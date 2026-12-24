from lib import *
def mix(a,b,k):
    k=cl(k); return ''.join('%02x'%int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in(0,2,4))
def grad(c,y0,y1,st):
    c.set_source(lg(c,0,y0,0,y1,[(o,h,1) for o,h in st])); c.rectangle(-M,y0,W+2*M,y1-y0+2); c.fill()
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def path(c,p):
    n=len(p); c.new_path(); c.move_to(*p[0])
    for i in range(n):
        q0,q1,q2,q3=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        c.curve_to(q1[0]+(q2[0]-q0[0])/8,q1[1]+(q2[1]-q0[1])/8,q2[0]-(q3[0]-q1[0])/8,q2[1]-(q3[1]-q1[1])/8,*q2)
    c.close_path()
def blob(c,p,col,a=1): path(c,p); fill(c,col,a)
def lab(c,x,y,s,size,col,a=1):
    if a<=0: return
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.text_path(s); c.set_line_join(1); c.set_line_width(size*.16); c.set_source_rgba(*hx('0c2233',.85*a)); c.stroke_preserve(); c.set_source_rgba(*hx(col,a)); c.fill()
def curve(c,y,amp,f,ph,col,a=1,x0=-M,x1=W+M,bot=H+M):
    c.new_path(); c.move_to(x0,bot); x=x0
    while x<=x1: c.line_to(x,y+amp*(math.sin(x*f+ph)+.45*math.sin(x*f*2.3+ph*1.7))); x+=12
    c.line_to(x1,bot); c.close_path(); fill(c,col,a)
def cracks(c,y0,y1,hor,col,seed,a=.5):
    """salt polygons in perspective"""
    r=np.random.RandomState(seed); pts={}
    R=11; C_=15
    def P(i,j):
        if (i,j) not in pts:
            v=(i+r.uniform(-.28,.28))/R; y=y0+(y1-y0)*max(0,v)**1.9; k=(y-hor)/(y1-hor); pts[i,j]=(540+(j+(i%2)*.5+r.uniform(-.2,.2)-C_/2)*300*(.12+k),y)
        return pts[i,j]
    for i in range(R+1):
        for j in range(C_+1):
            w=1+6*(i/R)
            line(c,[P(i,j),P(i,j+1)],w,col,a)
            if i<R: line(c,[P(i,j),P(i+1,j)],w,col,a)
def sun(c,x,y,r,t=0,rays=True):
    glow(c,x,y,r*4.5,'fff0a8',.7); ell(c,x,y,r,r,'ffe066'); ell(c,x,y,r*.84,r*.84,'fff3b0')
    if rays:
        for i in range(14): b=i*math.pi/7+t*.25; q=r*(1.45+.08*math.sin(t*3+i)); line(c,[(x+r*1.2*math.cos(b),y+r*1.2*math.sin(b)),(x+q*math.cos(b),y+q*math.sin(b))],9,'ffe066',.9)
def foam(c,x,y,r,t,n,seed,a=.85):
    q=np.random.RandomState(seed)
    for i in range(n):
        b=q.uniform(0,6.3); d=q.uniform(0,1)**.6*r; s=q.uniform(.1,.3)*r*(.8+.25*math.sin(t*6+i)); ell(c,x+d*math.cos(b),y+d*.55*math.sin(b)+6*math.sin(t*7+i*2),s,s*.8,q.choice(['ffffff','dff6fb','b9e8f2']),a)
