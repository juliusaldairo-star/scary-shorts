from lib import *
def mix(a,b,k):
    k=cl(k); return ''.join('%02x'%int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in(0,2,4))
def grad(c,y0,y1,st):
    c.set_source(lg(c,0,y0,0,y1,[(o,h,1) for o,h in st])); c.rectangle(-M,y0,W+2*M,y1-y0+2); c.fill()
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def lab(c,x,y,s,size,col,a=1):
    if a<=0: return
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.text_path(s); c.set_line_join(1); c.set_line_width(size*.16); c.set_source_rgba(*hx('0c2233',.85*a)); c.stroke_preserve(); c.set_source_rgba(*hx(col,a)); c.fill()
def curve(c,y,amp,f,ph,col,a=1,x0=-M,x1=W+M,bot=H+M):
    c.new_path(); c.move_to(x0,bot); x=x0
    while x<=x1: c.line_to(x,y+amp*(math.sin(x*f+ph)+.45*math.sin(x*f*2.3+ph*1.7))); x+=12
    c.line_to(x1,bot); c.close_path(); fill(c,col,a)

NV='10303a'; CR='fff4dc'; CO='ff6b3d'; YE='ffd23f'
def arrow(c,x0,y0,x1,y1,col,w=9,a=1):
    b=math.atan2(y1-y0,x1-x0); line(c,[(x0,y0),(x1,y1)],w,col,a)
    for k in(-.5,.5): line(c,[(x1,y1),(x1-34*math.cos(b+k),y1-34*math.sin(b+k))],w,col,a)

def host(c,x,y,s,t=0,scared=0,up=0):
    """our explorer: yellow helmet with lamp, big eyes, orange jacket; y = waist"""
    c.save(); c.translate(x,y); c.scale(s,s)
    c.new_path(); c.move_to(-46,0); c.curve_to(-50,-70,-30,-88,0,-88); c.curve_to(30,-88,50,-70,46,0); c.close_path(); fill(c,CO); rect(c,-6,-86,12,86,CR,.8)
    w=.25*math.sin(t*16) if scared else .1*math.sin(t*3)
    for d in(-1,1):
        if up or scared: e=(d*78,-120+20*w*d); line(c,[(d*40,-66),e],22,CO); ell(c,e[0]+d*3,e[1]-10,14,14,'f0b48a')
        else: line(c,[(d*40,-66),(d*56,-14)],22,CO)
    ell(c,0,-128,48,46,'f0b48a'); r=17 if scared else 13
    for d in(-1,1): ell(c,d*19,-126,r,r+2,'ffffff'); ell(c,d*19+3*math.sin(t*1.7),-124,6,7,NV)
    if scared: ell(c,0,-99,9,11,'5a2018')
    else: c.new_path(); c.arc(0,-108,12,.3,2.84); c.set_line_width(5); c.set_source_rgba(*hx('5a2018')); c.stroke()
    c.new_path(); c.arc(0,-142,52,math.pi,0); c.close_path(); fill(c,YE); rect(c,-62,-146,124,12,'e0a91e'); ell(c,0,-172,13,13,'fffbe0'); glow(c,0,-172,60,'fff2b0',.5); c.restore()
def rock(c,y0,y1,seed=2):
    grad(c,y0,y1,[(0,'a65a42'),(1,'6b3540')]); 
    for i in range(5): curve(c,y0+(i+.6)*(y1-y0)/5.5,9,.008,i+seed,['c0705030'[:6],'8f4a3f'][i%2],.35,bot=y0+(i+.6)*(y1-y0)/5.5+34)
def miner(c,x,y,s,t,run=0):
    c.save(); c.translate(x,y+(-abs(math.sin(t*9+x))*10 if run else 0)); c.scale(s,s); st=16*math.sin(t*12+x) if run else 0
    line(c,[(-6,-34),(-10+st,0)],12,NV); line(c,[(6,-34),(10-st,0)],12,NV); rect(c,-18,-76,36,46,'3a7ca5'); ell(c,0,-90,17,17,'c98a62'); c.new_path(); c.arc(0,-95,19,math.pi,0); c.close_path(); fill(c,YE); glow(c,14,-98,46,'fff2b0',.8); c.restore()
