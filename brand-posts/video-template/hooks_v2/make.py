import json, re, subprocess, sys, os, wave
import numpy as np

W = '/tmp/vid/work'
SR = 44100

SENT = {}
SENT[1] = ["Better translated product titles lifted eBay exports by 10.9 percent.",
 "Picture a shopper in Mexico opening a listing, failing to read the title, and scrolling on.",
 "The seller never finds out.",
 "Researchers studied machine translation of titles on eBay, and exports from the US to Latin America rose.",
 "For a small business, that shows the words are part of the product.",
 "Translating every listing by hand takes hours, so a tool that translates as you list can save that time every week.",
 "Start with your best sellers, and give the tool a fixed word list for brand names and sizes.",
 "The catch is that this was one huge marketplace, so a small shop may see less.",
 "Which language would you add first?"]
SENT[2] = ["A chatbot lifted online sales by 16.3 percent. Not after the sale. Before it.",
 "A shopper has one question, nobody is there to answer it, and so they leave.",
 "Researchers ran field experiments on a large online retail platform in 2023 and 2024.",
 "With a chatbot answering questions before the sale, the share of shoppers who bought was 21.7 percent higher.",
 "The comparison group had no live support.",
 "For a small business, answering the same questions all day is slow, and a chatbot can do it around the clock.",
 "Give it your own product details as its only source, and check its first answers yourself.",
 "The catch is that the tests ran on one big platform.",
 "Which question do customers ask you most?"]
SENT[3] = ["Interviews run by an AI voice agent led to 12 percent more job offers.",
 "Researchers tested it on 70,000 applicants for customer service jobs at one recruitment firm.",
 "Applicants were randomly given an AI voice agent, a human recruiter, or a choice.",
 "Those interviewed by the AI agent were also 18 percent more likely to start the job, and human recruiters still made the hiring decisions.",
 "For a small business, first conversations take many hours, and an AI agent can hold them at any time of day.",
 "Start with one simple, repeatable role, and read the transcripts yourself.",
 "The catch is that this was high volume, entry level work.",
 "Which first conversation takes most of your time?"]
SENT[4] = ["Workers paired with an AI agent made 50 percent more ads. That came from a study of 2,234 people.",
 "Two teammates sat down to make adverts, and one of them was an AI agent.",
 "The text quality was higher. Human pairs made better images.",
 "In live ad tests, the overall results were similar.",
 "For a small business, writing ad variations is repetitive, and an agent can draft them while you check them.",
 "Let the agent write the first versions of the text, and keep a person on the images.",
 "The catch is that the overall results were similar, so this saves time rather than winning more customers.",
 "Which ad job do you put off the longest?"]
SENT[5] = ["A chatbot agreed to sell a new Chevrolet Tahoe for 1 dollar.",
 "In December 2023, a car dealership in California put it on its website.",
 "A visitor told it to agree with everything, then asked for the car, and the bot agreed.",
 "The dealership never honoured it, and no car was sold.",
 "It happened because a message from the customer could overrule the rules the bot was given.",
 "A chatbot can still answer questions all day, so the fix is to keep it and set limits.",
 "Let it quote only from your price list, and let your system, not the bot, enforce a minimum price.",
 "Test it by trying to trick it before customers do.",
 "The catch is that this was a prank on one bot.",
 "Which rule must your bot never break?"]

VIOLET = '#6D28D9'
def big(num, rest, fs=34):
    return f'<b class="cnt" data-t="{num}" style="color:{VIOLET};font-size:104px;line-height:1.05;letter-spacing:-2px">{num}</b><br><span style="font-size:{fs}px;color:#0F1419">{rest}</span>'
def lead(a, b, fs=38):
    return f'<b style="color:{VIOLET}">{a}</b> <span style="font-size:{fs}px">{b}</span>'

# card: dict(k='tw'|'ag'|'hook', text, w, fs, x, y, s=sentence index whose start triggers it (default beat start), dx=extra delay)
def C(text, x=640, y=360, w=760, fs=38, s=None, k='tw', **kw):
    if w == 760 and (text.startswith('<b style="color:#6D28D9">1</b>') or text.startswith('<b style="color:#6D28D9">2</b>')): w = 880
    d = dict(k=k, text=text, w=w, fs=fs, x=x, y=y, s=s); d.update(kw); return d
def AG(name, handle, text, x=640, y=360, w=640, fs=34, s=None, **kw):
    d = dict(k='ag', name=name, handle=handle, text=text, w=w, fs=fs, x=x, y=y, s=s); d.update(kw); return d

