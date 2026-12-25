"""Own soundtrack for this Short; run instead of kit/mix.py"""
import os,sys;D=os.environ['STORY_DIR'];sys.path.insert(0,D)
import numpy as np,json,math,soundfile as sf,story as S
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
T=json.load(open(D+'/t.json'));L=T['lines'];sr=48000;N=int(T['dur']*sr);t=np.arange(N)/sr;r=np.random.RandomState(1)
v,_=sf.read(D+'/narr.wav');v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)))
v=sosfilt(butter(2,75,'hp',fs=sr,output='sos'),v);lo=sosfilt(butter(2,220,'lp',fs=sr,output='sos'),v);v=v+.35*lo
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bp',fs=sr,output='sos'),x)
nr=lambda x:x/np.abs(x).max()
ir=r.randn(int(1.6*sr),2)*np.exp(-np.arange(int(1.6*sr))/sr*4)[:,None];ir=np.stack([bp(ir[:,i],250,3500) for i in(0,1)],1)
rev=np.stack([fftconvolve(v,ir[:,i])[:N] for i in(0,1)],1);rev/=np.abs(rev).max()
out=np.zeros((N,2));prog=t/T['dur']
MOOD=getattr(S,'MOOD','dark')
CH=dict(warm=[(130.8,164.8,196,246.9),(110,164.8,196,261.6),(87.3,130.8,174.6,220),(98,146.8,196,246.9)],wonder=[(110,164.8,220,277.2),(92.5,138.6,185,277.2),(73.4,146.8,220,277.2),(82.4,164.8,246.9,277.2)],bright=[(130.8,196,261.6,329.6),(98,196,246.9,293.7),(110,164.8,261.6,329.6),(87.3,174.6,220,349.2)])
# --- own score: plucked strings, bass and frame drum, D minor, resolves to D major
BPM=100;bt=60/BPM;bar=4*bt;at=lambda i:L[i]['start']
mus=np.zeros((N,2));midi=lambda n:440*2**((n-69)/12)
def put(x,s_,g,pan=0):
    i=int(s_*sr)
    if i>=N: return
    x=x[:N-i];mus[i:i+len(x),0]+=x*g*(1-pan);mus[i:i+len(x),1]+=x*g*(1+pan)
_pc={}
def pluck(n,d=1.6):
    if n not in _pc:
        p=int(sr/midi(n));buf=np.convolve(r.uniform(-1,1,p+2),[1/3]*3,'valid');out_=np.zeros(int(d*sr));q=len(out_)
        for k in range(0,q,p): m_=min(p,q-k);out_[k:k+m_]=buf[:m_];buf=.996*.5*(buf+np.roll(buf,1))
        out_=np.interp(np.arange(q)*(p+.5)*midi(n)/sr,np.arange(q),out_,right=0)  # exact tuning
        _pc[n]=out_*np.minimum(1,np.arange(q)[::-1]/2000)/np.abs(out_).max()
    return _pc[n]
def drum(f=62,d=.5): q=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*q+3*(1-np.exp(-q*28))))*np.exp(-q*9)
_sh=bp(r.randn(int(.09*sr)),5000,11000);_sh=nr(_sh)*np.exp(-np.arange(len(_sh))/sr*45)
_tk=nr(bp(r.randn(int(.12*sr)),700,2600))*np.exp(-np.arange(int(.12*sr))/sr*38)
def pad(ns,d):
    q=np.arange(int((d+.8)*sr))/sr;e_=np.clip(q/.6,0,1)*np.clip((d+.8-q)/.8,0,1);return sum(np.sin(2*np.pi*midi(n)*q+n)+.35*np.sin(2*np.pi*midi(n)*1.004*q)+.2*np.sin(4*np.pi*midi(n)*q) for n in ns)*e_/len(ns)
