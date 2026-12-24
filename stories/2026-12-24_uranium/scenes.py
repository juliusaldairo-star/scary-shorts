from lib import *
def mix(a,b,k): 
    k=cl(k); return ''.join('%02x'%int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in(0,2,4))
def grad(c,y0,y1,st):
    c.set_source(lg(c,0,y0,0,y1,[(o,h,1) for o,h in st])); c.rectangle(-M,y0,W+2*M,y1-y0+4); c.fill()
def stars(c,n,y1,seed,a=1):
    r=np.random.RandomState(seed)
    for _ in range(n): c.arc(r.uniform(-M,W+M),r.uniform(-M,y1),r.uniform(1,3),0,7); fill(c,'eaf2ff',a*r.uniform(.2,.9))
def blob(c,p,col,a=1,closed=True):
    """smooth closed curve through the points"""
    n=len(p); c.move_to(*p[0])
    for i in range(n if closed else n-1):
        q0,q1,q2,q3=p[(i-1)%n],p[i],p[(i+1)%n],p[(i+2)%n]
        c.curve_to(q1[0]+(q2[0]-q0[0])/6,q1[1]+(q2[1]-q0[1])/6,q2[0]-(q3[0]-q1[0])/6,q2[1]-(q3[1]-q1[1])/6,*q2)
    c.close_path(); fill(c,col,a)
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def hill(c,y,amp,seed,col,a=1,f=1.):
    r=np.random.RandomState(seed); ph=r.uniform(0,6,3); c.move_to(-M,H+M)
    for x in range(-M,W+M+20,20): c.line_to(x,y+amp*(math.sin(x*.004*f+ph[0])+.5*math.sin(x*.009*f+ph[1])+.2*math.sin(x*.021*f+ph[2])))
    c.line_to(W+M+20,H+M); c.close_path(); fill(c,col,a)
def lab(c,x,y,s,size,col,a=1):
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.set_source_rgba(*hx(col,a)); c.show_text(s); c.new_path()
def trefoil(c,x,y,r,col,a=1,rot=0):
    for k in range(3):
        b=rot+math.pi/6+k*2*math.pi/3; c.new_path(); c.arc(x,y,r,b,b+math.pi/3); c.arc_negative(x,y,r*.32,b+math.pi/3,b); c.close_path(); fill(c,col,a)
    ell(c,x,y,r*.2,r*.2,col,a)
def barrel(c,x,y,a=1,dash=0):
    if dash>0:
        c.new_path(); c.rectangle(x-95,y-250,190,250); c.set_dash([22,16]); c.set_line_width(7); c.set_source_rgba(*hx('ff6b5e',dash)); c.stroke(); c.set_dash([]); lab(c,x,y-85,'?',130,'ff6b5e',dash)
    if a>0:
        c.set_source(lg(c,x-95,0,x+95,0,[(0,'8a5a08',a),(.3,'ffc933',a),(.7,'e8a512',a),(1,'7a4c05',a)])); c.rectangle(x-95,y-250,190,250); c.fill()
        for q in(-250,-172,-88,-14): rect(c,x-100,y+q,200,14,'6b4506',a)
        trefoil(c,x,y-124,33,'2a1c05',a)
def rock(c,x,y,s,a=1,seed=1):
    r=np.random.RandomState(seed); p=[(x+s*(1+r.uniform(-.16,.14))*math.cos(k*.698),y+s*.72*(1+r.uniform(-.16,.14))*math.sin(k*.698)) for k in range(9)]
    poly(c,p); fill(c,'4a4038',a); poly(c,[(x+(q[0]-x)*.78-s*.08,y+(q[1]-y)*.74-s*.09) for q in p]); fill(c,'6b5d4e',a)
    for _ in range(14): b,d=r.uniform(0,6.28),r.uniform(0,.62)*s; poly(c,[(x+d*math.cos(b)+q0*s*.07,y+.7*d*math.sin(b)+q1*s*.07) for q0,q1 in((-1,0),(0,-1),(1.2,.2),(.1,.9))]); fill(c,r.choice(['e8c53a','b8942a','2f2823']),a)