# ---- map
def G(lo,la): return ((lo+9.3)*23.6,1010-(la-30)*31)
MED=[(-5.6,36.1),(-4.4,36.7),(-2.2,36.8),(-.7,37.6),(.2,38.8),(-.3,39.5),(.8,40.9),(3.2,41.9),(3.1,43.1),(4.8,43.4),(6.5,43.1),(8.8,44.4),(10.2,43.6),(11.1,42.4),(12.6,41.4),(14.2,40.7),(15.7,39.9),(16.1,38.7),(15.75,37.95),(16.6,38.4),(17.1,39),(16.7,39.7),(17,40.5),(18.4,39.9),(18,40.7),(16,41.6),(15.3,41.95),(14.2,42.4),(13.5,43.6),(12.4,44.4),(12.4,45.4),(13.7,45.6),(14.5,45),(15.5,43.9),(17.5,42.9),(19.4,41.8),(19.4,40.5),(20.7,39),(21.3,37.6),(21.8,36.8),(22.9,36.5),(23.1,37.4),(24,37.8),(23,39.2),(22.9,40.4),(24.2,40.6),(26.1,40.7),(26.6,39.3),(27.3,37.5),(28.3,36.7),(30.6,36.7),(32.5,36.1),(34.6,36.7),(36.1,36.6),(35.8,35.2),(35.1,33.2),(34.4,31.5),(32.5,31.2),(30,31.2),(27,31.3),(24.9,31.9),(23.1,32.6),(21.5,32.9),(20.1,32),(20,30.8),(19,30.3),(17,31),(15.3,32.3),(13,32.9),(11,33.3),(10.1,34.2),(11,35.5),(11,37),(9.8,37.3),(7,37),(3,36.9),(0,35.9),(-2,35.1),(-4.5,35.2),(-5.4,35.85)]
ISL=[[(12.5,37.9),(15.5,38.2),(15.1,36.7),(13,37.4)],[(8.2,40.9),(9.6,41.1),(9.7,39.2),(8.5,38.9)],[(8.6,42.4),(9.4,43),(9.5,41.5),(8.8,41.6)],[(23.6,35.55),(26.3,35.25),(24.8,34.95)],[(32.4,35),(34.4,35.6),(33.6,34.75)],[(2.4,39.6),(3.4,39.8),(3,39.3)]]
ATL=[(-14,29),(-9.9,29.5),(-9.8,31.5),(-6.9,34),(-5.95,35.75),(-5.4,35.95),(-5.6,36.08),(-6.3,36.6),(-7,37.2),(-8.9,37),(-9.4,38.7),(-8.8,41),(-9,43.1),(-5,43.6),(-1.6,43.4),(-1.2,46),(-4.7,48.3),(-1.6,48.7),(1.6,50.9),(4,52),(8,54),(8.3,57),(9,70),(-14,70)]
BLK=[(28,41.5),(31,41.2),(35,42),(38,41),(41.5,41.6),(40,43.5),(37,45),(33.5,44.5),(31,46.5),(28.7,44)]
UK=[(-5.5,50.1),(1.3,51.2),(1.6,52.8),(-1.5,55),(-2,57.5),(-5.5,58.5),(-5,55),(-3,53.5),(-5,51.7)]
def mapbase(c):
    rect(c,-M,-M,W+2*M,H+2*M,'e9c98d')
    r=np.random.RandomState(5)
    for _ in range(90): x,y=r.uniform(-M,W+M),r.uniform(-M,H+M); ell(c,x,y,r.uniform(30,130),r.uniform(14,50),r.choice(['f1d8a4','dcb676','cfd08c' if y<620 else 'f1d8a4']),.38)
    blob(c,[G(*p) for p in ATL],'2f8fc4'); blob(c,[G(*p) for p in UK],'cfd08c'); blob(c,[G(*p) for p in BLK],'2f8fc4')
    path(c,[G(*p) for p in ATL]); c.set_line_width(6); c.set_source_rgba(*hx('fff6df',.7)); c.stroke()
def med(c,dry,fillr=None,t=0):
    P=[G(*p) for p in MED]; blob(c,P,'2f8fc4')
    if dry>0:
        path(c,P); c.save(); c.clip(); c.set_source_rgba(*hx('fbf3ea',dry)); c.paint()
        r=np.random.RandomState(2)
        for _ in range(420):
            x,y=r.uniform(80,1090),r.uniform(500,1010); b=r.uniform(0,6.3); s=r.uniform(8,22); line(c,[(x,y),(x+s*math.cos(b),y+s*math.sin(b))],2,'d3ab9d',.6*dry)
        for lo,la,rx,ry in((5,39.7,50,34),(12.4,39.6,32,24),(18.5,35.6,64,30),(29,33.6,58,22)): x,y=G(lo,la); ell(c,x,y,rx,ry,'5fb9c9',.9*dry)
        if fillr:
            gx,gy=G(-5.6,36)
            for k,h_ in((1,'ffffff'),(.965,'8fdcea'),(.93,'2f8fc4')):
                c.new_path(); n=60
                for i in range(n): b=i/n*6.283; q=fillr*k*(1+.03*math.sin(b*9+t*3)); c.line_to(gx+q*math.cos(b),gy+q*math.sin(b))
                c.close_path(); fill(c,h_)
        c.restore()
    path(c,P); c.set_line_width(6); c.set_source_rgba(*hx('fff6df',.8)); c.stroke()
    for p in ISL: blob(c,[G(*q) for q in p],'dcb676')
