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

NV='0c2d48'; CR='fff4dc'; CO='ff6b57'; YE='ffd23f'; TE='1fa6a8'
def arrow(c,x0,y0,x1,y1,col,w=9,a=1):
    b=math.atan2(y1-y0,x1-x0); line(c,[(x0,y0),(x1,y1)],w,col,a)
    for k in(-.5,.5): line(c,[(x1,y1),(x1-34*math.cos(b+k),y1-34*math.sin(b+k))],w,col,a)
def dim(c,x0,x1,y,col,w=9,a=1):
    line(c,[(x0,y),(x1,y)],w,col,a); [line(c,[(x,y-24),(x,y+24)],w,col,a) for x in(x0,x1)]
def deep(c,y0,seed=1):
    """sea in flat layers, surface at y0"""
    for i,h_ in enumerate(('35b8bd','2199a8','187a93','125d7b','0e4562','0b344e')): curve(c,y0+i*(1500-y0)/6,10 if i else 5,.006,i*1.3+seed,h_)
def ship(c,x,y,s,col=CO,d=1):
    c.save(); c.translate(x,y); c.scale(s*d,s); poly(c,[(-90,0),(96,0),(74,34),(-76,34)]); fill(c,col); rect(c,-60,-34,96,34,'e3e9ea'); rect(c,-44,-62,54,28,'b9c8cc'); rect(c,-16,-92,24,32,YE); [ell(c,-46+i*24,-16,7,7,NV) for i in range(4)]; c.restore()
def eiffel(c,x,y,h,col='7a5a46',a=1):
    """generic lattice tower, base y, height h"""
    k=h/330; hw=lambda f:62*(1-f)**2.1*k+4*k*(1-f)+2*k
    n=24; L_=[(x-hw(i/n),y-h*.92*i/n) for i in range(n+1)]; R_=[(x+hw(i/n),y-h*.92*i/n) for i in range(n+1)]
    poly(c,L_+R_[::-1]); fill(c,col,a); c.save(); c.new_path(); c.move_to(x-34*k,y+1); c.curve_to(x-30*k,y-56*k,x+30*k,y-56*k,x+34*k,y+1); c.close_path(); c.restore(); fill(c,BGK[0],a)
    for i in range(1,14):
        f=i/15; g=(i+1)/15; w0,w1=hw(f)*.8,hw(g)*.8; line(c,[(x-w0,y-h*.92*f),(x+w1,y-h*.92*g)],2,'e8c39a',.8*a); line(c,[(x+w0,y-h*.92*f),(x-w1,y-h*.92*g)],2,'e8c39a',.8*a)
    for f,w in((.19,1.25),(.4,1.35)): rect(c,x-hw(f)*w,y-h*.92*f-5*k,2*hw(f)*w,10*k,'e8c39a',a)
    line(c,[(x,y-h*.9),(x,y-h)],4*k,col,a)
BGK=['0e4562']
def profile(sill):
    """seabed: west (left) shallow sill, east (right) deep"""
    p=[(-M,900),(60,870),(200,760),(330,722),(450,735),(560,850),(680,1040),(800,1180),(900,1225),(1000,1215),(W+M,1160)]
    return p
def smooth(p,x):
    for (a,b),(c_,d) in zip(p,p[1:]):
        if a<=x<=c_: k=(x-a)/(c_-a); return b+(d-b)*k*k*(3-2*k)
    return p[-1][1]
def bed(c,col,dy=0):
    p=profile(0); c.new_path(); c.move_to(-M,H+M); [c.line_to(x,smooth(p,x)+dy) for x in range(-M,W+M+1,10)]; c.line_to(W+M,H+M); c.close_path(); fill(c,col)
# ---- backgrounds
def b0(c):
    rect(c,-M,-M,W+2*M,H+2*M,'2199a8')
    for i in range(9): curve(c,520+i*70,14,.005,i,'35b8bd',.16)
    N=[(-M,-M),(W+M,-M),(W+M,330),(930,395),(800,380),(690,450),(560,500),(430,470),(300,430),(140,455),(-M,400)]
    S=[(-M,1040),(120,985),(270,1000),(390,930),(540,900),(680,935),(820,985),(950,960),(W+M,1010),(W+M,H+M),(-M,H+M)]
    for P,g,d in((N,'8fbf5f','6fa24b'),(S,'e0894f','c26a3a')):
        poly(c,P); c.set_line_join(1); c.set_line_width(46); c.set_source_rgba(*hx('8fe0d6',.55)); c.stroke_preserve(); c.set_line_width(16); c.set_source_rgba(*hx('fff0c8')); c.stroke_preserve(); fill(c,g)
        r=np.random.RandomState(4); c.save(); poly(c,P); c.clip()
        for _ in range(70):
            x,y=r.uniform(-M,W+M),r.uniform(-M,H+M); s=r.uniform(12,30); poly(c,[(x-s,y),(x,y-s*1.1),(x+s,y)]); fill(c,d,.6)
        c.restore()
