from lib import *
from times import F1,F2,F3
YEL='ffc81f'; PK='ff3d9a'; TEAL='29e0d0'; SK='e2b697'; HAIR='2b1a1c'
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def ell(c,x,y,a,b,col,al=1): c.save(); c.translate(x,y); c.scale(a,b); c.arc(0,0,1,0,7); c.restore(); fill(c,col,al)
def grad(c,x,y,w,h,st): c.set_source(lg(c,0,y,0,y+h,st)); c.rectangle(x,y,w,h); c.fill()
def text(c,x,y,s,size,col,a=1):
    c.select_font_face('Anton'); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.set_source_rgba(*hx(col,a)); c.show_text(s)
def curve(c,p,w,col,a=1):
    c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_line_cap(1); c.set_line_width(w); c.set_source_rgba(*hx(col,a)); c.stroke()
# --- the narrator's face, centre x,y, half height about 150*s
def face(c,x,y,s,eyes='open',mouth='flat',look=(0,0),sk=SK,brow=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    for k in(-1,1): ell(c,k*112,8,22,34,'c99a7c')
    c.move_to(-112,-50); c.curve_to(-116,90,-70,152,0,156); c.curve_to(70,152,116,90,112,-50); c.curve_to(100,-160,-100,-160,-112,-50); c.close_path(); fill(c,sk)
    c.move_to(-112,40); c.curve_to(-90,150,-40,158,0,158); c.curve_to(40,158,90,150,112,40); c.curve_to(80,90,50,72,0,70); c.curve_to(-50,72,-80,90,-112,40); fill(c,'6b4a45',.30)
    c.move_to(-122,-20); c.curve_to(-150,-190,-40,-205,20,-190); c.curve_to(120,-195,140,-90,120,-20); c.curve_to(112,-70,90,-96,40,-98); c.curve_to(0,-84,-60,-90,-96,-70); c.curve_to(-108,-60,-112,-40,-122,-20); fill(c,HAIR)
    for k in(-1,1):
        ex=k*48
        if eyes=='shut': curve(c,[(ex-24,0),(ex-10,15),(ex+10,15),(ex+24,0)],7,'2a1516'); b=0
        else:
            q=1.0 if eyes=='open' else 1.4; ell(c,ex,0,24,19*q,'fbf8f0'); ell(c,ex+look[0]*8,look[1]*6,(12 if eyes=='open' else 9),(12 if eyes=='open' else 9),'1a1012'); b=1 if eyes=='open' else 2.4
        line(c,[(ex-28,-36-b*8-(17*brow if k>0 else 0)),(ex+28,-36-b*8-(17*brow if k<0 else 0))],10,HAIR)
    curve(c,[(2,12),(14,40),(14,48),(-8,48)],6,'b07f66')
    if mouth=='flat': curve(c,[(-30,96),(-10,92),(10,92),(30,97)],8,'7a3b38')
    elif mouth=='small': curve(c,[(-22,94),(-8,100),(8,100),(22,94)],7,'7a3b38')
    elif mouth=='half': curve(c,[(-34,90),(-10,108),(16,106),(36,82)],8,'7a3b38')
    elif mouth=='oh': ell(c,0,98,17,20,'3a1014')
    elif mouth=='scream': ell(c,0,102,38,50,'2a080c'); rect(c,-24,57,48,12,'f4efe6'); ell(c,0,136,22,12,'a5434a')
    c.restore()
def scarf(c,x,y,s,tail=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    if tail:
        poly(c,[(30,10),(100,0),(140,190),(66,205)]); fill(c,'e0a50f')
        for i in range(5): line(c,[(70+i*16,202-i*3),(73+i*16,232-i*3)],7,'e0a50f')
        line(c,[(47,80),(116,68)],9,'fff0b0',.6); line(c,[(56,122),(125,110)],9,'fff0b0',.6)
    c.move_to(-128,-30); c.curve_to(-60,24,60,24,128,-30); c.curve_to(152,0,150,40,122,58); c.curve_to(50,98,-50,98,-122,58); c.curve_to(-150,40,-152,0,-128,-30); fill(c,YEL)
    for i in range(3): curve(c,[(-128+i*6,-8+i*19),(-60,42+i*17),(60,42+i*17),(128-i*6,-8+i*19)],6,'c98a08',.6)
    c.restore()
# --- the bed as the camera sees it; local canvas 1000 wide, drawn past the edges
def bed(c,state,t=0):
    grad(c,-700,-900,2400,1500,[(0,'39566a',1),(1,'5f8794',1)]); rect(c,-700,598,2400,190,'5f8794')
    for i in range(-14,34): rect(c,i*50,-900,3,1680,'ffffff',.05)
    rect(c,-700,770,2400,30,'dfe3dc'); grad(c,-700,800,2400,1200,[(0,'6a4a3a',1),(1,'2c1c18',1)])
    # crooked picture and lamp make the room easy to recognise
    c.save(); c.translate(180,40); c.rotate(-.08); rect(c,-85,-105,170,210,'2a2b3a'); rect(c,-66,-86,132,172,'c9d6cf'); poly(c,[(-66,86),(-10,-20),(30,40),(66,0),(66,86)]); fill(c,'5d8a7a'); c.restore()
    rr(c,120,190,760,520,50); fill(c,'4a2d2a'); rr(c,160,230,680,440,34); fill(c,'63403a')
    rect(c,905,470,260,400,'3a2422'); rect(c,985,300,16,170,'20151a'); poly(c,[(930,310),(960,190),(1030,190),(1060,310)]); fill(c,'d9c9b2')
    rr(c,205,330,590,270,90); fill(c,'e9eef0'); rr(c,205,480,590,120,60); fill(c,'b9c8cf',.7)
    up=-120 if state=='scream' else 0
    if state=='empty':
        ell(c,500,455,120,74,'aebfc8'); ell(c,500,465,92,52,'93a8b4')
    if state!='empty':
        if state=='scream':
            c.move_to(270,820); c.curve_to(280,520,380,470,500,465); c.curve_to(620,470,720,520,730,820); c.close_path(); fill(c,'7a8fb5')
        else: c.move_to(290,820); c.curve_to(290,640,380,600,500,600); c.curve_to(620,600,710,640,710,820); c.close_path(); fill(c,'7a8fb5')
        face(c,500,450+up,1.0,dict(asleep='shut',awake='wide',scream='wide')[state],dict(asleep='small',awake='oh',scream='scream')[state],brow=1 if state!='asleep' else 0)
        scarf(c,500,598+up,1.0)
    # blanket
    top=770 if state!='empty' else 860
    c.move_to(-60,1900); c.line_to(60,top+10)
    if state=='empty': c.curve_to(200,top-90,330,top+120,470,top+60); c.curve_to(640,top-60,720,top+130,940,top-40)
    else: c.curve_to(300,top-60,700,top-60,940,top+10)
    c.line_to(1060,1900); c.close_path(); c.set_source(lg(c,0,top,0,1500,[(0,'8a3f52',1),(1,'4d2233',1)])); c.fill()
    for i in range(5): curve(c,[(160+i*170,top+70),(150+i*175,top+260),(170+i*165,top+420),(130+i*185,1700)],9,'5f2a3c',.7)
    if state=='empty':
        poly(c,[(150,590),(850,590),(960,1000),(40,1000)]); fill(c,'d3dde1'); [curve(c,[(230+i*150,620),(250+i*140,700),(200+i*160,780),(180+i*170,900)],6,'b2c1c8',.7) for i in range(5)]; c.move_to(60,870); c.curve_to(200,770,330,980,470,920); c.curve_to(640,800,720,990,940,820); c.line_to(1000,1100); c.line_to(0,1100); c.close_path(); fill(c,'8a3f52')
        curve(c,[(390,640),(470,560),(540,760),(640,690)],58,YEL); curve(c,[(390,640),(470,560),(540,760),(640,690)],6,'c98a08',.7)
        for i in range(4): line(c,[(640+i*2,668+i*16),(690,660+i*18)],7,'e0a50f')
    if state in('scream','awake'):
        for k in(-1,1):
            hx_,hy=(500+k*128,690+up) if state=='scream' else (500+k*170,775)
            if state=='scream': line(c,[(500+k*235,830),(500+k*220,720),(hx_+k*20,hy+10)],62,'6b80a6')
            for i in range(4): line(c,[(hx_+k*(i*13-20),hy-26+i*4),(hx_+k*(i*13-20),hy+20)],19,'e2b697')
def card(c,x,y,w,h,state,t=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); rect(c,-w/2+14,-h/2+18,w,h,'000000',.45); rect(c,-w/2,-h/2,w,h,'f4f1e8')
    m=w*.05; c.rectangle(-w/2+m,-h/2+m,w-2*m,h-2*m); c.clip(); k=(w-2*m)/1000; c.translate(-w/2+m,-h/2+m+k*70); c.scale(k,k); bed(c,state,t)
    c.set_source(C.SolidPattern(*hx('0a1626',.12))); c.paint(); c.restore()
SEQ=['asleep','awake','scream','empty']
def strip(c,x,y,w,rot=0):
    h=w*.92; c.save(); c.translate(x,y); c.rotate(rot); rect(c,-w/2,-h*2-10,w,h*4+20,'f4f1e8')
    for i,s in enumerate(SEQ): card(c,0,(i-1.5)*h,w,h*1.02,s)
    c.restore()
# --- arcade
def cabinet(c,x,y,s,col,seed):
    c.save(); c.translate(x,y); c.scale(s,s); glow(c,0,-430,420,col,.35)
    poly(c,[(-120,0),(-120,-300),(-150,-340),(-120,-620),(120,-620),(150,-340),(120,-300),(120,0)]); fill(c,'140c26')
    rect(c,-112,-610,224,60,col,.9); poly(c,[(-98,-350),(-92,-530),(92,-530),(98,-350)]); fill(c,'0b1030'); r=np.random.RandomState(seed)
    for _ in range(16): rect(c,r.uniform(-84,66),r.uniform(-520,-372),18,12,[col,'ffffff',TEAL][r.randint(3)],.8)
    poly(c,[(-140,-330),(140,-330),(122,-292),(-122,-292)]); fill(c,'33204f'); line(c,[(-50,-318),(-54,-356)],8,'d8d0f0'); c.arc(-54,-360,13,0,7); fill(c,PK)
    for i in range(3): c.arc(20+i*32,-312,9,0,7); fill(c,[YEL,TEAL,PK][i])
    c.restore()
def arcade(c,hor):
    grad(c,-M,-M,W+2*M,hor+M,[(0,'0c0618',1),(1,'2b1247',1)]); grad(c,-M,hor,W+2*M,H-hor+M,[(0,'35164f',1),(1,'0a0514',1)])
    r=np.random.RandomState(3)
    for i in range(70):
        f=r.uniform()**1.4; y=hor+15+f*(H-hor); x=r.uniform(-M,W+M); k=8+26*f; a=r.uniform(0,3); col=[PK,TEAL,YEL][i%3]
        line(c,[(x-k*math.cos(a),y-k*.4*math.sin(a)),(x+k*math.cos(a),y+k*.4*math.sin(a))],3+6*f,col,.35)
def booth(c,x,y,s,on=1,fl=0):
    """y = floor; curtain on the left, slot panel on the right"""
    c.save(); c.translate(x,y); c.scale(s,s)
    if on: glow(c,0,-860,620,PK,.4*on)
    rr(c,-360,-960,720,960,26); fill(c,'471a5c'); rr(c,-360,-960,720,960,26); c.set_line_width(8); c.set_source_rgba(*hx('a04fc0')); c.stroke()
    rr(c,-330,-940,660,130,20); fill(c,'fff0d0' if on else '3b2f45'); text(c,0,-840,'4 PHOTOS',104,'d01a6a' if on else '1c1424')
    rect(c,-300,-780,380,780,'0b0512')
    if fl>0:
        grad(c,-300,-780,380,780,[(0,'ffffff',fl),(1,'cfeaff',fl)])
    ell(c,-110,-130,92,20,'2a1b38'); rect(c,-120,-130,20,130,'2a1b38')
    # curtain, stops short of the floor so the empty stool shows
    n=9
    for i in range(n):
        x0=-300+i*380/n; c.set_source(lg(c,x0,0,x0+380/n,0,[(0,'7c1530',1),(.5,'d42a4c' if on else '7a2038',1),(1,'6a1028',1)])); c.rectangle(x0,-780,380/n+1,560+10*(i%2)); c.fill()
    if fl>0:
        c.rectangle(-300,-780,380,565); fill(c,'ffd9e4',.45*fl); glow(c,-110,-200,760,'e8f6ff',.95*fl)
    rect(c,-310,-792,400,16,'d8c9e8')
    for i in range(3): rect(c,130,-740+i*150,180,132,'f4f1e8'); rect(c,142,-728+i*150,156,108,['4fa8a0','c77a4a','6a6ac0'][i]); ell(c,220,-662+i*150,26,34,SK); ell(c,220,-690+i*150,30,18,HAIR)
    rr(c,140,-270,160,90,12); fill(c,'120818'); rect(c,165,-245,110,14,'000000'); c.arc(290,-140,12,0,7); fill(c,TEAL if on else '20303a')
    c.restore()
def fp(t,t0,d=.55): return 0 if t<t0 else math.exp(-(t-t0)*5) if t<t0+1.2 else 0
def b0(c): arcade(c,1330); cabinet(c,-10,1360,1.15,TEAL,1); cabinet(c,1090,1360,1.15,YEL,2)
def f0(c,t,u):
    fl=max(fp(t,at(0)+.30),fp(t,at(0)+2.35)); booth(c,540,1400,1.12,1 if (t*3)%5>.2 else .5,fl)
    if fl: glow(c,420,1330,900,'dff2ff',.5*fl)
def b1(c):
    arcade(c,1150); [cabinet(c,x,1160,.7,k,i) for i,(x,k) in enumerate(((40,TEAL),(250,PK),(1050,YEL)))]
def f1(c,t,u):
    T0=at(1)+2.55; fl=fp(t,T0); booth(c,690,1190,.8,1,fl)
    if fl: glow(c,600,900,1000,'dff2ff',.6*fl)
    j=sm((t-T0)/.15); man(c,270-24*j,1560,1.75,col='0b0614',head=10*j)
    x=470; line(c,[(x+20,1000),(x-20,1640)],16,'0b0614')  # broom
def b2(c):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,'5a2275',1),(1,'250d38',1)]); glow(c,200,100,1000,PK,.45)
    rr(c,190,170,700,240,40); fill(c,'1a0c26'); rr(c,190,170,700,240,40); c.set_line_width(9); c.set_source_rgba(*hx('b46fd6')); c.stroke()
    text(c,540,120,'YOUR PHOTOS',84,'ffe6f2'); rect(c,270,310,540,34,'000000')
