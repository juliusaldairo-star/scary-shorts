from lib import *
EM='12c46b'; GOLD='f2b84b'; SOIL='4a2c1a'; POT='c8653a'
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def ell(c,x,y,a,b,col,al=1,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(a,b); c.arc(0,0,1,0,7); c.restore(); fill(c,col,al)
def grad(c,x,y,w,h,st): c.set_source(lg(c,0,y,0,y+h,st)); c.rectangle(x,y,w,h); c.fill()
def curve(c,p,w,col,a=1): c.set_line_cap(1); c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_line_width(w); c.set_source_rgba(*hx(col,a)); c.stroke()
def text(c,x,y,s,size,col,a=1):
    c.select_font_face('Anton'); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.set_source_rgba(*hx(col,a)); c.show_text(s)
def emerald(c,x,y,r,t=0,gl=1):
    if gl: glow(c,x,y,r*4.2,'35ff9c',.5*gl)
    o=[(-.55,-1),(.55,-1),(1,-.55),(1,.55),(.55,1),(-.55,1),(-1,.55),(-1,-.55)]
    P=[(x+a*r*.85,y+b*r) for a,b in o]; Q=[(x+a*r*.5,y+b*r*.6) for a,b in o]
    cols=['7dffc0','2fe08a','0d9a55','077a42','056a3a','0a8a4c','18b468','4df0a4']
    for i in range(8): poly(c,[P[i],P[(i+1)%8],Q[(i+1)%8],Q[i]]); fill(c,cols[i])
    poly(c,Q); fill(c,'1fd07c'); poly(c,[Q[7],Q[0],Q[1],(x-r*.1,y+r*.1)]); fill(c,'b8ffdf',.6)
    k=.6+.4*math.sin(t*4); [line(c,[(x+r*.6-dx,y-r*.8-dy),(x+r*.6+dx,y-r*.8+dy)],6,'ffffff',k) for dx,dy in((r*.45*k,0),(0,r*.45*k))]
# plant: origin = pot rim centre. b=-1 leans left, +1 leans right
def leaf(c,x,y,l,a,col,vein='8fe08a'):
    c.save(); c.translate(x,y); c.rotate(a); c.move_to(0,0); c.curve_to(l*.3,-l*.38,l*.8,-l*.28,l,0); c.curve_to(l*.8,l*.22,l*.3,l*.30,0,0); fill(c,col); line(c,[(l*.08,0),(l*.86,-l*.01)],max(2,l*.03),vein,.55); c.restore()
def plant(c,x,y,s,b,t=0,seed=0,dark=0):
    c.save(); c.translate(x,y); c.scale(b*s,s); sw=.03*math.sin(t*1.3+seed)
    c.rotate(sw*.6); G=['2f9a4c','3cb45a','55cc6a']
    p=lambda u:(3*(1-u)*u*u*75+u**3*165, -(3*(1-u)**2*u*120+3*(1-u)*u*u*250+u**3*330))
    c.move_to(0,0); c.curve_to(0,-120,75,-250,165,-330); c.set_line_width(15); c.set_line_cap(1); c.set_source_rgba(*hx('2c8544')); c.stroke()
    for u,l,a,k in((.34,92,-2.55,0),(.44,112,-.30,1),(.72,96,-2.45,0)):
        q=p(u); leaf(c,q[0],q[1],l,a+sw,G[k])
    leaf(c,165,-330,120,-.45+sw,G[2]); leaf(c,165,-330,92,-1.5+sw,G[1]); c.restore()
def pot(c,x,y,s,col=POT):
    c.save(); c.translate(x,y); c.scale(s,s)
    poly(c,[(-62,20),(62,20),(46,140),(-46,140)]); c.set_source(lg(c,-62,0,62,0,[(0,'e88a58',1),(.5,col,1),(1,'8a3d20',1)])); c.fill()
    ell(c,0,4,64,13,SOIL); rr(c,-72,2,144,32,8); c.set_source(lg(c,-72,0,72,0,[(0,'f29a66',1),(.5,col,1),(1,'93431f',1)])); c.fill(); c.restore()
PX=[352,556,760,964]; ODD=2; SH=880
def window(c,x,y,w,h,fw=None,t=0):
    c.save(); c.move_to(x,y+h); c.line_to(x,y+w/2); c.arc(x+w/2,y+w/2,w/2,math.pi,0); c.line_to(x+w,y+h); c.close_path(); c.clip()
    grad(c,x,y,w,h,[(0,'14305e',1),(1,'5c8fc0',1)]); glow(c,x+w*.62,y+200,300,'e8f4ff',.6); c.arc(x+w*.62,y+200,46,0,7); fill(c,'f4f6ea')
    if fw:
        for i,(fx,fy,t0,col) in enumerate(fw):
            d=t-t0
            if 0<d<1.6:
                q=1-(1-min(1,d/.9))**2
                glow(c,fx,fy,240,col,.6*max(0,1-d/1.2))
                for k in range(16):
                    a=k*math.pi/8; r=130*q; line(c,[(fx+math.cos(a)*r*.6,fy+math.sin(a)*r*.6+14*d*d),(fx+math.cos(a)*r,fy+math.sin(a)*r+20*d*d)],6,col,max(0,1-d/1.6))
    r=np.random.RandomState(5)
    for i in range(34):
        xx=x+r.uniform(0,w)+12*math.sin(t+i); yy=y+(r.uniform(0,h)+t*55)%h; c.arc(xx,yy,r.uniform(2,5),0,7); fill(c,'ffffff',.75)
    ell(c,x+w*.4,y+h+10,w*.9,70,'e8f1fa'); c.restore()
    c.move_to(x,y+h); c.line_to(x,y+w/2); c.arc(x+w/2,y+w/2,w/2,math.pi,0); c.line_to(x+w,y+h); c.close_path(); c.set_line_width(22); c.set_source_rgba(*hx('e9dcc0')); c.stroke()
    rect(c,x+w/2-6,y,12,h,'e9dcc0'); [rect(c,x,y+h*k,w,11,'e9dcc0') for k in(.32,.62)]; rect(c,x-24,y+h-6,w+48,30,'fff2d6')
def wall(c,a='1d6a5c',b='0d3a38'):
    grad(c,-M,-M,W+2*M,H+2*M,[(0,a,1),(1,b,1)])
    for i in range(-1,13):
        for j in range(-1,15):
            x=i*100+(j%2)*50; y=j*140; line(c,[(x,y+30),(x,y-20)],4,'5fb49a',.13); [leaf(c,x,y+k*14,26,s,'5fb49a00'[:6] if 0 else '2b7d6c','2b7d6c') for k,s in((0,-.7),(0,-2.44))]
def beam(c,a=.25):
    poly(c,[(20,250),(230,250),(1060,1000),(200,1000)]); c.set_source(lg(c,100,0,900,0,[(0,'cfe6ff',a),(1,'cfe6ff',0)])); c.fill()
def lamp(c,x,y): line(c,[(x,-M),(x,y)],6,'2a1c12'); poly(c,[(x-70,y+70),(x-28,y),(x+28,y),(x+70,y+70)]); fill(c,GOLD); ell(c,x,y+72,58,16,'fff3c8')
def room0(c):
    wall(c); rect(c,-M,1235,W+2*M,H,'3a2114'); grad(c,-M,1235,W+2*M,800,[(0,'6b3d22',1),(1,'22110a',1)]); rect(c,-M,1235,W+2*M,14,'94603a')
def room(c,t,em=1,odd=False,lampon=1,fw=None,stand=True):
    window(c,-70,130,320,710,fw,t); beam(c)
    lamp(c,430,150); lamp(c,860,110)
    if lampon: glow(c,430,230,560,'ffd27a',.42); glow(c,860,190,560,'ffd27a',.42)
    rect(c,262,SH,W+M,28,'8a5a35'); rect(c,262,SH+28,W+M,12,'4a2c18'); [poly(c,[(x,SH+40),(x+26,SH+40),(x+26,SH+72),(x+8,SH+110),(x,SH+110)]) or fill(c,'5c3820') for x in(300,1000)]
    order=[i for i in range(4) if i!=ODD]+[ODD]
    for i in order: plant(c,PX[i],SH-138,1.0,1 if(i==ODD and odd) else -1,t,i)
    for i in range(4): pot(c,PX[i],SH-140,1.12)
    if stand:
        ell(c,540,1246,205,34,'1c0f08',.6); rr(c,360,1196,360,52,14); fill(c,'5a2f1a'); rr(c,360,1196,360,14,7); fill(c,GOLD)
        ell(c,540,1188,120,26,'7a1230'); ell(c,540,1180,108,20,'b01f46')
        if em: emerald(c,540,1095,72,t)
        c.move_to(385,1196); c.line_to(385,1080); c.curve_to(385,905,695,905,695,1080); c.line_to(695,1196); c.close_path(); fill(c,'d8f4ff',.10)
        c.move_to(385,1196); c.line_to(385,1080); c.curve_to(385,905,695,905,695,1080); c.line_to(695,1196); c.set_line_width(6); c.set_source_rgba(*hx('e6f8ff',.7)); c.stroke(); curve(c,[(415,1150),(410,1040),(420,1000),(460,965)],11,'ffffff',.55); c.arc(540,942,15,0,7); fill(c,GOLD)
# --- people. origin = head centre; head about 230 tall
def hand(c,x,y,s,col,flip=1,rot=0,dirt=0,edge='00000000'):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*flip,s)
    for i,(fx,l) in enumerate(((-36,70),(-12,86),(12,82),(35,62))): line(c,[(fx*.8,-20),(fx*1.15,-20-l)],23,col)
    line(c,[(-30,20),(-74,-26)],25,col); rr(c,-46,-42,92,100,34); fill(c,col)
    for fx in(-24,0,23): line(c,[(fx*.92,-34),(fx*1.0,-62)],3,'000000',.22)
    if dirt:
        r=np.random.RandomState(int(x)&255)
        for _ in range(26): q=r.uniform(-1,1),r.uniform(-1,1); ell(c,q[0]*38,q[1]*44-2,r.uniform(6,17),r.uniform(5,12),SOIL,.9,r.uniform(0,3))
        for fx,l in((-36,70),(-12,86),(12,82),(35,62)): ell(c,fx*1.13,-18-l,13,17,SOIL,.95)
    c.restore()