DP='120f33'; RK1='2a2352'; RK2='3a2f6b'
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def beam(c,x0,y0,x1,y1,w,pal=('f4fdff','a9e6f5','5aa9d6'),a=1):
    """one crystal from base to tip: three facets and a slanted point"""
    c.save(); c.translate(x0,y0); d=math.hypot(x1-x0,y1-y0); c.rotate(math.atan2(y1-y0,x1-x0)); t_=min(d*.3,w*1.1); L_=max(1,d-t_)
    for (u,v),h in zip(((-.5,-.2),(-.2,.22),(.22,.5)),pal): poly(c,[(0,u*w),(L_,u*w),(d,-.12*w),(L_,v*w),(0,v*w)]); fill(c,h,a)
    line(c,[(0,-.2*w),(L_,-.2*w),(d,-.12*w)],max(1.5,w*.03),'ffffff',.9*a); line(c,[(0,.22*w),(L_,.22*w),(d,-.12*w)],max(1.5,w*.025),'ffffff',.5*a)
    for k in(.3,.62): poly(c,[(d*k,-.2*w),(d*k+w*.5,-.2*w),(d*k+w*.15,.22*w),(d*k-w*.35,.22*w)]); fill(c,'ffffff',.28*a)
    c.restore()
WARM=('fff6dc','ffd9a0','d98f6a'); DIM=('6f8fc0','45609a','2c3f78')
def cavebg(c,a='1b1745',b='3b3478',floor=1080):
    grad(c,-M,H+M,[(0,a),(.55,b),(1,DP)]); r=np.random.RandomState(4)
    for y0,d in((-M,1),(floor,-1)):
        x=-M; p=[(-M,y0-M*d if d>0 else H+M)]
        while x<W+M: p.append((x,y0+(200 if d>0 else 0)+r.uniform(-60,60))); x+=r.uniform(50,110)
        p+=[(W+M,y0+150),(W+M,y0-M if d>0 else H+M)]; poly(c,p); fill(c,RK1)
def cave(c,pal=('f4fdff','a9e6f5','5aa9d6'),far=1,k=1,fl=('2a2352','120f33')):
    if far:
        for q in((90,1100,330,300,60),(420,1100,300,420,46),(700,1100,860,330,56),(1050,1100,800,480,48),(560,1100,620,360,40)): beam(c,*q[:2],q[0]+(q[2]-q[0])*k,q[1]+(q[3]-q[1])*k,q[4],DIM)
    for q in((-60,1130,560,330,150),(1140,1090,430,560,130),(200,1180,120,560,96),(860,1190,1010,380,120),(-60,640,330,1010,84),(690,1200,560,880,70)): beam(c,*q[:2],q[0]+(q[2]-q[0])*k,q[1]+(q[3]-q[1])*k,q[4]*(.5+.5*k),pal)
    r=np.random.RandomState(6); p=[(-M,H+M)]; x=-M
    while x<W+M: p.append((x,1118+r.uniform(-34,30))); x+=r.uniform(40,90)
    poly(c,p+[(W+M,1110),(W+M,H+M)]); c.set_source(lg(c,0,1090,0,1500,[(0,fl[0],1),(1,fl[1],1)])); c.fill()
def sparkle(c,t,n=16,y0=250,y1=1150,seed=2,col='ffffff'):
    r=np.random.RandomState(seed)
    for i in range(n):
        x,y=r.uniform(40,W-40),r.uniform(y0,y1); q=max(0,math.sin(t*2.6+i*1.9))**4*r.uniform(16,36)
        if q>2: poly(c,[(x,y-q),(x+q*.16,y-q*.16),(x+q,y),(x+q*.16,y+q*.16),(x,y+q),(x-q*.16,y+q*.16),(x-q,y),(x-q*.16,y-q*.16)]); fill(c,col,.95)
def shine(c,x,y,t): glow(c,x,y,420+20*math.sin(t*5),'fff2b0',.55)
def icesuit(c,x,y,s,t,up=0):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-72,-100,144,96,22); fill(c,'8fd8f0'); [rr(c,-66+i*46,-94,38,38,8) or fill(c,'e9fbff') for i in range(3)]
    c.restore(); host(c,x,y,s,t,0,up); c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-50,0); c.curve_to(-54,-72,-32,-92,0,-92); c.curve_to(32,-92,54,-72,50,0); c.close_path(); fill(c,'dfe9f5'); rect(c,-52,-46,104,12,'2f9be0'); rr(c,-20,-34,40,26,6); fill(c,'7fd0f0')
    ell(c,0,-128,64,62,'bfeaf2',.28); c.new_path(); c.arc(0,-128,64,0,7); c.set_line_width(7); c.set_source_rgba(*hx('ffffff',.95)); c.stroke(); c.restore()
