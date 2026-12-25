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
def boat(c,x,y,s,a=0,t=0,scared=0,up=0):
    c.save(); c.translate(x,y); c.rotate(a); host(c,0,-4*s,.62*s,t,scared,up); poly(c,[(-92*s,-22*s),(92*s,-22*s),(66*s,22*s),(-66*s,22*s)]); fill(c,'c4452d'); rect(c,-92*s,-24*s,184*s,9*s,CR); c.restore()
def barge(c,x,y,s,a=0,col='8a4a3a'):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); poly(c,[(-90,-18),(90,-18),(74,24),(-74,24)]); fill(c,col); rect(c,-78,-40,150,24,'b98a5a'); [rect(c,-66+i*36,-40,6,24,'7a5a3a') for i in range(4)]; c.restore()
def tree(c,x,y,s,a=0,col='3f7d4a'):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); rect(c,-7,-60,14,62,'6b4a30'); ell(c,0,-95,42,50,col); ell(c,-24,-72,28,28,col); ell(c,26,-74,28,28,col); c.restore()
def whirl(c,cx,cy,R,dep,t,sp=2.2,sq=.42):
    n=26; pal=['4fa39a','3b8f8b','2a7577','1c5a60','123f47','0a2830']
    P=lambda f,b:(cx+R*(1-f)*math.cos(b),cy+R*(1-f)*sq*math.sin(b)+dep*f**1.6)
    for i in range(n):
        f=i/n*.94; k=f/.94*5; j=min(4,int(k)); x,y=P(f,math.pi/2)[0],cy+dep*f**1.6; ell(c,cx,y,R*(1-f),R*(1-f)*sq,mix(pal[j],pal[j+1],k-j))
    for a0 in range(7):
        for g in range(3):
            pts=[P(f0:=min(.93,.02+u_*.9),a0*.898+g*.12+u_*5.2+t*sp*(1+0*u_)) for u_ in [q_/40 for q_ in range(41)]]
            line(c,pts,9-3*g,'d9f5ee',.5-.14*g)
    ell(c,cx,cy+dep*.94**1.6,R*.06,R*.06*sq,'05161b'); return P
def swamp(c,y,top='f2b56b',bot='ffe9b8'):
    grad(c,-M,y+30,[(0,top),(1,bot)]); r=np.random.RandomState(6); x=-M
    while x<W+M: tree(c,x,y+8,r.uniform(.8,1.5),0,r.choice(['7a9a5a','8aa866','6b8c52'])); x+=r.uniform(50,100)
RK='b5654a'
def rock(c,y0,y1,seed=2):
    grad(c,y0,y1,[(0,'a65a42'),(1,'6b3540')]); 
    for i in range(5): curve(c,y0+(i+.6)*(y1-y0)/5.5,9,.008,i+seed,['c0705030'[:6],'8f4a3f'][i%2],.35,bot=y0+(i+.6)*(y1-y0)/5.5+34)
def mine(c,water=0,t=0):
    """salt mine: big pale rooms with pillars"""
    rect(c,-M,800,W+2*M,470,'f3d6cf'); rect(c,-M,800,W+2*M,26,'fff3ee'); rect(c,-M,1010,W+2*M,26,'d9a8a2'); 
    for x in(-10,250,510,770,1030): poly(c,[(x-34,826),(x+34,826),(x+26,1010),(x-26,1010)]); fill(c,'e3b5ae'); poly(c,[(x-34,1036),(x+34,1036),(x+26,1236),(x-26,1236)]); fill(c,'e3b5ae')
    rect(c,-M,1236,W+2*M,H,'6b3540')
def miner(c,x,y,s,t,run=0):
    c.save(); c.translate(x,y+(-abs(math.sin(t*9+x))*10 if run else 0)); c.scale(s,s); st=16*math.sin(t*12+x) if run else 0
    line(c,[(-6,-34),(-10+st,0)],12,NV); line(c,[(6,-34),(10-st,0)],12,NV); rect(c,-18,-76,36,46,'3a7ca5'); ell(c,0,-90,17,17,'c98a62'); c.new_path(); c.arc(0,-95,19,math.pi,0); c.close_path(); fill(c,YE); glow(c,14,-98,46,'fff2b0',.8); c.restore()