# --- backgrounds
def b0(c):
    grad(c,-M,H+M,[(0,'10262b'),(.5,'1f4a4c'),(1,'0c1c20')]); glow(c,540,180,760,'d9f7e0',.3)
    for x in range(-60,1200,190): rect(c,x,-M,10,1300,'173a3e')
    rect(c,-M,1195,W+2*M,H,'16292c'); 
    for y in(520,850,1180): rect(c,-M,y,W+2*M,26,'c4552d'); rect(c,-M,y+26,W+2*M,8,'7c3119')
    for x in(20,1035): rect(c,x,150,26,1060,'a5441f')
def b1(c):
    grad(c,-M,1040,[(0,'bfe0cf'),(1,'8fc4b4')]); r=np.random.RandomState(1)
    for i in range(-1,12):
        for j in range(12): c.rectangle(i*110,j*88-60,104,82); fill(c,'d6ede0',.35)
    rect(c,620,170,380,330,'5a8f8a'); rect(c,634,184,352,302,'f8d9a0'); hill_=[(634,486),(634,400),(740,330),(840,390),(986,310),(986,486)]; poly(c,hill_); fill(c,'a9b56a'); rect(c,804,184,12,302,'5a8f8a'); rect(c,634,330,352,10,'5a8f8a')
    for x,h_,q in((70,150,'e2694a'),(150,200,'e8b23a'),(230,130,'4a86a8')): rect(c,x+16,420-h_,26,40,'eef7f2'); poly(c,[(x+16,455-h_),(x+42,455-h_),(x+66,420),(x-8,420)]); fill(c,'eef7f2',.9); poly(c,[(x+8,440-h_*.45),(x+50,440-h_*.45),(x+62,415),(x-4,415)]); fill(c,q)
    rect(c,-M,420,470,18,'6b4a34'); rect(c,-M,1040,W+2*M,46,'7a5136'); rect(c,-M,1086,W+2*M,H,'4f7f78')
    for x in(60,560): rect(c,x,1130,460,900,'5f938a'); rect(c,x+190,1170,80,14,'d8e8dc')
def b2(c): grad(c,-M,H+M,[(0,'3a1f12'),(.5,'7a4520'),(1,'2a150c')]); glow(c,540,560,900,'ffb35a',.25)
def b3(c):
    grad(c,-M,H+M,[(0,'07060f'),(.5,'1c1230'),(1,'07060f')]); r=np.random.RandomState(3)
    for _ in range(220): c.arc(r.uniform(-M,W+M),r.uniform(-M,H+M),r.uniform(1,3),0,7); fill(c,'fff2e0',r.uniform(.2,.9))
    glow(c,250,1200,700,'7a3a5a',.35)
def tower(c,x,y,s):
    c.set_source(lg(c,x-170*s,0,x+170*s,0,[(0,'8b6f78',1),(.35,'f0d9cc',1),(1,'6a5260',1)])); c.move_to(x-170*s,y); c.curve_to(x-90*s,y-230*s,x-95*s,y-330*s,x-115*s,y-470*s); c.line_to(x+115*s,y-470*s); c.curve_to(x+95*s,y-330*s,x+90*s,y-230*s,x+170*s,y); c.close_path(); c.fill(); ell(c,x,y-470*s,115*s,17*s,'4c3a48')
def b4(c):
    grad(c,-M,1100,[(0,'32406e'),(.55,'c8788a'),(1,'ffd0a0')]); hill(c,960,40,3,'8a6a86'); tower(c,300,1100,1.05); tower(c,640,1100,.85)
    rect(c,770,850,210,260,'d8c2ba'); ell(c,875,850,105,80,'e8d6cc'); trefoil(c,875,960,48,'c4552d'); rect(c,1010,640,26,470,'b59a98'); rect(c,1010,680,26,30,'c4552d'); rect(c,1010,760,26,30,'c4552d')
    rect(c,-M,1092,W+2*M,H,'4a3b52'); hill(c,1200,18,5,'3d3046')
