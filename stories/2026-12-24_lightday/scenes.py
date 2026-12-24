from lib import *
def mix(a,b,k):
    k=cl(k); return ''.join('%02x'%int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in(0,2,4))
def grad(c,y0,y1,st):
    c.set_source(lg(c,0,y0,0,y1,[(o,h,1) for o,h in st])); c.rectangle(-M,y0,W+2*M,y1-y0+4); c.fill()
def stars(c,n,seed,y1=H+M,a=1):
    r=np.random.RandomState(seed)
    for _ in range(n): c.arc(r.uniform(-M,W+M),r.uniform(-M,y1),r.uniform(1,3.2),0,7); fill(c,r.choice(['eaf2ff','ffe9cf','d9d2ff']),a*r.uniform(.2,.9))
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def blob(c,p,col,a=1):
    n=len(p); c.move_to(*p[0])
    for i in range(n):
        q0,q1,q2,q3=p[(i-1)%n],p[i],p[(i+1)%n],p[(i+2)%n]
        c.curve_to(q1[0]+(q2[0]-q0[0])/6,q1[1]+(q2[1]-q0[1])/6,q2[0]-(q3[0]-q1[0])/6,q2[1]-(q3[1]-q1[1])/6,*q2)
    c.close_path(); fill(c,col,a)
def lab(c,x,y,s,size,col,a=1):
    if a<=0: return
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.text_path(s); c.set_line_join(1); c.set_line_width(size*.12); c.set_source_rgba(*hx('0b0820',.75*a)); c.stroke_preserve(); c.set_source_rgba(*hx(col,a)); c.fill()
def hill(c,y,amp,seed,col,f=1.):
    ph=np.random.RandomState(seed).uniform(0,6,3); c.move_to(-M,H+M)
    for x in range(-M,W+M+20,20): c.line_to(x,y+amp*(math.sin(x*.004*f+ph[0])+.5*math.sin(x*.009*f+ph[1])+.2*math.sin(x*.021*f+ph[2])))
    c.line_to(W+M+20,H+M); c.close_path(); fill(c,col)
def shade(c,x,y,r,a=.75):
    c.save(); c.new_path(); c.arc(x,y,r+1,0,7); c.clip(); g=C.RadialGradient(x-r*.4,y-r*.4,r*.35,x,y,r*1.08); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,.03,.01,.12,a); c.set_source(g); c.paint(); c.restore()
LAND=[[(-330,-150),(-250,-270),(-120,-310),(-60,-240),(-110,-150),(-170,-90),(-150,-30),(-230,-60)],[(-150,10),(-60,20),(0,100),(-40,210),(-90,320),(-130,220),(-170,110)],[(120,-300),(260,-260),(350,-120),(300,-60),(220,-110),(150,-160),(90,-210)],[(110,-90),(220,-70),(280,20),(230,130),(180,230),(130,110),(80,10)]]
def earth(c,x,y,r,rot=0):
    s=r/420; glow(c,x,y,r*1.7,'5ab4ff',.45); ell(c,x,y,r,r,'2673c9'); c.save(); c.new_path(); c.arc(x,y,r,0,7); c.clip()
    for p in LAND: blob(c,[(x+(a+rot)*s,y+b*s) for a,b in p],'62b06a')
    ell(c,x,y-r*.98,r*.6,r*.14,'f4fbff',.95); ell(c,x,y+r*.98,r*.6,r*.13,'f4fbff',.95)
    for a,b,w in((-200,-190,170),(150,160,170),(-60,250,150),(120,-20,130)): ell(c,x+(a+rot*1.5)*s,y+b*s,w*s,20*s,'ffffff',.5)
    c.restore(); shade(c,x,y,r)
