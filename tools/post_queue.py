#!/usr/bin/env python3
"""Posts the items in queue/queue.json to Buffer (X, Threads and LinkedIn) as scheduled posts.
Safe to run any number of times: finished items are recorded in queue/state.json and never posted twice.
Python standard library only. Exit code 1 if anything needs attention (the workflow then opens a GitHub issue)."""
import base64, json, os, sys, time, urllib.request, urllib.error, datetime as dt, mimetypes

API = os.environ.get('BUFFER_API_URL', 'https://api.buffer.com')
UPLOAD = os.environ.get('BUFFER_UPLOAD_URL', 'https://uploads.buffer.com')
KEY = os.environ.get('BUFFER_API_KEY', '')
ORG = '6b171d3190b1909f40092dbd'
CH = {'twitter': '6b171d525ead0a865d4b8992', 'threads': '6b1b45745ead0a865d8c9573', 'linkedin': '6b171d745ead0a865d4b8aaf'}
WINDOW_DAYS = int(os.environ.get('WINDOW_DAYS', '10'))   # only post items due within this many days
MAX_SCHEDULED = int(os.environ.get('MAX_SCHEDULED', '7'))  # never more than 7 of my posts scheduled per channel, the rest is Abyan's own room
MAXLEN = {'twitter': 4000, 'threads': 500, 'linkedin': 3000}
Q, S = 'queue/queue.json', 'queue/state.json'
DRY = '--dry-run' in sys.argv
problems, notes = [], []

def now(): return dt.datetime.now(dt.timezone.utc)
def parse(s): return dt.datetime.fromisoformat(s)
def load(p): return json.load(open(p))
def save(p, d): json.dump(d, open(p, 'w'), indent=1)

def http(method, url, headers=None, data=None, tries=4):
    err = None
    for n in range(tries):
        req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.status, r.read().decode()
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors='replace')
            if e.code in (429, 500, 502, 503, 504) and n < tries - 1:
                time.sleep(min(60, 5 * 2 ** n)); err = (e.code, body); continue
            return e.code, body
        except Exception as e:
            err = (0, str(e))
            if n < tries - 1: time.sleep(5 * 2 ** n); continue
    return err

def gql(query, variables=None):
    st, body = http('POST', API, {'Content-Type': 'application/json', 'Authorization': 'Bearer ' + KEY},
                    json.dumps({'query': query, 'variables': variables or {}}).encode())
    try: return json.loads(body)
    except Exception: return {'errors': [{'message': f'HTTP {st}: {body[:300]}'}]}

def upload(path, state):
    if path in state['assets']: return state['assets'][path]
    data = open(path, 'rb').read()
    if len(data) > 100 * 1024 * 1024: raise RuntimeError(f'{path} is over 100 MB')
    md = ','.join(f'{k} {base64.b64encode(v.encode()).decode()}' for k, v in
                  (('filename', os.path.basename(path)), ('organizationId', ORG)))
    st, body = http('POST', UPLOAD + '/uploads', {
        'Authorization': 'Bearer ' + KEY, 'Tus-Resumable': '1.0.0',
        'Content-Type': 'application/offset+octet-stream', 'Upload-Length': str(len(data)),
        'Upload-Metadata': md}, data)
    if st not in (200, 201): raise RuntimeError(f'upload of {path} failed: HTTP {st} {body[:200]}')
    a = json.loads(body)
    aid, kind = a['id'], a.get('type', 'image')
    for wait in (0, 5, 10, 20, 40, 60):
        if a.get('status', 'ready') == 'ready': break
        time.sleep(wait)
        r = gql('query($i:AssetsInput!){assets(input:$i){edges{node{id status type}}}}', {'i': {'organizationId': ORG, 'ids': [aid]}})
        try: a = r['data']['assets']['edges'][0]['node']
        except Exception: pass
    if a.get('status', 'ready') != 'ready': raise RuntimeError(f'asset {aid} not ready: {a.get("status")}')
    if path.lower().endswith('.pdf'): kind = 'document'
    state['assets'][path] = {'id': aid, 'type': kind}
    return state['assets'][path]