def eyes(c,look=(0,0),brow=0,lid=0,iris='2a1a14',bc='3a2418'):
    for k in(-1,1):
        ell(c,k*44,-2,23,18,'fdfaf2'); ell(c,k*44+look[0]*9,-2+look[1]*6,12,13,iris); ell(c,k*44+look[0]*9-4,-7+look[1]*6,4,4,'ffffff')
        if lid: c.save(); c.rectangle(k*44-28,-24,56,lid); c.restore(); fill(c,bc,0); 
        line(c,[(k*44-24,-36-brow*k*-8),(k*44+24,-36-brow*k*8)],9,bc)
def head(c,sk,sh):
    for k in(-1,1): ell(c,k*98,8,18,28,sh)
    rect(c,-36,80,72,80,sh); c.move_to(-98,-40); c.curve_to(-102,80,-56,128,0,130); c.curve_to(56,128,102,80,98,-40); c.curve_to(88,-138,-88,-138,-98,-40); fill(c,sk); curve(c,[(0,8),(14,30),(14,40),(-6,40)],6,sh)
def gardener(c,t,hands=1):
    c.move_to(-230,1300); c.curve_to(-240,260,-200,170,-60,140); c.line_to(60,140); c.curve_to(200,170,240,260,230,1300); c.close_path(); fill(c,'d9913b')
    for i in range(-4,5): line(c,[(i*50,190+abs(i)*12),(i*54,1300)],7,'a8641f',.6)
    for i in range(6): line(c,[(-205,250+i*90),(205,250+i*90)],7,'a8641f',.5)
    poly(c,[(-105,250),(105,250),(150,1300),(-150,1300)]); fill(c,'2c6e49'); [line(c,[(k*95,255),(k*62,150)],20,'2c6e49') for k in(-1,1)]
    ell(c,0,-30,128,122,'d9d6d0'); head(c,'e8b48c','cf966c'); eyes(c,(0,.2),0,bc='b8b2a8'); curve(c,[(-34,72),(-14,90),(14,90),(34,72)],8,'9a4a38'); [ell(c,k*62,45,20,12,'e8886a',.5) for k in(-1,1)]
    ell(c,0,-66,210,36,'d8ac52'); c.move_to(-112,-70); c.curve_to(-108,-190,108,-190,112,-70); c.close_path(); fill(c,'ecc46c'); line(c,[(-110,-84),(110,-84)],24,'b8443a')
    if hands:
        for k in(-1,1): line(c,[(k*205,480),(k*160,400)],70,'d9913b'); hand(c,k*140,335+5*math.sin(t*2+k),1.12,'e8b48c',-k,k*.12,1)