LAY=['8a4b2c','a8623a','6f3b28','b8794a','7d4630','5a2f24','94553a','4a2620']
def b5(c):
    grad(c,-M,420,[(0,'8fd0d8'),(1,'e8f4c8')]); r=np.random.RandomState(6)
    for i in range(30): x=r.uniform(-60,W+60); ell(c,x,335+r.uniform(-20,40),r.uniform(50,95),r.uniform(40,75),r.choice(['2f6b3a','3f8246','24562f']))
    for i,k in enumerate(LAY): hill(c,400+i*185,20,i+3,k,1,.8)
    for _ in range(170): x,y=r.uniform(-M,W+M),r.uniform(450,H); ell(c,x,y,r.uniform(4,15),r.uniform(3,8),r.choice(['3a1d16','d09a68']),.3)
def cave(c):
    for i,k in enumerate(LAY): hill(c,-140+i*290,30,i+3,k,1,.7)
    r=np.random.RandomState(6)
    for _ in range(220): ell(c,r.uniform(-M,W+M),r.uniform(-M,H),r.uniform(4,20),r.uniform(3,10),r.choice(['3a1d16','d09a68']),.3)
    blob(c,LENS,'1d1210'); 
LENS=[(90,740),(200,520),(420,430),(680,440),(900,540),(1000,740),(890,960),(660,1070),(400,1060),(190,950)]
def b6(c): cave(c)
def b7(c): cave(c)
def b8(c):
    hill(c,1000,14,4,'7a4430'); hill(c,1000,14,4,'8a4b2c')
def b9(c):
    grad(c,-M,H+M,[(0,'050914'),(.5,'10203c'),(1,'050914')]); r=np.random.RandomState(9)
    for _ in range(240): c.arc(r.uniform(-M,W+M),r.uniform(-M,H+M),r.uniform(1,3),0,7); fill(c,'eaf4ff',r.uniform(.2,.9))
    glow(c,540,700,720,'4aa0e0',.4)
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
# --- animated foreground
def f0(c,t,u):
    n=0
    for j,y in enumerate((520,850,1180)):
        for i in range(4):
            x=165+i*250; miss=(j==1 and i in(1,2)) or (j==0 and i==2) or (j==2 and i in(0,3)) or (j==0 and i==0)
            if miss: k=sm((t-.9-n*.32)/.25); n+=1; barrel(c,x,y,1-k,k*(.75+.25*math.sin(t*5)))
            else: barrel(c,x,y)
def f1(c,t,u):
    # table instrument
    rect(c,640,800,330,240,'39545c'); rect(c,660,820,290,120,'122228'); p=[(660+i*5.8,880-(60*math.exp(-((i-18)/2.5)**2)+36*math.exp(-((i-33)/2.5)**2))*cl((t-starts[1])*1.2-i/50)+3*math.sin(i+t*9)) for i in range(50)]; line(c,p,5,'7dffb0')
    for i in range(4): ell(c,690+i*50,990,14,14,['ff6b5e','ffc933','7dffb0','ffc933'][i],.6+.4*math.sin(t*4+i))
    rect(c,480,1015,130,25,'d8e8dc'); rock(c,545,975,60)
    # worker, side on: legs hidden by bench
    b=5*math.sin(t*1.6); c.save(); c.translate(290,1040+b*.3)
    blob(c,[(-130,20),(-138,-160),(-100,-300),(-20,-335),(70,-300),(110,-160),(112,20)],'f2f6f2'); line(c,[(0,-300),(14,20)],4,'c2d2cc'); rect(c,-20,-365,48,60,'d99f7c')
    ell(c,8,-425+b*.4,76,88,'e8b48e'); blob(c,[(-78,-420),(-84,-490),(-30,-535),(50,-530),(84,-485),(60,-478),(0,-490),(-30,-450),(-44,-400)],'3a2a24'); ell(c,-22,-415,13,20,'d99f7c'); poly(c,[(78,-432),(100,-405),(74,-398)]); fill(c,'e8b48e')
    ell(c,46,-432,22,20,'2a3a40'); ell(c,46,-432,16,14,'dff4f4'); line(c,[(24,-432),(-24,-424)],5,'2a3a40'); ell(c,52,-430,5,6,'1a1a1a'); line(c,[(48,-382),(66,-384)],5,'a8604a')
    line(c,[(-6,-250),(90,-140),(205,-78+b)],54,'e2eae6'); ell(c,226,-74+b,25,22,'e8b48e'); c.restore()
    rect(c,-M,1040,W+2*M,46,'7a5136'); rect(c,-M,1086,W+2*M,8,'5a3a26')