# ---- backgrounds
def b0(c):
    grad(c,-M,430,[(0,'59c3ea'),(1,'fbe9c0')]); sun(c,850,170,80,0,False)
    c.new_path(); [c.line_to(*p) for p in((-M,430),(-M,300),(60,255),(170,300),(260,345),(420,400),(560,430))]; c.close_path(); fill(c,'c98f5e')
    for x,y,w,h in((-20,262,60,60),(50,238,56,60),(112,262,60,60),(180,300,52,50),(240,330,50,45)): rect(c,x,y,w,h,'fffaf0'); rect(c,x+w*.35,y+h*.4,w*.25,h*.35,'3a86b8'); ell(c,x+w/2,y,w*.42,16,'3a86b8')
    grad(c,430,H+M,[(0,'3cc6d6'),(.25,'1f93b8'),(.5,'15628f'),(.8,'123f68'),(1,'0f2f52')])
    for i in range(6): x=80+i*190; poly(c,[(x,430),(x+80,430),(x-60,1150),(x-210,1150)]); fill(c,'c8fbff',.07)
    c.save(); c.rectangle(-M,1010,W+2*M,H); c.clip(); curve(c,1070,24,.006,1,'9cc3cf'); curve(c,1105,18,.008,3,'dce9ea'); cracks(c,1110,H+M,1040,'8fb0bd',3,.75); c.restore()
def b1(c): mapbase(c)
def b2(c):
    grad(c,-M,640,[(0,'ff9d4a'),(.6,'ffc873'),(1,'ffe9b8')]); grad(c,640,H+M,[(0,'f3dccb'),(.5,'fff7ef'),(1,'f0ddd2')])
    curve(c,585,40,.005,2,'d98b5c',1,bot=660); curve(c,618,18,.009,0,'c27348',1,bot=660); cracks(c,650,H+M,600,'cf9f8d',7,.8)
def b3(c):
    grad(c,-M,760,[(0,'5a4fa0'),(.6,'e8739a'),(1,'ffc79a')]); grad(c,640,H+M,[(0,'d98f7a'),(1,'8d4a5a')])
    for i in range(9): curve(c,700+i*110,16,.007,i,'74344c',.16)
def b4(c): grad(c,-M,H+M,[(0,'0f6f7f'),(.5,'0b5268'),(1,'083850')])
def b5(c):
    grad(c,-M,520,[(0,'2fb4c9'),(1,'eafbe8')]); curve(c,470,46,.005,1,'7fb89a',1,bot=620); curve(c,520,30,.007,3,'5b9c7c',1,bot=620)
    grad(c,960,H+M,[(0,'6b5a55'),(1,'4a3d3c')]); rect(c,-M,940,W+2*M,26,'f3e6cf')
def b6(c):
    grad(c,-M,H+M,[(0,'ffd3b0'),(.55,'ffeedd'),(1,'f6cfae')]); sun(c,170,190,75,0,False)
def b7(c):
    grad(c,-M,380,[(0,'69bde8'),(1,'fff0c4')]); curve(c,340,50,.004,2,'9db6a0',1,bot=500); ell(c,800,330,0.1,0.1,'ffffff'); poly(c,[(560,360),(800,190),(1080,360)]); fill(c,'8492a8'); poly(c,[(735,236),(800,190),(873,234),(830,250),(800,232),(770,252)]); fill(c,'ffffff')
    grad(c,360,H+M,[(0,'dcc06a'),(.5,'c99f45'),(1,'a87832')])
