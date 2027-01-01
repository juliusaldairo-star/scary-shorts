"""STORY_DIR=stories/x python3 kit/render.py still 1.5 9 ...   -> sheet.jpg
STORY_DIR=stories/x python3 kit/render.py full [scene numbers]"""
import os,sys
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.environ["STORY_DIR"]]
from multiprocessing import get_context
Pool=get_context("spawn").Pool
from lib import *
from scenes import *
from story import DISP
rs=np.random.RandomState(0)
n=sum(cv2.resize(rs.rand(3*2**i,3*2**i).astype('f4'),(1080,480),interpolation=cv2.INTER_CUBIC)/2**i for i in range(5)); n=(n-n.min())/(n.max()-n.min()); n=np.concatenate([n,n[:,::-1]],1); n=np.concatenate([n,n],1)
yy=np.exp(-((np.linspace(0,1,480)-.55)/.2)**2)[:,None]; FT=(cl(0)+np.clip(n-.35,0,1)*yy*255*1.1).astype('u1')
gy,gx=np.mgrid[0:H,0:W].astype('f4'); v=np.clip(1.14-.42*(((gx/W-.5)*1.25)**2+((gy/H-.47)*1.15)**2)*2,.12,1); VG=cv2.merge([(v*255).astype('u1')]*3)
GR=[cv2.merge([rs.randint(0,15,(H,W),dtype='u1')]*3) for _ in range(5)]
def surf(w,h):
    a=np.zeros((h,w,4),'u1'); s=C.ImageSurface.create_for_data(memoryview(a.reshape(-1)),C.FORMAT_ARGB32,w,h); return a,s,C.Context(s)
_b={}
def bg(s):
    if s not in _b:
        w,h=int((W+2*M)*S),int((H+2*M)*S); a,sf,c=surf(w,h); c.scale(S,S); c.translate(M,M); BG[s](c); sf.flush(); _b.clear(); _b[s]=a.copy()
    return _b[s]
caps=[]
for i,l in enumerate(L):
    if i in MUTE: continue
    tx_=l['text']
    for a_,b_ in DISP.items(): tx_=tx_.replace(a_,b_)
    ws=tx_.split(); g=[];cur=[]
    ph=[]
    for w in ws:
        cur.append(w)
        if w[-1] in ',.?': ph.append(cur); cur=[]
    if cur: ph.append(cur)
    for c_ in ph:  # balanced groups of at most three words
        m_=math.ceil(len(c_)/3); g+=[' '.join(x) for x in np.array_split(np.array(c_,object),m_)]
    n_=[len(x)+2 for x in g]; t=l['start']; d=l['end']-t
    for x,k in zip(g,n_): e=t+d*k/sum(n_); caps.append((t,e+.02,x.upper().rstrip('.,?'))); t=e
def frame(i):
    t=i/FPS; s=max(k for k in range(NS) if t>=starts[k]); u=(t-starts[s])/(starts[s+1]-starts[s])
    z0,z1,fx,fy=Z[s]; z=z0+(z1-z0)*(u if s in(0,NS-1) else sm(u)*.4+u*.6)
    z+=extra_zoom(s,t)
    tx,ty=fx-z*fx+1.5*math.sin(t*.9),fy-z*fy+1.5*math.sin(t*1.3)
    m=np.float32([[z/S,0,tx-z*M],[0,z/S,ty-z*M]]); a,sf,c=surf(W,H); cv2.warpAffine(bg(s),m,(W,H),dst=a,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    c.save(); c.translate(tx,ty); c.scale(z,z); FG[s](c,t,u); c.restore(); sf.flush()
    f=a[:,:,:3].copy()
    o=int(t*26)%2160; ft=cv2.resize(FT[:,o:o+1080],(W,960)); f[620:1580]=cv2.add(f[620:1580],cv2.merge([cv2.convertScaleAbs(ft,alpha=FOG[s]*k) for k in(.62,.58,.47)]))
    f=cv2.multiply(f,VG,scale=1/255.); f=cv2.add(f,GR[i%5]); f=cv2.subtract(f,(7,7,7,0))
    d=min(1,(t-starts[s])/.16) if s in FADE_IN else 1; d=min(d,(starts[s+1]-t)/.14) if s in FADE_OUT else d
    if t>DUR-.75: d=0
    if d<1: f=cv2.convertScaleAbs(f,alpha=max(0,d))
    for a0,b0_,x in caps:
        if a0<=t<b0_:
            b,sf,c=surf(W,260); c.select_font_face(CAPF); c.set_font_size(112); e=c.text_extents(x); k=min(1,900/e[2])*(.93+.07*sm((t-a0)/.09)); c.translate(540,170); c.scale(k,k); c.move_to(-e[2]/2-e[0],0); c.text_path(x); c.set_line_join(1); c.set_line_width(18); c.set_source_rgba(0,0,0,.92); c.stroke_preserve(); c.set_source_rgba(*hx('f6f1e4')); c.fill(); sf.flush()
            y=1290; al=cv2.merge([255-b[:,:,3]]*3); f[y:y+260]=cv2.add(cv2.multiply(f[y:y+260],al,scale=1/255.),b[:,:,:3]); break
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
def part(s):
    cv2.setNumThreads(1); a=math.ceil(starts[s]*FPS-1e-6); b=math.ceil(starts[s+1]*FPS-1e-6) if s<NS-1 else int(DUR*FPS)
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 20 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -threads 1 {D}/s{s}.tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(f'{D}/s{s}.tmp.mp4',f'{D}/s{s}.mp4'); return s,b-a
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]]; ims=[cv2.resize(frame(int(t*FPS)),(432,768),interpolation=cv2.INTER_AREA) for t in ts]
        n=5; ims+=[ims[0]*0]*(-len(ims)%n); cv2.imwrite(D+'/sheet.jpg',cv2.cvtColor(np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]),cv2.COLOR_RGB2BGR))
    else:
        with Pool(2) as p: print(p.map(part,[int(x) for x in sys.argv[2:]] or range(NS),chunksize=1))