def rig(c,x,y,a=0,drill=0,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); 
    for d in(-120,0,120): rect(c,d-9,0,18,95,'5a6470')
    rect(c,-160,-22,320,30,'d9dee2'); rect(c,-150,-82,90,62,'b9c8cc'); rect(c,-136,-66,26,22,'fff2b0')
    for d in(-1,1): line(c,[(20+d*62,-22),(20+d*12,-330)],11,CO)
    for i in range(6): f=i/6; g=(i+1)/6; w0,w1=62-50*f,62-50*g; line(c,[(20-w0,-22-308*f),(20+w1,-22-308*g)],6,CO); line(c,[(20+w0,-22-308*f),(20-w1,-22-308*g)],6,CO)
    rect(c,4,-342,32,16,'5a6470'); c.restore()
def nobg(c): pass
# ---- backgrounds
def b0(c): swamp(c,330); rect(c,-M,325,W+2*M,H,'5fb3a6'); curve(c,1180,20,.006,1,'7a9a5a'); curve(c,1240,14,.009,2,'5c7f45')
def b1(c): swamp(c,560,'8fd0d8','fff4dc'); grad(c,560,1010,[(0,'5fb3a6'),(1,'2a7577')]); rock(c,1000,H+M); curve(c,1000,8,.01,1,'c9a36b',1,bot=1040)
def b2(c): swamp(c,620,'d98a6a','ffe0b0'); grad(c,620,H+M,[(0,'4fa39a'),(1,'123f47')])
def b3(c): swamp(c,300,'8fd0d8','fff4dc'); rect(c,-M,300,W+2*M,64,'4fa39a'); rock(c,360,830); mine(c)
def b4(c): swamp(c,300,'d98a6a','ffe0b0'); rock(c,300,830); mine(c)
def b5(c): grad(c,-M,H+M,[(0,'4f7d48'),(1,'5c7f45')])
def b6(c): grad(c,-M,520,[(0,'f2b56b'),(1,'ffe9b8')]); rock(c,470,H+M)
def b7(c): grad(c,-M,520,[(0,'6cc7ea'),(1,'fff4c8')]); ell(c,860,190,80,80,YE); curve(c,500,24,.006,1,'7fb35a'); rock(c,560,H+M,4)
def b8(c): swamp(c,480,'6cc7ea','fff4dc'); grad(c,480,H+M,[(0,'4fa39a'),(1,'123f47')])
def b9(c): grad(c,-M,360,[(0,'6cc7ea'),(1,'fff4dc')]); rock(c,350,H+M,5)
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
# ---- animated
def f0(c,t,u):
    P=whirl(c,540,745,650,170,t+1,2.2,.6)
    for i,(f0_,b,s) in enumerate(((.10,.4,.95),(.22,2.7,.85),(.42,4.6,.6),(.5,1.2,.5))):
        f=min(.9,f0_+.07*t/4); bb=b+t*(1.0+f); x,y=P(f,bb); barge(c,x,y,s*(1.2-f),.35*math.sin(bb)+.25,['8a4a3a','c4452d','5a6470','8a4a3a'][i])
    x,y=P(.16,1.75+.12*math.sin(t*2)); boat(c,x-30,y+30,1.55,-.22+.1*math.sin(t*9),t,1)
    for x,a in((40,.5),(985,-.5)): tree(c,x,640,1.5,a+.05*math.sin(t*8))
    lab(c,540,215,'THIS LAKE VANISHED',124,CR)