def f2(c,t,u):
    rock(c,540,330,150+4*math.sin(t*2),1,4); k=sm((t-at(2)-1.4)/.8); q=sm((t-at(2)-2.8)/.5)
    for x,s,v,h_,col in((310,'NORMAL','0.720%',420,'ffd36b'),(770,'THIS ROCK','0.717%',402,'ff7a5e')):
        lab(c,x,590,s,56,'fff0d8',k); rect(c,x-110,640,220,430,'2a150c',.7*k); rect(c,x-110,1070-h_*k,220,h_*k,col,k); lab(c,x,1160,v,84,col,k)
    if q>0: line(c,[(180,650),(900,650)],5,'fff6e0',q); a=.6+.4*math.sin(t*7); c.new_path(); c.rectangle(655,645,230,26); c.set_line_width(6); c.set_source_rgba(*hx('ffffff',q*a)); c.stroke(); lab(c,540,1235,'GAP ENLARGED TO SHOW',38,'fff0d8',q*.85)
AFR=[(-120,-250),(-20,-268),(70,-240),(150,-215),(190,-120),(265,-95),(215,10),(165,75),(160,160),(95,265),(30,275),(-5,170),(-10,60),(-55,10),(-150,15),(-215,-55),(-195,-170)]
def globe(c,x,y,r,rot=0):
    ell(c,x,y,r,r,'2f7fc4'); c.save(); c.arc(x,y,r,0,7); c.clip(); s=r/420
    blob(c,[(x+(a+rot)*s,y+(b+20)*s) for a,b in AFR],'6fae5a'); blob(c,[(x+(a+rot)*s,y+(b+20)*s) for a,b in((-190,-420),(20,-440),(260,-400),(200,-310),(80,-300),(-40,-320),(-130,-300))],'8fbc6a'); blob(c,[(x+(a+rot)*s,y+(b+20)*s) for a,b in((215,-250),(330,-280),(420,-180),(330,-90),(250,-150))],'c9b06a')
    for a,b,w in((-250,-120,150),(120,180,190),(-120,300,170),(230,-330,120)): ell(c,x+(a+rot*1.4)*s,y+b*s,w*s,20*s,'ffffff',.5)
    g=C.RadialGradient(x-r*.35,y-r*.35,r*.3,x,y,r*1.05); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,.01,.03,.12,.75); c.set_source(g); c.paint(); c.restore()
def f3(c,t,u):
    q=t-at(3); glow(c,390,420,420,'4aa0e0',.35); globe(c,390,420,230,-20+30*u)
    ell(c,790,790,130,130,'cfcabf'); 
    for dx,dy,r in((-50,-30,30),(40,-60,20),(30,40,36),(-40,60,18),(80,-5,14)): ell(c,790+dx,790+dy,r,r,'a59f94')
    mx,my=240+40*u,960-30*u; 
    for i in range(14): ell(c,mx-i*16,my-i*11,42-i*2.6,34-i*2.2,mix('ffcf6b','c4402d',i/14),.35)
    rock(c,mx,my,58,1,7)
    for x,y,d in((390,740,0),(790,1000,1.5),(mx,1090,2.4)): lab(c,x,y,'0.720%',70,'ffd36b',sm((q-d)/.3))