CH_=[(38,(62,65,69,74)),(34,(62,65,70,74)),(43,(62,67,70,74)),(33,(61,64,69,73))]
END=(38,(62,66,69,74));flood=at(3)+1.4;calm=at(8)-.1;fin=at(10)
i0=0;nb=int(T['dur']/bar)+1;s0_=flood-math.ceil(flood/bar)*bar if False else flood%bar-bar
for i in range(nb+2):
    b0=s0_+i*bar;ba,ch_=CH_[i%4]
    if b0>=fin-.6*bar: ba,ch_=END
    if b0>=T['dur']-1: break
    full=flood-.01<=b0<calm-.5*bar
    put(pad([ba+12,*[n-12 for n in ch_[:3]]],bar),max(0,b0),.05)
    pat=(0,2,1,3,2,1,3,2) if full else (0,None,1,None,2,None,3,None)
    for j,k in enumerate(pat):
        s_=b0+j*bt/2
        if k is not None and s_>=0: put(pluck(ch_[k]+(12 if full and j in(3,6) else 0)),s_,.085 if full else .1,.35*(-1)**j)
    for s_,g in(((0,1),(1.5,.7),(2,.8),(3.5,.6)) if full else ((0,.7),)):
        if b0+s_*bt>=0: q=np.arange(int(.9*sr))/sr;put((np.sin(2*np.pi*midi(ba)*q)+.5*np.sin(4*np.pi*midi(ba)*q))*np.exp(-q*3.2)*np.minimum(1,q*200),b0+s_*bt,.09*g)
    if full:
        for s_,g in((0,1),(1.5,.55),(2.5,.8)): put(drum(),b0+s_*bt,.2*g)
        for s_ in(1,3): put(_tk,b0+s_*bt,.07,.2)
        for j in range(8): put(_sh,b0+j*bt/2,.035 if j%2 else .02,-.3)
ru=int(1.6*sr);put(nr(bp(r.randn(ru),500,4000))*np.linspace(0,1,ru)**3,flood-1.6,.07)
mus*=.45  # quieter music
out+=mus
for ch in((0,1) if MOOD=='dark' else ()):
    d=sum(np.sin(2*np.pi*f*(1+.0012*(ch-.5))*t+ch)*a for f,a in((55,.5),(55.6,.4),(82.4,.25),(110.7,.18),(116.5,.16),(164.9,.07)))
    w=nr(bp(r.randn(N),180,700))*(.55+.45*np.sin(2*np.pi*.11*t+ch))
    out[:,ch]=.075*d*(.6+.7*prog)+.10*w
def add(x,at,g,pan=0):
    i=int(at*sr);x=x[:N-i];out[i:i+len(x),0]+=x*g*(1-pan);out[i:i+len(x),1]+=x*g*(1+pan)
def boom(d=2.2):
    q=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(38*q+9*(1-np.exp(-q*9))))*np.exp(-q*2.6)+.25*nr(bp(r.randn(len(q)),60,900))*np.exp(-q*16)
def sting(d=1.8):
    q=np.arange(int(d*sr))/sr;return nr(sum(np.sin(2*np.pi*f*q*(1+.002*np.sin(31*q))) for f in(622,659,698,932,1318)))*np.exp(-q*2.2)*np.minimum(1,q*60)
def water(): return nr(bp(r.randn(int(.5*sr)),300,1400))*np.sin(np.linspace(0,np.pi,int(.5*sr)))**2
def scratch():
    q=int(1.6*sr);return nr(bp(r.randn(q),1800,5200))*(np.abs(np.sin(np.arange(q)/sr*2*np.pi*5.5))**3)
at=lambda i:L[i]['start']
if MOOD=='dark': add(boom(),.02,.13)
def chime(d=1.8):
    q=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,k in((1046.5,3),(1568,4),(2093,5)))/3
def pop():
    q=np.arange(int(.14*sr))/sr;return np.sin(2*np.pi*(500+1800*q)*q)*np.exp(-q*30)
for k in S.CUES: add(dict(chime=chime,pop=pop,boom=boom,sting=sting,scratch=scratch,water=water)[k[0]](),at(k[1])+k[2],k[3],k[4] if len(k)>4 else 0)
e=L[-1]['end']+.25;
if MOOD=='dark': n=int((e-at(len(L)-2))*sr);x=np.linspace(0,1,n);add(nr(bp(r.randn(n),400,2600))*x**4,at(len(L)-2),.22);add(np.sin(2*np.pi*np.cumsum(90+240*x**2)/sr)*x**3,at(len(L)-2),.10);add(boom(3),e,.75);add(sting(2.2),e,.26)
else: add(chime(2.2),e,.16)
env=np.convolve(np.abs(nr(v))[::48],np.ones(250)/250,'same');env=np.interp(np.arange(N),np.arange(len(env))*48,np.clip(env/.06,0,1))
out-=mus*(.32*env)[:,None]
out*=.8  # effects a touch lower
m=out+.62*nr(v)[:,None]+.05*rev
m*=np.clip((T['dur']-.6-t)/.06,0,1)[:,None]*np.minimum(1,t/.02)[:,None]
sf.write(D+'/music.wav',mus,sr)
sf.write(D+'/mix.wav',np.tanh(m*1.15)*.9,sr)

for l in L:
    x=m[int(l['start']*sr):int(l['end']*sr)].mean(1);print(round(20*np.log10(np.sqrt((x**2).mean())),1),l['text'])