def f1(c,t,u):
    q=t-at(1); curve(c,560,7,.012,t*2,'8fd8cc',.9,bot=580); rig(c,640,545+3*math.sin(t*2),0); line(c,[(660,560),(660,1120+30*u)],10,'d9dee2'); 
    for i in range(14): y=570+((i*42+t*120)%560); line(c,[(654,y),(666,y+10)],4,'5a6470')
    boat(c,210,565+5*math.sin(t*2),1.25,.03*math.sin(t*2),t)
    k=sm((q-3.2)/.3); line(c,[(400,575),(400,995)],8,YE,k); [line(c,[(376,yy),(424,yy)],8,YE,k) for yy in(575,995)]; lab(c,250,850,'10 FEET',110,YE,k); lab(c,300,250,'1980',150,CR,sm((q-.5)/.3))
def f2(c,t,u):
    q=t-at(2); a=.42*sm((q-1.9)/2.2); sh=6*math.sin(t*45) if .5<q<2.0 else 0
    rig(c,560+sh+60*a,610+230*a,a,s=1.35); curve(c,640,12,.012,t*3,'3b8f8b',.92,bot=H+M); curve(c,644,10,.01,t*2,'2a7577',.9,bot=H+M)
    for i in range(16): f=(i*.37+t*.6)%1; ell(c,560+130*math.sin(i*2.1),1150-500*f,8+8*f,8+8*f,'d9f5ee',.6*(1-f))
    boat(c,205,650+7*math.sin(t*4),1.3,.06*math.sin(t*4),t,q>1.0); lab(c,250,360,'!',240*max(.05,sm((q-.6)/.2)),CO,sm((q-.6)/.2))
def f3(c,t,u):
    q=t-at(3); curve(c,302,5,.012,t*2,'8fd8cc',.9,bot=318); rig(c,560,296,0,s=.55); line(c,[(571,310),(571,560+225*sm(q/2.5))],8,'d9dee2')
    for i,(x,y) in enumerate(((120,1010),(180,1010),(380,1010),(650,1010),(900,1010),(100,1236),(330,1236),(400,1236),(640,1236),(900,1236),(960,1236))): miner(c,x+14*math.sin(t+i),y,1.0,t)
    lab(c,540,610,'SALT MINE',150,CR,sm((q-.9)/.3)); lab(c,540,735,'55 PEOPLE INSIDE',92,YE,sm((q-2.4)/.3))
def f4(c,t,u):
    q=t-at(4); d=sm((q-1.6)/3.6); w=14+60*sm((q-1.2)/2.5)
    if d<.98:
        yy=300+58*d; c.new_path(); c.move_to(-M,360)
        for x in range(-M,W+M+1,15): c.line_to(x,yy+(34+26*d)*math.exp(-((x-571)/(60+40*d))**2)*sm((q-1)/1)+3*math.sin(x*.03+t*5))
        c.line_to(W+M,362); c.close_path(); fill(c,'4fa39a')
    k=sm((q-1.0)/.5)
    poly(c,[(571-w*1.9,350),(571+w*1.9,350),(571+w,520),(571+w,830),(571-w,830),(571-w,520)]); fill(c,'4a2530',k)
    poly(c,[(571-w*1.6,352),(571+w*1.6,352),(571+w*.8,520),(571+w*.8,1010+226*k),(571-w*.8,1010+226*k),(571-w*.8,520)]); fill(c,'4fa39a',k)
    for i in range(18):
        f=(i*.61+t*1.7)%1; x=571+(((i*37)%100)/50-1)*w*.6; line(c,[(x,360+f*640),(x,420+f*640)],6,'d9f5ee',.8*k)
    lv=sm((q-1.8)/3.4); 
    if lv>0: curve(c,1236-170*lv,7,.02,t*5,'4fa39a',.95,bot=1238); curve(c,1262-170*lv,6,.017,t*4,'2a7577',.9,bot=1238)
    for i in range(12): ell(c,571+w*1.8*math.sin(i*2.3+t*3),1225-170*lv+14*math.sin(i+t*8),26,20,'ffffff',.8*k)
    for i,(x,y) in enumerate(((120,1010),(230,1010),(340,1010),(800,1010),(930,1010))): miner(c,(x+(-1 if x<571 else 1)*110*max(0,q-1.4)),y,1.0,t,q>1.4)
    if q<4.6: boat(c,250+60*d,312+50*d,.8,.15*d,t,q>1)
    lab(c,540,640,'PLUG PULLED',140,YE,sm((q-3.6)/.3))
