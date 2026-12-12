import numpy as np, subprocess, wave
SR=44100; DUR=42.6; N=int(SR*DUR)
rng=np.random.default_rng(7)
def tt(n): return np.arange(n)/SR
# voice
subprocess.run(['ffmpeg','-y','-v','error','-i',"/mnt/user-data/uploads/2a41b021-ElevenLabs_2026-12-11T22_56_13_Jack_-_Relaxed_Aussie_Explainer_pvc_s50_sim75_v4.mp3",'-ac','1','-ar',str(SR),'vo44.wav'])
w=wave.open('vo44.wav');vo=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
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
for tw in [2.55,5.5,8.5,13.5,20.5,32.7,38.4]: add(sfx,whoosh(.55),tw-.25,.5)
add(sfx,whoosh(.8,200,7000),26.2,.7)   # streak
pops=[11.2,12.8,27.3,27.6,.1,.25,.4,.9,1.3,2.85,2.97,3.09,3.21,3.33,5.6,7.1,7.4,7.7,7.8,8.6,8.8,9.05,9.3,11.5,13.6,14.9,15.9,16.3,16.7,17.1,18.3,19.1,20.7,20.95,22.6,22.85,25.1,29.8,30.0,30.2,33.1,33.6,35.3,37.0,38.6,40.5]
for i,tp in enumerate(pops): add(sfx,pop(620+60*(i%5)),tp,.45)
for tc in [1.9,10.7,39.0]: add(sfx,click(),tc,.7)
add(sfx,ding(1568),39.9,.2)
add(sfx,whoosh(.7,250,4000),40.15,.45)
add(sfx,whoosh(.5,300,3000),39.45,.35)
for a_,b_ in [(5.75,7.7),(11.4,12.6),(27.7,28.7),(33.6,34.6),(35.3,36.3),(37.0,37.8)]:
    tcur=a_
    while tcur<b_:
        add(sfx,tick(),tcur,.5);tcur+=rng.uniform(.045,.1)
# ---------- mix ----------
mix=v*1.0+mus*0.55+sfx*0.55
pk=np.abs(mix).max();print('peak',pk,'music rms',float(np.sqrt((mus**2).mean())))
mix=mix/max(pk,1)*0.95
pcm=(np.clip(mix,-1,1)*32767).astype(np.int16)
with wave.open('mix.wav','wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(pcm.tobytes())
# music-only preview stats