def singer(c,t,hands=1):
    ell(c,0,-70,150,130,'1c1012'); ell(c,0,-190,88,72,'1c1012'); [ell(c,a,b,50,46,'1c1012') for a,b in((-120,-30),(120,-30),(-95,-130),(95,-130))]
    c.move_to(-170,1300); c.curve_to(-190,420,-190,300,-150,250); c.curve_to(-60,300,60,300,150,250); c.curve_to(190,300,190,420,170,1300); c.close_path()
    sk='8a5334'; c.new_path(); c.move_to(-200,420); c.curve_to(-210,210,-150,170,-50,140); c.line_to(50,140); c.curve_to(150,170,210,210,200,420); c.close_path(); fill(c,sk)
    c.move_to(-165,1300); c.line_to(-160,300); c.curve_to(-90,240,-40,300,0,320); c.curve_to(40,300,90,240,160,300); c.line_to(165,1300); c.close_path(); c.set_source(lg(c,-160,0,160,0,[(0,'ff4f6e',1),(.6,'d11f48',1),(1,'8a0f30',1)])); c.fill()
    head(c,sk,'6e3f26'); eyes(c,(0,0),-.5,bc='1c1012'); [line(c,[(k*64,-10),(k*78,-20)],7,'1c1012') for k in(-1,1)]; ell(c,0,82,32,14,'d11f48'); line(c,[(-26,81),(26,81)],3,'7a0f28')
    for k in(-1,1): ell(c,k*102,58,11,20,GOLD)
    [ (c.arc(-60+i*20,188+18*math.sin(i*math.pi/6),9,0,7),fill(c,'fff6e0')) for i in range(7)]
    if hands:
        for k in(-1,1): line(c,[(k*205,370),(k*220,530)],64,sk); line(c,[(k*215,540),(k*150,410)],66,'f7f7fb'); line(c,[(k*200,520),(k*232,560)],66,'e2e4ee'); hand(c,k*135,335+4*math.sin(t*2+k),1.12,'fbfbff',-k,k*.12)
