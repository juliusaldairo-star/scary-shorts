from lib import *
OR='ff9a3c'; RED='e23b2e'; GRN='7dffb0'; SK='d9a982'; PINE='0a1a17'; CREAM='f4ead2'
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def box(c,x,y,w,h,r,col,a=1): rr(c,x,y,w,h,r); fill(c,col,a)
def edge(c,x,y,w,h,r,lw,col,a=1): rr(c,x,y,w,h,r); c.set_line_width(lw); c.set_source_rgba(*hx(col,a)); c.stroke()
def ell(c,x,y,a,b,col,al=1): c.save(); c.translate(x,y); c.scale(a,b); c.new_sub_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,al)
def grad(c,x,y,w,h,st): c.set_source(lg(c,0,y,0,y+h,st)); c.rectangle(x,y,w,h); c.fill()
def text(c,x,y,s,size,col,a=1,font='Anton'):
    c.select_font_face(font); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.set_source_rgba(*hx(col,a)); c.show_text(s)
def curve(c,p,w,col,a=1):
    c.set_line_cap(1); c.set_line_width(w); c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_source_rgba(*hx(col,a)); c.stroke()
def dark(c,a,col='02060a'): c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,col,a)
def coin(c,x,y,r,sq=1):
    c.save(); c.translate(x,y); c.scale(1,sq); ell(c,0,r*.12,r,r,'8a5f14'); ell(c,0,0,r,r,'f2c24a'); ell(c,0,0,r*.78,r*.78,'d9a02c'); ell(c,0,0,r*.7,r*.7,'f2c24a'); text(c,0,r*.38,'1',r*1.05,'9a6a14'); c.restore()
# road seen head on, running away to (vx,hor); lamps on both sides, n=0 nearest
def road(c,vx,hor,near,col='18211f',mark='c9a86a'):
    poly(c,[(vx-14,hor),(vx+14,hor),(vx+near,H+M),(vx-near,H+M)]); fill(c,col)
    for i in range(9):
        d0,d1=1+i*1.1,1.5+i*1.1; q=lambda d:hor+(H+M-hor)/d; w=lambda d:near*.022/d
        poly(c,[(vx-w(d0),q(d0)),(vx+w(d0),q(d0)),(vx+w(d1),q(d1)),(vx-w(d1),q(d1))]); fill(c,mark,.55)
def lamp(c,vx,hor,near,d,on,side,h=.62):
    """d = distance; on 0..1"""
    b=hor+(H+M-hor)/d; x=vx+side*near*1.12/d; t=b-(H+M-hor)*h*1.25/d; s=1/d
    line(c,[(x,b),(x,t),(x-side*190*s,t-34*s)],max(2,24*s),'0c1413')
    hx_,hy=x-side*200*s,t-26*s
    if on>0: glow(c,hx_,hy,520*s+30,OR,.75*on); ell(c,hx_,b,420*s,70*s,OR,.20*on)
    ell(c,hx_,hy,46*s+2,18*s+1.5,'fff0cf' if on>.5 else '2a302c')
def out_(t,t0,k,gap=.24,hold=.5):   # lamp k goes dark when the unseen thing passes, then returns (hold=None: stays dark)
    a=t0+k*gap
    if t<a: return 1
    if hold is None: return max(0,1-(t-a)/.05)
    return 1 if t>a+hold+.1 else (max(0,1-(t-a)/.05) if t<a+hold else (t-a-hold)/.1)
def mount(c,y,col,seed,h):
    r=np.random.RandomState(seed); p=[(-M,y+300)]; x=-M; 
    while x<W+M+150: p.append((x,y-r.uniform(.25,1)*h)); x+=r.uniform(90,210)
    poly(c,p+[(W+M,y+300)]); fill(c,col)
def night(c,hor,seed=5):
    grad(c,-M,-M,W+2*M,hor+M,[(0,'03100f',1),(.55,'0b2a28',1),(1,'2b5a4c',1)])
    r=np.random.RandomState(seed)
    for _ in range(90): c.new_sub_path(); c.arc(r.uniform(-M,W+M),r.uniform(-M,hor*.6),r.uniform(.8,2.4),0,7); fill(c,'e6f2e6',r.uniform(.2,.8))
def truck_front(c,x,y,s,beam=1):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,4,300,34,'000000',.5)
    for k in(-1,1): rect(c,k*190-50,-90,100,92,'080b0b')
    poly(c,[(-215,-330),(-165,-560),(165,-560),(215,-330)]); fill(c,'5c2f26'); poly(c,[(-178,-342),(-140,-530),(140,-530),(178,-342)]); fill(c,'132625'); poly(c,[(-178,-342),(-158,-440),(-40,-342)]); fill(c,'3f625a',.5)
    box(c,-255,-335,510,265,44,'7c3e30'); box(c,-255,-335,510,70,40,'94503e'); box(c,-120,-250,240,110,14,'150f0e')
    for i in range(5): rect(c,-108,-240+i*21,216,7,'8b8f88')
    box(c,-275,-110,550,48,18,'9da39b'); box(c,-62,-112,124,48,6,CREAM); text(c,0,-76,'OLD 310',34,'3a2a20')
    for k in(-1,1):
        line(c,[(k*215,-420),(k*262,-430)],14,'3a1e18'); box(c,k*285-26,-480,52,90,12,'2b1712')
        ell(c,k*188,-205,48,48,'c9c4b0'); ell(c,k*188,-205,39,39,'fff6d8' if beam else '6b6a5c')
        if beam: glow(c,k*188,-205,300,'ffe9a8',.8*beam)
    c.restore()