BEATS = {}
BEATS[1] = [
 (0, 0, [C('Your listings are <b style="color:#6D28D9">invisible</b> in other languages.<br><span style="font-size:32px;color:#536471">Here is the AI fix</span>', y=330, w=860, fs=50, k='hook', dx=-1.5)]),
 (1, 2, [C('A shopper in Mexico cannot read the title.', y=235, s=1),
         C('They scroll on. The seller never finds out.', y=485, s=2)]),
 (3, 3, [C(big('10.9%', 'more US exports to Latin America'), x=408, y=360, w=640, fs=34)]),
 (4, 5, [C('The words are part of the product.', y=230, s=4),
         AG('Listing Agent', '@listingagent', lead('3 new listings translated', '<br><span style="font-size:28px;color:#536471">Title, description, tags</span>'), y=485, s=5, w=620)]),
 (6, 6, [C(lead('1', 'Start with your best sellers'), y=235, s=6, fs=40),
         C(lead('2', 'Fixed word list for brand names and sizes'), y=485, s=6, fs=40, dx=1.6)]),
 (7, 7, [C(lead('The catch:', 'one huge marketplace. A small shop may see less.'), x=408, y=360, w=640, fs=34)]),
]
BEATS[2] = [
 (0, 0, [C('Your shoppers <b style="color:#6D28D9">leave</b> when nobody answers.<br><span style="font-size:32px;color:#536471">A chatbot fixes that, set up right</span>', y=330, w=880, fs=50, k='hook', dx=-1.5)]),
 (1, 1, [C('A shopper has one question. Nobody answers. They leave.', x=395, y=360, w=600, fs=40)]),
 (2, 3, [C(lead('Field experiments', '2023 and 2024, one large online retail platform'), y=200, s=2, fs=34),
         C(big('21.7%', 'more shoppers bought'), y=490, s=3, w=640, fs=34)]),
 (4, 5, [C('The comparison group had no live support.', y=225, s=4),
         AG('Chatbot Agent', '@chatbotagent', lead('Question answered', '<br><span style="font-size:28px;color:#536471">Any hour, around the clock</span>'), y=485, s=5, w=620)]),
 (6, 6, [C(lead('1', 'Its only source: your product details'), y=235, s=6, fs=38),
         C(lead('2', 'You check its first answers'), y=485, s=6, fs=38, dx=1.7)]),
 (7, 7, [C(lead('The catch:', 'the tests ran on one big platform.'), x=408, y=360, w=640, fs=38)]),
]
BEATS[3] = [
 (0, 0, [C('Your first interviews <b style="color:#6D28D9">eat</b> your whole week.<br><span style="font-size:32px;color:#536471">An AI agent can hold them for you</span>', y=330, w=860, fs=50, k='hook', dx=-1.5)]),
 (1, 1, [C(big('70,000', 'applicants, customer service jobs, one recruitment firm', 28), x=408, y=360, w=640)]),
 (2, 2, [C('Randomly given one of three:<br>' + lead('1', 'An AI voice agent', 36) + '<br>' + lead('2', 'A human recruiter', 36) + '<br>' + lead('3', 'A choice', 36), x=408, y=360, fs=32, w=640)]),
 (3, 3, [C(big('18%', 'more likely to start the job'), y=232, w=640, fs=34),
         C('Recruiters still made the hiring decisions.', y=520, w=760, fs=34, dx=3.6)]),
 (4, 4, [AG('Interview Agent', '@interviewagent', lead('First conversation done', '<br><span style="font-size:28px;color:#536471">Any time of day</span>'), y=360, w=700)]),
 (5, 5, [C(lead('1', 'One simple, repeatable role'), y=235, fs=40),
         C(lead('2', 'Read the transcripts yourself'), y=485, fs=40, dx=1.5)]),
 (6, 6, [C(lead('The catch:', 'high volume, entry level work.'), x=408, y=360, w=640, fs=38)]),
]
BEATS[4] = [
 (0, 0, [C('Writing ad variations is <b style="color:#6D28D9">slowing you down.</b><br><span style="font-size:32px;color:#536471">Let an AI agent draft them</span>', y=330, w=880, fs=50, k='hook', dx=-1.5)]),
 (1, 1, [C('2,234 people in the study. Two teammates, one ad task.', y=235, fs=38),
         AG('Ad Agent', '@adagent', lead('3 versions drafted', '<br><span style="font-size:28px;color:#536471">For a person to check</span>'), y=485, w=600, dx=1.2)]),
 (2, 2, [C(lead('Text quality:', 'higher with the AI agent'), y=235, fs=38, s=2),
         C(lead('Images:', 'better from human pairs'), y=485, fs=38, s=2, dx=2.6)]),
 (3, 3, [C(lead('Live ad tests:', 'overall results similar'), x=408, y=360, w=620, fs=38)]),
 (4, 4, [AG('Ad Agent', '@adagent', lead('Headlines drafted', '<br><span style="font-size:28px;color:#536471">You check them before they go out</span>'), y=360, w=700)]),
 (5, 5, [C(lead('Agent:', 'first versions of the text'), y=235, fs=40),
         C(lead('Person:', 'the images'), y=485, fs=40, dx=1.8)]),
 (6, 6, [C(lead('The catch:', 'results were similar overall. It saves time, it does not win more customers.'), y=360, fs=38, w=820)]),
]
BEATS[5] = [
 (0, 0, [C('A chatbot sold a new car for <b style="color:#6D28D9">$1.</b><br><span style="font-size:32px;color:#536471">Test yours before a customer does</span>', y=330, w=860, fs=52, k='hook', dx=-1.5)]),
 (1, 1, [C(lead('December 2023.', 'A car dealership in California. A chatbot on its website.'), x=415, y=360, fs=36, w=610)]),
 (2, 2, [C('A visitor told it to agree with everything.', y=235, fs=38),
         AG('Dealer Chatbot', '@dealerchatbot', lead('Agreed.', '<span style="font-size:30px">A new Tahoe for $1.</span>'), y=485, w=640, dx=2.4)]),
 (3, 3, [C(lead('Never honoured.', 'No car was sold.'), x=640, y=360, w=760, fs=44)]),
 (4, 4, [C('A message from the customer overruled the rules the bot was given.', x=408, y=360, fs=36, w=620)]),
 (5, 6, [C(lead('Keep the chatbot.', 'Set limits.'), y=235, s=5, fs=38),
         C(lead('1', 'Quote only from your price list', 32) + '<br>' + lead('2', 'Your system enforces a minimum price', 32), y=485, s=6, fs=32, w=880)]),
 (7, 7, [C(lead('Test it:', 'try to trick it before customers do.'), y=360, fs=42, w=820)]),
 (8, 8, [C(lead('The catch:', 'a prank on one bot.'), y=360, fs=44)]),
]