def cliffs(c):
    pass
def b1(c):
    grad(c,-M,370,[(0,'ffe2a8'),(1,'fff4dc')]); deep(c,330)
    poly(c,[(-M,230),(90,215),(170,300),(215,480),(300,760),(380,1010),(450,1200),(540,1232),(630,1200),(700,1010),(790,740),(860,500),(910,310),(1000,240),(W+M,225),(W+M,H+M),(-M,H+M)]); fill(c,'8a4b3c')
    for k,(a,b) in enumerate((((-M,340),(170,460)),((-M,620),(250,740)),((-M,900),(330,980)))): line(c,[a,b],10,'a86450',.6); line(c,[(W-a[0],a[1]),(W-b[0]+10,b[1])],10,'a86450',.6)
    poly(c,[(-M,230),(90,215),(165,296),(80,262),(-M,272)]); fill(c,'8fbf5f'); poly(c,[(W+M,225),(1000,240),(915,305),(1000,280),(W+M,270)]); fill(c,'e0b04f')
    for x in(10,50): rect(c,x,180,34,46,CR); poly(c,[(x-6,182),(x+17,158),(x+40,182)]); fill(c,CO)
    rect(c,1020,176,30,60,CR); rect(c,1014,170,42,12,TE); rect(c,1060,200,50,34,CR)
def b2(c):
    grad(c,-M,370,[(0,'ffe2a8'),(1,'fff4dc')]); deep(c,330); curve(c,1230,8,.01,2,'8a4b3c'); curve(c,1252,8,.012,1,'a86450')
def b3(c):
    grad(c,-M,520,[(0,'ff9f7a'),(1,'ffe2a8')]); deep(c,480,3); ell(c,820,240,70,70,'fff4dc')
def b4(c):
    rect(c,-M,-M,W+2*M,H+2*M,'f6e3bd')
    for x in range(-M,W+M,60): line(c,[(x,-M),(x,H+M)],2,'e2c896',.7)
    for y in range(-M,H+M,60): line(c,[(-M,y),(W+M,y)],2,'e2c896',.7)
def b5(c):
    grad(c,-M,1230,[(0,'3b2a6b'),(.55,'c2577e'),(1,'ffb478')]); ell(c,300,900,150,150,'ffd9a0',.9)
    r=np.random.RandomState(3); x=-M
    while x<W+M: w=r.uniform(40,90); h_=r.uniform(60,190); rect(c,x,1230-h_,w,h_,'7a3a6a',.8); x+=w+4
    rect(c,-M,1225,W+2*M,H,'2a1c4a')
def b6(c): grad(c,-M,860,[(0,'2c3a4f'),(1,'7d93a0')])
def b7(c):
    grad(c,-M,460,[(0,'bfeaf0'),(1,'fff4dc')]); deep(c,420,2); bed(c,'c98a4f'); bed(c,'a56a3c',50); bed(c,'8a5530',150)
def vy(x): d=abs(x-540); return 780 if d<120 else 460+320*(1-sm((d-120)/270)) if d<390 else 460
def b8(c):
    grad(c,-M,520,[(0,'bfeaf0'),(1,'fff4dc')]); deep(c,490,2)
    for col,dy in(('8fbf5f',0),('c98a4f',26),('a56a3c',90),('8a5530',330)):
        c.new_path(); c.move_to(-M,H+M); [c.line_to(x,vy(x)+dy+(0 if dy else 0)) for x in range(-M,W+M+1,8)]; c.line_to(W+M,H+M); c.close_path(); fill(c,col)
    c.new_path(); [c.line_to(x,vy(x)) for x in range(900,W+M+1,8)]; c.line_to(W+M,490); c.line_to(900,490); c.close_path(); fill(c,'e0b04f')
    c.new_path(); [c.line_to(x,vy(x)-2) for x in range(170,911,8)]; [c.line_to(x,vy(x)+28) for x in range(910,169,-8)]; c.close_path(); fill(c,'dba566')
    for x in(10,60): rect(c,x,414,36,48,CR); poly(c,[(x-6,416),(x+18,390),(x+42,416)]); fill(c,CO)
    rect(c,1000,400,28,62,CR); rect(c,994,392,40,12,TE); rect(c,1036,424,44,38,CR)