def drill(c,x,y,s,t):
    c.save(); c.translate(x+3*math.sin(t*60),y); c.scale(s,s); rr(c,-90,-24,120,48,12); fill(c,CO); rect(c,30,-14,40,28,'8a94a0'); poly(c,[(70,-18),(150,0),(70,18)]); fill(c,'d9dee2'); [line(c,[(80+i*18,-14+i*4),(86+i*18,14-i*4)],4,'5a6470') for i in range(3)]; c.restore()
def sludge(c,y,t,a=.55,col='1f86c4'): curve(c,y,9,.011,t*2,col,a); curve(c,y+8,7,.015,t*1.6+1,'5cc4e8',a*.45,bot=y+34)
def nob(c): pass
def b0(c): cavebg(c); cave(c)
def b1(c):
    grad(c,-M,330,[(0,'ff9a5a'),(1,'ffe2a8')]); curve(c,300,26,.006,1,'c9824e'); rock(c,340,H+M); rect(c,300,330,70,760,'2a1a24'); rect(c,300,980,W,190,'2a1a24')
    for i in range(7): rect(c,300,380+i*90,70,10,'8a5a34')
    for i in range(5): x=420+i*150; rect(c,x,980,16,190,'8a5a34'); rect(c,x-30,976,76,16,'a56c3e')
    for d in(-1,1): line(c,[(335+d*70,345),(335+d*14,130)],14,'5a3a44')
    line(c,[(300,240),(372,240)],10,'5a3a44'); ell(c,335,128,34,34,'5a3a44'); ell(c,335,128,14,14,'ffe2a8'); rr(c,430,236,190,110,10); fill(c,'b5485a'); poly(c,[(415,240),(525,180),(635,240)]); fill(c,'7a2f44'); rect(c,470,280,40,66,'3a1a24'); rect(c,550,270,44,36,'fff2b0')
def b2(c): cavebg(c,'1b1745','4a429a'); cave(c); 
def b3(c): cavebg(c,floor=1180); [beam(c,*q,DIM) for q in((60,1200,200,700,60),(1000,1200,900,620,70),(340,1200,300,900,50),(760,1200,820,880,54))]
def b4(c): cavebg(c,'4a1838','a8443e'); cave(c,WARM)
def b5(c): cavebg(c,'5a1430','b5382e'); cave(c,WARM)
def b7(c): grad(c,-M,H+M,[(0,'1f86c4'),(.6,'14508f'),(1,'0c1f4a')]); 
def b8(c): cavebg(c,'1b1745','3b3478')
def b9(c): rock(c,-M,H+M,3); rect(c,-M,1180,W+2*M,H,'4a2430')
def b10(c): cavebg(c,'0d0b28','1f1b4d')
BG=[b0,b1,b2,b3,b4,b5,b0,b7,b8,b9,b10]
def f0(c,t,u): shine(c,545,1010,t); host(c,545,1165,1.05,t,0,1); sparkle(c,t+1,22); lab(c,540,200,'HIDDEN UNDER A MINE',114,CR)
def f1(c,t,u):
    q=t-at(1); x=560+150*u; rect(c,x+150,976,W,200,'8f4a3f'); glow(c,x,1070,220,'fff2b0',.55); host(c,x-10,1168,1.0,t); drill(c,x+70,1110,1.0,t); miner(c,440,1168,1.5,t); miner(c,335,1160,1.2,t)
    for i in range(9): f=(i/9+t*2)%1; ell(c,x+175-90*f,1110-60*math.sin(i*2)*f+90*f*f,8,8,'c98a5a',1-f)
    lab(c,830,225,'2000',130,CR,sm((q-.9)/.25)); k=sm((q-4.0)/.5); line(c,[(200,345),(200,345+820*k)],10,YE,1 if k>0 else 0); lab(c,640,640,'1,000 FT DOWN',118,YE,sm((q-4.3)/.25))
_r=np.random.RandomState(8); HOLE=[(math.cos(i/18*6.283),math.sin(i/18*6.283),_r.uniform(.82,1.15)) for i in range(18)]
def f2(c,t,u):
    q=t-at(2); k=.04+.96*sm((q-.55)/.45); R=560*k if q>.4 else 0
    c.save(); c.set_fill_rule(1); c.rectangle(-M,-M,W+2*M,H+2*M)
    if R>0: poly(c,[(540+a*R*m,690+b*R*m) for a,b,m in HOLE])
    c.set_source(lg(c,0,0,0,H,[(0,'5a3440',1),(1,'2f1a28',1)])); c.fill(); c.set_fill_rule(0); c.restore()
    if R>0: poly(c,[(540+a*R*m,690+b*R*m) for a,b,m in HOLE]); c.set_line_width(26); c.set_source_rgba(*hx('8f5a5a')); c.stroke()
    for i in range(20):
        f=(q-.5)/1.1; a=i*.314*2
        if 0<f<1: s=20+i%4*12; x,y=540+math.cos(a)*(150+760*f),690+math.sin(a)*(150+620*f)+500*f*f; poly(c,[(x-s,y),(x,y-s),(x+s,y-4),(x+4,y+s)]); fill(c,'8f5a5a' if i%2 else '6b3f4a')
    if q>1: sparkle(c,t,18); shine(c,540,1000,t)
    host(c,540,1235,1.6,t,q>.5,q>1.2); 
    if q<.6: drill(c,640,1130,1.5,t)
    lab(c,540,285,'WHOA!',180,YE,sm((q-1.7)/.2))