def b8(c):
    rect(c,-M,-M,540+M,H+2*M,'2f6f95'); rect(c,540,-M,540+M,H+2*M,'c8553d'); rect(c,532,-M,16,H+2*M,'fff6df')
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b1]
# ---- animated
def f0(c,t,u):
    curve(c,424+0,7,.012,t*2.2,'8ff0ee',.9,bot=446)
    x,y=600+16*math.sin(t*.8),428+8*math.sin(t*2.2)
    # floating swimmer
    ell(c,x,y+14,150,30,'ff6f59'); ell(c,x,y+4,150,28,'ff8f6f'); ell(c,x-105,y-6,46,20,'fff6df'); ell(c,x-112,y-26,27,27,'8a4f33'); ell(c,x-122,y-34,25,20,'3a2118')
    line(c,[(x-80,y-12),(x+10,y-16)],38,'8a4f33'); line(c,[(x-10,y-16),(x+30,y-14)],40,'ffd23f'); line(c,[(x+40,y-10),(x+165,y+2)],20,'8a4f33'); line(c,[(x-60,y-10),(x-20,y+46+8*math.sin(t*3))],14,'8a4f33'); rect(c,x-128,y-34,34,9,'14202a')
    r=np.random.RandomState(8)
    for i in range(9): # fish
        d=(r.uniform(0,1300)+t*r.uniform(50,110))%1300-110; yy=r.uniform(560,960); s=r.uniform(.6,1.2); k=r.choice(['ffd23f','ff8f6f','c8fbff']); ell(c,d,yy+6*math.sin(t*3+i),30*s,13*s,k); poly(c,[(d-24*s,yy),(d-50*s,yy-14*s),(d-50*s,yy+14*s)]); fill(c,k)
    for i in range(16): f=(r.uniform()+t*.13)%1; ell(c,r.uniform(0,W),1050-600*f,5,5,'e6ffff',.45*(1-f))
    a=sm((t-2.9)/.35); lab(c,540,1010,'SALT DESERT',130,'ffffff',a)
    for k in(330,750): line(c,[(k,1035),(k,1100+10*math.sin(t*5))],10,'ffffff',a); line(c,[(k-22,1080+10*math.sin(t*5)),(k,1104+10*math.sin(t*5)),(k+22,1080+10*math.sin(t*5))],10,'ffffff',a)
def f1(c,t,u):
    q=t-at(1); med(c,0); k=max(.01,sm((q-1.9)/.5)); x,y=G(-5.5,36)
    ell(c,x,y,20*k,38*k,'b5533c'); 
    a=sm((q-1.9)/.3)
    for i in range(2): rr=50+((q*.9+i*.5)%1)*60; c.new_path(); c.arc(x,y,rr,0,7); c.set_line_width(9); c.set_source_rgba(*hx('e8412f',a*(1-(rr-50)/60))); c.stroke()
    lab(c,300,1130,'CUT OFF',140,'ff6a4d',a); line(c,[(200,985),(x+22,y+52)],10,'e8412f',a)
    lab(c,540,300,'6 MILLION YEARS AGO',104,'fff6df',sm((q-.2)/.3)); lab(c,640,1110-50,'',10,'ffffff',0)
def f2(c,t,u):
    q=t-at(2); sun(c,780,250,120+12*math.sin(t*2),t)
    k=sm((q-.2)/3.4); 
    # shrinking lake
    rx,ry=900*(1-.72*k),430*(1-.8*k); yy=880-60*k
    c.save(); c.rectangle(-M,640,W+2*M,H); c.clip()
    for e,h_ in((1.09,'ffffff'),(1,'59c9cf'),(.86,'2ba6bd'),(.6,'1c8bab')): ell(c,540,yy,rx*e,ry*e,h_,.95)
    c.restore()
    for i in range(12):
        f=(i*.37+t*.35)%1; x=540+(i-5.5)/6*rx*.8; y=yy-f*420; c.new_path()
        for j in range(12): c.line_to(x+13*math.sin(j*.8+t*3+i),y-j*9)
        c.set_line_width(8); c.set_source_rgba(*hx('ffffff',.6*math.sin(math.pi*f)*(1-.5*k))); c.stroke()
    r=np.random.RandomState(3); g=sm((q-2.2)/1.5)
    for i in range(16):
        x=r.uniform(20,1060); y=r.uniform(1000,1230); s=r.uniform(26,60)*g*(.6+(y-900)/400)
        poly(c,[(x-s*.6,y),(x-s*.35,y-s),(x+s*.25,y-s*1.15),(x+s*.65,y)]); fill(c,'ffffff'); poly(c,[(x+s*.1,y),(x+s*.25,y-s*1.15),(x+s*.65,y)]); fill(c,'e3bfb6')