def f5(c,t,u):
    q=t-at(5); r=np.random.RandomState(9); P=whirl(c,540,700,610+60*u,120,t,2.6,.86)
    for i in range(11):
        t0=.2+i*.2; f=.05+.9*sm((q-t0)/2.3); b=i*2.4+t*1.9+3*f; x,y=P(min(.93,f),b)
        if f<.93: barge(c,x,y,1.05*(1.05-f),b+1.57,['8a4a3a','c4452d','5a6470'][i%3])
    for i in range(26):
        b=i*.2417; k=sm((q-2.2-(i%7)*.16)/1.1); R=(730-430*k); x,y=540+R*math.cos(b+k),700+R*.95*math.sin(b+k); s=1.25*(1-.75*k)
        if y<1270: tree(c,x,y,s,k*3)
    n=min(11,max(0,int((q-.6)/.13))); lab(c,540,240,'%d BARGES'%n,150,CR,sm((q-.5)/.2)); lab(c,540,1185,'65 ACRES OF LAND',104,YE,sm((q-2.5)/.3))
def f6(c,t,u):
    q=t-at(6); 
    # deep empty lake bed on the left, canal on the right
    c.new_path(); c.move_to(-M,470); c.line_to(-M,1230); c.line_to(560,1230); c.curve_to(640,1000,640,700,650,560); c.line_to(660,470); c.close_path(); fill(c,'4a2530')
    rect(c,-M,420,60+M,810,'8f4a3f'); 
    k=sm((q-.3)/.7); rect(c,650,480,W,120,'2a7577'); curve(c,484,6,.02,-t*8,'5fb3a6',1,x0=650,bot=530)
    A=[];B=[]
    for i in range(31):
        f=i/30*k; x=660-190*f**.7; y=486+720*f**1.7; A.append((x-6*math.sin(i-t*14),y)); B.append((x+70+26*f,y+(60 if i<3 else 70*(1-f)+40)))
    poly(c,A+B[::-1]); fill(c,'5fb3a6')
    for j in range(34): f=((j*.61+t*1.3)%1)*k; o=((j*37)%100)/100*70; x=660-190*f**.7+o; y=490+720*f**1.7+o*.3; line(c,[(x,y),(x-6,y+60*f+10)],6,'ffffff',.75)
    lv=sm((q-1)/3); curve(c,1236-130*lv,10,.02,t*4,'4fa39a',1,x0=60,x1=575,bot=1236)
    for i in range(16): ell(c,510+90*math.sin(i*2.1),1215-130*lv+16*math.sin(i*1.7+t*8),34,26,'ffffff',.8*k)
    for i in range(3): x=1030-((t*170+i*120)%360); arrow(c,x+50,548,x-20,548,YE,11,.9)
    for x in(720,860,1000): tree(c,x,482,1.2)
    boat(c,930-20*u,482+4*math.sin(t*5),1.05,-.05,t,1)
    lab(c,800,300,'BACKWARDS',98,YE,sm((q-.9)/.3)); lab(c,300,700,'164 FT',130,CR,sm((q-2.0)/.3)); lab(c,300,800,'WATERFALL',76,CR,sm((q-2.0)/.3))