def probe(c,x,y,s,rot=0,t=0):
    """space probe, dish facing down-left at rot=0"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    # long boom with cross bracing
    for a,b in(((40,-20),(430,-150)),((44,6),(430,-142))): line(c,[a,b],5,'b9b4c9')
    for i in range(11):
        f=i/11; g=(i+1)/11; line(c,[(40+390*f,-20-130*f),(44+386*g,6-148*g)],3,'8f89a6')
    ell(c,434,-147,13,13,'efe9ff')
    # power generators arm
    line(c,[(-20,-30),(-150,-190)],9,'8f89a6')
    for k in range(3):
        c.save(); c.translate(-105-k*38,-135-k*46); c.rotate(.88); rect(c,-24,-17,50,34,'4a4460'); [rect(c,-22+j*12,-22,5,44,'7b7496') for j in range(4)]; c.restore()
    # instrument arm
    line(c,[(20,-40),(120,-230)],9,'8f89a6'); rect(c,96,-262,58,44,'d9b45a'); ell(c,150,-228,17,17,'2a2440'); ell(c,150,-228,9,9,'7fc8ff')
    # whip antennas
    line(c,[(0,0),(-300,-60)],3,'d8d2ea'); line(c,[(0,0),(90,-330)],3,'d8d2ea')
    # body
    poly(c,[(-80,-62),(80,-62),(98,-12),(80,38),(-80,38),(-98,-12)]); c.set_source(lg(c,-98,0,98,0,[(0,'8a6a24',1),(.45,'f2cf72',1),(1,'7a5a1e',1)])); c.fill()
    for k in(-48,-16,16,48): rect(c,k-1.5,-62,3,100,'5a4214',.8)
    ell(c,56,-14,26,26,'ffd75e'); ell(c,56,-14,18,18,'d9a92e'); ell(c,56,-14,5,5,'6a4a10')
    # dish
    c.save(); c.translate(0,88); line(c,[(-60,-50),(-90,0)],7,'8f89a6'); line(c,[(60,-50),(90,0)],7,'8f89a6')
    c.move_to(-205,30); c.curve_to(-170,-62,170,-62,205,30); c.close_path(); c.set_source(lg(c,-205,0,205,0,[(0,'c9c4da',1),(.4,'ffffff',1),(1,'8d87a6',1)])); c.fill()
    ell(c,0,30,205,46,'e9e5f5'); ell(c,0,34,180,36,'b8b2cc')
    for q in(-120,0,120): line(c,[(q,34 if q else 60),(0,128)],5,'efeaff')
    ell(c,0,130,24,13,'f6f2ff'); c.restore(); c.restore()
def dash(c,p,q,col,a=.5,w=5):
    c.save(); c.set_dash([6,24]); c.set_line_cap(1); c.move_to(*p); c.line_to(*q); c.set_line_width(w); c.set_source_rgba(*hx(col,a)); c.stroke(); c.restore()
def pulse(c,p,q,k,col='ffe07a',r=1):
    if not 0<k<1: return
    for i in range(10):
        f=max(0,k-i*.018); x,y=p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f; ell(c,x,y,(17-i*1.5)*r,(17-i*1.5)*r,col,.9*(1-i/10))
    x,y=p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k; glow(c,x,y,110*r,col,.8)
def space(c,a,b,d,seed,gx,gy,gc):
    grad(c,-M,H+M,[(0,a),(.5,b),(1,d)]); glow(c,gx,gy,900,gc,.3); stars(c,260,seed)
# backgrounds
def b0(c): space(c,'0c0926','2a1a5a','120c34',1,800,500,'b05ad0')
def b1(c): space(c,'100a2c','3a1c58','0c0824',2,300,900,'ff7a8a')
def b2(c): space(c,'06122e','14386a','081230',3,540,700,'4aa0ff')
def b3(c): space(c,'2a0c1c','5a2030','1a0a24',4,540,250,'ff8a3a')
def b4(c): space(c,'080a24','1c2460','0a1030',5,540,600,'6a7aff')
def b5(c): space(c,'0a1a2c','0f4a58','08162a',6,540,700,'3ad0c0')
def b6(c):
    grad(c,-M,1420,[(0,'f0a878'),(1,'d97f62')])
    for i in range(-1,8):
        for j in range(16): rect(c,i*160+(j%2)*80-60,j*92-60,152,84,'f7bd90',.35)
    grad(c,1420,H+M,[(0,'7a4038'),(1,'4a2430')]); rect(c,-M,1405,W+2*M,20,'f4d9b8')
    # fridge body + interior
    c.rectangle(170,170,560,1250); c.set_source(lg(c,170,0,730,0,[(0,'cfe6e0',1),(.6,'f4fffb',1),(1,'b8d4d0',1)])); c.fill()
    rect(c,212,215,476,1140,'dfeef0'); 
def b7(c):
    grad(c,-M,1300,[(0,'1a1448'),(.45,'6a3a86'),(.8,'f08a7a'),(1,'ffc98a')]); stars(c,130,8,700,.8); hill(c,1060,46,3,'7a4468'); hill(c,1140,34,5,'56305a'); hill(c,1230,16,9,'33204a')
def b8(c): space(c,'160a30','4a2464','140a2c',9,540,720,'ffc24a')
def b9(c): space(c,'0a1030','253a80','0c1234',10,540,600,'ffcf7a')
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
# animated
def f0(c,t,u):
    E=(230,1070); V=(730,560); k=(t-.35)/4.6
    dash(c,(330,975),(655,650),'cfc4ff',.55); earth(c,E[0],E[1],185,20*u); probe(c,V[0]+6*math.sin(t),V[1]+8*math.sin(t*1.3),1.0,.72,t)
    pulse(c,(330,975),(655,650),cl(k),r=1.3)
    lab(c,650,1130,'DEC 24',120,'9fe0ff',sm(t/.25)); lab(c,330,350,'DEC 25',120,'ffe07a',sm((t-4.5)/.3))
def f1(c,t,u):
    q=t-starts[1]; r=250-60*u; x,y=235-40*u,1010; glow(c,x,y,r*1.7,'ffb070',.35); ell(c,x,y,r,r,'e8b27e'); c.save(); c.new_path(); c.arc(x,y,r,0,7); c.clip()
    for i,(yy,h_,k) in enumerate(((-.75,.14,'c47d56'),(-.42,.12,'f5dcb4'),(-.12,.2,'b8674a'),(.25,.12,'f5dcb4'),(.52,.18,'c98a5e'))): ell(c,x,y+yy*r,r*1.2,h_*r*.8,k,.85)
    ell(c,x+.3*r,y+.3*r,r*.24,r*.12,'a84a3a'); c.restore(); shade(c,x,y,r)
    probe(c,520+30*u,640-20*u,1.35,.35+.12*u,t); lab(c,540,215,'LAUNCHED 1977',110,'ffe07a',sm((t-at(1)-2.2)/.35))
def f2(c,t,u):
    q=t-at(2); earth(c,300,960,215,25*u); ell(c,810,470,105,105,'d6d2cc')
    for dx,dy,r in((-40,-25,25),(30,-45,15),(25,35,30),(-35,45,14),(65,-5,12)): ell(c,810+dx,470+dy,r,r,'aaa49e')
    shade(c,810,470,105,.55); a,b=(740,565),(450,800); dash(c,a,b,'bfe0ff',.5)
    for s in(.3,2.6,4.3): pulse(c,a,b,(q-s)/1.28,'fff2b0',1.2)
    lab(c,540,300,'1.3 SECONDS',120,'fff2b0',sm((q-3.6)/.3))
def f3(c,t,u):
    q=t-at(3); glow(c,540,140,1000,'ffb03a',.7); ell(c,540,120,330,330,'ffcf4a'); ell(c,540,120,290,290,'ffe88a',.8)
    for i in range(18): b=i*.349+t*.15; r=395+22*math.sin(t*3+i); line(c,[(540+355*math.cos(b),120+355*math.sin(b)),(540+r*math.cos(b),120+r*math.sin(b))],9,'ffd76a',.7)
    dash(c,(540,520),(540,1010),'ffd8a0',.5); earth(c,540,1100,78); pulse(c,(540,520),(540,1010),(q+.2)/2.4,'fff2b0',1.2); lab(c,790,800,'8 MINUTES',100,'fff2b0',sm((q-.9)/.3))
def f4(c,t,u):
    q=t-at(4); earth(c,190,1130,75); A=(235,1070); B=(735,540); k=sm((q-.4)/4.3); x,y=A[0]+(B[0]-A[0])*k,A[1]+(B[1]-A[1])*k
    line(c,[A,(x,y)],10,'ffe07a',.85); glow(c,x,y,150,'ffe07a',.6*(1-.6*sm((q-4.7)/.4)))
    for i in range(1,24):
        f=i/24
        if f<k: px,py=A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f; line(c,[(px-14,py-13),(px+14,py+13)],5,'ffffff',.8)
    probe(c,790,470,.85,.74,t); lab(c,330,330,'NOV 2026',110,'9fe0ff',sm((q-.7)/.3)); a=sm((q-4.7)/.3); lab(c,740,960,'24 HOURS',120,'ffe07a',a); lab(c,740,1070,'AT LIGHT SPEED',62,'fff6e0',a)
def f5(c,t,u):
    q=t-at(5); k=sm(q/1.5); n=int(16.1e9*k); n=n if k<1 else 16100000000
    lab(c,540,760,f'{n:,}',150,'ffe07a'); lab(c,540,930,'MILES AWAY',130,'d8fff6',sm((q-.8)/.3)); probe(c,560,440,.62,.5+.05*math.sin(t),t)
    r=np.random.RandomState(4)
    for i in range(34):
        y=(r.uniform(0,2000)+t*r.uniform(700,1500))%2100-80; x=r.uniform(0,W)
        if abs(x-540)>330 or y>1000: line(c,[(x,y),(x,y+70)],3,'c8fff4',.35)
def f6(c,t,u):
    q=t-at(6); on=sm((q-.35)/.15); op=sm((q-.1)/.5)
    c.save(); c.rectangle(212,215,476,1140); c.clip(); rect(c,212,215,476,1140,'233044',.82*(1-on)); glow(c,450,330,1000,'ffe9a0',.85*on)
    for y in(620,860,1110): rect(c,212,y,476,12,'8fb4ba'); 
    # food
    rect(c,250,470,90,150,'f4f8ff'); poly(c,[(250,470),(295,425),(340,470)]); fill(c,'5aa0e0'); rect(c,250,520,90,40,'5aa0e0')
    for i in range(3): ell(c,455+i*72,585,34,34,['e2553f','8cc04a','e2553f'][i]); line(c,[(455+i*72,553),(460+i*72,535)],5,'5a3a20')
    poly(c,[(260,858),(480,858),(480,770)]); fill(c,'f7c53a'); [ell(c,x,y,r,r,'d99a1e') for x,y,r in((400,835,12),(450,815,9),(350,845,7))]
    rect(c,545,740,70,120,'d9503a'); rect(c,555,715,50,28,'f4e6c8'); ell(c,330,1070,70,40,'e98a3a'); ell(c,460,1070,62,40,'62a84a'); ell(c,590,1070,60,40,'b04a7a')
    c.restore()
    rect(c,425,215,50,34,'8a8fa0'); glow(c,450,300,240,'fff2b0',on); ell(c,450,296,44,52,mix('8a93a0','fffbe0',on)); 
    # open door
    poly(c,[(730,170),(730+215*op,120),(730+215*op,1480),(730,1420)]); fill(c,'a9cbc6'); 
    if op>.4:
        for y in(520,850,1180): poly(c,[(745,y),(720+200*op,y+12),(720+200*op,y+70),(745,y+52)]); fill(c,'e8f6f2')
        rect(c,785,400,54,125,'f2b84a'); rect(c,797,370,30,34,'c4452d'); rect(c,860,745,46,115,'5a9a4a'); rect(c,870,715,26,32,'e8e0c8')
    a=sm((q-2.0)/.3); lab(c,450,425,'ABOUT 22 WATTS',70,'fff6c8',a)
def f7(c,t,u):
    q=t-starts[7]
    for i in range(6):
        d=((t*.32+i/6)%1); x,y=950-350*d,170+330*d; c.save(); c.translate(x,y); c.rotate(math.pi*.75); c.new_path(); c.arc(-60,0,110+20*d,-.5,.5); c.set_line_width(9); c.set_source_rgba(*hx('ffe07a',.85*math.sin(math.pi*d))); c.stroke(); c.restore()
    ell(c,960,150,7,7,'ffffff'); glow(c,960,150,70,'ffffff',.7)
    # support building
    poly(c,[(290,1220),(400,850),(520,850),(640,1220)]); fill(c,'e6dcea'); poly(c,[(470,850),(520,850),(640,1220),(520,1220)]); fill(c,'a892b8'); 
    for a,b in(((345,1040),(575,1040)),((345,1040),(520,860)),((575,1040),(400,860))): line(c,[a,b],8,'7a6690')
    rect(c,240,1190,450,60,'c9b8d4'); [rect(c,270+i*70,1205,36,24,'ffd98a') for i in range(6)]
    c.save(); c.translate(460,770); c.rotate(.75)
    rect(c,-45,20,90,110,'b6a4c6'); c.move_to(-350,-90); c.curve_to(-250,90,250,90,350,-90); c.close_path(); c.set_source(lg(c,-350,0,350,0,[(0,'fff6f2',1),(.5,'e4d6ea',1),(1,'9a84b0',1)])); c.fill()
    ell(c,0,-90,350,66,'f8f0f6'); ell(c,0,-84,320,52,'cbbad8')
    for a in(-200,200,0): line(c,[(a,-88 if a else -40),(0,-300)],9,'fffaf6')
    ell(c,0,-300,40,20,'fffaf6'); glow(c,0,-300,150,'ffe07a',.35+.35*math.sin(t*4)**2); c.restore()
    # people for scale
    for x in(800,850): ell(c,x,1196,8,9,'1c1230'); rect(c,x-8,1206,16,34,'1c1230')
WD=[('HELLO',200,300),('HOLA',850,330),('BONJOUR',240,1160),('CIAO',900,1130),('HEJ',540,235),('NAMASTE',560,1225)]
def f8(c,t,u):
    q=t-at(8); x,y,R=540,720,335; glow(c,x,y,640,'ffc24a',.5); ell(c,x,y,R,R,'9a6a14'); ell(c,x,y,R-8,R-8,'e8b83e')
    for i in range(22): c.new_path(); c.arc(x,y,120+i*9.4,0,7); c.set_line_width(2.2); c.set_source_rgba(*hx('8a5a0c',.55)); c.stroke()
    for k in range(2):
        b=t*.9+k*math.pi
        for j in range(7): c.new_path(); c.move_to(x,y); c.arc(x,y,R-10,b-.05*(7-j),b+.05*(7-j)); c.close_path(); fill(c,'fff6c0',.085)
    ell(c,x,y,106,106,'fbe08a'); ell(c,x,y,96,96,'d99e2a'); b=t*.9; ell(c,x+66*math.cos(b),y+66*math.sin(b),9,9,'fff6c0'); ell(c,x,y,15,15,'2a1440')
    for i,(w,a,d) in enumerate(WD): k=sm((q-1.7-i*.3)/.3); lab(c,a,d+8*math.sin(t*1.6+i),w,84,['ffe9a8','9fe0ff','ffb0c0'][i%3],k)
def card(c,x,y,n,tag,k,col):
    if k<=0: return
    c.save(); c.translate(x,y); s=.7+.3*k; c.scale(s,s); rect(c,-128,-150,270,322,'050818',.35*k); rect(c,-140,-160,280,320,'fff8ea',k); rect(c,-140,-160,280,78,col,k)
    c.select_font_face(CAPF)
    for tx,yy,sz,cc in(('DEC',-100,58,'ffffff'),(str(n),108,190,'2a2050')): c.set_font_size(sz); e=c.text_extents(tx); c.move_to(-e[2]/2-e[0],yy); c.set_source_rgba(*hx(cc,k)); c.show_text(tx); c.new_path()
    c.restore(); lab(c,x,y+232,tag,53,'fff6e0',k)
def f9(c,t,u):
    a=at(9); b=at(10); E=(190,1130); V=(840,330); p,q_=(262,1045),(770,420)
    dash(c,(262,1045),(770,420),'cfd8ff',.35); earth(c,170,1150,125,20*u); probe(c,860,300,.62,.74,t)
    pulse(c,p,q_,(t-a-.3)/2.4,'9fe0ff',1.2); pulse(c,q_,p,(t-b-.9)/3.4,'ffe07a',1.4)
    card(c,200,640,24,'YOU SAY HI',sm((t-a-.1)/.3),'3a86d0'); card(c,540,640,25,'IT HEARS YOU',sm((t-a-2.4)/.3),'8a5ad0'); card(c,880,640,26,'REPLY ARRIVES',sm((t-b-4.0)/.3),'e0564a')
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1.02,1.07,540,760),(1,1.06,540,700),(1,1.04,540,760),(1,1.03,540,760),(1,1.03,540,760),(1,1.05,540,760),(1.0,1.06,450,500),(1,1.05,500,760),(1,1.05,540,720),(1,1.03,540,740)]
FOG=[0]*10
MUTE=set(); FADE_IN={1,2,4,6,7,8,9}; FADE_OUT={0,1,3,5,6,7,8}
def extra_zoom(s,t): return 0