def truck_rear(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,4,280,30,'000000',.5)
    for k in(-1,1): rect(c,k*180-45,-80,90,82,'060909')
    poly(c,[(-195,-330),(-155,-540),(155,-540),(195,-330)]); fill(c,'4a251e'); poly(c,[(-150,-360),(-128,-510),(128,-510),(150,-360)]); fill(c,'11201f')
    box(c,-240,-340,480,270,20,'6a342a'); rect(c,-205,-305,410,130,'57291f'); box(c,-255,-100,510,40,14,'8a8f88')
    for k in(-1,1): box(c,k*205-24,-260,48,110,10,'ff3a2a'); glow(c,k*205,-205,260,'ff2a1a',.7)
    c.restore()
def booth(c,x,y,s,face=True,dim=1):
    """small toll hut, y = ground"""
    c.save(); c.translate(x,y); c.scale(s,s); glow(c,0,-330,620,'ffe0a0',.35*dim)
    rect(c,-160,-520,320,520,'2c5a50'); rect(c,-160,-520,26,520,'1f433c'); poly(c,[(-205,-520),(-175,-590),(175,-590),(205,-520)]); fill(c,RED); rect(c,-205,-524,410,20,CREAM)
    grad(c,-120,-460,240,220,[(0,'fff0c4',dim),(1,'ffc566',dim)])
    if face:
        ell(c,0,-322,44,54,SK); box(c,-50,-392,100,44,16,'24466b'); rect(c,-58,-354,116,12,'1a3350'); poly(c,[(-80,-240),(-62,-276),(62,-276),(80,-240)]); fill(c,'24466b')
        for k in(-1,1): ell(c,k*17,-322,5,7,'1a1210')
    rect(c,-8,-460,0,220,INK); rect(c,-140,-244,280,22,CREAM); text(c,0,-120,'TOLL',104,CREAM)
    for i in range(6): poly(c,[(-160+i*56,-50),(-132+i*56,-50),(-160+i*56,0),(-188+i*56,0)]) if i else poly(c,[(-160,-50),(-132,-50),(-160,0)]); fill(c,CREAM,.8)
    c.restore()
def gate(c,x,y,L_,ang,s=1,dirn=1,bend=0):
    """pivot x,y; ang 0 = closed, 1 = up"""
    box(c,x-46*s,y-60*s,92*s,360*s,14*s,'c9a227'); box(c,x-46*s,y-60*s,92*s,60*s,14*s,'e6c045')
    c.save(); c.translate(x,y); c.scale(dirn,1); c.rotate(-ang*1.35); n=8; w=L_/n
    for i in range(n):
        y0,y1=bend*(i/n)**2,bend*((i+1)/n)**2
        poly(c,[(i*w,-26*s+y0),(i*w+w,-26*s+y1),(i*w+w,26*s+y1),(i*w,26*s+y0)]); fill(c,RED if i%2==0 else CREAM)
    c.new_sub_path(); c.arc(L_,bend,20*s,0,7); fill(c,'ff5040'); glow(c,L_,bend,150*s,'ff3020',.6); c.restore(); c.new_sub_path(); c.arc(x,y,30*s,0,7); fill(c,'3a3a30')