def f2(c,t,u):
    k=sm((t-at(2)+.15)/1.1); w=290; h=w*.92*4; c.save(); c.rectangle(-M,328,W+2*M,H); c.clip(); strip(c,540,328-h/2+(h-110)*k,w,.0); c.restore()
    rect(c,270,310,540,18,'0a0410')
def b3(c): grad(c,-M,-M,W+2*M,H+2*M,[(0,'1c0b2c',1),(1,'07030e',1)]); glow(c,100,200,900,PK,.28); glow(c,1000,1100,900,TEAL,.22)
def f3(c,t,u):
    for i in range(4):
        k=sm((t-at(3+i)+.14)/.2)
        if k>0: card(c,540+(1-k)*900,680,880,960,SEQ[i],t,[-.03,.025,-.02,.03][i])
    n=max(i for i in range(4) if t>=at(3+i)-.14 or i==0); c.arc(160,250,70,0,7); fill(c,'d01a6a'); text(c,160,288,str(n+1),100,'ffffff')
def b4(c):
    arcade(c,1500); cabinet(c,60,1300,1.2,TEAL,4); cabinet(c,1040,1300,1.2,PK,5)
def f4(c,t,u):
    c.move_to(150,H+M); c.curve_to(150,1230,300,1120,540,1110); c.curve_to(780,1120,930,1230,930,H+M); c.close_path(); fill(c,'2f5d78'); rect(c,470,1000,140,150,'c99a7c')
    r=at(8)-.3; laugh=t>r; look=(.9,.9)
    face(c,540,780,2.05,'open' if laugh else 'wide','half' if laugh else 'oh',look,brow=0 if laugh else 1)
    glow(c,250,760,420,TEAL,.16); glow(c,840,760,420,PK,.18)
    j=5*math.sin(t*31)*(0 if laugh else 1); c.save(); c.translate(j,j*.5); strip(c,860,1080,190,.10)
    for i in range(4): line(c,[(985,1210+i*44),(905,1200+i*44)],40,SK)
    line(c,[(760,1270),(840,1240)],44,SK); c.restore()