def b9(c): rect(c,-M,-M,W+2*M,H+2*M,'e9dcc3')
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
# ---- animated
def f0(c,t,u):
    q=t-at(0)
    for i,(y,s,sp,d) in enumerate(((610,.62,34,1),(690,.8,-44,-1),(800,.62,28,1))):
        x=(150+i*380+sp*t)%1240-80; ell(c,x-d*110,y+34,80,8,CR,.5); ship(c,x,y,s,[CO,YE,'f08a3c'][i],d)
    lab(c,300,300,'EUROPE',120,CR); lab(c,300,1190,'AFRICA',120,CR)
    k=sm((q-.3)/.5); y0,y1=505,895
    arrow(c,560,700,560,700-190*k,CR,10,k); arrow(c,560,700,560,700+190*k,CR,10,k); lab(c,770,740,'14 KM',120,YE,k)
    # bridge that starts and gives up
    b=sm((q-2.4)/.6); f=sm((q-3.4)/.4)
    for a_,e_ in((455,1),(945,-1)):
        for j in range(int(5*b)): rect(c,300,a_+e_*j*30-(24 if e_<0 else 0)+f*j*e_*0,54,24,'5a6470',1); rect(c,324,a_+e_*j*30-(20 if e_<0 else -4),6,16,YE)
    lab(c,327,770,'?',220*max(.05,f),CO,f)
def f1(c,t,u):
    q=t-at(1); d=sm((q-2.2)/2.4); ship(c,540+20*math.sin(t*.7),300+4*math.sin(t*2),.7)
    y=350+840*d
    line(c,[(540,340),(540,y)],6,YE); poly(c,[(520,y),(560,y),(540,y+34)]); fill(c,YE)
    for i in range(10):
        yy=350+i*93
        if yy<=y+5: line(c,[(540,yy),(570,yy)],5,YE)
    # little submarine with a lamp
    sx,sy=430+10*math.sin(t),max(440,min(y,1010)-10); poly(c,[(sx+50,sy),(sx+210,sy+60),(sx+210,sy-40)]); fill(c,'fff0a8',.25); ell(c,sx,sy,56,30,YE); rect(c,sx-14,sy-46,28,22,YE); ell(c,sx+22,sy-2,14,14,'bfeaf0'); ell(c,sx-58,sy,8,20+6*math.sin(t*30),'c99a1e')
    lab(c,540,205,'%d M DEEP'%(int(round(900*d/10))*10),110,CR,sm((q-1.9)/.3))
def f2(c,t,u):
    q=t-at(2); ship(c,250+12*t%50,300+4*math.sin(t*2),.6)
    for i,t0 in enumerate((.5,1.2)):
        k=sm((q-t0)/.35)
        if k>0: eiffel(c,540,1230-330*i-140*(1-k),330,'d0874f',min(1,k*2)); lab(c,790,1080-330*i,'330 M',84,CR,k)
    k=sm((q-2.6)/.4); arrow(c,540,540,540,540-185*k,YE,10,k); lab(c,790,470,'STILL 240 M',84,YE,k)
    r=np.random.RandomState(3)
    for i in range(8):
        x=(r.uniform(0,1300)+t*r.uniform(30,80))%1300-100; y=r.uniform(480,1120)
        if abs(x-540)>110 : ell(c,x,y,24,10,'ff9f7a',.8); poly(c,[(x-20,y),(x-42,y-12),(x-42,y+12)]); fill(c,'ff9f7a',.8)