def nephew(c,t,hands=1,worry=0):
    c.move_to(-225,1300); c.curve_to(-235,270,-190,180,-60,140); c.line_to(60,140); c.curve_to(190,180,235,270,225,1300); c.close_path(); fill(c,'2b2f63')
    poly(c,[(-52,140),(52,140),(26,480),(-26,480)]); fill(c,'f6f4ee'); [ (poly(c,[(k*50,138),(k*120,250),(k*24,500)]),fill(c,'1a1c40')) for k in(-1,1)]
    head(c,'f0c4a0','d6a17c'); [ (poly(c,[(0,166),(k*52,142),(k*52,194)]),fill(c,GOLD)) for k in(-1,1)]; ell(c,0,167,13,13,'c98a1e')
    c.move_to(-108,-10); c.curve_to(-130,-160,-20,-190,40,-165); c.curve_to(120,-160,122,-60,106,-10); c.curve_to(100,-60,70,-82,20,-84); c.curve_to(-30,-70,-84,-70,-108,-10); fill(c,'a8602a')
    eyes(c,(math.sin(t*1.7)*.9,0) if not worry else(.9*math.sin(t*5),.1),-1.3 if worry else 0,bc='7a4218')
    if worry: ell(c,0,84,20,15,'6a2a28'); [ell(c,q[0],q[1]+(t*40)%40,8,13,'9fdcff',.9) for q in((-92,-60),(84,-40))]
    else: curve(c,[(-28,82),(-8,94),(16,92),(36,74)],8,'8a3f34')
    if hands:
        for k in(-1,1): line(c,[(k*200,520),(k*120,410)],74,'2b2f63'); line(c,[(k*138,428),(k*116,402)],70,'f6f4ee')
        w=10*math.sin(t*9)
        hand(c,-78+w,350,1.12,'f0c4a0',1,.35); hand(c,84-w,342,1.12,'f0c4a0',-1,-.35)
        c.move_to(-150,350); c.curve_to(-60,300+w,70,410-w,160,340); c.line_to(150,560); c.curve_to(70,600,-70,560,-140,590); c.close_path(); fill(c,'dff3f7'); [curve(c,[(-120+i*62,372),(-128+i*64,430),(-110+i*62,500),(-118+i*62,560)],6,'9cc7d2',.8) for i in range(5)]
        for i in range(5):
            d=(t*.9+i*.21)%1; ell(c,-150+i*76,300+d*d*420-60,8,14,'8fe0ff',.95*(1-d))