PL=at(9)+.62
def b5(c):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,'3a1a55',1),(1,'180a26',1)]); rect(c,-M,1330,W+2*M,34,'0e0618'); grad(c,-M,1364,W+2*M,700,[(0,'2a1240',1),(1,'08040f',1)])
    rr(c,640,560,260,360,30); fill(c,'e6dcea'); rr(c,640,560,260,360,30); c.set_line_width(6); c.set_source_rgba(*hx('8f7f9c')); c.stroke()
    for y in(660,): c.arc(770,740,88,0,7); fill(c,'cbbdd2'); [ (c.arc(740+k*60,740,13,0,7),fill(c,'1a1020')) for k in(0,1)]
def f5(c,t,u):
    k=sm((t-PL)/.18); x=690-250*k; y=740+60*k; lit_=1-k
    if lit_>0: glow(c,-40,300,900,PK,.6*lit_)
    curve(c,[(x-90,y),(x-300,y+30),(120,1500),(-100,1250)],24,'0a0510')
    if k>.02:
        for i in(-30,30): line(c,[(x+70,y+i*.8),(x+130,y+i*.8)],13,'e8d9a0')
        for i in range(7):
            a=i*.9; d=t-PL
            if d<.35: line(c,[(690+math.cos(a)*(40+d*300),740+math.sin(a)*(40+d*300)),(690+math.cos(a)*(70+d*420),740+math.sin(a)*(70+d*420))],6,YEL,1-d/.35)
    rr(c,x-90,y-70,170,140,30); fill(c,'1c1226'); rr(c,x-90,y-70,170,140,30); c.set_line_width(5); c.set_source_rgba(*hx('7a5f92')); c.stroke()
    line(c,[(-120,y+420),(x-150,y+95)],130,'2f5d78'); line(c,[(x-170,y+110),(x-80,y+30)],96,SK)
    for i in range(4): line(c,[(x-60+i*32,y-78),(x-66+i*32,y+18)],36,SK); line(c,[(x-43+i*32,y-70),(x-49+i*32,y+10)],4,'b07f66')
    if k: c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,'05020a',.42*k)
