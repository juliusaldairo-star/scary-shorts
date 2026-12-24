from lib import *
GOLD,BLUE,GREEN='ffc24a','3f7bff','3fe08a'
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
def snow(c,t,n,seed,col='ffffff',a=.7,y1=H):
    r=np.random.RandomState(seed)
    for _ in range(n):
        x,y,v,s=r.uniform(-M,W+M),r.uniform(0,y1),r.uniform(50,150),r.uniform(2,6)
        c.arc(x+22*math.sin(t*.8+y),(y+v*t)%y1,s,0,7); fill(c,col,a*r.uniform(.3,1))
def antler(c,d,col,w=1):
    def curve(p,th):
        c.set_line_cap(1); c.set_line_width(th*w); c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_source_rgba(*hx(col)); c.stroke()
    curve([(d*48,-118),(d*120,-210),(d*270,-260),(d*250,-430)],24); curve([(d*250,-430),(d*245,-500),(d*215,-540),(d*170,-575)],17)
    curve([(d*250,-430),(d*280,-480),(d*300,-520),(d*290,-570)],15); curve([(d*247,-400),(d*300,-430),(d*340,-450),(d*350,-500)],14)
    curve([(d*188,-268),(d*250,-270),(d*300,-290),(d*318,-345)],14); curve([(d*85,-165),(d*80,-215),(d*62,-250),(d*28,-285)],15); curve([(d*75,-205),(d*92,-235),(d*98,-265),(d*90,-295)],12)
def face(c,x,y,s,eye,k,t,coat=('5b4a45','85706a','b9a9a3'),ant='a98d70',mane='d9d3d6'):
    """front view; eye = glow colour, k = glow strength"""
    c.save(); c.translate(x,y); c.scale(s,s)
    r=np.random.RandomState(3)
    blob(c,[(-150,110),(-260,420),(-370,1300),(370,1300),(260,420),(150,110)],mix(coat[0],'000000',.25))
    blob(c,[(-110,190),(-175,420),(-185,640),(0,760),(185,640),(175,420),(110,190)],mane)
    for _ in range(90):
        a,b=r.uniform(-165,165),r.uniform(300,660); line(c,[(a,b),(a*1.04+r.uniform(-8,8),b+r.uniform(35,80))],4,mix(mane,coat[1],r.uniform(.15,.6)),.6)
    for d in(-1,1): antler(c,d,mix(ant,'000000',.35),1.25); antler(c,d,ant,.85)
    e=.06*math.sin(t*1.7)+(.22*max(0,math.sin(t*1.1))**12)
    for d in(-1,1):
        c.save(); c.translate(d*112,-72); c.rotate(d*(.18+e)); blob(c,[(0,-26),(d*90,-52),(d*175,-20),(d*95,34),(0,28)],coat[0]); blob(c,[(d*22,-10),(d*90,-30),(d*150,-14),(d*88,16),(d*22,12)],mix(coat[1],'e8c8c0',.35)); c.restore()
    blob(c,[(0,-150),(78,-132),(128,-60),(122,30),(92,130),(84,215),(92,275),(62,335),(0,352),(-62,335),(-92,275),(-84,215),(-92,130),(-122,30),(-128,-60),(-78,-132)],coat[1])
    blob(c,[(0,-140),(52,-110),(44,20),(48,150),(40,220),(0,235),(-40,220),(-48,150),(-44,20),(-52,-110)],mix(coat[1],coat[0],.75))
    blob(c,[(0,190),(62,205),(84,262),(56,326),(0,344),(-56,326),(-84,262),(-62,205)],coat[2])
    blob(c,[(0,216),(44,222),(56,250),(30,280),(0,288),(-30,280),(-56,250),(-44,222)],'2a2226')
    for d in(-1,1): ell(c,d*30,250,11,8,'0c090b',1,d*.5)
    line(c,[(0,288),(0,306)],5,'4a3c3c'); line(c,[(-36,318),(0,306),(36,318)],5,'4a3c3c')
    for _ in range(26):
        a,b=r.uniform(-36,36),r.uniform(-135,-60); line(c,[(a,b),(a*1.1,b-26)],4,mix(coat[0],coat[1],r.uniform(0,.8)),.8)
    bl=1-(1 if (t%4.3)>4.17 else 0)*.92
    for d in(-1,1):
        ell(c,d*92,-12,40,33*max(bl,.2),mix(coat[0],'000000',.35),1,d*.35); ell(c,d*92,-12,31,27*bl,'0a0a10')
        if k>0 and bl>.5:
            glow(c,d*92,-12,170,eye,.75*k); ell(c,d*92,-12,28,25,eye,k); ell(c,d*92,-12,15,14,mix(eye,'ffffff',.55),k)
        if bl>.5: ell(c,d*92+10,-22,5,5,'ffffff',.95)
    c.restore()