def f3(c,t,u):
    q=t-at(3); k=sm((q-1.4)/.9); sea=640
    # Atlantic, high on the left
    c.new_path(); c.move_to(-M,H+M); 
    for x in range(-M,421,20): c.line_to(x,sea+8*math.sin(x*.02+t*2.5))
    c.line_to(420,H+M); c.close_path(); c.set_source(lg(c,0,sea,0,1500,[(0,'39b6cf',1),(1,'114a78',1)])); c.fill()
    if q>1.9:
        lv=sm((q-2)/2); yy=1340-150*lv; curve(c,yy,12,.013,t*4,'7fdcea',1,x0=600); curve(c,yy+26,10,.011,t*3,'2b9fc0',1,x0=600)
    # rock wall with growing gap
    top=520+175*k
    poly(c,[(330,H+M),(350,700),(400,top+10),(470,top),(560,top+22),(625,820),(680,1050),(705,1300),(715,H+M)]); fill(c,'6d3a4b')
    poly(c,[(470,top),(560,top+22),(625,820),(680,1050),(705,1300),(715,H+M),(590,H+M),(540,1000)]); fill(c,'8e4d58')
    if k<1:
        for a,b in(((440,530),(480,640)),((480,640),(450,760)),((480,640),(560,740)),((520,540),(500,620))): line(c,[a,b],10*sm((q-.3)/1),'2b1220',cl(1-4*k))
        r=np.random.RandomState(4)
        for i in range(12):
            if q>1.4: p=q-1.4; s=r.uniform(14,38); x,y=r.uniform(400,560)+p*r.uniform(80,560),540-r.uniform(100,500)*p+900*p*p; poly(c,[(x-s,y),(x-s*.2,y-s),(x+s,y-s*.3),(x+s*.4,y+s)]); fill(c,'6d3a4b')
    if q>1.45:
        g=sm((q-1.45)/.7); n=40; TH=110*(.35+.65*g)
        fy=lambda f: sea+max(0,f-.12)**1.75*860
        X=lambda f: 340+f*520
        def rib(o0,o1,h_,al=1):
            m=max(2,int(n*g)); A=[];B=[]
            for i in range(m+1):
                f=i/n; sl=max(0,f-.12)**.75*1.75*860/520; nn=math.hypot(1,sl); w=8*math.sin(i*.9-t*14)*min(1,f*4)
                A.append((X(f)-sl/nn*TH*o0,fy(f)+TH*o0/nn+w)); B.append((X(f)-sl/nn*TH*o1,fy(f)+TH*o1/nn))
            poly(c,A+B[::-1]); fill(c,h_,al)
        rib(0,1,'2ba6c4'); rib(0,.55,'39b6cf'); rib(0,.16,'e6fbff'); rib(.4,.5,'a8ecf4',.8); rib(.7,.78,'8fdcea',.7)
        for j in range(30):
            f=((j*.61+t*1.6)%1)*g; o=((j*37)%100)/100*TH*.9; sl=max(0,f-.12)**.75*2.9; nn=math.hypot(1,sl); x=X(f)-sl/nn*o; y=fy(f)+o/nn; line(c,[(x,y),(x+40/nn,y+40*sl/nn)],6,'ffffff',.7)
        if g>.95: foam(c,830,1225,150,t,30,5)
    a=1; lab(c,205,860,'ATLANTIC',92,'ffffff',sm((q-.2)/.3)); lab(c,850,800,'EMPTY BASIN',74,'ffe2c4',sm((q-.5)/.3)*(1-sm((q-1.6)/.3)))
def drop(c,x,y,s,col): c.new_path(); c.move_to(x,y-s*1.5); c.curve_to(x+s*.3,y-s*.8,x+s,y-s*.3,x+s,y+s*.2); c.curve_to(x+s,y+s*1.2,x-s,y+s*1.2,x-s,y+s*.2); c.curve_to(x-s,y-s*.3,x-s*.3,y-s*.8,x,y-s*1.5); fill(c,col)
def f4(c,t,u):
    q=t-at(4); n=int(400*sm((q-.9)/2.4))
    for i in range(400):
        j=i//20; x=122+(i%20)*44; y=1120-j*39+3*math.sin(t*2.5+i%20*.6)
        if i<n: drop(c,x,y,13,'7fe3ee' if (i*7)%5 else 'd8fbff')
        else: drop(c,x,y,13,'0d4a5e')
    a=sm((q-.1)/.3); drop(c,235,235,34,'ffd23f'); lab(c,600,262,'= 1 AMAZON RIVER',88,'ffe48a',a)