def bus(c,x,y,w):
    s=w/800; rr(c,x,y-210*s,w,190*s,26*s); fill(c,YE); rect(c,x,y-90*s,w,16*s,'e0861e'); [rr(c,x+(30+i*108)*s,y-184*s,88*s,72*s,10*s) or fill(c,'bfeaf2') for i in range(7)]; [ell(c,x+d*s,y-14*s,44*s,44*s,NV) or ell(c,x+d*s,y-14*s,18*s,18*s,'d9dee2') for d in(150,650)]
def f3(c,t,u):
    q=t-at(3); k=sm((q+.1)/.8); glow(c,540,560,560,'8fd8ff',.4); beam(c,80,640,80+920*k,520,190); b=sm((q-.9)/.5); bus(c,120+(1-b)*1100,1000,830); sparkle(c,t,12,380,740)
    j=sm((q-1.6)/.3); line(c,[(120,760),(950,760)],9,YE,j); [line(c,[(x,730),(x,790)],9,YE,j) for x in(120,950)]; lab(c,540,340,'36 FEET LONG',140,CR,j); host(c,540,1225,.95,t,1,1)
def f4(c,t,u):
    q=t-at(4); glow(c,540,700,900,'ff5a2a',.25+.08*math.sin(t*4)); host(c,400,1200,2.3,t,1,0)
    for i in range(12): f=(i/12+t*.8)%1; x=400+(-1 if i%2 else 1)*(105+30*math.sin(i*2)); ell(c,x,870+260*f,9,14,'5cc4e8',1-f*f)
    for i in range(7): x=60+i*165; line(c,[(x+22*math.sin(t*3+j*.8+i),1150-j*60) for j in range(9)],9,'ffd9a0',.28)
    k=sm((q-.3)/1.8); rr(c,800,390,110,560,55); fill(c,CR); rr(c,828,420,54,470,27); fill(c,'e9c9b8'); h=430*k; rr(c,828,890-h,54,h+20,min(27,(h+20)/2)); fill(c,'e0302a'); ell(c,855,950,84,84,CR); ell(c,855,950,62,62,'e0302a')
    lab(c,430,265,'%d°F'%int(60+62*k)+('+' if k>.98 else ''),190,YE); lab(c,430,375,'SO HUMID',100,CR,sm((q-3.2)/.2))
def f5(c,t,u):
    q=t-at(5); f=cl(q/2.6); ell(c,540,620,300,300,NV); ell(c,540,620,268,268,CR); rect(c,505,270,70,50,NV)
    c.new_path(); c.move_to(540,620); c.arc(540,620,250,-math.pi/2,-math.pi/2+6.283*(1-.92*f)); c.close_path(); fill(c,'e0302a'); 
    for i in range(12): a=i*math.pi/6; line(c,[(540+222*math.cos(a),620+222*math.sin(a)),(540+250*math.cos(a),620+250*math.sin(a))],9,NV)
    a=-math.pi/2+6.283*(1-.92*f); line(c,[(540,620),(540+215*math.cos(a),620+215*math.sin(a))],16,NV); ell(c,540,620,22,22,NV)
    c.save(); c.translate(540,1235); c.rotate(.12*math.sin(t*5)); host(c,0,0,1.3,t,1,0); c.restore(); lab(c,540,215,'10 MINUTES',170,YE,sm((q-1.2)/.2))
def f6(c,t,u):
    q=t-at(6); shine(c,540,900,t); icesuit(c,540,1225,2.35,t,1); icesuit(c,170,1190,1.1,t+1); icesuit(c,915,1190,1.1,t+2); sparkle(c,t,14,250,700)
    for i in range(12): f=(i/12+t*.35)%1; ell(c,540+260*math.sin(i*2.3),1150-300*f,16+30*f,12+20*f,'dff6ff',.4*(1-f))
    lab(c,540,215,'ICE SUITS',190,CR,sm((q-1.2)/.2))