def f4(c,t,u):
    r=np.random.RandomState(2)
    for x0,y0,s in((300,610,1.),(640,705,.8)):
        for i in range(16): p=(i/16+t*.09)%1; ell(c,x0+p*170*s+26*math.sin(t+i),y0-p*430*s,(60+110*p)*s,(44+80*p)*s,'fff2ec',.34*(1-p))
    ell(c,1023,632,10,10,'ff4a3a',.5+.5*math.sin(t*5))
def f5(c,t,u):
    a=sm((t-at(5)-.3)/.8); glow(c,540,1010,420,'ffce4a',.35+.15*math.sin(t*2.5)); rock(c,540,1010,170,1,5)
    y=440+410*a; line(c,[(850,440),(850,y)],8,'fff0d8'); line(c,[(815,440),(885,440)],8,'fff0d8'); line(c,[(822,y-32),(850,y),(878,y-32)],8,'fff0d8',a)
    k=sm((t-at(5)-1.5)/.4); lab(c,430,690,'2 BILLION',120,'fff0d8',k); lab(c,430,800,'YEARS',120,'ffd36b',k)
def clipl(c): 
    blob_=LENS; n=len(blob_); c.new_path(); c.move_to(*blob_[0])
    for i in range(n):
        a,b,d,e=blob_[(i-1)%n],blob_[i],blob_[(i+1)%n],blob_[(i+2)%n]; c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    c.clip()
_r=np.random.RandomState(11); AT=[]
while len(AT)<34:
    x,y=_r.uniform(170,910),_r.uniform(500,1010)
    if ((x-545)/400)**2+((y-750)/285)**2<1 and all((x-a)**2+(y-b)**2>82**2 for a,b in AT): AT.append((x,y))
def chamber(c,t,wat,hot,steam):
    c.save(); clipl(c); yy=1080-660*wat
    if wat>0: rect(c,0,yy,W,700,'2c8fd0',.6); line(c,[(x,yy+8*math.sin(x*.02+t*3)) for x in range(0,W+30,30)],8,'a8e4ff',.8*min(1,wat*4))
    glow(c,540,750,680,'ff9a2a',.75*hot)
    for i,(x,y) in enumerate(AT):
        d=(t*1.3+i*.37)%1.0; s=hot*(1 if (i*7)%5<3 else 0); k=sm(d*1.6) if s>.3 else 0
        if k>0: glow(c,x,y,95*(1-abs(d-.4)),'fff0a0',.9*s*(1-d))
        o=34*k
        for g in(-1,1): ell(c,x+g*(o+(3 if k else 0)),y,20,20,'8a6a10'); ell(c,x+g*(o+(3 if k else 0))-3,y-3,15,15,mix('d8b830','fff6b0',hot*.7))
        if k>0:
            for m in range(3): b=i+m*2.1; ell(c,x+math.cos(b)*110*d,y+math.sin(b)*110*d,6,6,'ffffff',s*(1-d))
    if steam>0:
        for i in range(26): p=(i*.137+t*.45)%1; ell(c,150+(i*97)%800,1040-p*620,40+50*p,30+40*p,'f4faff',.32*steam*(1-p))
    c.restore()
def f6(c,t,u):
    w=sm((t-at(6)-1.9)/1.4); h_=sm((t-at(6)-3.0)/.6)
    for i in range(7):
        x=140+i*130; L_=cl((t-at(6)-1.2)/1.2)
        if L_>0: line(c,[(x+16*math.sin(k*.9+i),k*46*L_-60) for k in range(0,13)],9,'5cc0f0',.8)
    chamber(c,t,w,h_,0)