def strip_tags(t):
    # X and Threads never use hashtags (Abyan, 20 Dec 2026)
    keep = [l for l in t.split('\n') if not (l.strip() and all(w.startswith('#') for w in l.split()))]
    return '\n'.join(keep).strip()

def caption(item, ch):
    t = item.get('text_' + ch) or item.get('text_linkedin') or item['text']
    t = strip_tags(t) if ch in ('twitter', 'threads') else t
    if ch == 'twitter':
        # verified official X handles only (Abyan, 28 Dec 2026); Threads never tagged
        for m in item.get('mentions', []):
            if m.get('x') and m['x'] not in t: t = t.replace(m['name'], m['x'], 1)
    return t

def li_annotations(item, txt):
    out = []
    for m in item.get('mentions', []):
        s = txt.find(m['name'])
        if s < 0: continue
        out.append({'id': m['li_id'], 'link': 'https://www.linkedin.com/company/' + m['li_vanity'] + '/',
                    'entity': 'urn:li:organization:' + m['li_id'], 'vanityName': m['li_vanity'],
                    'localizedName': m['name'], 'start': s, 'length': len(m['name'])})
    return out

def split500(t):
    parts, cur = [], ''
    for para in t.strip().split('\n\n'):
        c = (cur + '\n\n' + para) if cur else para
        if len(c) <= 500: cur = c
        else:
            if cur: parts.append(cur)
            cur = para
    parts.append(cur)
    return parts

CREATE = '''mutation($i: CreatePostInput!){createPost(input:$i){__typename
 ... on PostActionSuccess{post{id status dueAt}} ... on MutationError{message}}}'''

def asset_obj(item, a, k):
    if a['type'] == 'document': return {'document': {'id': a['id'], 'title': item.get('doc_title', 'Slides')}}
    if a['type'] == 'video': return {'video': {'id': a['id']}}
    alts = item.get('alt_text') or []
    o = {'image': {'id': a['id']}}
    if k < len(alts) and alts[k]: o['image']['metadata'] = {'altText': alts[k][:900]}
    return o

def create(item, ch, assets, with_topic):
    txt = caption(item, ch)
    parts = split500(txt) if ch == 'threads' else [txt]
    inp = {'channelId': CH[ch], 'text': parts[0], 'schedulingType': 'automatic', 'mode': 'customScheduled',
           'dueAt': parse(item['due']).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'),
           'assets': [asset_obj(item, a, k) for k, a in enumerate(assets)]}
    if item.get('tag_id'): inp['tagIds'] = [item['tag_id']]
    if ch == 'linkedin' and li_annotations(item, parts[0]):
        inp['metadata'] = {'linkedin': {'annotations': li_annotations(item, parts[0])}}
    if ch == 'threads':
        md = {'type': 'post'}
        if with_topic: md['topic'] = item.get('threads_topic', 'AI Threads')
        if len(parts) > 1:
            md['thread'] = [{'text': parts[0], 'assets': inp['assets']}] + [{'text': x} for x in parts[1:]]
        inp['metadata'] = {'threads': md}
    r = gql(CREATE, {'i': inp})
    if r.get('errors') and (inp.get('tagIds') or any('metadata' in x.get('image', {}) for x in inp['assets'])):
        # extras (tag, alt text) are never allowed to block a post: retry plain
        inp.pop('tagIds', None)
        inp.pop('metadata', None) if ch == 'linkedin' else None
        for x in inp['assets']:
            if 'image' in x: x['image'].pop('metadata', None)
        if ch == 'threads' and 'thread' in inp.get('metadata', {}).get('threads', {}):
            inp['metadata']['threads']['thread'][0]['assets'] = inp['assets']
        r = gql(CREATE, {'i': inp})
    return r

