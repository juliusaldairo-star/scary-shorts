import os,sys;D=os.environ['STORY_DIR'];sys.path.insert(0,D)
import numpy as np,json,soundfile as sf,story as S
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
if False:
    bar={'bright':2.0}.get(MOOD,4.0);ch_=CH[MOOD]
    for i in range(int(T['dur']/bar)+1):
        a=int(i*bar*sr);q=np.arange(int((bar+.8)*sr))/sr;q=q[:max(0,N-a)]
        if len(q)==0: break
        env=np.minimum(1,q/(.05 if MOOD=='bright' else .7))*np.exp(-q*(1.3 if MOOD=='bright' else .25))*np.clip((bar+.8-q)/.8,0,1)
        for k,f in enumerate(ch_[i%4]):
            tone=(np.sin(2*np.pi*f*q)+.3*np.sin(4*np.pi*f*q)+.1*np.sin(6*np.pi*f*q))*env*.032
            out[a:a+len(q),0]+=tone*(1-.15*k);out[a:a+len(q),1]+=tone*(.55+.15*k)
        for j in range(4):
            p=a+int(j*bar/4*sr);u=np.arange(int(.9*sr))/sr;u=u[:max(0,N-p)]
            if len(u):out[p:p+len(u)]+=(np.sin(2*np.pi*2*ch_[i%4][j]*u)*np.exp(-u*6)*.03)[:,None]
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
# own score: ukulele-like plucks, soft bass and shaker, swing around G - E7 - A7 - D7; new sound effects
midi=lambda n:440*2**((n-69)/12)
env=lambda d:np.arange(int(d*sr))/sr
_pc={}
def pluck(n,d=1.1):
    if n not in _pc:
        p=int(sr/midi(n));buf=np.convolve(r.uniform(-1,1,p+2),[1/3]*3,'valid');o_=np.zeros(int(d*sr))
        for k in range(0,len(o_),p): m_=min(p,len(o_)-k);o_[k:k+m_]=buf[:m_];buf=.994*.5*(buf+np.roll(buf,1))
        o_=np.interp(np.arange(len(o_))*(p+.5)*midi(n)/sr,np.arange(len(o_)),o_,right=0);_pc[n]=o_*np.minimum(1,np.arange(len(o_))[::-1]/2000)/np.abs(o_).max()
    return _pc[n]
bt=60/116;UK=[(43,(59,62,67,71)),(40,(56,62,64,71)),(45,(57,61,64,67)),(38,(57,60,62,66))]
sh=nr(bp(r.randn(int(.08*sr)),5000,11000))*np.exp(-env(.08)*50)
q=0;endm=at(len(L)-1)+3.45
while q*bt/2<endm:
    b_,ch_=UK[(q//8)%4];j=q%8;s_=q*bt/2+(bt*.12 if j%2 else 0)
    if j in(0,3,4,6,7):
        for i_,n_ in enumerate(ch_): add(pluck(n_),s_+.012*i_*(1 if j%2==0 else -1)+.04,.036 if j in(0,4) else .024,.3*(-1)**q)
    if j in(0,4): e_=env(.6);add((np.sin(2*np.pi*midi(b_)*e_)+.4*np.sin(4*np.pi*midi(b_)*e_))*np.exp(-e_*4)*np.minimum(1,e_*200),s_+.04,.07)
    add(sh,s_+.04,.016 if j%2 else .008,-.3);q+=1
for i_,n_ in enumerate((55,59,62,67,71)): add(pluck(n_,1.1),endm+.04+.03*i_,.06)
def whoosh(d=.8): e_=env(d);return nr(bp(r.randn(len(e_)),400,3500))*np.sin(np.pi*e_/d)**2
def boing(): e_=env(.6);return np.sin(2*np.pi*np.cumsum(180+420*e_/.6+30*np.sin(2*np.pi*14*e_))/sr)*np.exp(-e_*5)*np.minimum(1,e_*100)
def splash(): e_=env(.9);return nr(bp(r.randn(len(e_)),500,5000))*np.exp(-e_*5)*np.minimum(1,e_*60)
def flip(): e_=env(.25);return nr(bp(r.randn(len(e_)),1500,8000))*np.sin(np.pi*e_/.25)**2
def clunk(): e_=env(.35);return .8*np.sin(2*np.pi*120*e_)*np.exp(-e_*22)+.5*nr(bp(r.randn(len(e_)),400,2600))*np.exp(-e_*45)
def ding(): e_=env(1.2);return (np.sin(2*np.pi*1568*e_)+.6*np.sin(2*np.pi*2093*e_))*np.exp(-e_*4)/1.6
def bell(): e_=env(2);return sum(np.sin(2*np.pi*f*e_)*np.exp(-e_*k)*a for f,k,a in((392,1.6,1),(784,2,.6),(932,2.8,.4),(1176,3.4,.4)))/2.4
def fwk(): e_=env(1.2);x=e_;return nr(bp(r.randn(len(e_)),80,800))*np.exp(-x*6)+.3*nr(bp(r.randn(len(e_)),2000,8000))*(r.rand(len(e_))>.985)*np.exp(-x*3)*6
def plane_(): e_=env(2.8);return nr(bp(r.randn(len(e_)),120,700))*np.sin(np.pi*e_/2.8)**2
def steps():
    o=np.zeros(int(2.2*sr))
    for a in np.arange(0,2.05,.31): x=clunk();i=int(a*sr);o[i:i+len(x)]+=x[:len(o)-i]*.7
    return o
def crunch(): e_=env(.5);return nr(bp(r.randn(len(e_)),900,6000)*(np.sin(2*np.pi*7*e_)>.1))*np.exp(-e_*4)
def engine(): e_=env(2.4);return nr(bp(r.randn(len(e_)),60,420)*(.6+.4*np.sin(2*np.pi*26*e_)))*np.sin(np.pi*e_/2.4)**.7
FX=dict(steps=steps,crunch=crunch,engine=engine,whoosh=whoosh,boing=boing,splash=splash,flip=flip,clunk=clunk,ding=ding,bell=bell,fw=fwk,plane=plane_,chime=chime,pop=pop,boom=boom)
for k in S.CUES: add(FX[k[0]](),at(k[1])+k[2],k[3],k[4] if len(k)>4 else 0)
e=L[-1]['end']+.25;
if MOOD=='dark': n=int((e-at(len(L)-2))*sr);x=np.linspace(0,1,n);add(nr(bp(r.randn(n),400,2600))*x**4,at(len(L)-2),.22);add(np.sin(2*np.pi*np.cumsum(90+240*x**2)/sr)*x**3,at(len(L)-2),.10);add(boom(3),e,.75);add(sting(2.2),e,.26)
else: add(chime(2.2),e,.16)
m=out+.62*nr(v)[:,None]+.05*rev
m*=np.clip((T['dur']-.6-t)/.06,0,1)[:,None]*np.minimum(1,t/.02)[:,None]
sf.write(D+'/mix.wav',np.tanh(m*1.15)*.9,sr)

for l in L:
    x=m[int(l['start']*sr):int(l['end']*sr)].mean(1);print(round(20*np.log10(np.sqrt((x**2).mean())),1),l['text'])