def f3(c,t,u):
    q=t-at(3); g=sm((q-.2)/1.4); wob=0 if q<1.7 else 14*math.sin(t*22)*math.exp(-(q-1.7)*1.6); ln=560*g
    for i in range(3):
        x=250+i*290; y0=430; n=20; pts=[(x+wob*(j/n)*2+10*math.sin(j*.7+t*4)*g*(j/n),y0+ (60+ln)*j/n) for j in range(n+1)]
        line(c,pts,34,'b9c4cc'); line(c,pts,12,'8b99a5'); ex,ey=pts[-1]; rect(c,ex-52,ey-6,104,34,CO); ell(c,ex-52,ey+12,18,17,CO); ell(c,ex+60,ey+12,24,17,CO)
    rect(c,-M,392+wob*.4,W+2*M,46,'5a6470'); [rect(c,i*110-40,410+wob*.4,56,8,YE) for i in range(12)]; [line(c,[(i*54-20,392+wob*.4),(i*54-20,366+wob*.4)],6,'5a6470') for i in range(22)]; line(c,[(-M,366+wob*.4),(W+M,366+wob*.4)],6,'5a6470')
    # worried little face on the deck
    for x in(490,580): ell(c,x,340,24,28,'ffffff'); ell(c,x,350,10,13,NV)
    a=sm((q-1.6)/.25); lab(c,540,1210,'TOO DEEP',150,CO,a)
def f4(c,t,u):
    q=t-at(4); X0=50; px=70
    lab(c,540,250,'SKIP THE LEGS?',120,CR,sm((q-.1)/.25))
    k=sm((q-1.0)/.5); a=k; base=640; w=2*px
    x0=540-w/2 if q<4.7 else 540-w/2+(X0-(540-w/2))*sm((q-4.7)/.4); x1=x0+w
    z=1
    for x in(x0,x1): rect(c,x-6,base-130,12,150,CO,a)
    c.new_path(); c.move_to(x0,base-128); c.curve_to(x0+w*.3,base-10,x1-w*.3,base-10,x1,base-128); c.set_line_width(6); c.set_source_rgba(*hx(CO,a)); c.stroke(); line(c,[(x0-40*(q<4.7),base),(x1+40*(q<4.7),base)],10,'5a6470',a)
    for i in range(1,8): x=x0+w*i/8; line(c,[(x,base),(x,base-128+118*math.sin(math.pi*i/8)**.8)],3,CO,a)
    dim(c,x0,x1,base+60,NV,8,a); lab(c,min(540,x0+105) if q>=4.7 else 540,base+205,'2 KM',110,CO,a)
    k=sm((q-5.0)/.8)
    if k>0:
        y=960; rect(c,X0,y,14*px*k,90,'2199a8'); 
        for i in range(int(14*k)): x=X0+i*px; line(c,[(x,y),(x,y+90)],4,CR,.8)
        rect(c,-M,y-20,M+X0,200,'8fbf5f'); rect(c,X0+14*px,y-20,200,200,'e0894f'); lab(c,540,y+255,'14 KM',150,TE,k)
def f5(c,t,u):
    q=t-at(5); s=.98; b=1230
    # tall skyscraper silhouette (828 m)
    k=sm((q-1.3)/.5); H1=828*s*k; x=310
    for w,f in((120,.32),(92,.5),(66,.68),(42,.82),(20,.92),(7,1)): rect(c,x-w/2,b-H1*f,w,H1*f,'e9b7a0' if w%4 else 'f6cdb0')
    for i in range(int(16*k)): rect(c,x-18,b-60-i*42*s,36,5,'8c4a72',.6)
    g=sm((q-.2)/.8); H2=910*s*g; x=740
    for dx in(-62,62): poly(c,[(x+dx*1.25-17,b),(x+dx*1.25+17,b),(x+dx*.75+13,b-H2),(x+dx*.75-13,b-H2)]); fill(c,CO)
    for i in range(1,8):
        f=i/8+.1
        if f<1: hw=62*(1.25-.5*f); rect(c,x-hw,b-H2*f,2*hw,16,'c9463a')
    for d in(-1,1): line(c,[(x+d*46,b-H2+8),(x+d*700,b-H2*.35)],7,CR,.8*g)
    rect(c,-M,b-90,W+2*M,20,'5a6470',g); rect(c,-M,b-4,W+2*M,H,'2a1c4a')
    lab(c,740,270,'910 M',110,YE,sm((q-.8)/.3)); lab(c,300,365,'828 M',90,CR,sm((q-1.7)/.3))