def deer(c,x,y,s,col,lt=None,ant=None,graze=0,ph=0,flip=1,eye=None):
    """side view facing right, y = ground"""
    lt=lt or col; ant=ant or col; c.save(); c.translate(x,y); c.scale(s*flip,s)
    for lx,o in((-118,.4),(92,2.2)): k=7*math.sin(ph+o); line(c,[(lx,-170),(lx+4+k,-85),(lx-6+k*2,-2)],17,mix(col,'000000',.3))
    for lx,o in((-140,0),(112,1.4)): k=7*math.sin(ph+o); line(c,[(lx,-180),(lx+k,-88),(lx-8+k*2,-2)],20,col); line(c,[(lx-10+k*2,-3),(lx+8+k*2,-3)],13,mix(col,'000000',.5))
    blob(c,[(-175,-262),(-90,-292),(30,-280),(120,-300),(165,-235),(120,-160),(0,-138),(-110,-148),(-172,-190)],col)
    blob(c,[(-186,-262),(-170,-268),(-172,-215),(-192,-222)],lt)
    hx_,hy=(262,-385) if not graze else (285,-120)
    blob(c,[(85,-292),(150,-330 if not graze else -290),(hx_-42,hy-32),(hx_+4,hy+34),(178,-225),(118,-190)],lt)
    c.save(); c.translate(hx_-18,hy); c.rotate(.28 if not graze else 1.0)
    blob(c,[(-40,-32),(20,-38),(70,-16),(112,-8),(122,14),(98,30),(40,32),(-30,36)],col); blob(c,[(-26,-24),(-78,-52),(-88,-30),(-36,-6)],col)
    if eye: glow(c,24,-12,46,eye,.8); ell(c,24,-12,8,7,eye)
    for q,w in(([(-10,-34),(-60,-100),(-110,-170),(-50,-262)],13),([(-72,-160),(-100,-215),(-120,-235),(-112,-268)],9),([(0,-34),(10,-80),(30,-96),(62,-104)],10),([(-30,-66),(-70,-70),(-100,-78),(-122,-108)],8),([(-60,-235),(-30,-245),(-10,-268),(-8,-292)],8)):
        c.set_line_cap(1); c.set_line_width(w); c.move_to(*q[0]); c.curve_to(*q[1],*q[2],*q[3]); c.set_source_rgba(*hx(ant)); c.stroke()
    c.restore(); c.restore()
# --- backgrounds
def b0(c):
    grad(c,-M,1250,[(0,'0a0b2c'),(.55,'2a2468'),(1,'6a55a8')]); stars(c,190,900,1); hill(c,980,60,2,'3b3480'); hill(c,1090,45,5,'5a50a0')
    hill(c,1270,30,8,'c4c0ea'); r=np.random.RandomState(4)
    for x in(-20,90,170,905,1000,1090): pine(c,x,1290+r.uniform(-20,30),r.uniform(330,560),'1b1848',r)
