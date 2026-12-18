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
    return f'<b style="color:{VIOLET};font-size:104px;line-height:1.05;letter-spacing:-2px">{num}</b><br><span style="font-size:{fs}px;color:#0F1419">{rest}</span>'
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
 (0, 0, [C('Better translated titles lifted eBay exports by 10.9%.', y=330, w=860, fs=50, k='hook', dx=-1.5)]),
 (1, 2, [C('A shopper in Mexico cannot read the title.', y=235, s=1),
         C('They scroll on. The seller never finds out.', y=485, s=2)]),
 (3, 3, [C(big('10.9%', 'more US exports to Latin America'), y=360, w=760, fs=36)]),
 (4, 5, [C('The words are part of the product.', y=230, s=4),
         AG('Listing Agent', '@listingagent', lead('3 new listings translated', '<br><span style="font-size:28px;color:#536471">Title, description, tags</span>'), y=485, s=5, w=620)]),
 (6, 6, [C(lead('1', 'Start with your best sellers'), y=235, s=6, fs=40),
         C(lead('2', 'Fixed word list for brand names and sizes'), y=485, s=6, fs=40, dx=1.6)]),
 (7, 7, [C(lead('The catch:', 'one huge marketplace. A small shop may see less.'), y=360, fs=40)]),
]
BEATS[2] = [
 (0, 0, [C('A chatbot lifted online sales by 16.3%. Before the sale, not after.', y=330, w=900, fs=48, k='hook', dx=-1.5)]),
 (1, 1, [C('A shopper has one question. Nobody answers. They leave.', y=360, fs=42)]),
 (2, 3, [C(lead('Field experiments', '2023 and 2024, one large online retail platform'), y=200, s=2, fs=34),
         C(big('21.7%', 'more shoppers bought'), y=490, s=3, w=640, fs=34)]),
 (4, 5, [C('The comparison group had no live support.', y=225, s=4),
         AG('Chatbot Agent', '@chatbotagent', lead('Question answered', '<br><span style="font-size:28px;color:#536471">Any hour, around the clock</span>'), y=485, s=5, w=620)]),
 (6, 6, [C(lead('1', 'Its only source: your product details'), y=235, s=6, fs=38),
         C(lead('2', 'You check its first answers'), y=485, s=6, fs=38, dx=1.7)]),
 (7, 7, [C(lead('The catch:', 'the tests ran on one big platform.'), y=360, fs=42)]),
]
BEATS[3] = [
 (0, 0, [C('AI voice interviews led to 12% more job offers.', y=330, w=860, fs=50, k='hook', dx=-1.5)]),
 (1, 1, [C(big('70,000', 'applicants, customer service jobs, one recruitment firm', 30), y=360, w=800)]),
 (2, 2, [C('Randomly given one of three:<br>' + lead('1', 'An AI voice agent', 36) + '<br>' + lead('2', 'A human recruiter', 36) + '<br>' + lead('3', 'A choice', 36), y=360, fs=34, w=760)]),
 (3, 3, [C(big('18%', 'more likely to start the job'), y=232, w=640, fs=34),
         C('Recruiters still made the hiring decisions.', y=520, w=760, fs=34, dx=3.6)]),
 (4, 4, [AG('Interview Agent', '@interviewagent', lead('First conversation done', '<br><span style="font-size:28px;color:#536471">Any time of day</span>'), y=360, w=700)]),
 (5, 5, [C(lead('1', 'One simple, repeatable role'), y=235, fs=40),
         C(lead('2', 'Read the transcripts yourself'), y=485, fs=40, dx=1.5)]),
 (6, 6, [C(lead('The catch:', 'high volume, entry level work.'), y=360, fs=42)]),
]
BEATS[4] = [
 (0, 0, [C('Workers paired with an AI agent made 50% more ads.', y=330, w=880, fs=50, k='hook', dx=-1.5)]),
 (1, 1, [C('2,234 people in the study. Two teammates, one ad task.', y=235, fs=38),
         AG('Ad Agent', '@adagent', lead('3 versions drafted', '<br><span style="font-size:28px;color:#536471">For a person to check</span>'), y=485, w=600, dx=1.2)]),
 (2, 2, [C(lead('Text quality:', 'higher with the AI agent'), y=235, fs=38, s=2),
         C(lead('Images:', 'better from human pairs'), y=485, fs=38, s=2, dx=2.6)]),
 (3, 3, [C(lead('Live ad tests:', 'overall results similar'), y=360, fs=42)]),
 (4, 4, [AG('Ad Agent', '@adagent', lead('Headlines drafted', '<br><span style="font-size:28px;color:#536471">You check them before they go out</span>'), y=360, w=700)]),
 (5, 5, [C(lead('Agent:', 'first versions of the text'), y=235, fs=40),
         C(lead('Person:', 'the images'), y=485, fs=40, dx=1.8)]),
 (6, 6, [C(lead('The catch:', 'results were similar overall. It saves time, it does not win more customers.'), y=360, fs=38, w=820)]),
]
BEATS[5] = [
 (0, 0, [C('A chatbot agreed to sell a new Tahoe for $1.', y=330, w=860, fs=52, k='hook', dx=-1.5)]),
 (1, 1, [C(lead('December 2023.', 'A car dealership in California. A chatbot on its website.'), y=360, fs=38, w=820)]),
 (2, 2, [C('A visitor told it to agree with everything.', y=235, fs=38),
         AG('Dealer Chatbot', '@dealerchatbot', lead('Agreed.', '<span style="font-size:30px">A new Tahoe for $1.</span>'), y=485, w=640, dx=2.4)]),
 (3, 3, [C(lead('Never honoured.', 'No car was sold.'), y=360, fs=44)]),
 (4, 4, [C('A message from the customer overruled the rules the bot was given.', y=360, fs=40, w=840)]),
 (5, 6, [C(lead('Keep the chatbot.', 'Set limits.'), y=235, s=5, fs=38),
         C(lead('1', 'Quote only from your price list', 32) + '<br>' + lead('2', 'Your system enforces a minimum price', 32), y=485, s=6, fs=32, w=880)]),
 (7, 7, [C(lead('Test it:', 'try to trick it before customers do.'), y=360, fs=42, w=820)]),
 (8, 8, [C(lead('The catch:', 'a prank on one bot.'), y=360, fs=44)]),
]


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
    spec = dict(vid=vid, D=D, dur=D + 2.4, beats=beats, end=end, B=B)
    return spec