def f5(c,t,u):
    q=t-at(5)
    # torrent
    c.set_source(lg(c,0,560,0,960,[(0,'3fc1cf',1),(1,'16709a',1)])); c.rectangle(-M,575,W+2*M,365); c.fill()
    for i in range(5): curve(c,585+i*72,20,.012,-t*(9+i)+i*2,['c9f6fb','49c6d6','2ba6c4','2090b4','187da3'][i],.95,bot=942)
    r=np.random.RandomState(6)
    for i in range(46): sp=r.uniform(1300,2100); x=(r.uniform(0,1500)+t*sp)%1500-200; y=r.uniform(610,925); line(c,[(x,y),(x+r.uniform(60,190),y+3)],r.uniform(4,11),'ffffff',r.uniform(.3,.8))
    for i in range(7): foam(c,(i*230+t*1500)%1600-200,585,55,t,8,i,.9)
    for i in range(8): x=1300-((i*220+t*1500)%1760); rect(c,x,1200,120,14,'f3e6cf',.9)
    # car
    x,y=430+120*sm(q/2.2),1130+3*math.sin(t*24); ell(c,x,y+52,210,14,'2a2020',.5)
    c.new_path(); c.move_to(x-205,y+30); c.curve_to(x-215,y-30,x-190,y-42,x-130,y-46); c.curve_to(x-85,y-112,x+40,y-112,x+88,y-44); c.curve_to(x+170,y-36,x+212,y-18,x+208,y+30); c.close_path(); fill(c,'e8412f')
    poly(c,[(x-105,y-46),(x-72,y-92),(x-16,y-96),(x-16,y-46)]); fill(c,'d5f4f6'); poly(c,[(x,y-46),(x,y-96),(x+30,y-88),(x+66,y-46)]); fill(c,'d5f4f6')
    for w in(-122,125): ell(c,x+w,y+34,42,42,'211a1c'); ell(c,x+w,y+34,20,20,'d9d4cf'); b=t*30; line(c,[(x+w-17*math.cos(b),y+34-17*math.sin(b)),(x+w+17*math.cos(b),y+34+17*math.sin(b))],6,'6a6464')
    for i in range(4): line(c,[(x-250-i*12,y-50+i*26),(x-360-30*math.sin(t*20+i),y-50+i*26)],6,'ffffff',.5)
    lab(c,540,300,'70 MPH',230,'ffd23f',sm((q-.9)/.3))
def f6(c,t,u):
    q=t-at(6); k=sm((q-.4)/3.2); base=1200; topy=600
    rect(c,-M,base,W+2*M,H,'c98f5e'); 
    # three-storey house, 33 ft
    x0,x1=430,850; rect(c,x0,topy+90,x1-x0,base-topy-90,'fff3e2'); poly(c,[(x0-40,topy+95),((x0+x1)/2,topy-60),(x1+40,topy+95)]); fill(c,'d9553b')
    for r_ in range(3):
        yy=topy+130+r_*170
        for j in range(3):
            if r_==2 and j==1: rect(c,x0+165,yy,90,130,'3a86b8'); continue
            rect(c,x0+45+j*125,yy,80,96,'5bb0c9'); rect(c,x0+82+j*125,yy,6,96,'fff3e2'); rect(c,x0+38+j*125,yy+96,94,10,'d9b48c')
    # ruler
    rect(c,215,topy,64,base-topy,'ffd23f')
    for i in range(12): y=base-i*(base-topy)/11; line(c,[(215,y),(215+(44 if i%2==0 else 26),y)],5,'5a3a1a')
    y=base-(base-topy)*k
    curve(c,y,9,.013,t*3,'2ba6c4',.72,bot=H+M); curve(c,y-2,9,.013,t*3,'e6fdff',.9,bot=y+10) if k>.02 else None
    # clock
    c.new_path(); X,Y=930,330; ell(c,X,Y,104,104,'23455a'); ell(c,X,Y,90,90,'fffaf0')
    for i in range(12): b=i*math.pi/6; line(c,[(X+74*math.cos(b),Y+74*math.sin(b)),(X+83*math.cos(b),Y+83*math.sin(b))],6,'23455a')
    for m_,l_,w_ in((k*4*math.pi,46,12),(k*48*math.pi,68,7)): line(c,[(X,Y),(X+l_*math.sin(m_),Y-l_*math.cos(m_))],w_,'d9553b' if w_==12 else '23455a')
    lab(c,540,370,'+33 FT',170,'ffffff',sm((q-2.0)/.3)); lab(c,540,480,'IN ONE DAY',84,'ffd23f',sm((q-2.8)/.3))