def b1(c):
    grad(c,-M,980,[(0,'ff9d5c'),(.5,'ffc777'),(1,'fff0b8')]); glow(c,760,800,620,'fff6d0',.9); c.arc(760,800,95,0,7); fill(c,'fffbe6')
    hill(c,900,50,3,'c98a4e'); hill(c,1000,35,6,'8f8a3c'); hill(c,1130,26,9,'6b7d2c'); hill(c,1320,20,12,'4d6424'); r=np.random.RandomState(5)
    for _ in range(260):
        y=r.uniform(1170,H); x=r.uniform(-M,W+M); k=(y-1100)/800; line(c,[(x,y),(x+r.uniform(-8,8),y-20-30*k)],2+3*k,'a5a942',.6)
        if r.rand()<.4: c.arc(x,y-24-30*k,5+7*k,0,7); fill(c,r.choice(['fff3c4','ffb0a0','ffd84a']))
def b2(c):
    grad(c,-M,H+M,[(0,'0d3b46'),(.5,'14606a'),(1,'0a2e38')]); glow(c,540,760,900,'3fb7b0',.3)
def b3(c):
    grad(c,-M,H+M,[(0,'1a0f33'),(.45,'4a1f5c'),(.75,'93385f'),(1,'2a1230')]); stars(c,90,700,7,.8); c.arc(800,360,105,0,7); fill(c,'ffe9c9'); glow(c,800,360,430,'ffd9a0',.35)
    r=np.random.RandomState(9)
    for x,w,h in((-80,260,560),(200,190,430),(400,230,640),(650,170,400),(830,330,560)):
        rect(c,x,1240-h,w,h+40,'26123a')
        for i in range(int(w/62)):
            for j in range(int(h/95)):
                if r.rand()<.3: rect(c,x+22+i*60,1240-h+34+j*92,28,42,'ffb45e',.75)
    rect(c,-M,1120,W+2*M,H,'3c2140'); rect(c,-M,1108,W+2*M,30,'5d3658')
    for j in range(10):
        for i in range(-1,9): c.rectangle(i*150+(j%2)*75,1146+j*86,142,78); fill(c,'4a2a4c',.8)
def b4(c):
    grad(c,-M,1040,[(0,'06143d'),(.5,'0f3a86'),(.85,'3f7fd0'),(1,'9cc4ee')])
    stars(c,80,520,3,.7); hill(c,960,70,4,'2c5fae'); hill(c,1050,40,7,'5d8fd2')
def b5(c):
    grad(c,-M,H+M,[(0,'1b1440'),(.5,'2f2266'),(1,'120d2c')]); glow(c,540,480,700,'7a5fd0',.3)
def b6(c): grad(c,-M,H+M,[(0,'050716'),(.5,'0b1236'),(1,'050716')])
def b7(c):
    grad(c,-M,1000,[(0,'2a4d78'),(.6,'6f9cc4'),(1,'c9ddec')]); hill(c,820,70,6,'93b4d2'); hill(c,930,40,3,'bcd2e6'); r=np.random.RandomState(8)
    for _ in range(15): pine(c,r.uniform(-60,W+60),930+r.uniform(-20,30),r.uniform(90,190),'4d7299',r)
    hill(c,1080,24,10,'e6eff8'); hill(c,1330,24,13,'d2e0ee')
def b8(c):
    grad(c,-M,1000,[(0,'160f2e'),(.45,'4a2748'),(.8,'c0603a'),(1,'ffab55')]); glow(c,540,950,900,'ffb04a',.55)
    hill(c,840,60,2,'3a2140'); r=np.random.RandomState(12)
    for i in range(34):
        x=-70+i*36+r.uniform(-8,8); h=r.uniform(50,190)*(1-.35*abs(x-540)/620); rect(c,x,985-h,34,h+30,'24152c')
        for _ in range(int(h/16)): rect(c,x+r.choice([6,20]),985-h+8+r.uniform(0,h-10),8,9,r.choice(['ffd98a','ffb347','fff2c9']),.95)
    rect(c,-M,1000,W+2*M,150,'5a3040')
    for _ in range(140):
        x,y=r.uniform(-M,W+M),r.uniform(1005,1140); line(c,[(x,y),(x+r.uniform(14,60),y)],3,'ffc06a',r.uniform(.15,.7))
    hill(c,1130,16,15,'a5809a'); hill(c,1330,18,16,'8b6888')