def scheduled_count(ch):
    """How many 1 PM posts (13.00 London) are scheduled in Buffer for this channel right now. None if unknown.
    The extra 8.30, 9, 6 and 7 PM posts are not counted, so they can never block a 1 PM post (fix 30 Dec 2026).
    Buffer itself allows 10 scheduled posts per channel, so if the channel is full the post still waits."""
    from zoneinfo import ZoneInfo
    try:
        r = gql('query($i: PostsInput!){posts(first:100,input:$i){edges{node{id dueAt}}}}',
                {'i': {'organizationId': ORG, 'filter': {'status': ['scheduled'], 'channelIds': [CH[ch]]}}})
        edges = r['data']['posts']['edges']
        one_pm = 0
        for e in edges:
            d = dt.datetime.fromisoformat(e['node']['dueAt'].replace('Z', '+00:00')).astimezone(ZoneInfo('Europe/London'))
            if d.hour == 13 and d.minute == 0: one_pm += 1
        return 10 if len(edges) >= 10 else one_pm
    except Exception:
        return None

def check(items):
    ok = True
    for it in items:
        for ch in it['channels']:
            t=caption(it, ch)
            if ch == 'threads': ok_len = all(len(x) <= 500 for x in split500(t))
            else: ok_len = len(t) <= MAXLEN[ch]
            if not ok_len: problems.append(f"{it['id']}: text too long for {ch} ({len(t)})"); ok = False
        for m in it['media'] + it.get('media_linkedin', []):
            if not os.path.exists(m): problems.append(f"{it['id']}: missing file {m}"); ok = False
    return ok

def main():
    q, state = load(Q), load(S)
    items = q['items']
    check(items)
    if DRY:
        print('items:', len(items), 'problems:', problems or 'none'); return 1 if problems else 0
    if not KEY: print('BUFFER_API_KEY is not set'); return 1
    counts = {}
    for it in sorted(items, key=lambda x: x['due']):
        due = parse(it['due'])
        pending = [c for c in it['channels'] if f"{it['id']}|{c}" not in state['done']]
        if not pending: continue
        if due <= now() + dt.timedelta(minutes=5):
            problems.append(f"{it['id']}: due time {it['due']} has passed and it was never posted (post it by hand or move the date)"); continue
        if due > now() + dt.timedelta(days=WINDOW_DAYS): continue
        try:
            amap = {c: [upload(m, state) for m in it.get('media_' + c, it['media'])] for c in pending}
        except Exception as e:
            problems.append(f"{it['id']}: {e}"); save(S, state); continue
        for ch in list(pending):
            used = counts.get(ch)
            if used is None: used = counts[ch] = scheduled_count(ch)
            if used is None:
                notes.append(f"{it['id']} {ch}: could not count scheduled posts, not posted"); pending.remove(ch); continue
            if used >= MAX_SCHEDULED:
                notes.append(f"{it['id']} {ch}: {used} already scheduled, cap is {MAX_SCHEDULED}, waiting (room kept for Abyan)"); pending.remove(ch); continue
        for ch in pending:
            r = create(it, ch, amap[ch], True)
            res = (r.get('data') or {}).get('createPost') or {}
            if res.get('__typename') == 'PostActionSuccess':
                counts[ch] = counts.get(ch, 0) + 1
                state['done'][f"{it['id']}|{ch}"] = res['post']['id']; state['log'].append(f"{now().isoformat()} posted {it['id']} {ch}")
            else:
                msg = res.get('message') or json.dumps(r.get('errors') or r)[:300]
                if ch == 'threads' and 'topic' in msg.lower():
                    r = create(it, ch, amap[ch], False); res = (r.get('data') or {}).get('createPost') or {}
                    if res.get('__typename') == 'PostActionSuccess':
                        state['done'][f"{it['id']}|{ch}"] = res['post']['id']
                        notes.append(f"{it['id']} on Threads was scheduled WITHOUT the AI Threads topic ({msg})"); continue
                if 'limit' in msg.lower():
                    notes.append(f"{it['id']} {ch}: Buffer limit reached, will retry next run")
                else:
                    problems.append(f"{it['id']} {ch}: {msg}")
            save(S, state)
    state['log'] = state['log'][-50:]
    save(S, state)
    left = [f"{i['id']}|{c}" for i in items for c in i['channels'] if f"{i['id']}|{c}" not in state['done']]
    summary = {'problems': problems, 'notes': notes, 'still_waiting': left}
    json.dump(summary, open('queue/last_run.json', 'w'), indent=1)
    print(json.dumps(summary, indent=1))
    return 1 if problems else 0

if __name__ == '__main__':
    sys.exit(main())