HEAD = open('/tmp/vid/parts_head.html').read()
TWEET = open('/tmp/vid/parts_tweet.js').read()
ENDC = open('/tmp/vid/parts_end.js').read()
TOPO = open('/tmp/vid/parts_topo.js').read()

ENGINE = r'''
const S={s8:$('s8')};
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
    const el=mk(sc,html);el._c=c;return el;
  });
});
function plainOf(h){const d=document.createElement('div');d.innerHTML=h;return d.textContent}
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
 $('bg').style.background=`radial-gradient(560px 460px at ${300+320*Math.sin(k)}px ${220+160*Math.cos(k*1.3)}px,rgba(88,98,238,.97),transparent 70%),radial-gradient(600px 480px at ${1000+280*Math.cos(k*.8)}px ${520+170*Math.sin(k)}px,rgba(248,150,210,1),transparent 70%),radial-gradient(520px 420px at ${660+380*Math.sin(k*.6)}px ${600+90*Math.cos(k)}px,rgba(165,145,248,.9),transparent 70%),radial-gradient(420px 360px at ${200+120*Math.cos(k*.9)}px ${600+80*Math.sin(k*.7)}px,rgba(130,190,255,.55),transparent 70%),linear-gradient(120deg,#8392ec,#9f8ce2 50%,#df96cc)`;
 const wPale=1-eo(prog(t,2.55,3.1));
 $('pale').style.opacity=wPale;$('pale').style.background=`radial-gradient(600px 400px at ${1100+160*Math.sin(t*1.6)}px ${650+60*Math.cos(t*1.3)}px,rgba(206,196,255,.6),transparent 70%),radial-gradient(500px 360px at ${120+160*Math.cos(t*1.3)}px ${80+60*Math.sin(t*1.1)}px,rgba(255,226,236,.6),transparent 70%),#efedfa`;
 const wPur=eo(prog(t,2.6,3.1))*(1-eo(prog(t,5.1,5.8)));
 $('purple').style.opacity=wPur;$('purple').style.background=`radial-gradient(520px 380px at ${240+90*Math.sin(t*1.2)}px 650px,rgba(210,205,255,.8),transparent 70%),radial-gradient(560px 420px at ${1150-80*Math.sin(t)}px 80px,rgba(225,222,255,.85),transparent 70%),linear-gradient(140deg,#6254e0,#6c5ce6 55%,#7d70ea)`;
 const wEnd=eo(prog(t,END.t0,END.t0+.9));
 $('endbg').style.opacity=wEnd;
 topo($('tw1'),t,0,1,.3*(.5+.5*Math.sin(t*.55))*(1-wEnd));
 topo($('tw2'),t,2.1,1.3,.3*(.5+.5*Math.cos(t*.55))*(1-wEnd));
 topo($('tv'),t,4.0,.8,(.12+.3*wPale+.4*wEnd));
 $('dim').style.opacity=0;
 const nb=SPEC.beats.length;
 SPEC.beats.forEach((bt,bi)=>{
   const f=.35;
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
    spec = build_spec(vid)
    os.makedirs(f'{W}/v{vid}', exist_ok=True)
    json.dump(spec, open(f'{W}/v{vid}/spec.json', 'w'))
    write_html(spec, f'{W}/v{vid}.html')
    print('D', spec['D'], 'dur', spec['dur'], 'B', [round(x, 2) for x in spec['B']])
