"""Drawing helpers. Canvas is 1080x1920 logical units; colours are hex strings.
at(i) = start time of line i. See stories/ for worked examples."""
import cairocffi as C, numpy as np, cv2, json, math, sys, subprocess, os
from multiprocessing import get_context
Pool=get_context('spawn').Pool
W,H,FPS=1080,1920,30; S=1.25
D=os.environ['STORY_DIR']; T=json.load(open(D+'/t.json')); L=T['lines']; DUR=T['dur']
CAPF='Anton'; NS=len(set(l['scene'] for l in L))
starts=[0]+[min(l['start'] for l in L if l['scene']==s)-.22 for s in range(1,max(l['scene'] for l in L)+1)]+[DUR]
at=lambda i:L[i]['start']
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def sm(x): x=cl(x); return x*x*(3-2*x)
def hx(h,a=1): return (int(h[:2],16)/255,int(h[2:4],16)/255,int(h[4:],16)/255,a)
INK='04070c'; AMB='ffb347'
def lg(c,x0,y0,x1,y1,st):
    g=C.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(o,*hx(h,a)) for o,h,a in st]; return g
def glow(c,x,y,r,h,a):
    g=C.RadialGradient(x,y,0,x,y,r)
    for o,k in((0,1),(.25,.5),(.55,.16),(1,0)): g.add_color_stop_rgba(o,*hx(h,a*k))
    c.set_source(g); c.arc(x,y,r,0,7); c.fill()
def fill(c,h,a=1): c.set_source_rgba(*hx(h,a)); c.fill()
def poly(c,p): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
def rect(c,x,y,w,h,col,a=1): c.rectangle(x,y,w,h); fill(c,col,a)
def line(c,p,w,col,a=1):
    c.set_line_cap(1); c.set_line_join(1); c.set_line_width(w); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
    c.set_source_rgba(*hx(col,a)); c.stroke()
M=80
def sky(c,hor,top='060b16',bot='23404d',moon=None,seed=1):
    c.set_source(lg(c,0,0,0,hor,[(0,top,1),(.6,'10212f',1),(1,bot,1)])); c.rectangle(-M,-M,W+2*M,hor+M+4); c.fill()
    r=np.random.RandomState(seed)
    for _ in range(130):
        x,y=r.uniform(-M,W+M),r.uniform(-M,hor*.75); c.arc(x,y,r.uniform(.7,2.3),0,7); fill(c,'dfe9f2',r.uniform(.15,.75))
    if moon:
        x,y,q=moon; glow(c,x,y,q*5,'b9d3dc',.38); c.arc(x,y,q,0,7); fill(c,'dfe6df')
        for dx,dy,k in((-.3,-.2,.22),(.25,.1,.3),(-.1,.45,.16)): c.arc(x+dx*q,y+dy*q,k*q,0,7); fill(c,'b4c0bd',.55)
def pine(c,x,y,h,col,r):
    w=h*.2; p=[(x,y-h)]; n=7
    for i in range(1,n+1):
        f=i/n; p+=[(x+w*f*r.uniform(.8,1.15),y-h*(1-f*.97)),(x+w*f*.5,y-h*(1-f*.97)-h*.02)]
    q=[(x,y-h)]
    for i in range(1,n+1):
        f=i/n; q+=[(x-w*f*r.uniform(.8,1.15),y-h*(1-f*.97)),(x-w*f*.5,y-h*(1-f*.97)-h*.02)]
    poly(c,p+q[::-1]); fill(c,col)
def trees(c,y,h0,h1,col,seed,step=26,gap=None):
    r=np.random.RandomState(seed); x=-M
    while x<W+M:
        if not(gap and gap[0]<x<gap[1]): pine(c,x,y+6,r.uniform(h0,h1),col,r)
        x+=r.uniform(step*.5,step*1.4)