def b9(c):
    grad(c,-M,1330,[(0,'2a1430'),(.5,'6d2f48'),(1,'e08a4a')]); stars(c,50,500,1,.6); r=np.random.RandomState(3)
    for _ in range(60):
        x,y,q=r.uniform(-M,W+M),r.uniform(800,1180),r.uniform(16,46); c.arc(x,y,q,0,7); fill(c,r.choice(['ffd27a','ffab55','fff0c0']),r.uniform(.12,.4))
    hill(c,1260,24,8,'c9a0a8')
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
# --- animated foreground
def f0(c,t,u):
    face(c,540,740,1.12,BLUE,sm((t-1.0)/1.2) if t<30 else 1,t); snow(c,t,70,4)
def f1(c,t,u):
    deer(c,170,1180,.55,'9a6d45','d9b88c','7a5636',1,t*1.5); deer(c,985,1075,.26,'9a6d45','d9b88c','7a5636',0,t*1.5+1,-1)
    deer(c,500,1235,1.3,'7d5636','e0c39a','5f412a',0,t*1.4,1,GOLD)
    r=np.random.RandomState(2)
    for _ in range(26):
        x,y=r.uniform(0,W),r.uniform(500,1500); c.arc(x+30*math.sin(t+y),y-20*math.sin(t*.7+x),4,0,7); fill(c,'fff7d8',.7)
def f2(c,t,u):
    X,Y,R=590,740,330; tt=t-starts[2]; m=sm((t-at(2)-2.1)/.5)
    ell(c,X,Y,R+16,R+16,'f3e7da'); ell(c,X,Y,R-8,R-8,'8fd0d4'); ell(c,X,Y,R-30,R-30,'bfe8e6')
    c.arc(X,Y,R-18,-1.15,1.15); c.set_line_width(26); c.set_source_rgba(*hx('e98a86')); c.stroke()            # retina
    col=mix(GOLD,BLUE,.5+.5*math.sin((t-at(2)-2.6)*1.6-1.2))
    ell(c,X-R-4,Y,76,150,'d4f2f4',.85); rect(c,X-R+42,Y-190,26,112,'7a5a3a'); rect(c,X-R+42,Y+78,26,112,'7a5a3a'); ell(c,X-R+100,Y,46,100,'f4fdff',.95)
    # light in, bounce out
    p=(tt*.9)%1.0
    for yy in(-34,0,34):
        line(c,[(-40,Y+yy*1.5),(X-R+100,Y+yy)],7,'fff6d0',.55); line(c,[(X-R+100,Y+yy),(X+R-24,Y-yy*2)],7,'fff6d0',.55)
        x=-40+p*(X+R); c.arc(min(x,X+R-30),Y+(yy*1.3 if x<X-R+100 else yy-3*yy*cl((x-X+R-100)/(2*R-130))),11,0,7); fill(c,'ffffff')
    if m>0:
        glow(c,X+R-10,Y,330,col,.65*m); c.arc(X,Y,R+4,-1.0*m,1.0*m); c.set_line_cap(1); c.set_line_width(26); c.set_source_rgba(*hx(col)); c.stroke()
        c.select_font_face(CAPF); c.set_font_size(74); e=c.text_extents('MIRROR'); c.move_to(780-e[2]/2,310); c.set_source_rgba(*hx('ffffff',m)); c.show_text('MIRROR'); c.new_path()
        line(c,[(790,335),(845,455)],7,'ffffff',m)
    snow(c,t,18,2,'bff3ee',.3)