def who(c,f,x,y,s,*a,**k): c.save(); c.translate(x,y); c.scale(s,s); f(c,*a,**k); c.restore()
# --- scenes
OUT=at(1)+2.4; BACK=at(2)-.12
def f0(c,t,u): room(c,t)
def f1(c,t,u):
    dark=sm((t-OUT)/.12) if t<BACK else 0; gone=t>OUT+.9
    room(c,t,0 if gone else 1,gone,1 if not dark else 0)
    if dark:
        c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,'020816',.80*dark)
        k=(t-OUT-.15)/(BACK-OUT-.2)
        c.push_group(); window(c,-70,130,320,710,None,t); c.pop_group_to_source(); c.paint_with_alpha(.75)
        if 0<k<1: who(c,lambda c:man(c,0,0,3.4,col='01040a'),-260+1500*k,1700,1)
    elif t>=BACK: c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,'fff6d8',.6*math.exp(-(t-BACK)*7))
def b2(c):
    wall(c,'205f6a','0c2c38'); rect(c,150,60,780,1240,'4a2816'); 
    for x in(180,548): rect(c,x,90,352,1210,'7a4526'); [ (rr(c,x+45,y,262,320,14),fill(c,'5f3219')) for y in(130,)]
    rect(c,-M,1235,W+2*M,H,'2a160c')
def f2(c,t,u):
    k=sm((t-at(3)-.25)/.15); y=560; rect(c,300,y-30-0,480,64,'2d3038'); rect(c,300,y-30,480,12,'6d7280'); rr(c,455,y-66,170,190,24); fill(c,GOLD); rr(c,455,y-66,170,190,24); c.set_line_width(7); c.set_source_rgba(*hx('8a5a14')); c.stroke()
    c.arc(540,y+12,20,0,7); fill(c,'3a240a'); rect(c,531,y+12,18,58,'3a240a')
    if k<1: glow(c,540,y+20,300*k+10,'fff0b0',.8*(1-k))
    for i,(g,x) in enumerate(((gardener,205),(singer,540),(nephew,875))):
        q=(t-at(3)-1.35-.3*i)/.22
        if q>0: j=sm(q); who(c,g,x,880+500*(1-j),.78,t,hands=0)
def spot(a,b,g): 
    def f(c): grad(c,-M,-M,W+2*M,H+2*M,[(0,a,1),(1,b,1)]); glow(c,540,640,950,g,.55)
    return f