def head(c,x,y,s,who,eyes='open',mouth=0,smile=0,look=(0,0),brow=0,shade=0):
    """who: me (cap), driver (beard, wool hat), lady (glasses, bun); mouth 0..1 opens"""
    c.save(); c.translate(x,y); c.scale(s,s); sk,hair=dict(me=(SK,'3a2418'),driver=('c08a66','c9c4b6'),lady=('8f5d40','241612'))[who]
    if who=='lady': ell(c,0,-190,62,56,hair); ell(c,0,-70,140,142,hair)
    for k in(-1,1): ell(c,k*116,8,22,34,sk); ell(c,k*118,10,11,20,'7a4a34',.5)
    c.move_to(-114,-60); c.curve_to(-120,90,-76,156,0,160); c.curve_to(76,156,120,90,114,-60); c.curve_to(100,-170,-100,-170,-114,-60); c.close_path(); fill(c,sk)
    if who=='driver':
        c.move_to(-116,10); c.curve_to(-126,150,-80,262,0,270); c.curve_to(80,262,126,150,116,10); c.curve_to(96,60,62,52,0,50); c.curve_to(-62,52,-96,60,-116,10); fill(c,hair)
        for i in range(-3,4): curve(c,[(i*26,130),(i*28,170),(i*24,200),(i*20,240)],5,'9d988a',.8)
    if who=='me': c.move_to(-112,40); c.curve_to(-90,150,-40,160,0,160); c.curve_to(40,160,90,150,112,40); c.curve_to(80,92,50,76,0,74); c.curve_to(-50,76,-80,92,-112,40); fill(c,'6b4a35',.28)
    for k in(-1,1):
        ex=k*48
        if eyes=='shut': curve(c,[(ex-24,0),(ex-10,14),(ex+10,14),(ex+24,0)],7,'2a1812')
        else:
            q=dict(open=1,wide=1.4,half=1,narrow=.62)[eyes]; ell(c,ex,0,25,20*q,'fbf8ee'); r_=10 if eyes=='wide' else 12
            c.save(); c.translate(ex,0); c.scale(25,20*q); c.new_sub_path(); c.arc(0,0,1,0,7); c.restore(); c.save(); c.clip(); ell(c,ex+look[0]*11,look[1]*8,r_,r_,'17100e'); ell(c,ex+look[0]*11-4,look[1]*8-4,3,3,'ffffff')
            if eyes=='half': rect(c,ex-30,-30,60,30,sk)
            c.restore()
            if eyes=='half': line(c,[(ex-25,0),(ex+25,0)],6,'5a3826')
        b=-36-(14 if eyes=='wide' else 0); line(c,[(ex-28,b-(15*brow if k>0 else -0)),(ex+28,b-(15*brow if k<0 else 0))],12,'a8a294' if who=='driver' else hair)
    curve(c,[(2,10),(16,42),(16,52),(-10,52)],7,'7a4a34',.8)
    my=100
    if who=='driver': ell(c,-34,72,48,20,'dcd7c9'); ell(c,34,72,48,20,'dcd7c9')
    if smile>0:
        g=58*smile; c.move_to(-g,my-16); c.curve_to(-g*.5,my+34*smile,g*.5,my+34*smile,g,my-16); c.curve_to(g*.4,my+2,-g*.4,my+2,-g,my-16); c.close_path(); fill(c,'2a0d0c'); c.move_to(-g*.84,my-9); c.curve_to(-g*.4,my+14*smile,g*.4,my+14*smile,g*.84,my-9); c.curve_to(g*.4,my+3,-g*.4,my+3,-g*.84,my-9); c.close_path(); fill(c,'f4eedc')
    elif mouth>.06: ell(c,0,my,24+8*(1-mouth),26*mouth,'2a0d0c'); ell(c,0,my+13*mouth,13,8*mouth,'a5483f')
    else: curve(c,[(-28,my+2),(-10,my-4),(10,my-4),(28,my+2)],8,'6b3026')
    if who=='me': box(c,-124,-176,248,96,44,'24466b'); rect(c,-124,-112,248,26,'1a3350'); c.move_to(-118,-88); c.curve_to(-70,-52,70,-52,118,-88); c.close_path(); fill(c,'152a42'); box(c,-40,-160,80,40,8,'e6c045'); text(c,0,-128,'TOLL',30,'1a3350')
    if who=='driver': c.move_to(-126,-66); c.curve_to(-130,-230,130,-230,126,-66); c.close_path(); fill(c,'3d5a3a'); box(c,-134,-100,268,50,22,'4f7349'); [line(c,[(-110+i*24,-92),(-110+i*24,-60)],5,'35502f') for i in range(10)]
    if who=='lady':
        c.move_to(-122,0); c.curve_to(-130,-190,130,-190,122,0); c.curve_to(96,-90,20,-110,-20,-104); c.curve_to(-80,-100,-110,-50,-122,0); fill(c,hair)
        for k in(-1,1): edge(c,k*48-36,-30,72,60,24,7,'e8b54a')
        line(c,[(-12,-4),(12,-4)],7,'e8b54a')
    c.restore()
def hand(c,x,y,s,coins,col=SK,sleeve='3d5a3a',side=-1):
    """open palm, arm leaves towards side"""
    c.save(); c.translate(x,y); c.scale(s*-side,s)
    line(c,[(-560,150),(-190,40)],150,sleeve); line(c,[(-230,54),(-196,42)],168,'2c4428' if sleeve=='3d5a3a' else '1a3350'); line(c,[(-170,34),(-60,10)],104,col)
    for i in range(4): line(c,[(20,-34+i*27),(150-abs(i-1.3)*16,-48+i*30)],30,col)
    for i in range(3): line(c,[(52,-22+i*28),(128,-31+i*30)],3,'7a4a34',.55)
    box(c,-90,-70,150,142,56,col); line(c,[(-40,-56),(24,-104)],34,col); curve(c,[(-50,-30),(-20,10),(-10,30),(-40,56)],4,'7a4a34',.5)
    c.restore()
    for dx,dy,r in coins: coin(c,x+dx*s,y+dy*s,r*s,.72)