def f3(c,t,u):
    k=sm((t-at(3)-.9)/.5); tw=.12*math.sin(t*2); K='140a1c'
    c.set_line_cap(1); c.set_line_width(46); c.move_to(650,1090); c.curve_to(860,1120,880,960,820+60*tw*4,860); c.set_source_rgba(*hx(K)); c.stroke()
    blob(c,[(430,1115),(395,960),(430,800),(540,740),(650,800),(685,960),(650,1115)],K); ell(c,470,1108,58,26,K); ell(c,610,1108,58,26,K)
    poly(c,[(395,640),(392,470),(510,560)]); fill(c,K); poly(c,[(685,640),(688,470),(570,560)]); fill(c,K); ell(c,540,665,160,130,K)
    for d in(-1,1):
        poly(c,[(540+d*128,590),(540+d*130,510),(540+d*70,562)]); fill(c,'5d3058')
        ell(c,540+d*66,655,36,31,'33203c')
        if k>0: glow(c,540+d*66,655,190,'b8ff6a',.6*k); ell(c,540+d*66,655,35,30,'d2ff8a',k); ell(c,540+d*66,655,9,25,K,k)
        for j in(-1,0,1): line(c,[(540+d*50,722+j*6),(540+d*200,715+j*24)],3,'8a6a90',.8)
    poly(c,[(526,700),(554,700),(540,716)]); fill(c,'c77a90')
def f4(c,t,u):
    q=cl((t-starts[4])/3.2); y=850+330*sm(q)
    c.save(); c.rectangle(-M,-M,W+2*M,1010+M); c.clip(); glow(c,540,y,520,'ffb867',.8*(1-sm(q))); c.arc(540,y,92,0,7); fill(c,'ffe2a6'); c.restore()
    hill(c,985,34,4,'3c70bf'); d=sm((t-at(6)+.3)/1.2); rect(c,-M,-M,W+2*M,H+2*M,'0b2f92',.05+.25*d)
    hill(c,1130,26,11,'a9c8f0')
    for x,yy,s,g,f in((120,1160,.38,1,1),(390,1175,.46,0,1),(650,1165,.42,0,1),(955,1180,.4,1,-1)): deer(c,x+18*u,yy,s,'10264f',None,None,g,t*2+x,f)
    hill(c,1330,18,14,'7fa8de'); snow(c,t,60,6,'e6f1ff',.7)
def f5(c,t,u):
    p=sm((t-at(7)-.5)/2.2); q=sm((t-at(8)-.2)/2.2)
    ell(c,540,430,250,190,'f1ebf5'); ell(c,540,430,182,182,'6d4b34'); ell(c,540,430,176,176,'93683f')
    r=np.random.RandomState(1)
    for i in range(60): a=i/60*6.283; line(c,[(540+90*math.cos(a),430+90*math.sin(a)),(540+170*math.cos(a),430+170*math.sin(a))],4,'c0915a',.6)
    R=62+100*p; ell(c,540,430,120+40*p,R,'08060f'); col=mix(GOLD,BLUE,q); glow(c,540,430,R*1.5,col,.65*p); ell(c,590,370,20,16,'ffffff',.9)
    for d in(-1,1):                                     # pressure arrows
        for yy in(330,430,530):
            x=540+d*(300+14*math.sin(t*5)); a=sm((t-at(7)-2.8)/.5)
            line(c,[(x+d*120,yy),(x,yy)],13,'ff8fa8',a); line(c,[(x+d*34,yy-28),(x,yy),(x+d*34,yy+28)],13,'ff8fa8',a)
    g=68-34*q; y0=970
    a=.25+.75*sm((t-at(7)-2.6)/.8); glow(c,540,y0,520,col,.4*a)
    for j in range(-3,4):
        for i in range(-7,8):
            x=540+(i+(j%2)*.5)*g*1.1+0; y=y0+j*g*.95
            if abs(x-540)<470: ell(c,x,y,15,15,mix(col,'000000',.35),a); ell(c,x,y,11,11,mix(col,'ffffff',.25),a)