b3=spot('1f7a52','0a2a20','9be070')
b4=spot('6a1f52','220a24','ff9ac0')
b5=spot('1f4f8a','0a1836','7fd0ff')
def sprig(c,t,xs):
    for x,y,s,b in xs: plant(c,x,y,s,b,t,x)
def f3(c,t,u): sprig(c,t,((90,1200,1.7,1),(1000,1200,1.7,-1))); who(c,gardener,540,520,1.72,t); 
def f4(c,t,u):
    for i in range(9): curve(c,[(i*140-20,-M),(i*140+30,500),(i*140-40,900),(i*140,H+M)],50,'3a0f30',.55)
    who(c,singer,540,560,1.72,t)
def f5(c,t,u):
    rect(c,770,820,400,60,'dfe9ee'); rect(c,960,560,34,270,'aab8c2'); curve(c,[(977,570),(977,480),(860,480),(860,570)],32,'aab8c2'); d=(t*1.1)%1; ell(c,860,600+200*d*d,12,20,'8fe0ff',1)
    who(c,nephew,500,520,1.72,t)
def b6(c): wood(c,-M,-M,W+2*M,H+2*M,12,'8a5430','4a2814'); glow(c,540,700,900,'ffd890',.4)
def f6(c,t,u):
    A=at(7)
    def ap(i,fn,x,y,r=0):
        k=sm((t-A+.25-.28*i)/.18)
        if k>0: c.save(); c.translate(x,y-120*(1-k)); c.rotate(r); c.scale(1.2+.3*(1-k),1.2+.3*(1-k)); fn(); c.restore()
    def shears():
        ell(c,8,12,130,30,'000000',.25,.5)
        for k in(-1,1): line(c,[(-20,-20*k*0),(120,k*26)],26,'c5ccd6'); 
        for k in(-1,1): curve(c,[(-20,0),(-70,k*10),(-110,k*70),(-170,k*50)],28,'d23b3b')
        c.arc(-10,0,13,0,7); fill(c,'5a6270')
    def lipstick(): rr(c,-34,0,68,130,8); fill(c,'1d1a28'); rect(c,-30,-34,60,38,GOLD); poly(c,[(-22,-34),(-22,-90),(22,-112),(22,-34)]); fill(c,'e0244e')
    def key():
        c.new_path(); c.arc(-70,0,44,0,7); c.set_line_width(20); c.set_source_rgba(*hx(GOLD)); c.stroke(); line(c,[(-26,0),(110,0)],20,GOLD); line(c,[(80,0),(80,38)],18,GOLD); line(c,[(108,0),(108,46)],18,GOLD)
    def seeds(): rect(c,-70,-90,140,190,'f1e3bf'); rect(c,-70,-90,140,40,'3f9a55'); leaf(c,-30,50,80,-.9,'3f9a55'); 
    def ticket(): rr(c,-120,-55,240,110,12); fill(c,'f7d9e2'); text(c,0,20,'OPERA',60,'9a1f48')
    def comb(): rr(c,-120,-34,240,34,10); fill(c,'2b2f63'); [line(c,[(-105+i*17,0),(-105+i*17,44)],8,'2b2f63') for i in range(13)]
    ap(0,shears,300,420,-.4); ap(0.4,seeds,760,400,.12); ap(1,lipstick,250,790,-.15); ap(1.5,ticket,720,770,-.1); ap(2,key,340,1110,.2); ap(2.5,comb,770,1090,-.18)
Q0=L[8]['end']+.1
def f7(c,t,u):
    room(c,t,0,True,stand=False)
    if t>Q0-.05:
        c.new_path()
        k=cl((t-Q0)/2.8); x,y=655,1105; c.arc(x,y,84,0,7); fill(c,'08201e',.92); c.new_path(); c.arc(x,y,72,-math.pi/2,-math.pi/2+2*math.pi*(1-k)); c.set_line_width(15); c.set_source_rgba(*hx(GOLD)); c.stroke(); text(c,x,y+36,str(max(1,3-int(k*2.999))),100,'fff3d0')