def talk(t,i,sp=17): return (.35+.65*abs(math.sin(t*sp*.5)*math.cos(t*sp*.23))) if L[i]['start']<t<L[i]['end']-.08 else 0
def counter(c,x,y,s,val,nxt,k):
    """mechanical counter; val rolls to nxt as k goes 0..1"""
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-330,-250,660,480,40,'1c2a28'); box(c,-330,-250,660,110,40,'2f4a45'); edge(c,-330,-250,660,480,40,8,'6d8f84')
    text(c,0,-165,'CARS TONIGHT',72,CREAM); [ell(c,a*295,b*205-10,11,11,'8fa79e') for a in(-1,1) for b in(-1,1)]
    for i in range(3):
        bx=-270+i*186; c.save(); c.rectangle(bx,-110,168,290); c.clip(); grad(c,bx,-110,168,290,[(0,'b9ae92',1),(.5,'f7f0dc',1),(1,'a89d82',1)])
        if i<2: text(c,bx+84,110,'0',240,'1a1a18')
        else: text(c,bx+84,110+300*k,str(val),240,'b3261c'); text(c,bx+84,110-300*(1-k),str(nxt),240,'b3261c')
        c.restore(); edge(c,bx,-110,168,290,6,8,'0b1211')
    c.restore()
# 0 ------------- the truck at the window, empty road behind
V0=(470,760)
def b0(c): night(c,580); mount(c,560,'123430',3,300); mount(c,590,'0c2421',8,150); grad(c,-M,570,W+2*M,H,[(0,'173029',1),(1,'050c0b',1)]); trees(c,605,60,150,PINE,4,gap=(300,500)); road(c,400,560,900)
def f0(c,t,u):
    T0=at(1)+.25
    for k,d in enumerate((12,8.6,6.3,4.7,3.6)):
        for s in(-1,1): lamp(c,400,560,900,d,out_(t,T0,k,.27,.75),s)
    truck_front(c,385,1300,.98)
    booth(c,910,1330,1.12)
    k=sm((t-.7)/.5); line(c,[(560,955),(570+130*k,985)],42,'3d5a3a'); ell(c,584+145*k,987,25,21,'c08a66'); coin(c,596+150*k,962,23); coin(c,628+150*k,978,23)
# 1 ------------- mountain, tunnel, truck arrives from the side
def b1(c):
    night(c,1000,7); mount(c,1000,'14403a',12,620); poly(c,[(150,1210),(300,560),(470,330),(640,250),(800,420),(1000,620),(W+M,760),(W+M,1210)]); fill(c,'1f5048'); poly(c,[(640,250),(800,420),(1000,620),(W+M,760),(W+M,1210),(700,1210),(760,700)]); fill(c,'17403a'); poly(c,[(470,330),(640,250),(800,420),(700,400),(640,450),(570,380)]); fill(c,'bfd8cc',.75)
    for x0,x1,h,sd in((-M,300,200,1),): pass
    c.new_sub_path(); c.arc(760,960,235,math.pi,2*math.pi); c.line_to(995,1215); c.line_to(525,1215); c.close_path(); fill(c,'4b5f57')
    c.new_sub_path(); c.arc(760,965,190,math.pi,2*math.pi); c.line_to(950,1215); c.line_to(570,1215); c.close_path(); c.set_source(lg(c,0,775,0,1215,[(0,'ffb558',1),(1,'b5531a',1)])); c.fill()
    for i in range(3): c.new_sub_path(); c.arc(760,1000+i*26,130-i*38,math.pi,2*math.pi); c.line_to(890-i*38,1215); c.line_to(630+i*38,1215); c.close_path(); fill(c,['8f3f14','5f270e','1c0c06'][i],.9)
    glow(c,760,1000,620,OR,.45); trees(c,1215,120,300,'071a17',6,gap=(330,W+M+10)); grad(c,-M,1205,W+2*M,800,[(0,'26362f',1),(1,'070d0c',1)]); line(c,[(-M,1420),(W+M,1420)],10,'c9a86a',.5)
def f1(c,t,u):
    booth(c,440,1235,.72); 
    box(c,340,700,200,86,14,'0a1513'); edge(c,340,700,200,86,14,4,'4b6a60'); text(c,440,768,'3:10',66,GRN); glow(c,440,743,180,GRN,.25)
    k=sm((t-at(3)+.25)/1.9); x=-420+670*k
    c.save(); c.translate(x,1330-abs(math.sin(t*9))*3*(1-k)); c.scale(.86,.86); ell(c,0,4,330,24,'000000',.5)
    poly(c,[(330,-170),(1050,-330),(1050,60)]); c.set_source(C.LinearGradient(330,0,1050,0)); g=C.LinearGradient(330,0,1050,0); g.add_color_stop_rgba(0,1,.92,.62,.55); g.add_color_stop_rgba(1,1,.9,.6,0); c.set_source(g); c.fill()
    rect(c,-330,-210,360,140,'6a342a'); rect(c,-330,-222,360,24,'94503e'); poly(c,[(20,-70),(20,-320),(150,-320),(205,-205),(320,-190),(335,-70)]); fill(c,'7c3e30'); poly(c,[(44,-215),(44,-298),(138,-298),(178,-215)]); fill(c,'243f3b'); ell(c,95,-240,26,30,'c08a66'); ell(c,95,-262,30,18,'4f7349')
    ell(c,322,-150,16,24,'fff6d8'); glow(c,330,-150,170,'ffe9a8',.8); rect(c,-338,-180,14,50,'ff3a2a')
    for wx in(-215,215):
        ell(c,wx,-50,66,66,'0a0d0d'); ell(c,wx,-50,30,30,'8a8f88'); a=x*.02; line(c,[(wx-24*math.cos(a),-50-24*math.sin(a)),(wx+24*math.cos(a),-50+24*math.sin(a))],7,'3a3f3a')
    c.restore()