def b6(c):
    grad(c,-M,-M,W+2*M,1330,[(0,'14323a',1),(1,'2c5a5a',1)])
    for i in range(12): rect(c,-M,i*110,W+2*M,4,'0c2228',.6)
    rect(c,250,60,580,1130,'0b1a1e'); rect(c,285,95,510,1095,'8a3a24')
    for x in(325,560): rect(c,x,150,195,360,'6e2b1a'); rect(c,x,570,195,480,'6e2b1a')
    c.arc(745,640,24,0,7); fill(c,'e8c060'); text(c,540,560,'7',90,'e8c060')
    rect(c,930,300,14,60,'0b1a1e'); rr(c,895,350,84,130,16); fill(c,'ffe3a0'); glow(c,937,415,640,'ffc060',.6)
    grad(c,-M,1190,W+2*M,900,[(0,'4a5a52',1),(1,'121c1c',1)]); poly(c,[(200,1210),(880,1210),(980,1330),(100,1330)]); fill(c,'3b2a20'); 
    glow(c,700,1230,500,'ffc060',.25)
def f6(c,t,u):
    c.save(); c.translate(540,1270)
    ell(c,10,8,235,28,'000000',.5); poly(c,[(-200,0),(-200,-230),(200,-230),(200,0)]); fill(c,'c08a4e'); poly(c,[(-200,-230),(-160,-300),(160,-300),(200,-230)]); fill(c,'dba766')
    rect(c,-28,-300,56,300,'e9cf9c',.75); line(c,[(-200,-230),(200,-230)],5,'8a5c2e'); c.restore()