def f7(c,t,u):
    q=t-at(7); cave(c,far=1,k=.35+.65*sm(q/4.5),fl=('123a78','0c1f4a')); r=np.random.RandomState(3)
    for i in range(30): f=(i/30+t*.12)%1; ell(c,r.uniform(0,W)+14*math.sin(t+i),1250-1200*f,*(r.uniform(4,12),)*2,'dff6ff',.4)
    k=sm((q-1.7)/.3)
    if k>0:
        c.save(); c.translate(540,640); c.rotate(-.06+.03*math.sin(t*2)); c.scale(k,k); rect(c,-150,-190,300,380,'0c1f4a',.35); rect(c,-160,-200,300,380,'ffffff'); [line(c,[(-130,-150+i*44),(110 if i%3 else 60,-150+i*44)],6,'b9d3e6') for i in range(8)]; c.restore()
    lab(c,540,245,'1 SHEET OF PAPER',118,CR,k); lab(c,540,960,'= 200 YEARS',150,YE,sm((q-3.2)/.25))
def f8(c,t,u):
    q=t-at(8); cave(c); y=330+800*sm((q-.6)/2.4); sludge(c,y,t,.72); rect(c,905,-M,80,1240,'5a6470'); rect(c,920,-M,18,1240,'8a94a0'); rr(c,875,1080,140,130,16); fill(c,CO)
    for i in range(7): yy=1050-((t*340+i*160)%1100); arrow(c,945,yy+44,945,yy,'8fe0ff',11)
    host(c,470,1190,1.1,t,0,1) if y>1010 else None; sparkle(c,t,12,260,int(max(300,y-20))); lab(c,440,215,'WATER OUT',160,CR,sm((q-1.6)/.2))
def f9(c,t,u):
    q=t-at(9); rr(c,190,420,700,820,300); fill(c,'140c24'); glow(c,540,900,330,'5cc4e8',.35); c.save(); rr(c,190,420,700,820,300); c.clip(); beam(c,260,1240,560,640,80,DIM); beam(c,800,1240,520,760,70,DIM); sludge(c,1240-330*sm((q-.9)/2.2),t,.85); c.restore()
    d=sm((q-2.0)/.45); w=350*d
    for s in(-1,1):
        x=190 if s<0 else 890-w
        c.save(); rr(c,190,420,700,820,300); c.clip(); rect(c,x,420,w,820,'5a6470'); [rect(c,(190+w-350+i*70 if s<0 else 890-w+i*70)+20,420,14,820,'8a94a0') for i in range(5)]; rect(c,x,760,w,40,'3f4752'); c.restore()
    rr(c,190,420,700,820,300); c.set_line_width(34); c.set_source_rgba(*hx('6b3f4a')); c.stroke(); k=sm((q-2.5)/.15)
    if k>0: c.save(); c.translate(540,800); c.rotate(-.1); c.scale(1.5-.5*k,1.5-.5*k); rr(c,-270,-95,540,190,20); fill(c,'e0302a',k); lab(c,0,52,'CLOSED',160,'ffffff',k); c.restore()
    host(c,135,1235,1.0,t,1,0); lab(c,540,240,'2015',190,CR,sm((q-.5)/.2))
def f10(c,t,u):
    q=t-at(10); y=1160-760*sm((q-.4)/2.4); g=1+.05*sm((q-1.5)/4); c.save(); c.translate(540,1150); c.scale(g,g); c.translate(-540,-1150); cave(c,('dff6ff','7fc4e8','3f7ab8')); c.restore(); sludge(c,y,t,.62)
    for i in range(16): f=(i/16+t*.15)%1; yy=1200-900*f; ell(c,(i*173)%1000+40,yy,7,7,'dff6ff',.5) if yy>y+10 else None
    d=sm((q-3.4)/.8); rect(c,-M,-M,W+2*M,H+2*M,'050314',.6*d); sparkle(c,t,20,430,1150,5,'bfeaf2'); 
    lab(c,540,215,'STILL GROWING?',142,YE,sm((q-2.2)/.25))
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,f10]
Z=[(1.0,1.07,545,900),(1,1.03,540,800),(1,1.05,540,700),(1,1.03,540,700),(1,1.03,540,800),(1,1.03,540,700),(1,1.04,540,900),(1,1.03,540,700),(1,1.02,540,700),(1,1.03,540,800),(1,1.05,540,750)]
FOG=[0]*11
MUTE=set(); FADE_IN={3,6,7,8,9,10}; FADE_OUT={2,5,6,7,8,9}
def extra_zoom(s,t): return 0
