import os,sys;D=os.environ['STORY_DIR'];sys.path[:0]=[D]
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
if MOOD!='dark':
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
def flash(d=1.3):
    q=np.arange(int(d*sr))/sr;n=lambda k,a:nr(bp(r.randn(len(q)),900,7000))*np.exp(-np.maximum(q-a,0)*k)*(q>=a)
    return nr(n(90,0)+.8*n(70,.07)+.35*n(9,.07)+.16*np.sin(2*np.pi*(1500*q+900*q*q))*np.exp(-q*2.4)*(q>.1))
def slide():
    q=np.arange(int(1.1*sr))/sr;return nr(bp(r.randn(len(q)),1200,5200))*(.35+.65*np.abs(np.sin(2*np.pi*4*q)))*np.sin(np.pi*q/1.1)
def thud():
    q=np.arange(int(.4*sr))/sr;return nr(np.sin(2*np.pi*88*q)*np.exp(-q*16)+.4*nr(bp(r.randn(len(q)),400,3000))*np.exp(-q*55))
def clunk():
    q=np.arange(int(.7*sr))/sr;return nr(np.sin(2*np.pi*70*q)*np.exp(-q*9)+.6*np.sin(2*np.pi*410*q)*np.exp(-q*30)+.7*nr(bp(r.randn(len(q)),500,4000))*np.exp(-q*60))
def lid():
    q=np.arange(int(1.1*sr))/sr;return nr(sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,k in((187,6),(402,8),(655,10),(1020,14)))+.8*nr(bp(r.randn(len(q)),300,3500))*np.exp(-q*30))
# arcade hum that dies when the plug is pulled
off=at(9)+.62;hum=(np.sin(2*np.pi*120*t)+.5*np.sin(2*np.pi*240*t)+.3*np.sin(2*np.pi*360*t))*.013*np.clip((off-t)/.05,0,1)*np.minimum(1,t/.3);out+=hum[:,None]
from times import F1,F2,F3
out*=(1-.75*np.clip((t-at(14)+.1)/1.2,0,1)*(t<F1))[:,None]
KIND=dict(flash=flash,slide=slide,thud=thud,clunk=clunk,lid=lid,boom=boom,sting=sting)
for k in S.CUES: add(KIND[k[0]](),at(k[1])+k[2],k[3],k[4] if len(k)>4 else 0)
n=int((F1-at(14))*sr);x=np.linspace(0,1,n);add(np.sin(2*np.pi*np.cumsum(90+240*x**2)/sr)*x**3,at(14),.08)
for f_,g in((F1,.26),(F2,.5),(F3,.5)): add(flash(),f_-.02,g)
add(sting(),F1+.02,.10);add(sting(2.),F2,.30);add(boom(),F2,.55);add(boom(2.2),F3,.75)
m=out+.62*nr(v)[:,None]+.05*rev
m*=np.clip((T['dur']-.6-t)/.06,0,1)[:,None]*np.minimum(1,t/.02)[:,None]
sf.write(D+'/mix.wav',np.tanh(m*1.15)*.9,sr)

for l in L:
    x=m[int(l['start']*sr):int(l['end']*sr)].mean(1);print(round(20*np.log10(np.sqrt((x**2).mean())),1),l['text'])