def b7(c):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,'214a48',1),(1,'0b1c1e',1)]); wood(c,-M,-M,W+2*M,H+2*M,41,'3a4a40','18211f')
def f7(c,t,u):
    k=sm((t-at(11)+.1)/1.3); ell(c,560,760,480,480,'000000',.35)
    rect(c,160,330,760,850,'8f6233'); rect(c,200,370,680,770,'3a2615'); rect(c,200,370,680,770,'f3ead8',.88)
    r=np.random.RandomState(4)
    for _ in range(26): x,y=r.uniform(210,800),r.uniform(380,1100); poly(c,[(x,y),(x+70,y+r.uniform(-20,40)),(x+30,y+60)]); fill(c,'cfc0a6',.5)
    glow(c,540,760,520,YEL,.35)
    rr(c,290,520,500,460,60); fill(c,YEL)
    for i in range(3): rr(c,290,520+i*150,500,160,60); fill(c,['ffd445','ffc81f','f0b413'][i]); curve(c,[(320,672+i*150),(430,690+i*150),(650,690+i*150),(760,672+i*150)],7,'b97c06',.8)
    for i in range(24): line(c,[(330,540+i*18.4),(330,549+i*18.4)],14,'fff0b0',.6); line(c,[(750,540+i*18.4),(750,549+i*18.4)],14,'fff0b0',.6)
    for i in range(13): line(c,[(312+i*38,975),(310+i*38,1040)],12,'e0a50f')
    # flaps open
    a=k*300
    if k<1:
        for q in([(160,330),(540-a*1.27,330),(540-a*1.27,1180),(160,1180)],[(920,330),(540+a*1.27,330),(540+a*1.27,1180),(920,1180)]): poly(c,q); fill(c,'c08a4e'); poly(c,q); c.set_line_width(5); c.set_source_rgba(*hx('7a4f26')); c.stroke()
    poly(c,[(160,330),(20-0,300),(20,1210),(160,1180)]); fill(c,'b07c42',k); poly(c,[(920,330),(1060,300),(1060,1210),(920,1180)]); fill(c,'b07c42',k)