def water(c,hor,seed=3,mx=None):
    c.set_source(lg(c,0,hor,0,H,[(0,'1d3843',1),(.25,'0f212c',1),(1,'050a11',1)])); c.rectangle(-M,hor,W+2*M,H-hor+M); c.fill()
    r=np.random.RandomState(seed)
    for _ in range(170):
        f=r.uniform()**1.6; y=hor+6+f*(H-hor); w=r.uniform(20,90)*(.4+2*f); x=r.uniform(-M,W+M)
        line(c,[(x,y),(x+w,y)],1+2.5*f,'6f98a3',r.uniform(.05,.2))
    if mx:
        for i in range(46):
            f=i/46; y=hor+8+f*620; w=r.uniform(20,60)*(1+1.6*f); line(c,[(mx-w+r.uniform(-16,16),y),(mx+w,y)],2+3*f,'cfe0df',.34*(1-f))
def house(c,x,y,s,col='070c13'):
    poly(c,[(x-150*s,y),(x-150*s,y-190*s),(x-180*s,y-180*s),(x,y-330*s),(x+180*s,y-180*s),(x+150*s,y-190*s),(x+150*s,y)]); fill(c,col)
    rect(c,x+70*s,y-345*s,36*s,110*s,col)
def lit(c,x,y,w,h,a=1,cross=True,bar=None):
    glow(c,x+w/2,y+h/2,w*2.6,'ff9a2e',.5*a)
    c.set_source(lg(c,0,y,0,y+h,[(0,'ffce73',a),(1,'e98a2c',a)])); c.rectangle(x,y,w,h); c.fill()
    if cross:
        b=bar or w*.05; rect(c,x+w/2-b/2,y,b,h,INK); rect(c,x,y+h*.42,w,b,INK)
def man(c,x,y,s,arm=None,point=0,col=INK,head=0):
    """bust, y = bottom; arm = forearm angle for a wave"""
    c.save(); c.translate(x,y); c.scale(s,s)
    c.move_to(-92,0); c.curve_to(-98,-120,-92,-178,-34,-196); c.line_to(34,-196); c.curve_to(92,-178,98,-120,92,0); c.close_path(); fill(c,col)
    rect(c,-20,-225,40,50,col); c.save(); c.translate(head,-268); c.scale(.8,1); c.arc(0,0,58,0,7); c.restore(); fill(c,col)
    line(c,[(-76,-150),(-100,-10)],44,col)
    if point:
        e=(76+190*point,-150+18*(1-point)); line(c,[(70,-150),e],38,col); line(c,[e,(e[0]+34,e[1])],30,col); line(c,[(e[0]+34,e[1]-6),(e[0]+88,e[1]-8)],11,col)
    elif arm is not None:
        el=(142,-128); line(c,[(70,-152),el],40,col)
        hx_,hy=el[0]+math.sin(arm)*150,el[1]-math.cos(arm)*150; line(c,[el,(hx_,hy)],32,col); c.arc(hx_,hy,24,0,7); fill(c,col)
        for k in(-.5,-.17,.17,.5): line(c,[(hx_,hy),(hx_+math.sin(arm+k)*50,hy-math.cos(arm+k)*50)],11,col)
    else: line(c,[(76,-150),(100,-10)],44,col)
    c.restore()
def wood(c,x,y,w,h,seed,a='17120f',b='0b0908'):
    c.set_source(lg(c,0,y,0,y+h,[(0,a,1),(1,b,1)])); c.rectangle(x,y,w,h); c.fill(); r=np.random.RandomState(seed)
    c.save(); c.rectangle(x,y,w,h); c.clip()
    for i in range(int(h/9)):
        yy=y+i*9+r.uniform(-3,3); c.move_to(x,yy); c.curve_to(x+w*.3,yy+r.uniform(-9,9),x+w*.6,yy+r.uniform(-9,9),x+w,yy+r.uniform(-5,5)); c.set_line_width(r.uniform(.8,2.6)); c.set_source_rgba(*hx('6b5140',r.uniform(.08,.3))); c.stroke()
    c.restore()
wave=lambda t,sp=5.2,am=.38:am*math.sin(t*sp)+.1