# 2 ------------- driver at his window (reused darker in 7 and 9)
def cab(c,night_=1):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,'8b4534',1),(1,'4a221a',1)]); box(c,60,70,960,960,110,'2b1712'); rr(c,95,105,890,890,90); c.save(); c.clip(); grad(c,0,100,W,900,[(0,'0c211f',1),(1,'1a3a34',1)]); box(c,640,380,300,640,70,'20100d'); rect(c,95,105,160,890,'0e2825'); c.restore()
    rect(c,-M,1040,W+2*M,16,'2b1712',.6); box(c,820,1110,170,44,20,'c9c4b0'); line(c,[(-M,1560),(W+M,1560)],12,'2b1712',.6); glow(c,-60,500,900,'ffd890',.22)
def driver(c,t,coins,mouth=0,smile=0,x=540,y=560,s=1.75,eyes='narrow',look=(0,.2),brow=.3,hk=1):
    c.save(); rr(c,95,105,890,890,90); c.clip(); c.move_to(x-420,1100); c.curve_to(x-400,860,x-240,820,x,820); c.curve_to(x+240,820,x+400,860,x+420,1100); c.close_path(); fill(c,'3d5a3a')
    for i in(-1,1): line(c,[(x+i*190,840),(x+i*210,1100)],14,'2c4428')
    head(c,x,y,s,'driver',eyes,mouth,smile,look,brow); c.restore()
    hand(c,690,1130+(1-hk)*420,1.25,coins,'c08a66')
def f2(c,t,u):
    two=sm((t-at(4)-1.15)/.2); cs=[(-58,-14,44)]
    if two>0: cs.append((32,4-60*(1-two),44*min(1,two*1.3)))
    driver(c,t,cs,talk(t,4),y=540+6*math.sin(t*2),look=(-.2,.3) if t<at(4)+1.3 else (.9,0),hk=sm((t-starts[2])/.35))
# 3 ------------- gate up, truck leaves into the tunnel
def tunnel(c):
    grad(c,-M,-M,W+2*M,1240,[(0,'0d2b27',1),(1,'16413a',1)]); r=np.random.RandomState(2)
    for _ in range(40): x,y=r.uniform(-M,W+M),r.uniform(-M,900); poly(c,[(x,y),(x+r.uniform(50,130),y+r.uniform(10,40)),(x+r.uniform(10,60),y+r.uniform(50,100))]); fill(c,'0a221f' if _%2 else '1b4a42',.5)
    c.new_sub_path(); c.arc(560,700,470,math.pi,2*math.pi); c.line_to(1030,1160); c.line_to(90,1160); c.close_path(); fill(c,'5b6f66')
    c.new_sub_path(); c.arc(560,705,405,math.pi,2*math.pi); c.line_to(965,1160); c.line_to(155,1160); c.close_path(); fill(c,'a3521d')
    grad(c,-M,1150,W+2*M,900,[(0,'2b3a34',1),(1,'0a100f',1)])
    c.save(); c.rectangle(155,295,810,900); c.clip()
    for i in range(1,7):
        f=.72**i; R=405*f; cy=705+75*(1-f); b=1160-250*(1-f); c.new_sub_path(); c.arc(560,cy,R,math.pi,2*math.pi); c.line_to(560+R,b); c.line_to(560-R,b); c.close_path(); fill(c,['8f4518','7a3a14','632d10','4a200c','301508','160a04'][i-1])
    poly(c,[(155,1160),(965,1160),(560+405*.14,944),(560-405*.14,944)]); fill(c,'2b2622'); c.restore()
    for i in range(5): line(c,[(560,1900-i*170),(560,1830-i*170)],16-i*2,'c9a86a',.6)
def b3(c): tunnel(c)
def f3(c,t,u):
    T0=at(5)+2.35; 
    for k in range(6):
        f=.72**(5-k); on=out_(t,T0+.0,5-k,.13,.45); R=405*f; cy=705+75*(1-f)
        for s in(-1,1): ell(c,560+s*R*.52,cy-R*.72,34*f+3,13*f+2,'fff0cf' if on>.5 else '3a2010'); (glow(c,560+s*R*.52,cy-R*.72,210*f,OR,.7*on) if on>0 else 0)
    m=cl((t-at(5)-.95)/2.0); s=.98*(1-m)**1.5+.10
    if m<1: truck_rear(c,560,1175-225*m**.6,s)
    g=sm((t-at(5)-.1)/.7); gate(c,110,1120,860,g)
