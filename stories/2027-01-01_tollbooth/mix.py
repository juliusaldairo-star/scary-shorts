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

q_=lambda d:np.arange(int(d*sr))/sr
def clink():
    q=q_(.7);return nr(sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,k in((2900,9),(4350,12),(6120,16)))+.6*np.concatenate([np.zeros(int(.09*sr)),(np.sin(2*np.pi*3300*q)*np.exp(-q*12))[:len(q)-int(.09*sr)]]))
def clack():
    q=q_(.35);return nr(nr(bp(r.randn(len(q)),700,5000))*np.exp(-q*70)+.7*np.sin(2*np.pi*190*q)*np.exp(-q*28))
def button():
    q=q_(.4);return nr(np.sin(2*np.pi*95*q)*np.exp(-q*18)+.7*nr(bp(r.randn(len(q)),500,3500))*np.exp(-q*60))
def motor(d=.9):
    q=q_(d);return nr((np.sign(np.sin(2*np.pi*92*q))*.3+np.sin(2*np.pi*184*q)+.4*nr(bp(r.randn(len(q)),300,1800))))*np.sin(np.pi*q/d)**.5
def shudder():
    q=q_(1.6);return nr(nr(bp(r.randn(len(q)),300,3000))*np.exp(-q*30)+(np.abs(np.cos(17*q))*sum(np.sin(2*np.pi*f*q) for f in(143,317,523,811)))*.35*np.exp(-q*3))
def rumble(d,up=.4,dn=.8):
    q=q_(d);x=nr(sosfilt(butter(2,160,'lp',fs=sr,output='sos'),np.sign(np.sin(2*np.pi*33*q+.6*np.sin(2*np.pi*3*q))))+.5*nr(bp(r.randn(len(q)),60,300)));return x*np.clip(q/up,0,1)*np.clip((d-q)/dn,0,1)
def beep(f=1180):
    q=q_(.22);return np.sin(2*np.pi*f*q)*np.minimum(1,q*200)*np.clip((.22-q)/.03,0,1)
def lampoff(f):
    q=q_(.5);return nr(np.sin(2*np.pi*f*q)*np.exp(-q*14)+.5*nr(bp(r.randn(len(q)),900,6000))*np.exp(-q*90))
en=lambda i:L[i]['end']
add(rumble(at(2)-.2,.1,.6),0,.10);add(clink(),1.15,.12)
for k in range(5): add(lampoff(70),at(1)+.25+k*.27,.13)
add(rumble(3.6,1.6,.9),at(3)-.3,.13,-.3)
add(clink(),at(4)+.1,.10);add(clink(),at(4)+1.2,.12)
add(motor(.8),at(5)+.05,.05);add(rumble(3.0,.3,2.0),at(5)+.8,.13)
for k in range(6): add(lampoff(66),at(5)+2.35+k*.13,.11)
add(clack(),at(6)+1.17,.32);add(clack(),at(6)+2.32,.42);add(boom(1.6),at(6)+2.32,.16)
add(button(),at(7)+1.33,.34);add(motor(.5),at(7)+1.42,.05)
add(shudder(),at(8)+.34,.27);add(boom(1.8),at(8)+.34,.19)
add(clack(),at(9)+.02,.30)
add(rumble(2.4,.4,1.2),at(10)-.2,.10);add(clink(),at(10)+1.75,.12);add(sting(1.6),at(10)+1.0,.04)
add(boom(2.4),at(12)+1.75,.22);add(sting(1.8),en(12)+.05,.07)
w_=nr(bp(r.randn(int(3.2*sr)),300,1100))*np.sin(np.linspace(0,np.pi,int(3.2*sr)));add(w_,at(13)-.2,.06)
add(beep(),at(14)+.15,.05);add(beep(880),at(15)+.92,.07);add(beep(880),at(15)+1.25,.07)
add(clink(),at(17)+.55,.12)
GO=en(17)+.35;duck=1-.7*np.clip((t-at(16)-1.2)/.8,0,1)*(t<GO);out*=(.4+.6*duck)[:,None]
for k in range(6): add(lampoff(64-3*k),GO+k*.24,.22+.07*k);add(boom(1.2),GO+k*.24,.10+.05*k)
add(boom(1.8),GO+6*.24+.1,.8)
m=out+.62*nr(v)[:,None]+.05*rev
m*=np.clip((T['dur']-.6-t)/.06,0,1)[:,None]*np.minimum(1,t/.02)[:,None]
sf.write(D+'/mix.wav',np.tanh(m*1.15)*.9,sr)

for l in L:
    x=m[int(l['start']*sr):int(l['end']*sr)].mean(1);print(round(20*np.log10(np.sqrt((x**2).mean())),1),l['text'])