A1=at(9)+2.05
def f8(c,t,u):
    room(c,t,0,True,stand=False)
    k=sm((t-at(9)-.35)/.7)
    if t<A1:
        for i in range(4):
            if i!=ODD: x=PX[i]; e=x-40-105*k; line(c,[(x-20,SH-520),(e-20,SH-520)],12,GOLD,k); poly(c,[(e-48,SH-520),(e-12,SH-546),(e-12,SH-494)]); fill(c,GOLD,k)
    else:
        q=sm((t-A1)/.25); x=PX[ODD]; c.rectangle(-M,-M,W+2*M,H+2*M); fill(c,'031512',.74*q); glow(c,x+60,SH-280,420,'d8ffb0',.45*q)
        plant(c,x,SH-138,1.0,1,t,ODD); pot(c,x,SH-140,1.12); e=x+40+150*q
        line(c,[(x-20,SH-560),(e-20,SH-560)],18,'ff5a4a',q); poly(c,[(e+36,SH-560),(e-22,SH-600),(e-22,SH-520)]); fill(c,'ff5a4a',q)
def b9(c): wall(c,'22786a','0b3532'); rect(c,-M,1180,W+2*M,H,'3a2114'); rect(c,-M,1180,W+2*M,22,'a06a40'); glow(c,540,700,800,'ffe0a0',.35)
def bigpot(c,cut=0):
    c.save(); c.translate(540,800); c.scale(3.0,3.0); 
    poly(c,[(-62,20),(62,20),(48,128),(-48,128)]); c.set_source(lg(c,-62,0,62,0,[(0,'e88a58',1),(.5,POT,1),(1,'8a3d20',1)])); c.fill()
    if cut:
        poly(c,[(-54,26),(54,26),(41,121),(-41,121)]); fill(c,'2c170c',cut); r=np.random.RandomState(2)
        for _ in range(60):
            yy=r.uniform(66,117); w=52-(yy-26)*.13; ell(c,r.uniform(-w+7,w-7),yy,r.uniform(3,8),r.uniform(2,5),['5a361f','4a2c1a','6b4326'][r.randint(3)],cut)
    rr(c,-72,-2,144,32,8); c.set_source(lg(c,-72,0,72,0,[(0,'f29a66',1),(.5,POT,1),(1,'93431f',1)])); c.fill(); c.restore()
def rootball(c,x,y,b,t,s=1.75):
    c.save(); c.translate(x,y); c.scale(b,1)
    r=np.random.RandomState(8)
    c.move_to(-140,0); c.curve_to(-150,120,-90,200,0,205); c.curve_to(90,200,150,120,140,0); c.close_path(); fill(c,SOIL); ell(c,0,0,140,26,'5e3a22')
    for i in range(16): a=r.uniform(-115,115); curve(c,[(a*.5,30),(a,90),(a*.8,140),(a*1.05,r.uniform(190,262))],5,'e6cfa0',.85)
    c.restore(); c.save(); c.translate(x,y); c.scale(abs(b)*1,1); plant(c,0,0,s,1 if b>0 else -1,t,3); c.restore()
def clipabove(c,y): c.rectangle(-M,-M,W+2*M,y+M)
def f9(c,t,u):
    T=at(10); up=sm((t-T-.3)/.8)-sm((t-T-2.35)/.45); b=math.cos(math.pi*sm((t-T-1.3)/.85)); b=-b
    if abs(b)<.08: b=.08*(1 if b>=0 else -1)
    c.save(); clipabove(c,802); c.clip(); ell(c,540,806,190,30,'2a160c'); rootball(c,540,800-265*up,b,t); c.restore(); bigpot(c)
    r=np.random.RandomState(3)
    for i in range(18):
        d=t-T-.6-r.uniform(0,1.5); 
        if 0<d<.8: ell(c,540+r.uniform(-150,150),640+900*d*d*.6,r.uniform(5,12),r.uniform(4,9),SOIL)
    if up>0: 
        for k in(-1,1): line(c,[(540+k*640,900),(540+k*175,640-200*up)],100,'0a1a24',min(1,up*3)); hand(c,540+k*150,620-190*up,1.5,'0a1a24',k,-k*1.2) if up>.2 else None