LK=at(12)+1.05
def b8(c):
    sky(c,1100,'07131c','2a4f5c',seed=9)
    rect(c,560,330,620,900,'16262e'); poly(c,[(500,345),(870,90),(1240,345)]); fill(c,'0c171d')
    rect(c,-M,1180,W+2*M,H,'101a1e'); grad(c,-M,1180,W+2*M,400,[(0,'33474a',1),(1,'0c1416',1)])
    line(c,[(120,1190),(120,230),(210,190)],18,'0a1216'); glow(c,225,215,620,'ffd890',.75); poly(c,[(225,215),(-60,1300),(560,1300)]); c.set_source(lg(c,0,215,0,1300,[(0,'ffd890',.3),(1,'ffd890',.03)])); c.fill()
def f8(c,t,u):
    on=t<LK+1.0; 
    lit(c,680,520,170,220,1 if on else .0); 
    if not on: rect(c,680,520,170,220,'0a1318')
    rect(c,950,640,170,560,'3a1a14' ); c.arc(975,930,11,0,7); fill(c,'e8c060')
    k=sm((t-LK+.22)/.22); x=330
    poly(c,[(x-165,800),(x+165,800),(x+135,1240),(x-135,1240)]); fill(c,'5d7680')
    for i in range(6): line(c,[(x-115+i*46,840),(x-98+i*39,1215)],9,'3c5058')
    curve(c,[(x-60,800),(x-10,760),(x+40,780),(x+90,800)],56,YEL); poly(c,[(x+62,790),(x+125,790),(x+140,960),(x+80,970)]); fill(c,'f0b413'); [line(c,[(x+88+i*14,968-i*2),(x+90+i*14,1000)],7,'e0a50f') for i in range(4)]
    c.save(); c.translate(x-170,795-k*15); c.rotate(-1.15*(1-k)); rr(c,0,-34,345,40,16); fill(c,'7f9aa4'); rr(c,130,-58,80,28,12); fill(c,'4a626c'); c.restore()
