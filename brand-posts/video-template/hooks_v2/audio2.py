import numpy as np, subprocess, wave, json, sys
VID=sys.argv[1]; SPEC=json.load(open(f'/tmp/vid/work/v{VID}/spec.json'))
SR=44100; DUR=SPEC['dur']; N=int(SR*DUR)
rng=np.random.default_rng(7)
def tt(n): return np.arange(n)/SR
# voice
subprocess.run(['ffmpeg','-y','-v','error','-i',f'/tmp/vid/audio/v{VID}.mp3','-ac','1','-ar',str(SR),f'/tmp/vid/work/v{VID}/vo44.wav'])
w=wave.open(f'/tmp/vid/work/v{VID}/vo44.wav');vo=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
v=np.zeros(N,np.float32);v[:min(N,len(vo))]=vo[:N]
v*=0.9/np.abs(v).max()
# voice envelope for ducking
win=int(SR*0.05);env=np.sqrt(np.convolve(v**2,np.ones(win)/win,'same'))
env=np.convolve(env,np.ones(int(SR*.18))/int(SR*.18),'same');env=np.clip(env/0.12,0,1)
def add(buf,sig,t0,g=1.0):
    i=int(t0*SR)
    if i>=len(buf):return
    sig=sig[:len(buf)-i];buf[i:i+len(sig)]+=sig*g
def mono2(x): return x
# ---------- music ----------
BPM=127;beat=60/BPM
mus=np.zeros(N,np.float32)
def env_ad(n,a,d):
    t=np.arange(n)/SR;return np.minimum(t/max(a,1e-4),1)*np.exp(-t/d)
def kick(): 
    n=int(.35*SR);t=np.arange(n)/SR;f=45+90*np.exp(-t*28);ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*9)
def hat():
    n=int(.06*SR);x=rng.standard_normal(n);x=np.diff(x,prepend=0);return x*np.exp(-np.arange(n)/SR*70)*.35
def clap():
    n=int(.18*SR);x=rng.standard_normal(n);x=np.convolve(x,np.ones(6)/6,'same');return x*np.exp(-np.arange(n)/SR*28)*.5
def pluck(f,d=.22):
    n=int(.5*SR);t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t)
    return x*np.exp(-t/d)*np.minimum(t/.004,1)
def pad(freqs,n):
    t=np.arange(n)/SR;x=np.zeros(n)
    for f in freqs:
        for det in(-.004,0,.004):
            ff=f*(1+det);x+=np.sin(2*np.pi*ff*t)+.3*np.sin(4*np.pi*ff*t)+.12*np.sin(6*np.pi*ff*t)
    a=np.minimum(t/.5,1)*np.minimum((n/SR-t)/.6,1);return x*a/len(freqs)/3
def bass(f):
    n=int(beat*SR*.95);t=np.arange(n)/SR;x=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)
    return x*np.exp(-t/.35)*np.minimum(t/.005,1)
E2,A2=82.41,110.0
chords=[([164.81,196.0,246.94],82.41),([130.81,164.81,196.0],65.41),([196.0,246.94,293.66],98.0),([146.83,185.0,220.0],73.42)]  # Em C G D
bar=4*beat
nbars=int(DUR/bar)+1
for b in range(nbars):
    t0=b*bar;ch,bf=chords[b%4]
    # pad whole bar, music enters softly
    add(mus,pad(ch,int(bar*SR*1.02)),t0,.20)
    for k in range(4):
        tb=t0+k*beat
        if tb>=2.5:
            add(mus,kick(),tb,.75)
            add(mus,bass(bf*(1 if k%2==0 else 1)),tb,.42)
        if tb>=2.5 and k in(1,3):add(mus,clap(),tb,.28)
        if tb>=5.4:add(mus,hat(),tb+beat/2,.35)
    # arpeggio 8ths
    for k in range(8):
        tb=t0+k*beat/2
        if tb>=0.6:
            f=ch[[0,1,2,1,0,1,2,1][k]]*2
            add(mus,pluck(f),tb,.16 if tb>=2.5 else .10)
# simple echo
d=int(beat*.75*SR);echo=np.zeros_like(mus);echo[d:]=mus[:-d]*.28;mus=mus+echo
# lowpass (one pole) for warmth
a=.55;out=np.zeros_like(mus);acc=0.0
for i in range(0,len(mus)):
    acc+=a*(mus[i]-acc);out[i]=acc
mus=out
mus*=0.5/np.abs(mus).max()
# fade in/out
fi=np.minimum(tt(N)/1.0,1);fo=np.minimum((DUR-tt(N))/1.6,1);mus*=fi*fo
# duck under voice
mus*= (1-0.62*env)
# ---------- sfx ----------
sfx=np.zeros(N,np.float32)
def whoosh(dur=.55,lo=250,hi=5000,g=1.0):
    n=int(dur*SR);x=rng.standard_normal(n);t=np.arange(n)/SR
    out=np.zeros(n);y=0.0;z=0.0
    cut=lo+(hi-lo)*np.sin(np.pi*np.clip(t/dur,0,1)*.5)**2
    k=np.clip(2*np.pi*cut/SR,0,1)
    for i in range(n):
        y+=k[i]*(x[i]-y);z+=k[i]*(y-z);out[i]=y-z   # band-ish
    out=out/np.abs(out).max()
    e=np.sin(np.pi*np.clip(t/dur,0,1))**1.5
    return out*e*g
def pop(f=760,g=1.0):
    n=int(.11*SR);t=np.arange(n)/SR;fr=f*(1-.55*t/.11)
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*38)*g
def click():
    n=int(.03*SR);x=rng.standard_normal(n);return np.convolve(x,np.ones(3)/3,'same')*np.exp(-np.arange(n)/SR*180)*.9
def ding(f=1318.5):
    n=int(1.0*SR);t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t)+.25*np.sin(2*np.pi*f*2*t))*np.exp(-t*5)*np.minimum(t/.003,1)
def tick():
    n=int(.012*SR);x=rng.standard_normal(n);return x*np.exp(-np.arange(n)/SR*600)*.5

bs=[b['a'] for b in SPEC['beats'][1:]]
for tw in bs+[SPEC['end']['t0']]: add(sfx,whoosh(.55),tw-.25,.5)
pi=0
for b in SPEC['beats']:
    for c in b['cards']:
        add(sfx,pop(620+60*(pi%5)),b['a']+c['d'],.45); pi+=1
E=SPEC['end']
add(sfx,click(),E['a'],.7)
add(sfx,ding(1568),E['t0']+.2,.2)
add(sfx,whoosh(.7,250,4000),E['t0']-.2,.45)
tcur=E['a']+.35
while tcur<E['t0']-.4:
    add(sfx,tick(),tcur,.5);tcur+=rng.uniform(.045,.1)
for c in SPEC['beats'][0]['cards']:
    if c.get('typed'):
        tcur=.3
        while tcur<SPEC['B'][1]-.4:
            add(sfx,tick(),tcur,.5);tcur+=rng.uniform(.045,.1)
# ---------- mix ----------
mix=v*1.0+mus*0.55+sfx*0.55
pk=np.abs(mix).max();print('peak',pk,'music rms',float(np.sqrt((mus**2).mean())))
mix=mix/max(pk,1)*0.95
pcm=(np.clip(mix,-1,1)*32767).astype(np.int16)
with wave.open(f'/tmp/vid/work/v{VID}/mix.wav','wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(pcm.tobytes())
# music-only preview stats