def f7(c,t,u):
    a,b=at(7),at(8)
    if t<b-.1:
        q=t-a; off=sm((q-.4)/1.2)*(1-sm((q-3.0)/.9)); hot=1-sm((q-1.2)/.6)*(1-sm((q-4.0)/.5)); steam=sm((q-.2)/.4)*(1-sm((q-2.9)/.6)); wat=1-off
        chamber(c,t,wat,hot,steam); on=hot>.5; k=1 if q>.3 else 0; lab(c,540,330,'ON' if on else 'OFF',150,'ffd36b' if on else '9fc4d8',k)
    else:
        q=t-b; on=q<2.45; chamber(c,t,1 if on else .08,1 if on else .0,0 if on else .5); lab(c,540,250,'ON' if on else 'OFF',130,'ffd36b' if on else '9fc4d8'); lab(c,540,360,'30 MINUTES' if on else '2.5 HOURS',88,'fff0d8')
def f8(c,t,u):
    ph=(t-starts[8])*2.6; day=.5+.5*math.sin(ph); g=mix('141433','f0b070',day); c.set_source(lg(c,0,-M,0,1000,[(0,mix('07071a','5a8fb8',day),1),(1,g,1)])); c.rectangle(-M,-M,W+2*M,1100); c.fill()
    r=np.random.RandomState(4)
    for _ in range(90): c.arc(r.uniform(0,W),r.uniform(0,850),r.uniform(1,3),0,7); fill(c,'ffffff',(1-day)*r.uniform(.3,.9))
    for o,col,rr in((0,'fff0b8',62),(math.pi,'dfe6ef',44)):
        x,y=540-560*math.cos(ph+o),930-620*math.sin(ph+o)
        if y<1000: glow(c,x,y,rr*4,col,.5); ell(c,x,y,rr,rr,col)
    hill(c,840,60,8,mix('2a1c30','a0604a',day)); hill(c,930,30,2,mix('201526','7a4430',day))
    for i,k in enumerate(['8a4b2c','a8623a','6f3b28','5a2f24','4a2620','3a1d18']): hill(c,1000+i*150,14,i+3,mix('140c12',k,.65+.35*day),1,.8)
    p=.55+.45*math.sin(t*6); glow(c,540,1170,480,'ffb02a',.35+.35*p); ell(c,540,1170,230,52,'ffcf4a',.45+.4*p); ell(c,540,1170,150,28,'fff6c8',.5+.4*p)
def f9(c,t,u):
    R=400; globe(c,540,700,R,20*u); s=R/420; x,y=540+(-20+20*u)*s,700+(22+20)*s-8
    k=sm((t-at(11)+.1)/.5); p=.5+.5*math.sin(t*5)
    if k>0:
        glow(c,x,y,300+60*p,'ffb02a',.85*k); ell(c,x,y,46,46,'fff0a0',k); trefoil(c,x,y,38,'7a2f08',k)
        for j in range(3): d=((t-at(11))*.5+j/3)%1; c.new_path(); c.arc(x,y,50+300*d,0,7); c.set_line_width(7*(1-d)+1); c.set_source_rgba(*hx('ffd36b',.7*k*(1-d))); c.stroke()
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1,1.08,540,760),(1,1.12,480,820),(1,1.04,540,760),(1,1.05,540,740),(1.02,1.1,540,900),(1,1.07,540,900),(1,1.08,540,750),(1.02,1.02,540,750),(1.0,1.06,540,1000),(1.0,1.14,540,740)]
FOG=[.08,0,0,0,.1,0,0,0,0,0]
MUTE=set(); FADE_IN={1,2,3,4,5,6,8,9}; FADE_OUT={0,1,2,3,4,5,7,8}
def extra_zoom(s,t): return 0