def f6(c,t,u):
    q=t-at(6); r=np.random.RandomState(5)
    for i in range(7): x=(i*210+t*150)%1500-200; ell(c,x,110+40*(i%3),170,60,'4a5a6c'); ell(c,x+90,80+40*(i%3),120,56,'5a6b7d')
    for i in range(26): x=(r.uniform(0,1500)+t*r.uniform(1100,1700))%1500-200; y=r.uniform(190,650); line(c,[(x,y),(x+r.uniform(90,220),y-8)],5,'ffffff',.35)
    sw=16*math.sin(t*5)
    c.new_path(); c.move_to(-M,520)
    for x in range(-M,W+M+1,20): c.line_to(x,520+sw*math.sin(x*.012+t*4))
    c.set_line_width(26); c.set_source_rgba(*hx('d9dee2')); c.stroke()
    for x in(230,850): rect(c,x-14,260,28,560,CO); 
    for a_,b_ in((230,850),): c.new_path(); c.move_to(a_,265); c.curve_to(a_+180,520+sw,b_-180,520+sw,b_,265); c.set_line_width(7); c.set_source_rgba(*hx(CO)); c.stroke()
    line(c,[(230,265),(-M,480)],7,CO); line(c,[(850,265),(W+M,480)],7,CO)
    for i,h_ in enumerate(('2f8f9c','23788a','1a6076','134a61')): curve(c,700+i*85,30-4*i,.009,t*(3-.4*i)*(1 if i%2 else -1)+i,h_)
    for i in range(6): x=(i*230+t*260*(1 if i%2 else -1))%1400-150; y=825+i*44; d=1 if i%2 else -1; arrow(c,x,y,x+110*d,y,'8fe0d6',10,.8)
    k=sm((q-2.7)/.4); curve(c,1095,10,.01,1,'8a4b3c'); curve(c,1130,8,.012,2,'6f3a30'); j=(5*math.sin(t*40) if q>2.7 else 0)
    z=[(480+j,1090),(540,1150),(500+j,1210),(570,1290),(520+j,1380),(600,1500),(540,1640),(620,1800),(590,H+M)]; n=max(2,int(len(z)*k)+1)
    if k>0: line(c,z[:n],26,'2a120e'); line(c,z[:n],10,CO)
    for tx,x,y,t0 in(('CURRENTS',300,800,.7),('WINDS',760,215,1.6),('FAULT LINE',800,1215,2.8)): lab(c,x,y,tx,96,YE,sm((q-t0)/.25))
def f7(c,t,u):
    q=t-at(7); k=sm((q-.3)/1.3); x=880-540*k; y=420; b=smooth(profile(0),x)
    ship(c,x,y-28+4*math.sin(t*2),.8,CO,-1); line(c,[(x,y+14),(x,b)],7,YE); ell(c,x,b,12,12,YE)
    lab(c,860,760,'900 M',110,CR,1-.5*k); lab(c,560,640,'300 M',130,YE,sm((q-1.7)/.3)); arrow(c,760,235,560,235,NV,12,k); lab(c,860,268,'WEST',90,CR,k)
def tun(x): return 955-((x-540)/620)**2*400
def f8(c,t,u):
    q=t-at(8); p=[(x,tun(x)) for x in range(-M,W+M+1,10)]
    c.save(); c.rectangle(-M,-M,W+2*M,H+2*M); c.clip()
    k=sm((q-.6)/2.0); n=max(2,int(len(p)*k)); line(c,p[:n],70,'3a241a'); line(c,p[:n],50,'f6e3bd')
    if k>=1:
        h_=(q-2.5)*400-60
        for i in range(4):
            x=h_-i*96; 
            if x<-M or x>W+M: continue
            a=math.atan2(tun(x+5)-tun(x-5),10); c.save(); c.translate(x,tun(x)); c.rotate(a); rect(c,-44,-17,88,34,CO if i else 'e04a3a'); [rect(c,-34+j*24,-9,16,13,'bfeaf0') for j in range(3)]; c.restore()
    else: x,y=p[n-1]; ell(c,x,y,40,40,YE); [line(c,[(x,y),(x+36*math.cos(t*9+j*1.57),y+36*math.sin(t*9+j*1.57))],7,NV) for j in range(4)]
    c.restore(); ship(c,430+15*math.sin(t*.5),462+4*math.sin(t*2),.8)
    lab(c,540,240,'RAIL TUNNEL PLAN',116,CR,sm((q-1.4)/.3)); a=sm((q-2.8)/.3); line(c,[(560,500),(560,915)],6,YE,a); lab(c,540,1140,'475 M BELOW THE SEA',92,YE,a); lab(c,130,360,'SPAIN',76,CR,a); lab(c,905,360,'MOROCCO',76,CR,a)