def f7(c,t,u):
    q=t-starts[7]; r=np.random.RandomState(12); it=[]
    for i in range(9):
        for j in range(-1,8): it.append((i,j,r.uniform(-30,30),r.uniform(.85,1.2)))
    for i,j,dx,s in it:
        v=(i+.7)/9; y=400+1000*v**1.5; k=.25+1.0*v; x=540+(j-3.2+(i%2)*.5)*250*k+dx*k; g=sm((q-.2-i*.12)/.5)
        L_,h_=112*k*s,54*k*s*g
        c.new_path(); c.move_to(x-L_,y); c.curve_to(x-L_*.7,y-h_*1.5,x-L_*.2,y-h_*1.3,x+L_,y+6*k); c.curve_to(x+L_*.3,y+22*k,x-L_*.6,y+20*k,x-L_,y); fill(c,'8c9a4a',g)
        c.new_path(); c.move_to(x-L_,y); c.curve_to(x-L_*.7,y-h_*1.5,x-L_*.2,y-h_*1.3,x+L_,y+6*k); c.curve_to(x+L_*.2,y-h_*.3,x-L_*.5,y-h_*.35,x-L_,y); fill(c,'e9d98a',g)
    a=sm((q-2.6)/.6)
    for i in range(30):
        y=430+r.uniform()*800; k=.3+(y-400)/900; f=(r.uniform()+t*.9)%1; x=-200+f*1500; c.new_path()
        for j in range(14): c.line_to(x+j*13*k,y+7*k*math.sin(j*.5+i))
        c.set_line_width(9*k); c.set_source_rgba(*hx('5fd8ee',.8*a)); c.stroke()
    lab(c,540,330,'300+ RIDGES',150,'ffffff',sm((q-1.7)/.3))
def f8(c,t,u):
    q=t-starts[8]
    for i,(x,w,kk) in enumerate(((270,'SLOW?',.12+.3*sm(q/2.6)),(810,'SUDDEN?',sm((q-.9)/.5)*.88))):
        rect(c,x-165,520,330,640,'0c2233',.35)
        c.save(); c.rectangle(x-150,535,300,610); c.clip(); y=1145-610*kk; curve(c,y,8+(10 if i else 0),.03,t*(3+4*i),'5fd8ee',1,x0=x-160,x1=x+165,bot=1150); curve(c,y+30,8,.025,t*2+1,'2b9fc0',1,x0=x-160,x1=x+165,bot=1150)
        if i and .8<q<1.7: line(c,[(x,535),(x,y+40)],80,'c9f6fb'); foam(c,x,y+10,90,t,14,3)
        if not i: f=(t*1.6)%1; drop(c,x,540+f*(y-560),16,'c9f6fb')
        c.restore(); c.new_path(); c.rectangle(x-158,527,316,626); c.set_line_width(16); c.set_source_rgba(*hx('fff6df')); c.stroke()
        lab(c,x,440,w,130 if not i else 116,'fff6df',sm((q-.35-i*.7)/.25))
def f9(c,t,u):
    a,b=at(9),at(10); r=1150*sm((t-b-.1)/2.1); med(c,1,r if r>4 else None,t); x,y=G(-5.5,36)
    if r<4: ell(c,x,y,20,38,'b5533c')
    k=sm((t-a-2.0)/.3); lab(c,540,230,'CUT OFF: 600,000 YEARS',96,'ff8a6a',k)
    k=sm((t-b-.7)/.3); lab(c,540,380,'BACK IN 2 YEARS?',118,'8ff0ff',k)
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1.0,1.07,540,800),(1,1.08,300,800),(1,1.05,540,700),(1.02,1.07,540,760),(1,1.03,540,760),(1,1.03,540,760),(1,1.03,540,800),(1,1.06,540,700),(1,1.02,540,760),(1,1.04,540,760)]
FOG=[0]*10
MUTE=set(); FADE_IN={2,4,6,7,9}; FADE_OUT={1,3,5,6,8}
def extra_zoom(s,t): return 0