def f7(c,t,u):
    q=t-at(7); rect(c,440,540,200,H,'3a1c26'); 
    for d in(462,618): line(c,[(d,300),(d,H)],8,'8a94a0')
    for d in(-1,1): line(c,[(540+d*150,560),(540+d*50,270)],18,CO)
    ell(c,540,270,52,52,'5a6470'); ell(c,540,270,20,20,CR); [line(c,[(540,270),(540+48*math.cos(t*6+j*1.57),270+48*math.sin(t*6+j*1.57))],6,CR) for j in range(4)]
    y=1150-600*sm(q/1.5); line(c,[(540,300),(540,y-150)],7,'d9dee2'); rect(c,470,y-150,140,160,YE); rect(c,482,y-138,116,136,'5a4020'); [miner(c,506+i*34,y,.8,t) for i in range(3)]
    for i in range(9):
        k=sm((q-1.0-.1*i)/.4); x=[70,150,230,310,390,700,790,880,980][i]
        if k>0: miner(c,x,520-(26*abs(math.sin(t*7+i))),1.15*k,t)
    boat(c,-400,0,1,0,t); lab(c,540,820,'%d / 55 OUT'%int(55*sm((q-.2)/1.0)),150,CR,sm((q-.3)/.2)); lab(c,540,1025,'ALIVE',170,YE,sm((q-1.15)/.25))
def f8(c,t,u):
    q=t-at(8); n=0
    for i in range(9):
        t0=1.75+i*.24; k=q-t0; x=[180,560,900,330,740,110,980,470,650][i]; y=[600,560,620,760,790,880,900,970,1090][i]
        if k>0:
            n+=1; h_=300*max(0,k)*(1.1-k*1.25) if k<.88 else 10*math.sin(t*3+i); s=1.25+.0008*(y-560)
            ell(c,x,y+14,120*s*.9,20,'d9f5ee',.7); barge(c,x,y-max(-14,h_),s,.4*math.exp(-k*1.5)*math.sin(k*9),['8a4a3a','c4452d','5a6470'][i%3])
            if k<.5: [ell(c,x+d*(50+200*k),y-160*k+300*k*k,14,14,'ffffff',1-k*2) for d in(-1,-.4,.4,1)]
        elif k>-.7: [ell(c,x+22*math.sin(j*2+t*7),y+8*math.sin(j+t*9),13,9,'d9f5ee',.8) for j in range(6)]
    if q<1.9: boat(c,540,660+6*math.sin(t*2),1.7,.03*math.sin(t*2),t,0)
    lab(c,540,250,'%d OF 11 ARE BACK'%n,118,YE,1 if n else 0)
def f9(c,t,u):
    q=t-at(9); k=sm((q-1.5)/1.4); px=3.9
    for x0,x1,dep,name in((70,470,10*px,'BEFORE'),(610,1010,10*px+190*px*k,'NOW')):
        c.new_path(); c.move_to(x0,360); c.curve_to(x0+30,360+dep*1.0,x0+90,360+dep,(x0+x1)/2,360+dep); c.curve_to(x1-90,360+dep,x1-30,360+dep,x1,360); c.close_path(); c.set_source(lg(c,0,360,0,1140,[(0,'5fb3a6',1),(1,'0a2830',1)])); c.fill()
        curve(c,360,4,.03,t*2,'8fd8cc',1,x0=x0+2,x1=x1-2,bot=372)
        lab(c,(x0+x1)/2,120,name,84,CR)
    boat(c,270,356+3*math.sin(t*2),1.0,0,t); boat(c,810,356+4*math.sin(t*2+1),1.0,.03*math.sin(t*2),t,1 if .9<q<3.2 else 0)
    lab(c,270,520,'10 FT',120,YE,sm((q-.3)/.3)); lab(c,810,760,'200 FT',150,YE,sm((q-2.4)/.3))
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1.06,1.0,540,800),(1,1.04,540,600),(1,1.05,540,650),(1,1.03,540,850),(1,1.04,560,700),(1,1.05,540,700),(1,1.03,540,760),(1,1.03,540,600),(1,1.03,540,760),(1,1.03,540,500)]
FOG=[0]*10
MUTE=set(); FADE_IN={3,6,7,8,9}; FADE_OUT={2,5,6,7,8}
def extra_zoom(s,t): return 0