# 4 ------------- counter
def b4(c): grad(c,-M,-M,W+2*M,H+2*M,[(0,'23483f',1),(1,'0a1a17',1)]); [rect(c,-M,i*240,W+2*M,5,'10271f') for i in range(8)]; glow(c,540,200,900,'ffe0a0',.35); grad(c,-M,1060,W+2*M,900,[(0,'6b4a30',1),(1,'20140c',1)]); rect(c,-M,1060,W+2*M,14,'8f6a48')
def f4(c,t,u):
    A=at(6)+1.15; B=at(6)+2.3; j=3*math.exp(-max(0,t-B)*7)*math.sin(t*70) if t>B else 0
    a,b=sm((t-A)/.16),sm((t-B)/.16); c.save(); c.translate(j,0)
    counter(c,540,700,1.3,0 if t<B else 1,1 if t<B else 2,a if t<B else b); c.restore()
    for i,T_ in enumerate((A,B)):
        if t>T_:
            k=cl((t-T_)/.6); text(c,330+i*420,300-40*k,'+1',150,GRN if i==0 else 'ff6a50',1)
    if t<A: pass
# 5 ------------- narrator presses the button, last night
BT=at(7)+1.35
def room(c):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,'35665a',1),(1,'16302a',1)]); box(c,90,110,900,760,24,'1c3a33'); rect(c,120,140,840,700,'0b2422'); glow(c,600,160,600,'ffe0a0',.12)
def b5(c):
    room(c); c.save(); c.rectangle(120,140,840,700); c.clip(); mount(c,620,'123430',4,330); rect(c,120,690,840,160,'1f2e29'); glow(c,300,700,300,OR,.5); c.restore()
    grad(c,-M,1120,W+2*M,900,[(0,'6b4a30',1),(1,'20140c',1)]); rect(c,-M,1120,W+2*M,14,'8f6a48')
def torso(c,x,y,s,col='24466b',bot=H+M):
    c.move_to(x-230*s,y+420*s); c.curve_to(x-230*s,y+60*s,x-130*s,y+10*s,x,y); c.curve_to(x+130*s,y+10*s,x+230*s,y+60*s,x+230*s,y+420*s); c.line_to(x+230*s,bot); c.line_to(x-230*s,bot); c.close_path(); fill(c,col); poly(c,[(x-50*s,y),(x+50*s,y),(x,y+80*s)]); fill(c,CREAM)
def f5(c,t,u):
    c.save(); c.rectangle(120,140,840,700); c.clip(); m=cl((t-starts[5])/1.6); 
    if m<1: truck_rear(c,290,770-60*m,.55*(1-m)+.06)
    gate(c,905,650,720,1-sm((t-BT-.05)/.45),.8,-1); c.restore()
    c.save(); c.rectangle(-M,-M,W+2*M,1120+M); c.clip(); torso(c,520,930,1.25); c.restore(); line(c,[(520-40,900),(520+40,900)],110,SK); head(c,520,690,1.35,'me','half',0,0,(.3,.7),0)
    p=sm((t-BT+.3)/.28)-.5*sm((t-BT-.2)/.3); box(c,700,1075,260,80,20,'2a2f2c'); ell(c,830,1080+16*sm((t-BT+.03)/.05),88,34,'8f1c14'); ell(c,830,1060+18*sm((t-BT+.03)/.05),88,34,RED)
    hy=850+190*p; line(c,[(700,1065),(745,1040),(812,hy-14)],88,'24466b'); line(c,[(808,hy-10),(826,hy+14)],70,SK); line(c,[(826,hy+10),(834,hy+38)],26,SK)
    c.save(); c.translate(260,1010); c.rotate(-.04); box(c,-150,-70,300,120,10,CREAM); text(c,0,20,'LAST NIGHT',62,'8f1c14'); c.restore()
# 6 ------------- closed gate shakes; the counter says one
HIT=at(8)+.30
def b6(c): night(c,760,11); mount(c,760,'123430',6,300); grad(c,-M,760,W+2*M,H,[(0,'20322b',1),(1,'070d0c',1)]); trees(c,790,70,190,PINE,9,gap=(430,650)); road(c,540,750,760)
def f6(c,t,u):
    for k,d in enumerate((11,7.6,5.2,3.7,2.7)):
        for s in(-1,1): lamp(c,540,750,760,d,out_(t,HIT-1.0,k,.2,None if t<HIT+1 else .0) if t<HIT+.9 else 1,s)
    d=t-HIT; sh=46*math.exp(-d*3.2)*math.cos(d*34) if d>0 else 0
    gate(c,100,800,880,0,1.25,1,sh)
    if 0<d<.5:
        for i in range(8): a=math.pi+i*math.pi/7; line(c,[(620+math.cos(a)*(60+d*300),780+math.sin(a)*(40+d*260)),(620+math.cos(a)*(110+d*420),780+math.sin(a)*(90+d*360))],7,CREAM,1-d*2)
    k=sm((t-at(9)+.12)/.25); 
    if k>0: dark(c,.55*k); counter(c,540,760+700*(1-k),1.3,1,1,0)
# 7, 9 ---------- tonight
def b2(c): cab(c)
def b7(c): cab(c)
def f7(c,t,u):
    driver(c,t,[(-20,-6,50)] ,0,.35+.65*sm((t-at(10)-.9)/.8),y=540,eyes='wide',look=(-.1,.2),brow=-.3,hk=sm((t-at(10)-1.5)/.4))
    k=1-sm((t-starts[7]-.0)/.4)
    if k>0: dark(c,k)