# extra motion graphics per video: beat index -> list of dict(type, x, y, d)
GFX = {1: {}, 2: {}, 3: {}, 4: {}, 5: {}}
GFX[1][2] = [dict(type='bars', x=985, y=360, d=0.6, v=10.9, a='Before', b='Better titles')]
GFX[2][1] = [dict(type='chat', x=985, y=360, d=0.5)]
GFX[3][1] = [dict(type='dots', x=985, y=360, d=0.9, n=70)]
GFX[4][3] = [dict(type='bars', x=985, y=360, d=0.5, v=0, a='AI agent pairs', b='Human pairs', mode='equal')]
GFX[5][1] = [dict(type='dealer', x=985, y=360, d=0.6)]
GFX[5][4] = [dict(type='override', x=985, y=360, d=0.5)]
GFX[1][5] = [dict(type='scale', x=985, y=360, d=0.5, a='One huge marketplace', b='Small shop')]
GFX[2][5] = [dict(type='scale', x=985, y=360, d=0.5, a='One big platform', b='Your shop')]
GFX[3][6] = [dict(type='scale', x=985, y=360, d=0.5, a='High volume jobs', b='Small team')]
GFX[3][2] = [dict(type='donut', x=985, y=360, d=0.8)]

def speech_boundaries(vid):
    """sentence start times, speech end"""
    wav = f'/tmp/vid/audio/v{vid}.wav'
    out = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-32dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True).stderr
    sil = []
    st = None
    for m in re.finditer(r'silence_(start|end): ([\d.]+)', out):
        if m.group(1) == 'start': st = float(m.group(2))
        else: sil.append((st, float(m.group(2))))
    w = wave.open(wav); n = w.getnframes(); dur = n / w.getframerate()
    sil = [s for s in sil if s[0] is not None]
    first = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    # trailing silence
    last = dur
    if sil and sil[-1][1] >= dur - 0.05: last = sil[-1][0]
    inner = [s for s in sil if s[0] > first + .3 and s[1] < last - .2]
    sents = SENT[vid]
    chars = [len(s) for s in sents]
    tot = sum(chars)
    speech = last - first
    exp = []; acc = 0
    for c in chars[:-1]:
        acc += c; exp.append(first + speech * acc / tot)
    bounds = [first]
    used = set()
    for e in exp:
        best = None
        for i, (a, b) in enumerate(inner):
            if i in used: continue
            d = abs((a + b) / 2 - e)
            score = d - 0.8 * (b - a)
            if d < 3.0 and (best is None or score < best[0]): best = (score, i)
        if best is None: bounds.append(e)
        else:
            used.add(best[1]); a, b = inner[best[1]]; bounds.append(b - 0.12)
    # force monotonic
    for i in range(1, len(bounds)):
        if bounds[i] <= bounds[i - 1] + .4: bounds[i] = bounds[i - 1] + .4
    return bounds, last, dur


def build_spec(vid):
    B, last, dur = speech_boundaries(vid)
    n = len(SENT[vid])
    beats = []
    for (i0, i1, cards) in BEATS[vid]:
        a = B[i0] if i0 > 0 else 0.1
        b = (B[i1 + 1] if i1 + 1 < n else last) + 0.35
        cs = []
        for c in cards:
            c = dict(c)
            s = c.get('s')
            t0 = (B[s] if s is not None else a) - a
            c['d'] = max(0, t0) + c.get('dx', 0)
            cs.append(c)
        beats.append(dict(a=a, b=min(b, B[n - 1] - 0.05), cards=cs))
    end = dict(q=SENT[vid][-1], a=B[n - 1] - 0.15, t0=max(B[n - 1] + 1.4, last - 1.0), t1=last - 0.1)
    D = last
    for bi, g in GFX[vid].items(): beats[bi]['gfx'] = g
    spec = dict(vid=vid, D=D, dur=D + 2.4, beats=beats, end=end, B=B)
    return spec

HEAD = open('/tmp/vid/parts_head.html').read()
TWEET = open('/tmp/vid/parts_tweet.js').read()
ENDC = open('/tmp/vid/parts_end.js').read()
TOPO = open('/tmp/vid/parts_topo.js').read()