def f6(c,t,u):
    k=t-at(9); n=int(1000*sm((k-1.9)/2.2)); 
    ell(c,540,250,17,17,GOLD); glow(c,540,250,110,GOLD,.7)
    c.select_font_face(CAPF); c.set_font_size(58)
    def lab(x,y,s,col): e=c.text_extents(s); c.move_to(x-e[2]/2,y); c.set_source_rgba(*hx(col)); c.show_text(s); c.new_path()
    lab(540,185,'SUMMER',GOLD)
    if 1:
        lab(540,385,'WINTER','8fb4ff')
        for i in range(1000): c.arc(540+(i%40-19.5)*22.5,440+(i//40)*32,6,0,7); fill(c,'26345f')
        glow(c,540,800,760,BLUE,.45*n/1000)
        for i in range(n):
            x=540+(i%40-19.5)*22.5; y=440+(i//40)*32; f=.75+.25*math.sin(t*4+i*2.4); c.arc(x,y,8,0,7); fill(c,mix(BLUE,'cfe0ff',f*.8))
def f7(c,t,u):
    x=330+150*u; y=1160; K='2b3446'; ph=t*4.2; c.save(); c.translate(x,y); c.scale(1.25,1.25)
    for lx,o in((-112,1.6),(78,4.7)): a=30*math.sin(ph+o); line(c,[(lx,-120),(lx+a*.4,-62),(lx+a,-4)],19,'1c2331')
    c.set_line_cap(1); c.set_line_width(34); c.move_to(-150,-170); c.curve_to(-210,-160,-235,-110,-250,-70+8*math.sin(ph)); c.set_source_rgba(*hx(K)); c.stroke()
    blob(c,[(-168,-176),(-90,-196),(10,-190),(95,-222),(140,-190),(128,-120),(80,-92),(0,-112),(-90,-116),(-150,-106)],K)
    for lx,o in((-130,0),(98,3.1)): a=30*math.sin(ph+o); line(c,[(lx,-126),(lx+a*.4,-62),(lx+a,-4)],23,K); line(c,[(lx+a,-3),(lx+a+16,-3)],13,K)
    blob(c,[(60,-205),(120,-250),(176,-262),(200,-214),(168,-160),(110,-130)],K)
    poly(c,[(140,-248),(140,-306),(172,-262)]); fill(c,K); poly(c,[(166,-258),(176,-308),(200,-250)]); fill(c,K)
    blob(c,[(140,-262),(196,-262),(228,-232),(276,-220),(278,-202),(226,-192),(170,-190),(140,-215)],K); blob(c,[(180,-214),(230,-212),(262,-204),(222,-194),(176,-192)],'5a667c'); ell(c,277,-214,8,7,'0c0f16'); ell(c,207,-238,6,5,'ffd873')
    c.restore(); snow(c,t,110,3,'ffffff',.9)
def f8(c,t,u):
    r=np.random.RandomState(4)
    for i in range(26): x,y=r.uniform(-60,W+60),r.uniform(820,980); glow(c,x,y,46,'ffd98a',.35+.25*math.sin(t*2.3+i*1.7))
    deer(c,125,1200,.5,'2a1a30',None,None,1,t*1.3); deer(c,800,1205,.66,'2a1a30',None,None,0,t*1.3+2,-1); deer(c,480,1245,.95,'1d1224',None,None,0,t*1.2)
    snow(c,t,50,7,'ffe6c4',.6)
def f9(c,t,u):
    k=sm((t-at(13)-1.25)/.5); face(c,540,740,1.12+.02*u,GREEN,k,t+1.5,('5e4640','8d6f62','c6aa9c'),'b08c68','e2cfc6'); glow(c,540,740,700,GREEN,.16*k); snow(c,t,60,4,'fff0dc',.7)
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1,1.12,540,720),(1.02,1.12,600,900),(1,1.05,560,740),(1,1.12,540,680),(1.0,1.08,540,950),(1,1.04,540,700),(1,1.03,540,760),(1.0,1.1,560,950),(1.0,1.1,540,980),(1.0,1.09,540,740)]
FOG=[.3,0,0,.1,.25,0,0,.5,.15,.1]
MUTE=set(); FADE_IN={1,2,3,4,5,6,7,8}; FADE_OUT={0,1,2,3,4,5,6,7}
def extra_zoom(s,t): return 0