def b8(c): room(c); c.save(); c.rectangle(120,140,840,700); c.clip(); glow(c,960,500,700,'ffe9a8',.45); c.restore()
def f8(c,t,u):
    torso(c,540,960,1.6); line(c,[(490,920),(590,920)],130,SK); head(c,540,650,1.8,'me','open' if t<at(11)+1.1 else 'wide',talk(t,11),0,(sm((t-at(11)-1)/.3)*.9-.1,0),.8)
def b9(c): grad(c,-M,-M,W+2*M,H+2*M,[(0,'1a0f0c',1),(1,'060505',1)]); glow(c,540,1500,1100,'c9502a',.35)
def f9(c,t,u):
    x=540; c.move_to(x-520,1500); c.curve_to(x-500,1080,x-300,1000,x,1000); c.curve_to(x+300,1000,x+500,1080,x+520,1500); c.line_to(x+520,H+M); c.line_to(x-520,H+M); c.close_path(); fill(c,'1f2f1e')
    q=at(12)+1.75; m=talk(t,12); head(c,540,590,2.35+.1*u,'driver','narrow' if t<q else 'wide',m if t<L[12]['end'] else 0,0 if t<L[12]['end'] else sm((t-L[12]['end'])/.4),(0,.1),.5 if t<q else -.3)
    g=C.LinearGradient(0,0,W,0); g.add_color_stop_rgba(0,0,0,0,.0); g.add_color_stop_rgba(.55,0,0,0,.25); g.add_color_stop_rgba(1,0,0,0,.85); c.set_source(g); c.rectangle(-M,-M,W+2*M,H+2*M); c.fill()
# 10 ------------ sunrise bridge
def b10(c):
    grad(c,-M,-M,W+2*M,1040,[(0,'4a5f8a',1),(.45,'d98a86',1),(.8,'ffc07a',1),(1,'ffe2a6',1)]); glow(c,800,900,760,'fff0b8',.9); ell(c,800,905,92,92,'fff6d6'); mount(c,960,'a8707c',5,260); mount(c,1010,'70506a',9,150)
    grad(c,-M,1040,W+2*M,1000,[(0,'f0b58a',1),(.3,'a8707c',1),(1,'2c2440',1)]); r=np.random.RandomState(1)
    for _ in range(60): y=1060+r.uniform()**1.5*700; x=r.uniform(-M,W+M); line(c,[(x,y),(x+r.uniform(30,120),y)],3,'ffe2a6',r.uniform(.15,.5))
    for x in(170,910):
        rect(c,x-34,330,24,1060,'5a2f3a'); rect(c,x+10,330,24,1060,'5a2f3a'); [rect(c,x-34,y,68,20,'5a2f3a') for y in(330,520,700)]
    for a,b,s in((-570,170,1),(170,910,1),(910,1650,1)):
        c.move_to(a,345); c.curve_to(a+230,960,b-230,960,b,345); c.set_line_width(13); c.set_source_rgba(*hx('5a2f3a')); c.stroke()
        for i in range(1,12):
            f=i/12; y=345*(1-f)**3+3*960*f*(1-f)**2+3*960*f*f*(1-f)+345*f**3; x=(1-f)**3*a+3*(a+230)*f*(1-f)**2+3*(b-230)*f*f*(1-f)+b*f**3; line(c,[(x,y),(x,950)],4,'5a2f3a',.9)
    rect(c,-M,950,W+2*M,46,'43222f'); rect(c,-M,944,W+2*M,8,'ffce8a',.8)
def f10(c,t,u):
    x=-60+900*u
    for i in range(7):
        X=60+i*165; d=x-150-X; on=0 if 0<d<190 else 1
        line(c,[(X,950),(X,790),(X+34,782)],8,'43222f'); ell(c,X+40,784,17,8,'fff6d6' if on else '43222f'); 
        if on: glow(c,X+40,784,80,'fff0b8',.8)
    c.save(); c.translate(x,948); ell(c,0,0,95,7,'000000',.4); box(c,-92,-50,184,38,14,'2f6fa0'); poly(c,[(-62,-48),(-36,-88),(34,-88),(62,-48)]); fill(c,'2f6fa0'); poly(c,[(-46,-50),(-28,-80),(28,-80),(48,-50)]); fill(c,'bfe0ea'); rect(c,-4,-82,8,34,'2f6fa0')
    for k in(-52,52): ell(c,k,-12,19,19,'151018'); ell(c,k,-12,8,8,'b0a8b0')
    c.restore()