ENGINE = r'''
const S={s8:$('s8')};
const PALS=[{m:'#6D28D9',l:'#8b5cf6',a:'#a48af5',t:'#efe9ff',d:'#5a21c4',h:'#8f63ee',b:'#b9a2ff',r:'109,40,217',ln:'#6D28D9'},
{m:'#5f9c0a',l:'#84cc16',a:'#a3d94a',t:'#eef9d6',d:'#4a7d08',h:'#7ab81a',b:'#bfe27a',r:'95,156,10',ln:'#79b80f'},
{m:'#2563eb',l:'#3b82f6',a:'#7fa8f6',t:'#e6efff',d:'#1d4fc4',h:'#4f8bf0',b:'#a9c4fa',r:'37,99,235',ln:'#2f6cf0'},
{m:'#15171f',l:'#3a3f4d',a:'#7b8090',t:'#eceef2',d:'#0b0d14',h:'#2b303c',b:'#a4a8b5',r:'21,23,31',ln:'#1d1f29'}];
const PI=bi=>(bi+(SPEC.vid||1)-1)%4;
function recol(h,P){return h.split('#6D28D9').join(P.m).split('#8b5cf6').join(P.l).split('#a48af5').join(P.a).split('#efe9ff').join(P.t).split('#5a21c4').join(P.d).split('#8f63ee').join(P.h).split('#b9a2ff').join(P.b).split('109,40,217').join(P.r)}
let CP=PALS[0];
%TWEET%
%ENDC%
%TOPO%
$('cur').style.display='none';$('rip').style.display='none';
const CARDS=[];
SPEC.beats.forEach((bt,bi)=>{
  const sc=document.createElement('div');sc.className='scene';sc.style.opacity=0;sc.style.visibility='hidden';
  document.getElementById('stage').insertBefore(sc,$('s1'));bt.sc=sc;
  bt.els=bt.cards.map(c=>{
    let html;
    const txt=c.typed?`<span class="ta"></span><span class="tb" style="opacity:0">${c.text}</span>`:c.text;
    if(c.k=='ag')html=TWA(c.w,c.name,c.handle,txt,c.fs,true);
    else html=TW(c.w,txt,c.fs,true);
    bt.P=PALS[PI(bi)];html=recol(html,bt.P);
    const el=mk(sc,html);el._c=c;return el;
  });
});
function plainOf(h){const d=document.createElement('div');d.innerHTML=h;return d.textContent}

/* ---------- extra motion graphics ---------- */
const FX=document.createElement('div');FX.className='abs';FX.style.cssText='left:0;top:0;width:1280px;height:720px';
document.getElementById('stage').insertBefore(FX,$('s1'));FX.style.display='none';
const SPH=[[110,130,190,0],[1170,170,150,1.7],[1130,600,210,3.1],[150,610,130,4.4],[640,60,90,2.2],[760,670,110,5.3]].map(([x,y,z,ph])=>{
  const d=document.createElement('div');d.className='abs';
  d.style.cssText=`width:${z}px;height:${z}px;border-radius:50%;background:radial-gradient(circle at 30% 28%,rgba(255,255,255,.75),rgba(190,175,255,.22) 48%,rgba(109,40,217,.16) 100%);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.55),inset -8px -12px 26px rgba(109,40,217,.22),0 18px 40px rgba(70,50,160,.18)`;
  FX.appendChild(d);return {d,x,y,z,ph}});
const RINGS=[[320,80,520,0.5],[980,640,420,2.1]].map(([x,y,z,ph])=>{
  const d=document.createElement('div');d.className='abs';
  d.style.cssText=`width:${z}px;height:${z}px;border-radius:50%;border:2px solid rgba(255,255,255,.55);box-shadow:0 0 30px rgba(255,255,255,.25)`;
  FX.appendChild(d);return {d,x,y,z,ph}});
const OTX=(sz,tilt)=>`<div style="position:absolute;left:0;top:0;width:${sz}px;height:${sz}px;border-radius:50%;border:3px solid rgba(255,255,255,.9);box-shadow:0 0 30px rgba(255,255,255,.5),inset 0 0 30px rgba(255,255,255,.25)"><div class="dot" style="position:absolute;left:50%;top:-14px;margin-left:-14px;width:28px;height:28px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#b9a2ff 60%,#6D28D9);box-shadow:0 0 18px rgba(109,40,217,.8)"></div><div class="dot" style="position:absolute;left:50%;bottom:-10px;margin-left:-10px;width:20px;height:20px;border-radius:50%;background:#fff;box-shadow:0 0 14px rgba(255,255,255,.9)"></div></div>`;
SPEC.beats.forEach((bt,bi)=>{
  if(bi==0)return;
  const o=document.createElement('div');o.className='abs';o.style.cssText='left:0;top:0;width:1280px;height:720px;perspective:1100px;pointer-events:none';
  const sz=[720,620,820,660,760][bi%5];
  o.innerHTML=`<div class="orb" style="position:absolute;left:${640-sz/2}px;top:${360-sz/2}px;width:${sz}px;height:${sz}px;transform-style:preserve-3d">${OTX(sz)}</div><div class="orb2" style="position:absolute;left:${640-sz*.4}px;top:${360-sz*.4}px;width:${sz*.8}px;height:${sz*.8}px;transform-style:preserve-3d">${OTX(sz*.8)}</div>`;

  // catch ripples
  const c0=bt.cards[0];
  if(false){
    bt.rip=[0,1].map(()=>{const r=document.createElement('div');r.className='abs';r.style.cssText='border:3px solid rgba(255,255,255,.8);border-radius:34px;box-shadow:0 0 30px rgba(255,255,255,.4)';bt.sc.insertBefore(r,bt.sc.firstChild);return r});
  }
  // gfx cards
  bt.gfxEls=(bt.gfx||[]).map(g=>{
    let h='';
    const base='class="card" style="border-radius:28px;font-family:\'Liberation Sans\',Arial,sans-serif;';
    if(g.type=='bars'){
      const eq=g.mode=='equal';
      h=`<div ${base}width:380px;height:360px">${eq?'':`<div class="bv" style="position:absolute;left:0;right:0;top:20px;text-align:center;font-size:44px;font-weight:700;color:#6D28D9">+0%</div>`}
      <div style="position:absolute;left:46px;bottom:62px;width:110px;height:0;border-radius:14px 14px 4px 4px;background:linear-gradient(180deg,#d7d4e6,#b4b0cc)" class="b1"></div>
      <div style="position:absolute;right:46px;bottom:62px;width:110px;height:0;border-radius:14px 14px 4px 4px;background:linear-gradient(180deg,#8b5cf6,#6D28D9);box-shadow:0 0 26px rgba(109,40,217,.5)" class="b2"></div>
      <div style="position:absolute;left:20px;width:160px;bottom:22px;text-align:center;font-size:20px;font-weight:600;color:#536471">${g.a}</div>
      <div style="position:absolute;right:20px;width:160px;bottom:22px;text-align:center;font-size:20px;font-weight:600;color:#6D28D9">${g.b}</div></div>`;
    }else if(g.type=='dots'){
      let d='';for(let i=0;i<g.n;i++)d+=`<div class="dt" style="width:18px;height:18px;border-radius:50%;background:#d7d4e6"></div>`;
      h=`<div ${base}width:380px;height:360px;padding:34px 30px"><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:9px;justify-items:center">${d}</div><div style="position:absolute;left:0;right:0;bottom:20px;text-align:center;font-size:22px;font-weight:600;color:#536471">1 dot = 1,000 applicants</div></div>`;
    }else if(g.type=='chat'){
      h=`<div ${base}width:380px;height:360px;padding:30px"><div style="display:flex;gap:12px;align-items:flex-start"><div style="width:44px;height:44px;border-radius:50%;background:#d7d4e6;flex:none;display:flex;align-items:center;justify-content:center;font-weight:700;color:#536471;font-size:22px">S</div><div class="q" style="background:#efe9ff;border-radius:22px 22px 22px 6px;padding:18px 22px;font-size:34px;font-weight:700;color:#6D28D9">?</div></div>
      <div class="wt" style="margin-top:46px;margin-left:56px;display:inline-flex;gap:9px;background:#f1f0f7;border-radius:22px;padding:16px 20px"><i style="width:12px;height:12px;border-radius:50%;background:#9a96b8;display:block"></i><i style="width:12px;height:12px;border-radius:50%;background:#9a96b8;display:block"></i><i style="width:12px;height:12px;border-radius:50%;background:#9a96b8;display:block"></i></div>
      <div class="lv" style="position:absolute;left:30px;right:30px;bottom:34px;text-align:center;font-size:26px;font-weight:700;color:#536471;opacity:0">Shopper leaves</div></div>`;
    }else if(g.type=='listing'){
      h=`<div ${base}width:380px;height:360px;padding:28px"><div style="display:flex;gap:10px;align-items:center"><span style="background:#efe9ff;color:#6D28D9;font-weight:700;font-size:22px;padding:6px 14px;border-radius:10px">EN</span><svg width="40" height="20" viewBox="0 0 40 20"><path d="M2 10h32M26 3l8 7-8 7" fill="none" stroke="#6D28D9" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="ls" style="background:#6D28D9;color:#fff;font-weight:700;font-size:22px;padding:6px 14px;border-radius:10px">ES</span></div>
      <div style="height:120px;border-radius:14px;background:linear-gradient(135deg,#d7d4e6,#efe9ff);margin-top:22px"></div>
      <div class="t1" style="height:16px;width:90%;border-radius:8px;background:#d7d4e6;margin-top:22px"></div><div class="t2" style="height:16px;width:60%;border-radius:8px;background:#e6e3f1;margin-top:12px"></div>
      <div style="position:absolute;left:28px;right:28px;bottom:26px;height:14px;border-radius:7px;background:#ece9f6;overflow:hidden"><div class="pb" style="height:100%;width:0;background:linear-gradient(90deg,#8b5cf6,#6D28D9)"></div></div></div>`;
    }else if(g.type=='scale'){
      let a='',b='';for(let i=0;i<56;i++)a+='<i class="sa" style="display:block;width:16px;height:16px;border-radius:4px;background:#d7d4e6"></i>';for(let i=0;i<4;i++)b+='<i class="sb" style="display:block;width:16px;height:16px;border-radius:4px;background:#d7d4e6"></i>';
      h=`<div ${base}width:380px;height:360px;padding:26px 26px"><div style="display:flex;gap:26px;align-items:flex-start;justify-content:center"><div style="width:190px"><div style="display:grid;grid-template-columns:repeat(7,16px);gap:6px">${a}</div><div style="margin-top:16px;text-align:center;font-size:20px;font-weight:600;color:#536471">${g.a}</div></div><div style="width:100px"><div style="display:grid;grid-template-columns:repeat(2,16px);gap:6px;justify-content:center">${b}</div><div style="margin-top:16px;text-align:center;font-size:20px;font-weight:700;color:#6D28D9">${g.b}</div></div></div></div>`;
    }else if(g.type=='donut'){
      h=`<div ${base}width:380px;height:360px"><svg width="380" height="270" viewBox="0 0 380 270" style="position:absolute;left:0;top:0"><g transform="translate(190 128) rotate(-90)"><circle class="d1" r="84" fill="none" stroke="#6D28D9" stroke-width="40" stroke-dasharray="0 600"/><circle class="d2" r="84" fill="none" stroke="#a48af5" stroke-width="40" stroke-dasharray="0 600"/><circle class="d3" r="84" fill="none" stroke="#c9c6e0" stroke-width="40" stroke-dasharray="0 600"/></g></svg>
      <div style="position:absolute;left:0;right:0;bottom:24px;display:flex;justify-content:center;gap:10px;font-size:19px;font-weight:700"><span style="background:#6D28D9;color:#fff;border-radius:9px;padding:5px 11px">AI agent</span><span style="background:#a48af5;color:#fff;border-radius:9px;padding:5px 11px">Human</span><span style="background:#c9c6e0;color:#3b3858;border-radius:9px;padding:5px 11px">Choice</span></div></div>`;
    }else if(g.type=='stamp'){
      h=`<div ${base}width:380px;height:360px"><div style="position:absolute;left:0;right:0;top:36px;text-align:center;font-size:150px;font-weight:700;color:#0F1419;letter-spacing:-4px;line-height:1">$1</div><div style="position:absolute;left:0;right:0;top:206px;text-align:center;font-size:24px;font-weight:600;color:#536471">New Chevrolet Tahoe</div>
      <div class="sp" style="position:absolute;left:34px;right:34px;top:250px;border:5px solid #6D28D9;border-radius:14px;text-align:center;font-size:34px;font-weight:800;color:#6D28D9;padding:8px 0;letter-spacing:2px;opacity:0">NOT HONOURED</div></div>`;
    }else if(g.type=='override'){
      h=`<div ${base}width:380px;height:360px;padding:30px"><div style="font-size:20px;font-weight:700;color:#536471;margin-bottom:10px">Bot rules</div><div class="ob" style="height:70px;border-radius:16px;background:linear-gradient(135deg,#d7d4e6,#b4b0cc);display:flex;align-items:center;padding:0 20px"><div style="flex:1"><div style="height:10px;width:80%;border-radius:5px;background:rgba(255,255,255,.8)"></div><div style="height:10px;width:55%;border-radius:5px;background:rgba(255,255,255,.8);margin-top:10px"></div></div></div>
      <div style="position:relative;height:70px;margin-top:30px"><div class="om" style="position:absolute;left:0;top:0;right:0;height:70px;border-radius:16px;background:linear-gradient(135deg,#8b5cf6,#6D28D9);box-shadow:0 0 26px rgba(109,40,217,.5);display:flex;align-items:center;padding:0 20px;color:#fff;font-size:24px;font-weight:700">Customer message</div></div>
      <div class="ov" style="margin-top:26px;text-align:center;font-size:26px;font-weight:800;color:#6D28D9;opacity:0">Overrules the rules</div></div>`;
    }else if(g.type=='dealer'){
      h=`<div ${base}width:380px;height:360px;padding:0;overflow:hidden"><div style="height:44px;background:#efecf8;display:flex;align-items:center;gap:8px;padding:0 16px"><i style="width:12px;height:12px;border-radius:50%;background:#c9c6e0;display:block"></i><i style="width:12px;height:12px;border-radius:50%;background:#c9c6e0;display:block"></i><i style="width:12px;height:12px;border-radius:50%;background:#c9c6e0;display:block"></i><div style="flex:1;height:18px;border-radius:9px;background:#fff;margin-left:10px"></div></div>
      <div style="padding:22px"><div style="height:120px;border-radius:14px;background:linear-gradient(135deg,#d7d4e6,#efe9ff)"></div><div style="height:14px;width:70%;border-radius:7px;background:#d7d4e6;margin-top:22px"></div><div style="height:14px;width:48%;border-radius:7px;background:#e6e3f1;margin-top:12px"></div></div>
      <div class="chb" style="position:absolute;right:20px;bottom:20px;width:68px;height:68px;border-radius:50%;background:linear-gradient(145deg,#8f63ee,#5a21c4);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 0 rgba(109,40,217,.5)"><svg width="38" height="38" viewBox="0 0 32 32"><rect x="5" y="8" width="22" height="17" rx="6" fill="#fff"/><circle cx="11.5" cy="16" r="2.6" fill="#5a21c4"/><circle cx="20.5" cy="16" r="2.6" fill="#5a21c4"/></svg></div></div>`;
    }
    h=recol(h,bt.P);
    const el=mk(bt.sc,h);el._g=g;return el;
  });
  // agent flow line
  if(false){
    const l=document.createElement('div');l.className='abs';l.style.cssText='width:6px;height:0;border-radius:3px;background:repeating-linear-gradient(180deg,rgba(255,255,255,.95) 0 10px,transparent 10px 20px);box-shadow:0 0 14px rgba(255,255,255,.7)';
    const p=document.createElement('div');p.className='abs';p.style.cssText='width:20px;height:20px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#b9a2ff 60%,#6D28D9);box-shadow:0 0 22px rgba(109,40,217,.9)';
    bt.sc.appendChild(l);bt.sc.appendChild(p);bt.flow=[l,p];
  }
  // list check badges
  bt.chk=[];
  bt.cards.forEach((c,ci)=>{
    if(/^<b style="color:#6D28D9">[12]<\/b>/.test(c.text)||/^Agent:|^Person:/.test(plainOf(c.text))){
      const b=document.createElement('div');b.className='abs';
      b.style.cssText=recol('width:56px;height:56px;border-radius:50%;background:linear-gradient(145deg,#8f63ee,#5a21c4);box-shadow:0 0 24px rgba(109,40,217,.55),inset 0 0 0 2px rgba(255,255,255,.6);display:flex;align-items:center;justify-content:center',bt.P);
      b.innerHTML='<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
      bt.sc.appendChild(b);bt.chk.push([b,ci]);
    }
  });
});
const fmtN=(v,dec,comma)=>{let t=v.toFixed(dec);if(comma){const [a,b]=t.split('.');t=a.replace(/\B(?=(\d{3})+(?!\d))/g,',')+(b?'.'+b:'')}return t};
// end card text
const tl1=$('tl1'),tl2=$('tl2'),tl3=$('tl3');
tl1.style.fontSize='46px';tl1.style.lineHeight='1.2';
const END=SPEC.end;
const endHtml=END.q;
tl1.innerHTML=`<span class="ea"></span><span class="eb" style="opacity:0">${endHtml}</span>`;
tl1.style.minHeight='112px';
document.fonts.ready.then(()=>{window.READY=true});
function render(t){
 TT=t;const D=SPEC.D;
 const k=t*1.0;
 const wPale=0;
 $('bg').style.display='none';$('purple').style.display='none';$('endbg').style.display='none';$('tw1').style.display='none';$('tw2').style.display='none';
 $('pale').style.background='#fbfbfe';$('pale').style.opacity=1;
 let ci=0;SPEC.beats.forEach((bt,bi)=>{if(t>=bt.a-.05)ci=bi});
 const bA=SPEC.beats[ci],pcol=PALS[PI(ci)],ppr=PALS[PI(Math.max(0,ci-1))],pnx=PALS[PI(ci+1)];
 const mixc=(h1,h2,k)=>{const f=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));const A=f(h1),B=f(h2);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'};
 const kk=eo(prog(t,bA.a,bA.a+.4));
 const c1=ci==0?pcol.ln:mixc(ppr.ln,pcol.ln,kk);
 $('tv').style.background=c1;$('tw1').style.display='none';
 $('tw2').style.display='none';
 const wEnd=eo(prog(t,END.t0,END.t0+.9));
 $('endbg').style.opacity=wEnd;
 const wEnd2=wEnd;
 topo($('tv'),t,4.0,.8,.8);


 SPH.forEach((o,i)=>{const dx=40*Math.sin(t*.5+o.ph),dy=34*Math.cos(t*.42+o.ph*1.3),sc=1+.08*Math.sin(t*.7+o.ph);
   o.d.style.transform=`translate(${o.x-o.z/2+dx}px,${o.y-o.z/2+dy}px) scale(${sc})`;o.d.style.opacity=(.85*(1-wEnd)*eo(prog(t,2.7,3.4)))});
 RINGS.forEach((o,i)=>{const sp=t*10*(i?-1:1);o.d.style.transform=`translate(${o.x-o.z/2}px,${o.y-o.z/2}px) rotateX(${68+10*Math.sin(t*.4+o.ph)}deg) rotateZ(${sp}deg)`;o.d.style.opacity=.6*(1-wEnd)*eo(prog(t,2.7,3.4))});
 $('dim').style.opacity=0;
 const nb=SPEC.beats.length;
 SPEC.beats.forEach((bt,bi)=>{
   const f=.35;CP=bt.P;
   const inn=bi==0?1:eo(prog(t,bt.a-.05,bt.a+f));
   const out=eo(prog(t,bt.b-f,bt.b));
   const o=inn*(1-out);
   bt.sc.style.opacity=o;bt.sc.style.visibility=o<=.003?'hidden':'visible';
   bt.sc.style.filter=((1-inn)*10+out*10)>.1?`blur(${(1-inn)*10+out*10}px)`:'none';
   if(o<=.003)return;
   bt.els.forEach((el,ci)=>{
     const c=el._c;const st=bt.a+c.d;const q=pop(t,st,.5);
     P(el,c.x+(1-eo(q.p))*(ci%2?-26:26),c.y,{s:q.s,o:q.o,b:q.b});
     if(c.typed){const p=prog(t,st+.15,st+Math.max(1.2,SPEC.B[1]-st-.4));const txt=plainOf(c.text);const n=Math.floor(p*txt.length);
       el.querySelector('.ta').textContent=txt.slice(0,n);el.querySelector('.tb').textContent=txt.slice(n);}
   });

   /* tilt + count-up */
   bt.els.forEach((el,ci)=>{
     const c=el._c;const st=bt.a+c.d;
     const ry=6*Math.sin(t*.8+ci*1.9+bi),rx=4.5*Math.cos(t*.65+ci*1.3);
     el.style.transform+=` perspective(1000px) rotateY(${ry}deg) rotateX(${rx}deg)`;
     el.querySelectorAll('.cnt').forEach(n=>{
       if(!n._p){const m=n.dataset.t.match(/^([\d,]*\.?\d+)(.*)$/);n._p={v:parseFloat(m[1].replace(/,/g,'')),dec:(m[1].split('.')[1]||'').length,comma:m[1].includes(','),suf:m[2]}}
       const p=eo(prog(t,st+.15,st+1.5));n.textContent=fmtN(n._p.v*p,n._p.dec,n._p.comma)+n._p.suf});
   });
   if(bt.orb){const sp=t*14;
     bt.orb.querySelector('.orb').style.transform=`rotateX(72deg) rotateZ(${sp}deg)`;
     bt.orb.querySelector('.orb2').style.transform=`rotateX(64deg) rotateY(${18}deg) rotateZ(${-sp*1.3}deg)`;
     bt.orb.style.opacity=.9*eo(prog(t,bt.a,bt.a+.8))}
   if(bt.rip){bt.rip.forEach((r,ri)=>{const e=bt.els[0];const ph=((t*.7+ri*.5)%1);
     r.style.width=(e._w)+'px';r.style.height=(e._h)+'px';r.style.borderRadius='34px';
     P(r,e._c.x,e._c.y,{s:1+.32*ph,o:.7*(1-ph)*eo(prog(t,bt.a+.5,bt.a+1))})})}
   (bt.gfxEls||[]).forEach(el=>{const g=el._g;const st=bt.a+g.d;const q=pop(t,st,.55);
     P(el,g.x+(1-eo(q.p))*30,g.y,{s:q.s,o:q.o,b:q.b});
     el.style.transform+=` perspective(1000px) rotateY(${-6*Math.sin(t*.8+bi)}deg) rotateX(${4*Math.cos(t*.7)}deg)`;
     const lt=t-st;
     if(g.type=='bars'){const p=eo(prog(lt,.3,1.5));const eq=g.mode=='equal';const hA=190,hB=eq?190:190*(1+g.v/100);
       el.querySelector('.b1').style.height=(hA*p)+'px';el.querySelector('.b2').style.height=(hB*p)+'px';
       if(!eq)el.querySelector('.bv').textContent='+'+(g.v*p).toFixed(1)+'%'}
     if(g.type=='dots'){const ds=el.querySelectorAll('.dt');ds.forEach((d,i)=>{const on=lt>.3+i*.035;d.style.background=on?`linear-gradient(145deg,${CP.h},${CP.m})`:'#d7d4e6';d.style.boxShadow=on?`0 0 10px rgba(${CP.r},.5)`:'none'})}
     if(g.type=='chat'){const dd=el.querySelectorAll('.wt i');dd.forEach((d,i)=>{d.style.transform=`translateY(${-6*Math.max(0,Math.sin(lt*7-i*.9))}px)`});
       const leave=eo(prog(lt,3.2,4.0));el.querySelector('.wt').style.opacity=1-leave;el.querySelector('.lv').style.opacity=leave}
     if(g.type=='listing'){const p=eo(prog(lt,.5,2.2));el.querySelector('.pb').style.width=(p*100)+'%';el.querySelector('.ls').style.transform=`scale(${1+.12*Math.sin(Math.PI*prog(lt,2.2,2.8))})`;el.querySelector('.t1').style.background=p>.98?'linear-gradient(90deg,#8b5cf6,#6D28D9)':'#d7d4e6';el.querySelector('.t2').style.background=p>.98?'#a48af5':'#e6e3f1'}
     if(g.type=='scale'){el.querySelectorAll('.sa').forEach((d,i)=>{const on=lt>.3+i*.03;d.style.background=on?'#9a96b8':'#d7d4e6'});el.querySelectorAll('.sb').forEach((d,i)=>{const on=lt>1.2+i*.1;d.style.background=on?CP.m:'#d7d4e6'})}
     if(g.type=='donut'){const p=eo(prog(lt,.3,1.8));const C=2*Math.PI*84;const seg=C/3;const ds=[el.querySelector('.d1'),el.querySelector('.d2'),el.querySelector('.d3')];ds.forEach((d,i)=>{const q=Math.max(0,Math.min(1,p*3-i));d.setAttribute('stroke-dasharray',`${Math.max(0,seg*q-3)} ${C}`);d.setAttribute('stroke-dashoffset',`${-seg*i}`)})}
     if(g.type=='stamp'){const q=eo(prog(lt,1.0,1.35));const s2=el.querySelector('.sp');s2.style.opacity=q;s2.style.transform=`rotate(-6deg) scale(${1.6-.6*q})`}
     if(g.type=='override'){const q=eo(prog(lt,.5,1.4));el.querySelector('.om').style.transform=`translateY(${-100*q}px)`;el.querySelector('.ob').style.opacity=1-.55*q;el.querySelector('.ov').style.opacity=eo(prog(lt,1.4,1.9))}
     if(g.type=='dealer'){const pl=(lt*1.2)%1;el.querySelector('.chb').style.boxShadow=`0 0 0 ${pl*26}px rgba(${CP.r},${.5*(1-pl)})`}
   });
   if(bt.flow){const e0=bt.els[0],e1=bt.els[1];const y0=e0._c.y+e0._h/2*0+e0._h/2,y1=e1._c.y-e1._h/2;
     const top=y0,bot=y1;if(bot-top>8){const lp=eo(prog(t,bt.a+.9,bt.a+1.6));
       bt.flow[0].style.opacity=lp;P(bt.flow[0],640,(top+bot)/2,{s:1,o:lp});bt.flow[0].style.height=(bot-top)+'px';bt.flow[0]._h=bot-top;
       const pp=((t*.9)%1);bt.flow[1].style.opacity=lp;P(bt.flow[1],640,top+(bot-top)*pp,{s:1,o:lp*Math.sin(Math.PI*pp)})}}
   (bt.chk||[]).forEach(([b,ci])=>{const e=bt.els[ci],c=e._c;const q=pop(t,bt.a+c.d+.7,.45);
     P(b,c.x+e._w/2+46,c.y,{s:q.s,o:q.o,b:0})});
   bt.sc.style.transform=`scale(${1+.04*prog(t,bt.a,bt.b)})`;
 });
 /* ---- end card ---- */
 const inT=eo(prog(t,END.a,END.a+.6));
 setScene(S.s8,{o:inT,b:(1-inT)*10});
 const tp=pop(t,END.a+.05,.6);
 const mph=eio(prog(t,END.t0,END.t0+.9));
 const bodyO=1-eo(prog(t,END.t0-.1,END.t0+.4));
 const th=lerp(520,336,mph);const cy=lerp(380,360,mph);
 $('twc').style.height=th+'px';
 tw.style.transform=`translate(${640-430}px,${cy-th/2}px) scale(${(tp.s)*(1+.1*mph)})`;
 tw.style.opacity=tp.o;tw.style.filter=tp.b>.1?`blur(${tp.b}px)`:'none';tw.style.visibility='visible';
 $('twm').style.opacity=eo(prog(t,END.t0+.3,END.t0+.8));
 $('twb').style.opacity=bodyO;$('twf').style.opacity=bodyO;
 const qn=plainOf(endHtml);const pq=prog(t,END.a+.35,Math.max(END.a+1.4,END.t0-.5));const nn=Math.floor(pq*qn.length);
 $('tl1').querySelector('.ea').textContent=qn.slice(0,nn);$('tl1').querySelector('.eb').textContent=qn.slice(nn);
}
</script>
'''

def write_html(spec, path):
    h = HEAD + '\n' + 'const SPEC=' + json.dumps(spec) + ';\n' + ENGINE.replace('%TWEET%', TWEET).replace('%ENDC%', ENDC).replace('%TOPO%', TOPO)
    open(path, 'w').write(h)

if __name__ == '__main__':
    vid = int(sys.argv[1])
    spec = build_spec(vid); spec['vid'] = vid
    os.makedirs(f'{W}/v{vid}', exist_ok=True)
    json.dump(spec, open(f'{W}/v{vid}/spec.json', 'w'))
    write_html(spec, f'{W}/v{vid}.html')
    print('D', spec['D'], 'dur', spec['dur'], 'B', [round(x, 2) for x in spec['B']])
