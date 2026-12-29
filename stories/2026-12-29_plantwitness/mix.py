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
# extra sounds for this story
def env(d): q=np.arange(int(d*sr))/sr; return q
def step(): q=env(.16); return .8*np.sin(2*np.pi*(95-120*q)*q)*np.exp(-q*32)+.35*nr(bp(r.randn(len(q)),300,1800))*np.exp(-q*70)
def clunk(): q=env(.3); return .7*np.sin(2*np.pi*150*q)*np.exp(-q*28)+.5*nr(bp(r.randn(len(q)),400,2600))*np.exp(-q*45)
def paper(): q=env(.4); return nr(bp(r.randn(len(q)),2500,9000))*np.sin(np.pi*q/.4)**2*(.6+.4*np.sin(2*np.pi*17*q))
def switch(): q=env(.05); return nr(bp(r.randn(len(q)),1500,7000))*np.exp(-q*160)
def clink(): q=env(.8); return sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,k in((2637,7),(3951,10),(5274,14)))/3
def door():
    q=env(.55); return .6*nr(bp(np.sign(np.sin(2*np.pi*np.cumsum(70+50*q)/sr)),500,2000))*np.sin(np.pi*q/.55)**2
def ding(): q=env(1.4); return (np.sin(2*np.pi*1318.5*q)+.4*np.sin(2*np.pi*2637*q))*np.exp(-q*3.2)/1.4
def slide(): q=env(.8); return nr(bp(r.randn(len(q)),250,1600))*np.sin(np.pi*q/.8)**2
def down(): q=env(.9); return np.sin(2*np.pi*np.cumsum(240*np.exp(-q*3.2)+30)/sr)*np.exp(-q*3)+.5*nr(bp(r.randn(len(q)),900,5000))*np.exp(-q*70)
def rustle(): q=env(.9); return nr(bp(r.randn(len(q)),900,5200))*(.3+.7*np.abs(np.sin(2*np.pi*3.3*q)))*np.sin(np.pi*q/.9)
def thud(): q=env(.4); return nr(np.sin(2*np.pi*88*q)*np.exp(-q*16)+.4*nr(bp(r.randn(len(q)),400,3000))*np.exp(-q*55))
def fw(): q=env(1.6); x=np.maximum(q-.05,0); return nr(bp(r.randn(len(q)),70,700))*np.exp(-x*5)+.35*nr(bp(r.randn(len(q)),2000,8000))*(r.rand(len(q))>.985)*np.exp(-x*2)*6
# sneaky plucked bass and clock ticks; both stop while the lights are out
off0,off1=at(1)+2.4,at(2)-.12
BASS=[(110,130.8,164.8,130.8),(92.5,110,138.6,110),(73.4,110,146.8,110),(82.4,103.8,123.5,146.8)]
j=0
while j*.5<at(15):
    p_=j*.5; f=BASS[(j//8)%4][(j//2)%4]
    if not(off0-.1<p_<off1):
        q=env(.45)
        if j%2==0: add((np.sin(2*np.pi*f*q)+.4*np.sin(4*np.pi*f*q))*np.exp(-q*7)*np.minimum(1,q*300),p_,.085)
        elif (j//2)%4 in(1,3): add((np.sin(2*np.pi*f*4*q))*np.exp(-q*11)*np.minimum(1,q*300),p_,.03,.3)
    j+=1
out*=(1-.85*((t>off0)&(t<off1)))[:,None]
Q0=L[8]['end']+.1
for i in range(6): add(switch(),Q0+i*.467,.20 if i%2==0 else .11,.2)
add(ding(),Q0+2.8,.14)
for k in S.CUES: add(dict(down=down,rustle=rustle,thud=thud,fw=fw,step=step,clunk=clunk,paper=paper,switch=switch,clink=clink,door=door,ding=ding,slide=slide,chime=chime,pop=pop,boom=boom,sting=sting,scratch=scratch,water=water)[k[0]](),at(k[1])+k[2],k[3],k[4] if len(k)>4 else 0)
e=L[-1]['end']+.25;
if MOOD=='dark': n=int((e-at(len(L)-2))*sr);x=np.linspace(0,1,n);add(nr(bp(r.randn(n),400,2600))*x**4,at(len(L)-2),.22);add(np.sin(2*np.pi*np.cumsum(90+240*x**2)/sr)*x**3,at(len(L)-2),.10);add(boom(3),e,.75);add(sting(2.2),e,.26)
else: add(chime(2.2),e,.16)
m=out+.62*nr(v)[:,None]+.05*rev
m*=np.clip((T['dur']-.6-t)/.06,0,1)[:,None]*np.minimum(1,t/.02)[:,None]
sf.write(D+'/mix.wav',np.tanh(m*1.15)*.9,sr)

for l in L:
    x=m[int(l['start']*sr):int(l['end']*sr)].mean(1);print(round(20*np.log10(np.sqrt((x**2).mean())),1),l['text'])