def f9(c,t,u):
    q=t-at(9); o=sm((q-2.5)/.5)
    # window
    X,Y,w,h_=110,250,860,680; c.save(); c.new_path(); c.arc(X+70,Y+70,70,math.pi,1.5*math.pi); c.arc(X+w-70,Y+70,70,1.5*math.pi,0); c.arc(X+w-70,Y+h_-70,70,0,.5*math.pi); c.arc(X+70,Y+h_-70,70,.5*math.pi,math.pi); c.close_path(); c.clip()
    if o<1:
        rect(c,X,Y,w,h_,'1b2430')
        for i in range(5): x=X+w-((t*1500+i*300)%1500)+200; rect(c,x,Y+190,150,18,'ffe08a'); glow(c,x+75,Y+200,190,'ffd23f',.35)
        for i in range(8): y=Y+330+i*48; line(c,[(X,y),(X+w,y)],4,'2c3a4a')
    if o>0:
        c.save(); xx=X+w-(w+40)*o; c.rectangle(xx,Y,w+60,h_); c.clip()
        grad(c,Y,Y+h_,[(0,'5cc4e8'),(.7,'fff0c8'),(1,'ffd9a0')]); ell(c,760,Y+170,62,62,YE)
        curve(c,Y+420,50,.005,t*.35,'d98a5a',1,X-20,X+w+20); curve(c,Y+500,30,.008,t*.9,'c26a3a',1,X-20,X+w+20)
        for i in range(5):
            x=X+w-((t*260+i*230)%1150)+120; line(c,[(x,Y+640),(x+10,Y+500)],14,'7a4a2c')
            for b_ in(-2.7,-2.1,-1.5,-.9,-.35): line(c,[(x+10,Y+500),(x+10+66*math.cos(b_),Y+500+44*math.sin(b_)+12)],13,'4f9a4a')
        curve(c,Y+625,8,.01,t*3,'8fbf5f',1,X-20,X+w+20); c.restore()
    c.restore()
    c.new_path(); c.arc(X+70,Y+70,70,math.pi,1.5*math.pi); c.arc(X+w-70,Y+70,70,1.5*math.pi,0); c.arc(X+w-70,Y+h_-70,70,0,.5*math.pi); c.arc(X+70,Y+h_-70,70,.5*math.pi,math.pi); c.close_path(); c.set_line_width(34); c.set_source_rgba(*hx(TE)); c.stroke()
    rect(c,-M,1010,W+2*M,16,TE); rect(c,-M,1026,W+2*M,H,'d8c6a4')
    # passenger seen from behind and a cup on the ledge
    bo=3*math.sin(t*9); c.new_path(); c.move_to(20,1500); c.curve_to(20,1060,130,1020,290,1005); c.curve_to(450,1020,560,1060,560,1500); c.close_path(); fill(c,CO); rect(c,250,950,80,80,'8a5a3c'); ell(c,290,890+bo,88,100,'3a2118'); ell(c,205,900+bo,14,22,'8a5a3c'); ell(c,375,900+bo,14,22,'8a5a3c'); c.new_path(); c.arc(80,1190,60,math.pi,1.5*math.pi); c.arc(500,1190,60,1.5*math.pi,0); c.line_to(560,H+M); c.line_to(20,H+M); c.close_path(); fill(c,TE); rect(c,60,1165,440,10,'35c3c0'); rect(c,700,940+bo*.4,72,72,CR); rect(c,700,962+bo*.4,72,14,CO)
    lab(c,540,185,'HELLO, AFRICA!',108,YE,sm((q-2.8)/.3))
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1.0,1.06,540,700),(1,1.03,540,760),(1,1.02,540,760),(1,1.03,540,700),(1,1.0,540,760),(1,1.03,540,900),(1.02,1.06,540,700),(1,1.03,540,700),(1,1.03,540,800),(1,1.04,540,700)]
FOG=[0]*10
MUTE=set(); FADE_IN={2,4,6,7,9}; FADE_OUT={1,3,5,6,8}
def extra_zoom(s,t): return 0