# 11 ------------ the second toll booth
def b11(c):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,'f0c090',1),(1,'b06a58',1)]); box(c,70,90,940,800,30,'8a4a48'); rect(c,105,125,870,730,'ffdca6'); glow(c,250,300,700,'fff6d6',.8); rect(c,105,640,870,220,'c78a80'); grad(c,-M,1130,W+2*M,800,[(0,'7a4440',1),(1,'2a1620',1)]); rect(c,-M,1130,W+2*M,14,'b07060')
def f11(c,t,u):
    c.save(); c.rectangle(-M,-M,W+2*M,1130+M); c.clip(); torso(c,360,960,1.35,'7a2f5a'); c.restore(); line(c,[(315,930),(405,930)],110,'8f5d40'); head(c,360,690,1.5,'lady','open' if t<at(15) else 'wide',talk(t,15),0,(.9,.5) if t<L[15]['end']-.5 else (-.2,.1),-.4 if t<at(15) else .8)
    c.save(); c.translate(800,930); rect(c,-30,120,60,90,'2a2030'); box(c,-210,-190,420,320,24,'2a2030'); box(c,-185,-165,370,270,12,'0c2a22'); glow(c,0,-30,330,GRN,.28)
    text(c,0,-95,'VEHICLES',58,GRN)
    b=t>at(15)+.9
    for i,x in enumerate((-85,85)):
        on=1 if i==0 else (b and (t*3)%1<.75); col=GRN if i==0 else 'ff6a50'
        if on: box(c,x-62,5,124,34,10,col); poly(c,[(x-40,8),(x-22,-26),(x+22,-26),(x+40,8)]); fill(c,col); ell(c,x-34,42,14,14,col); ell(c,x+34,42,14,14,col)
    text(c,0,98,'2' if b else '1',46,CREAM); c.restore()
# 12 ------------ the mirror
GO=L[17]['end']+.35
def b12(c):
    grad(c,-M,-M,W+2*M,1100,[(0,'8a7f9c',1),(.6,'e8a888',1),(1,'ffd49a',1)]); mount(c,1010,'9a6a78',7,160); grad(c,-M,1000,W+2*M,1000,[(0,'5a4650',1),(1,'2a2030',1)])
    poly(c,[(-M,-M),(W+M,-M),(W+M,90),(-M,90)]); fill(c,'1a141c'); poly(c,[(-M,-M),(40,-M),(-M,1100)]); fill(c,'1a141c'); poly(c,[(W+M,-M),(1040,-M),(W+M,1100)]); fill(c,'1a141c')
    c.move_to(-M,1240); c.curve_to(300,1140,780,1140,W+M,1240); c.line_to(W+M,H+M); c.line_to(-M,H+M); c.close_path(); fill(c,'1d1720')
    c.new_sub_path(); c.arc(300,1560,330,0,7); c.set_line_width(62); c.set_source_rgba(*hx('0c090d')); c.stroke()
    line(c,[(540,60),(540,330)],40,'0c090d')
def f12(c,t,u):
    c.save(); box(c,50,290,980,560,110,'0c090d'); edge(c,50,290,980,560,110,8,'4a3f4e'); rr(c,82,322,916,496,86); c.clip()
    grad(c,0,320,W,230,[(0,'5f6a90',1),(1,'f0b08a',1)]); c.save(); c.translate(540,0); 
    hor=540; poly(c,[(-900,hor),(900,hor),(900,900),(-900,900)]); fill(c,'6e4f5a'); poly(c,[(-900,hor),(-700,hor-50),(-420,hor-16),(-160,hor-60),(60,hor-14),(330,hor-64),(620,hor-20),(900,hor-50),(900,hor)]); fill(c,'7d5f78')
    poly(c,[(-8,hor),(8,hor),(430,900),(-430,900)]); fill(c,'3a2f3a')
    for i in range(7):
        d0,d1=1+i*.9,1.4+i*.9; q=lambda d:hor+360/d; poly(c,[(-10/d0,q(d0)),(10/d0,q(d0)),(10/d1,q(d1)),(-10/d1,q(d1))]); fill(c,'ffe2a6',.7)
    kk=0
    for k,d in enumerate((11,7.2,4.9,3.4,2.4,1.7)):
        on=out_(t,GO,k,.24,None); kk+=1-on
        for s in(-1,1):
            x=s*520/d; b=hor+360/d; tp=b-430/d; line(c,[(x,b),(x,tp),(x-s*90/d,tp-16/d)],max(2.5,13/d),'2a2030'); X=x-s*96/d
            if on>0: glow(c,X,tp-10/d,230/d+22,'ffd890',.95*on)
            ell(c,X,tp-12/d,26/d+2,11/d+1.5,'fffbe8' if on>.5 else '1a141c')
    c.restore(); c.rectangle(0,300,W,560); fill(c,'05030a',.13*kk); c.restore()
    k=sm((t-at(17)-.25)/.45); s=1.15
    if k>0 : 
        y=1120+500*(1-k); hand(c,720,y,s,[(-58,-14,44),(30,4,44)],SK,'24466b',-1)
    dark(c,.10*kk)
    e=GO+6*.24+.12
    if t>e: dark(c,min(1,(t-e)/.05))
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12]; FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12]
Z=[(1.0,1.08,480,900),(1,1.06,600,950),(1,1.05,540,600),(1,1.05,560,850),(1,1.06,540,700),(1,1.05,520,750),(1,1.05,540,800),(1,1.07,540,560),(1,1.07,540,650),(1,1.06,540,620),(1,1.06,600,800),(1,1.05,500,750),(1,1.10,540,600)]
FOG=[.35,.35,.05,.25,0,.03,.3,.05,.03,.1,.05,0,0]
MUTE=set(); FADE_IN={5,7,10}; FADE_OUT={4,6,9}
def extra_zoom(s,t): return 0