def b9(c):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,'0c2030',1),(.6,'173646',1),(1,'060f18',1)])
    ell(c,480,900,520,400,'7f9dab'); ell(c,480,960,460,310,'64828f')
def f9(c,t,u):
    w=sm((t-at(14)+.05)/.7); op=t>at(13)+1.35 and not(at(14)-.45<t<at(14)-.33)
    # clock on the night stand
    rr(c,690,190,330,190,26); fill(c,'0a0f14'); rr(c,690,190,330,190,26); c.set_line_width(5); c.set_source_rgba(*hx('2f4a56')); c.stroke()
    glow(c,855,285,330,'39ffb0',.35); text(c,855,345,'3:00',136,'5dffc0')
    c.move_to(-M,1500); c.curve_to(60,1190,300,1120,480,1120); c.curve_to(700,1120,900,1190,1000,1500); c.close_path(); fill(c,'4d6288')
    face(c,480,800,1.85,'wide' if op else 'shut','flat' if t<at(14) else 'oh',(0,.95*w),sk='b3978c',brow=1 if op else 0)
    scarf(c,480,1075,1.85,1)
    # covers slip down on "my neck was warm"
    y=985+260*w; c.move_to(-M,H+M); c.line_to(-M,y+80); c.curve_to(200,y-30,700,y-30,W+M,y+90); c.line_to(W+M,H+M); c.close_path(); c.set_source(lg(c,0,y,0,y+600,[(0,'6b3346',1),(1,'240f1c',1)])); c.fill()
    curve(c,[(-M,y+92),(200,y-14),(700,y-14),(W+M,y+102)],16,'93506a')
    for k in(-1,1): pass
    if w: glow(c,480,1110,420,YEL,.22*w)
    c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,'04101c',.22)
def b10(c): rect(c,-M,-M,W+2*M,H+2*M,'03060a')
def f10(c,t,u):
    st='asleep' if t<at(15)-9 else 'awake' if t<F2 else 'scream' if t<F3 else 'empty'
    t0=F1 if t<F2 else F2 if t<F3 else F3; d=t-t0
    c.save(); c.translate(-20,330); c.scale(1.12,1.12); bed(c,st,t); c.restore()
    # darkness lifts for each flash, then falls back; the last picture stays
    dk=.86 if d<0 else sm((d-.45)/.4)*.93 if st!='empty' else 0
    if d<0 or st!='empty': c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,'020710',dk)
    if d>=0:
        if d<.5 or st=='empty':  # white photo border, same as the strip
            for q in((-M,-M,W+2*M,M+54),(-M,1690,W+2*M,H),(-M,-M,M+44,H+2*M),(1036,-M,M+90,H+2*M)): rect(c,*q,'f4f1e8')
        c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,'ffffff',math.exp(-d*9))
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10]; FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,f10]
Z=[(1.0,1.12,480,800),(1,1.1,640,850),(1,1.06,540,700),(1,1.05,540,680),(1,1.08,560,820),(1,1.06,700,740),(1,1.16,540,1050),(1,1.09,540,760),(1,1.07,420,900),(1,1.08,480,860),(1,1,540,900)]
FOG=[.25,.25,.05,.03,.1,.05,.12,.03,.3,.05,0]
MUTE=set(); FADE_IN={4,6,9}; FADE_OUT={3,5,8,9}
def extra_zoom(s,t): return .08*fp(t,at(1)+2.55) if s==1 else 0