def f10(c,t,u):
    T=at(11); up=sm((t-T+.05)/.8); k=sm((t-T-.75)/.45)
    c.save(); clipabove(c,802); c.clip(); ell(c,540,806,190,30,'2a160c'); rootball(c,540,800-250*up,1,t); c.restore(); bigpot(c,k)
    if k: c.save(); emerald(c,540,1010,86*k,t,1.3*k); c.restore(); [line(c,[(540+math.cos(a)*(150+20*math.sin(t*5)),1010+math.sin(a)*150),(540+math.cos(a)*215,1010+math.sin(a)*215)],8,'b8ffdf',.75*k) for a in np.arange(12)*math.pi/6+t*.3]
def card(c,i,x,off,hot,t):
    g=[gardener,singer,nephew][i]; w,h,y=326,800,340; c.save(); c.translate(0,18*off)
    if hot: glow(c,x,y+h/2,520,'ff4a3a',.6*hot)
    rr(c,x-w/2-9,y-9,w+18,h+18,30); fill(c,'fff2d6' if not hot else 'ff5a4a'); rr(c,x-w/2,y,w,h,24); c.save(); c.clip(); grad(c,x-w/2,y,w,h,[(0,['2f9a68','8a2f6a','2f69b0'][i],1),(1,'0c2430',1)]); who(c,g,x,y+300,.80,t,**({'worry':1} if hot>.5 else {}))
    if off: c.rectangle(x-w/2,y,w,h); fill(c,'0a1418',.68*off)
    c.restore()
    if off: s=.8+.6*(1-off); line(c,[(x-70*s,y+h*.5),(x-20*s,y+h*.5+55*s),(x+80*s,y+h*.5-70*s)],30,'4fe08a',off)
    text(c,x,y-34,['GARDENER','SINGER','NEPHEW'][i],62,'fff2d6',1-.5*off); c.restore()
def b11(c): grad(c,-M,-M,W+2*M,H+2*M,[(0,'17404a',1),(1,'081c24',1)]); glow(c,540,700,900,'ffd890',.25)
def f11(c,t,u):
    o0=sm((t-at(12)-2.0)/.25); o1=sm((t-at(13)-1.2)/.25)
    card(c,0,186,o0,0,t); card(c,1,540,o1,0,t); card(c,2,894,0,sm((t-at(13)-1.6)/.3),t)
b12=spot('7a1f2a','200810','ff8a5a')
def f12(c,t,u): who(c,nephew,540,520,1.72,t,worry=1)
def f13(c,t,u):
    T=at(15); room(c,t,1,False,fw=[(60,430,T+.1,'ffd24a'),(170,300,T+1.3,'ff6a9a'),(60,520,T+2.6,'6affc0'),(180,420,T+3.6,'ffd24a')])
    k=sm((t-T-1.9)/.5); x=PX[ODD]; glow(c,x-60,SH-300,330,'c8ffb0',.42*k)
    for a in range(8):
        if k: q=a*math.pi/4; line(c,[(x-70+math.cos(q)*215,SH-290+math.sin(q)*215),(x-70+math.cos(q)*(225+35*k),SH-290+math.sin(q)*(225+35*k))],9,GOLD,k)
BG=[room0,room0,b2,b3,b4,b5,b6,room0,room0,b9,b9,b11,b12,room0]; FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13]
Z=[(1.28,1.0,560,1200),(1,1.05,540,950),(1,1.05,540,700),(1,1.06,540,800),(1,1.06,540,800),(1,1.06,500,800),(1,1.05,540,750),(1.0,1.05,850,700),(1.05,1.08,850,680),(1,1.04,540,800),(1.02,1.12,540,960),(1,1.03,540,700),(1.05,1.18,540,800),(1.0,1.08,720,760)]
FOG=[.03]*14; MUTE=set(); FADE_IN=set(); FADE_OUT=set()
def extra_zoom(s,t): return 0
