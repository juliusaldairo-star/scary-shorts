from lib import *
GOLD='ffc04d'; TEAL='2fd0c0'; PI=math.pi
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-PI/2,0); c.arc(x+w-r,y+h-r,r,0,PI/2); c.arc(x+r,y+h-r,r,PI/2,PI); c.arc(x+r,y+r,r,PI,1.5*PI); c.close_path()
def ell(c,x,y,a,b,col,al=1,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(a,b); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,al)
def grad(c,x,y,w,h,st): c.set_source(lg(c,0,y,0,y+h,st)); c.rectangle(x,y,w,h); c.fill()
def curve(c,p,w,col,a=1): c.new_path(); c.set_line_cap(1); c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_line_width(w); c.set_source_rgba(*hx(col,a)); c.stroke()
def arcl(c,x,y,r,a,b,w,col,al=1): c.new_path(); c.arc(x,y,r,a,b); c.set_line_width(w); c.set_source_rgba(*hx(col,al)); c.stroke()
def text(c,x,y,s,size,col,a=1):
    c.select_font_face('Anton'); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.set_source_rgba(*hx(col,a)); c.show_text(s)
class at_:
    def __init__(s,c,x,y,k=1,r=0,fx=1): s.c=c; s.v=(x,y,k,r,fx)
    def __enter__(s): x,y,k,r,fx=s.v; s.c.save(); s.c.translate(x,y); s.c.rotate(r); s.c.scale(k*fx,k)
    def __exit__(s,*a): s.c.restore()
ALL=(-M,-M,W+2*M,H+2*M)
# --- sky: painted stars on ceiling panels
PW,PH=180,170
def star(c,x,y,r,a=1):
    glow(c,x,y,r*5,'bcd4ff',.35*a); p=[]
    for i in range(8): q=r*(2.1 if i%2==0 else .7); p.append((x+math.sin(i*PI/4)*q,y-math.cos(i*PI/4)*q))
    poly(c,p); fill(c,'fffbe6',a)
SR=np.random.RandomState(11); STARS=[(SR.uniform(-60,1140),SR.uniform(-60,900),SR.uniform(3,9)) for _ in range(95)]
SKY=[(0,'141246',1),(.55,'3b2a86',1),(1,'b0568f',1)]
def nightsky(c,hor=1000,t=0,stars=True):
    grad(c,-M,-M,W+2*M,hor+M,SKY)
    if stars:
        for i,(x,y,r) in enumerate(STARS):
            if y<hor*.85: star(c,x,y,r,.75+.25*math.sin(t*2.2+i))
# --- houses, drawn standing on y=0
HC=['c4553f','2f7f8f','d98a3a','6b4fa0','3f8f63','b84a72']; RC=['5a2430','1d3f55','6b3a20','33265e','1f4a3a','562340']
def hs(c,w,h,k,seed,lights=1):
    r=np.random.RandomState(seed); col,rc=HC[k%6],RC[k%6]
    c.set_source(lg(c,-w/2,0,w/2,0,[(0,col,1),(1,rc,1)])); c.rectangle(-w/2,-h,w,h+6); c.fill()
    rect(c,w*.18,-h-w*.62,w*.13,w*.4,rc)
    poly(c,[(-w*.6,-h+3),(0,-h-w*.55),(w*.6,-h+3)]); fill(c,rc); poly(c,[(-w*.6,-h+3),(0,-h-w*.55),(-w*.02,-h-w*.40),(-w*.46,-h+3)]); fill(c,'fff0dc',.25)
    n=max(1,int(h/(w*.52)))
    for j in range(n):
        for i in(-1,1):
            x=i*w*.23; y=-h+w*.12+j*w*.5
            if y>-w*.36: continue
            on=r.uniform()<.8*lights
            if on: glow(c,x,y+w*.14,w*.42,'ffb347',.4)
            rect(c,x-w*.12,y,w*.24,w*.28,'ffd98a' if on else '2a2140'); rect(c,x-w*.012,y,w*.024,w*.28,rc)
    rr(c,-w*.12,-w*.34,w*.24,w*.36,w*.1); fill(c,'3a1c22')
def tower(c,h=420,t=0,bell=0,hand=0):
    c.set_source(lg(c,-70,0,70,0,[(0,'efc9a0',1),(1,'8a5560',1)])); c.rectangle(-70,-h,140,h+8); c.fill()
    rect(c,-86,-h-14,172,22,'f7dcb8'); poly(c,[(-90,-h-150),(0,-h-300),(90,-h-150)]); fill(c,'2c4a7a'); rect(c,-66,-h-150,18,140,'c9947c'); rect(c,48,-h-150,18,140,'c9947c')
    rect(c,-48,-h-150,96,138,'2a1838')
    with at_(c,0,-h-145,1,bell): poly(c,[(-14,8),(14,8),(26,70),(40,92),(-40,92),(-26,70)]); fill(c,GOLD); ell(c,0,98,11,11,'a86a1a')
    glow(c,0,-h+78,140,'fff0b0',.5); ell(c,0,-h+78,54,54,'fff6dc'); arcl(c,0,-h+78,54,0,7,8,'7a4a2a')
    for i in range(12): a=i*PI/6; line(c,[(math.sin(a)*42,-h+78-math.cos(a)*42),(math.sin(a)*47,-h+78-math.cos(a)*47)],4,'5a3030')
    line(c,[(0,-h+78),(0,-h+78-26)],8,'3a1c22'); line(c,[(0,-h+78),(math.sin(hand)*40,-h+78-math.cos(hand)*40)],5,'3a1c22')
def row(c,cx,cy,R,a0,a1,s,seed,tw=None,t=0,lights=1):
    """houses standing on the inside of a circle (angle 0 = bottom)"""
    r=np.random.RandomState(seed); a=a0; k=seed
    while a<a1:
        w=r.uniform(105,165)*s; h=r.uniform(130,270)*s; da=w*1.06/R; m=a+da/2
        if not(tw is not None and abs(m-tw)<(80*s+w/2)/R):
            with at_(c,cx-math.sin(m)*R,cy+math.cos(m)*R,1,m): hs(c,w,h,k,seed*100+k,lights)
        a+=da; k+=1+r.randint(3)
    if tw is not None:
        with at_(c,cx-math.sin(tw)*R,cy+math.cos(tw)*R,s,tw): tower(c,360,t)
def ground(c,cx,cy,R,a='8a6a9a',b='2a1c48',lip='e6c6d8'):
    c.save(); c.new_path(); c.rectangle(cx-1500,cy+R*.8,3000,R*.2+2600); c.clip(); c.rectangle(cx-R-10,cy-R-10,2*R+3000,2*R+3000); c.new_sub_path(); c.arc(cx,cy,R,0,7); c.set_fill_rule(1); c.set_source(lg(c,0,cy+R-60,0,cy+R+800,[(0,a,1),(.5,b,1),(1,'140c2a',1)])); c.fill(); c.set_fill_rule(0); c.restore()
    arcl(c,cx,cy,R+4,.0,PI,10,lip,.7)
# --- small people, feet at 0, about 250 tall
COAT=['e2574c','2fa89a','f0a23c','7a62d0','4f8fe0','d85a94']; SK=['f0c4a0','8a5334','d9a074','5e3a28','f4d2b8','b87a50']; HAT=['ffd35c','f4f0e6','4fc3d9','ff8a5c','c9f06a','ffb6d0']
def person(c,k,bow=1,back=False,t=0,arm=0):
    co,sk,ha=COAT[k%6],SK[(k*5+1)%6],HAT[(k*2+k//3)%6]; b=2*math.sin(t*1.6+k)
    ell(c,0,2,62,12,'0a0620',.45); [ (rect(c,x-15,-60,30,52,'2a2348'),ell(c,x,-6,22,12,'1a1430')) for x in(-22,22)]
    c.move_to(-58,-46); c.curve_to(-66,-150,-46,-176,0,-178+b); c.curve_to(46,-176,66,-150,58,-46); c.close_path(); c.set_source(lg(c,-60,0,60,0,[(0,co,1),(1,RC[(k+1)%6],1)])); c.fill()
    for x in(-1,1): line(c,[(x*48,-140),(x*58,-76)],22,co); ell(c,x*58,-66,12,12,sk)
    d=22*bow; y=-206+d+b
    if not back:
        ell(c,0,y,43,44,sk); [curve(c,[(x*17-9,y+14),(x*17-4,y+20),(x*17+4,y+20),(x*17+9,y+14)],4,'2a1626') for x in(-1,1)]; [ell(c,x*28,y+24,8,5,'ff7a6a',.5) for x in(-1,1)]
    c.move_to(-47,y+(2 if bow else -12)); c.curve_to(-50,y-66,50,y-66,47,y+(2 if bow else -12)); c.close_path(); fill(c,ha); line(c,[(-44,y+(0 if bow else -14)),(44,y+(0 if bow else -14))],15,'fffaf0'); ell(c,0,y-54,14,14,'fffaf0')
    line(c,[(-30,-172+b+d*.5),(30,-172+b+d*.5)],20,HAT[(k+3)%6])
# --- faces. origin = head centre, about 260 tall
def face(c,sk,sh,look=(0,0),lid=0,brow=0,mouth='smile',bc='3a2030',wr=0,iris='2a1a2a',big=1):
    for k in(-1,1): ell(c,k*102,10,20,30,sh)
    rect(c,-38,90,76,80,sh); c.move_to(-102,-40); c.curve_to(-108,86,-58,134,0,136); c.curve_to(58,134,108,86,102,-40); c.curve_to(92,-146,-92,-146,-102,-40); fill(c,sk)
    [ell(c,k*66,52,23,14,'ff7a6a',.42) for k in(-1,1)]
    for k in(-1,1):
        ell(c,k*44,0,25*big,23*big,'fffdf6'); ell(c,k*44+look[0]*10,look[1]*9,15*big,16*big,iris); ell(c,k*44+look[0]*10-5,look[1]*9-6,5,5,'ffffff')
        if lid: c.save(); c.rectangle(k*44-30,-30,60,2+lid*30); c.clip(); ell(c,k*44,0,28*big,26*big,sh); c.restore(); line(c,[(k*44-24,-28+2+lid*30),(k*44+24,-28+2+lid*30)],5,bc)
        line(c,[(k*44-24,-42-brow*10+brow*k*5),(k*44+24,-42-brow*10-brow*k*5)],10,bc)
        if wr: curve(c,[(k*78,-6),(k*88,-2),(k*88,4),(k*92,12)],3,sh); curve(c,[(k*30,34),(k*40,40),(k*52,40),(k*60,32)],4,sh)
    curve(c,[(0,14),(14,36),(14,46),(-6,46)],6,sh)
    if mouth=='smile': curve(c,[(-34,78),(-14,98),(14,98),(34,78)],8,'8a3040')
    elif mouth=='sly': curve(c,[(-26,88),(0,96),(22,90),(38,72)],8,'8a3040')
    elif mouth=='o': ell(c,0,90,17,21,'5a1c2c')
    else: line(c,[(-24,88),(24,88)],8,'8a3040')
def mirror(c,x,y,r,rot=0,inside=None,hand=True,sk='d9a074'):
    with at_(c,x,y,1,rot):
        rr(c,-r*.13,r*.9,r*.26,r*1.0,r*.12); fill(c,'8a4a2a')
        if hand: rr(c,-r*.34,r*1.25,r*.68,r*.45,r*.2); fill(c,sk); [line(c,[(-r*.24,r*(1.33+i*.11)),(r*.22,r*(1.33+i*.11))],3,'8a5334',.6) for i in(1,2)]
        ell(c,0,0,r*1.12,r*1.12,'8a4a2a'); ell(c,0,0,r*1.08,r*1.08,GOLD); ell(c,0,0,r,r,'241a5a')
        c.save(); c.new_path(); c.arc(0,0,r,0,7); c.clip()
        if inside: inside(c,r)
        poly(c,[(-r*.9,-r*.1),(-r*.1,-r*.95),(r*.12,-r*.95),(-r*.85,r*.16)]); fill(c,'ffffff',.16); c.restore()
def hero(c,t,look=(0,0),lid=0,mouth='smile',brow=0,big=1):
    c.move_to(-240,1500); c.curve_to(-250,300,-210,190,-70,150); c.line_to(70,150); c.curve_to(210,190,250,300,240,1500); c.close_path(); c.set_source(lg(c,-240,0,240,0,[(0,'ff9a3c',1),(1,'b8452a',1)])); c.fill()
    line(c,[(0,190),(0,900)],8,'7a2a1a'); [ell(c,24,290+i*110,12,12,'fff0c8') for i in range(5)]
    c.move_to(-118,-50); c.curve_to(-170,60,-150,170,-120,190); c.line_to(120,190); c.curve_to(150,170,170,60,118,-50); fill(c,'3a1f2a')
    face(c,'d9a074','b87a50',look,lid,brow,mouth,big=big)
    rr(c,-128,136,256,66,33); fill(c,TEAL); rr(c,50,170,62,170,20); fill(c,'1f9a90'); [line(c,[(x,140),(x-10,198)],6,'1f9a90') for x in(-80,-30,20,70)]
    c.move_to(-118,-44); c.curve_to(-128,-210,128,-210,118,-44); c.close_path(); fill(c,'7a5be0'); rr(c,-126,-86,252,52,24); fill(c,'a78bff'); ell(c,0,-176,32,32,'fff6ff')
    [line(c,[(x,-80),(x,-42)],5,'7a5be0') for x in range(-105,120,30)]
def oldw(c,t,look=(0,0),lid=0,mouth='smile'):
    c.move_to(-230,1500); c.curve_to(-240,300,-200,190,-70,150); c.line_to(70,150); c.curve_to(200,190,240,300,230,1500); c.close_path(); c.set_source(lg(c,-240,0,240,0,[(0,'3fae8a',1),(1,'14504e',1)])); c.fill()
    ell(c,0,-60,140,120,'f2eefa'); ell(c,0,-190,62,52,'f2eefa'); arcl(c,0,-190,30,0,5,6,'cfc6e2')
    face(c,'e8b894','c98e6c',look,lid,.3,mouth,'cfc6e2',1)
    c.move_to(-108,-36); c.curve_to(-112,-150,-30,-140,0,-108); c.curve_to(30,-140,112,-150,108,-36); c.curve_to(90,-90,40,-96,0,-84); c.curve_to(-40,-96,-90,-90,-108,-36); fill(c,'fffaff')
    for k in(-1,1): arcl(c,k*44,2,35,0,7,6,GOLD)
    line(c,[(-10,0),(10,0)],6,GOLD); c.move_to(-180,250); c.curve_to(-120,130,-60,150,0,170); c.curve_to(60,150,120,130,180,250); c.curve_to(80,330,-80,330,-180,250); fill(c,'e2578a'); [line(c,[(x,288-abs(x)*.12),(x,330-abs(x)*.12)],6,'ff9ac0') for x in range(-120,130,30)]
def lantern(c,x,y,s,t=0,a=1):
    glow(c,x,y,70*s,'ffae3c',.6*a*(.9+.1*math.sin(t*7+x))); rr(c,x-13*s,y-17*s,26*s,34*s,8*s); fill(c,'fff0b0',a); rect(c,x-15*s,y-20*s,30*s,6*s,'c0462c',a); rect(c,x-15*s,y+14*s,30*s,6*s,'c0462c',a)
# --- the hidden side: metal ceiling frame
def hull(c,y0=-M,y1=H+M):
    grad(c,-M,y0,W+2*M,y1-y0,[(0,'0e2638',1),(1,'123a48',1)])
# --- scenes
CX,R0=540,2600; GY=960
def b0(c): nightsky(c,1100)
def sign(c,x,y,t):
    rect(c,x-9,y,18,230,'6b3a20'); rr(c,x-190,y-120,380,170,20); fill(c,'fff4dc'); rr(c,x-190,y-120,380,170,20); c.set_line_width(12); c.set_source_rgba(*hx('d8383c')); c.stroke(); text(c,x,y+18,'EYES DOWN',84,'d8383c')
def f0(c,t,u):
    for i,(x,y,r) in enumerate(STARS): star(c,x,y,r*.55,.4*abs(math.sin(t*2+i)))
    ground(c,CX,GY-R0,R0); row(c,CX,GY-R0,R0,-.27,.27,1.35,7,tw=-.06,t=t)
    for j,(y,s,n) in enumerate(((1040,.95,7),(1190,1.25,5))):
        for i in range(n):
            x=(i+.5)*W/n+(30 if j else -10)
            with at_(c,x,y,s): person(c,i+j*4+1,1,t=t)
    with at_(c,0,0): sign(c,560,690,t)
def b1(c): nightsky(c,1500)
def f1(c,t,u):
    ground(c,CX,1330-R0,R0); row(c,CX,1330-R0,R0,-.27,.27,1.2,4,tw=None)
    with at_(c,540,1330,1.85): tower(c,300,t,.45*math.sin((t-at(1))*5.2+.6))
    T=t-at(1)
    for k in(0,.6,1.2):
        q=T-k
        if 0<q<1: [arcl(c,540,520,170+q*420,a-.35,a+.35,14*(1-q),'fff0b0',.8*(1-q)) for a in(0,PI)]
def b2(c):
    grad(c,*ALL,[(0,'6a4a8a',1),(1,'2c1c4c',1)]); r=np.random.RandomState(4)
    for j in range(16):
        for i in range(-1,9): rr(c,i*150+(j%2)*75-40,j*130-60,138,118,26); fill(c,['8a6aa8','7a5a9a','9678b4'][r.randint(3)],.75)
    glow(c,540,600,900,'ffc890',.35)
def shoe(c,k,t):
    col=['e2574c','2fa89a','f0a23c','4f8fe0','d85a94','7a62d0'][k%6]
    for x in(-1,1):
        with at_(c,x*62,0,1,x*.10+.03*math.sin(t*3+k)*(1 if x>0 else 0),x):
            rr(c,-46,-250,92,170,30); fill(c,'2a2348'); rr(c,-54,-128,108,40,20); fill(c,'fffaf0')
            c.move_to(-50,-100); c.curve_to(-62,40,-56,120,0,122); c.curve_to(56,120,62,40,50,-100); c.close_path(); fill(c,col); c.move_to(-52,50); c.curve_to(-46,122,46,122,52,50); c.curve_to(30,84,-30,84,-52,50); fill(c,'fff4dc'); [line(c,[(-24,-60+i*34),(24,-46+i*34)],8,'fffaf0') for i in range(3)]
def f2(c,t,u):
    for i,(x,y) in enumerate(((290,330),(790,330),(290,790),(790,790),(290,1250),(790,1250))):
        with at_(c,x,y,1.3): shoe(c,i,t)
    T=t-at(2)-1.75
    if T>0:
        k=sm(T/.18); ell(c,540,560,175*k,175*k,'1a1040',.93); arcl(c,540,560,150*k,-PI/2,-PI/2+2*PI*(1-cl(T/2)*.2),18,GOLD); text(c,540,628,'10',190*k+1,'fff6dc')
def b3(c):
    grad(c,-M,-M,W/2+M,H+2*M,[(0,'2f7f8f',1),(1,'123848',1)]); grad(c,W/2,-M,W/2+M,H+2*M,[(0,'a83a5a',1),(1,'40122e',1)]); glow(c,270,600,560,'a8f0e0',.4); 
    c.save(); c.rectangle(540,-M,700,H+2*M); c.clip(); glow(c,810,600,560,'ffc0a0',.4); c.restore()
def grandpa(c,t):
    c.move_to(-200,1500); c.curve_to(-220,280,-180,190,-60,150); c.line_to(60,150); c.curve_to(180,190,220,280,200,1500); c.close_path(); fill(c,'d98a3a'); [line(c,[(x,200+abs(x)*.3),(x,1500)],10,'b06a24') for x in range(-170,180,34)]
    face(c,'f0c4a0','d6a17c',(0,1),.62,0,None,'efeaf2',1); c.move_to(-84,66); c.curve_to(-50,30,50,30,84,66); c.curve_to(100,190,-100,190,-84,66); fill(c,'f6f2fa'); curve(c,[(-24,92),(-8,102),(8,102),(24,92)],7,'a06a70')
    c.move_to(-116,-40); c.curve_to(-120,-190,120,-190,116,-40); c.close_path(); fill(c,'4a5a8a'); ell(c,0,-46,142,24,'36446e')
def mayor(c,t):
    c.move_to(-215,1500); c.curve_to(-230,280,-190,190,-60,150); c.line_to(60,150); c.curve_to(190,190,230,280,215,1500); c.close_path(); fill(c,'2a1a4a'); poly(c,[(-50,150),(50,150),(20,420),(-20,420)]); fill(c,'fff6ea'); poly(c,[(-14,170),(14,170),(22,380),(0,410),(-22,380)]); fill(c,'d8383c')
    curve(c,[(-130,190),(-110,430),(110,430),(130,190)],20,GOLD); ell(c,0,376,48,48,'ffdf8a'); star(c,0,376,15)
    face(c,'8a5334','6a3c24',(-.2+.4*math.sin(t*2),0),.2,-1.1,'flat','1c1012'); curve(c,[(0,66),(-30,54),(-60,56),(-72,78)],14,'1c1012'); curve(c,[(0,66),(30,54),(60,56),(72,78)],14,'1c1012')
    rect(c,-86,-260,172,190,'1c1236'); rect(c,-86,-120,172,36,'d8383c'); ell(c,0,-78,150,22,'1c1236')
    w=.18*math.sin(t*9)
    with at_(c,150,520,1,w): line(c,[(0,240),(0,30)],76,'2a1a4a'); rr(c,-44,-60,88,96,30); fill(c,'8a5334'); line(c,[(-14,-50),(-14,-140)],28,'8a5334')
def f3(c,t,u):
    a=sm((t-at(3)+.2)/.3); b=sm((t-at(3)-1.55)/.25)
    c.save(); c.rectangle(-M,-M,540+M,H+2*M); c.clip()
    with at_(c,270,520+700*(1-a),1.25): grandpa(c,t)
    c.restore(); c.save(); c.rectangle(540,-M,540+M,H+2*M); c.clip()
    with at_(c,790,520+900*(1-b),1.15): mayor(c,t)
    c.restore(); rect(c,533,-M,14,H+2*M,'fff4dc')
def b4(c):
    nightsky(c,1200); ground(c,CX,1050-R0,R0); row(c,CX,1050-R0,R0,-.27,.27,1.5,9)
def starin(c,r,t=0,off=-1):
    grad(c,-r,-r,2*r,2*r,[(0,'1a1758',1),(1,'5a3a9a',1)]); q=np.random.RandomState(6)
    for i in range(22): star(c,q.uniform(-r,r),q.uniform(-r,r),q.uniform(.02,.045)*r,.8+.2*math.sin(t*3+i))
def f4(c,t,u):
    k=sm((t-at(4)-.35)/.45); d=sm((t-at(5)+.1)/.35)
    with at_(c,520,520,1.7): hero(c,t,(.25*d+.5*k*(1-d),.95*d+.3*k),.28*d,'sly' if d>.5 else 'smile',.4)
    y=1900-900*k
    line(c,[(960,2000),(770,y+330)],150,'d9622e'); mirror(c,740,y,185,.12*math.sin(t*1.5)-.1,lambda c,r:starin(c,r,t))
    if k>.9:
        g=max(0,1-abs(t-at(4)-1.0)/.4); [line(c,[(620-dx*g,y-130-dy*g),(620+dx*g,y-130+dy*g)],10,'ffffff',g) for dx,dy in((90,0),(0,90))]
# scene 5: looking into the sky, panels switching off
NX,NY=6,12
OFF0=at(6)+1.45
def panel(c,i,j,al=1):
    x,y=i*PW,j*PH-90; rect(c,x+3,y+3,PW-6,PH-6,'0d2230',al)
def hidden(c,t):
    hull(c); 
    c.save(); c.translate(0,0); upside(c,t); c.restore()
def upside(c,t,z=1,people=False):
    """the other town, hanging from the top"""
    with at_(c,540,560,1,PI):
        ground(c,0,560-R0-60,R0,'5a7a8a','16303e','a8e0e0')
def f5(c,t,u):
    q=np.random.RandomState(3)
    for i in range(NX):
        for j in range(NY):
            d=t-(OFF0+q.uniform(0,.55)); 
            if d>0:
                x,y=i*PW,j*PH-90; rect(c,x,y,PW+1,PH+1,'08131f'); rr(c,x+8,y+8,PW-16,PH-16,10); fill(c,'10283a'); rr(c,x+8,y+8,PW-16,PH-16,10); c.set_line_width(4); c.set_source_rgba(*hx('2f5a70')); c.stroke()
                if d<.12: rect(c,x,y,PW,PH,'eaf6ff',.8*(1-d/.12))
                else: ell(c,x+PW-28,y+28,6,6,'ff5a4a',.5+.5*math.sin(t*9+i+j))
def b5(c):
    grad(c,*ALL,SKY); q=np.random.RandomState(21)
    for _ in range(120): star(c,q.uniform(-60,1140),q.uniform(-60,1980),q.uniform(3,10))
def b6(c):
    hull(c); glow(c,540,640,700,'5ad0d8',.25)
    for i in range(-2,8): line(c,[(i*180,-M),(540+(i*180-540)*.55,700),(i*180,1500)],4,'2f6a7a',.35)
    with at_(c,540,250,1,PI): ground(c,0,-R0,R0,'4f7f92','14303e','b8f0ea'); row(c,0,-R0,R0,-.25,.25,1.3,15,tw=.05)
    with at_(c,540,0): 
        for x,y in((-330,280),(-120,272),(130,272),(350,284)): lantern(c,x,y,1,0)
    ground(c,CX,1250-R0,R0); row(c,CX,1250-R0,R0,-.27,.27,1.0,7)
def f6(c,t,u):
    q=np.random.RandomState(9)
    for i in range(40): x=(q.uniform(0,1200)+t*q.uniform(8,30))%1200-60; ell(c,x,q.uniform(300,1100),3,3,'d8fbff',.35+.3*math.sin(t*2+i))
    with at_(c,300,1800,1.15): person(c,2,1,t=t)
    with at_(c,800,1800,1.1): person(c,7,1,t=t)
def b7(c):
    hull(c); glow(c,540,900,800,'5ad0d8',.3)
    with at_(c,540,560,1,PI): ground(c,0,-R0,R0,'6a98a8','14303e','b8f0ea'); row(c,0,-R0+30,R0-90,-.27,.27,1.5,22,tw=-.03)
def f7(c,t,u):
    for i in range(6):
        x=60+i*195; y=430-((x-540)/540)**2*0
        with at_(c,x,y+(30 if i%2 else 0),1.15,PI): person(c,i*2+1,1,t=t)
def b8(c):
    grad(c,*ALL,[(0,'050716',1),(1,'0c1030',1)]); q=np.random.RandomState(8)
    for _ in range(200): ell(c,q.uniform(-60,1140),q.uniform(-60,1980),q.uniform(1,3.4),q.uniform(1,3.4),'ffffff',q.uniform(.3,.95))
    glow(c,980,1500,700,'6a4ae0',.35)
def f8(c,t,u):
    x0,x1,y0,y1=60,880,330,1090; ym=(y0+y1)/2
    f=1+.12*math.sin(t*20)
    for y in(ym-230,ym,ym+230): glow(c,-10,y,200*f,'5ad8ff',.9); poly(c,[(20,y-80),(80,y-50),(80,y+50),(20,y+80)]); fill(c,'8a98b0')
    # hull with rounded nose
    c.new_path(); c.move_to(x0,y0-34); c.line_to(x1-60,y0-34); c.curve_to(1080,y0,1080,y1,x1-60,y1+34); c.line_to(x0,y1+34); c.close_path(); c.set_source(lg(c,0,y0,0,y1,[(0,'e8eef8',1),(.5,'9aa8c4',1),(1,'56627e',1)])); c.fill()
    c.save(); c.rectangle(x0+30,y0,x1-x0-60,y1-y0); c.clip_preserve(); c.set_source(lg(c,0,y0,0,y1,[(0,'123a48',1),(1,'123a48',1)])); c.fill()
    rect(c,x0,y0,900,26,'5a8a9a'); rect(c,x0,y1-26,900,26,'8a6a9a')
    r=np.random.RandomState(5); x=x0+80; k=0
    while x<x1-50:
        w=r.uniform(58,80); h=r.uniform(70,130)
        with at_(c,x,y1-26): hs(c,w,h,k,k+50)
        with at_(c,x,y0+26,1,PI): hs(c,w,h*.9,k+3,k+90)
        x+=w*1.12; k+=1
    c.restore()
    # painted sky layer in the middle slides in
    k=sm((t-at(9)-.25)/.6); c.save(); c.rectangle(x0+30,y0,(x1-x0-60)*k,y1-y0); c.clip(); grad(c,x0,ym-46,900,92,[(0,'3b2a86',1),(.5,'141246',1),(1,'3b2a86',1)]); [star(c,x0+70+i*58,ym+(18 if i%2 else -18),5) for i in range(14)]; line(c,[(x0,ym-46),(x1,ym-46)],6,GOLD); line(c,[(x0,ym+46),(x1,ym+46)],6,GOLD); c.restore()
    for i in range(3): ell(c,930,ym-120+i*120,26,26,'1a2a4a'); ell(c,930,ym-120+i*120,17,17,'8ff0ff')
    [line(c,[(x,y0-34),(x,y0-6)],5,'6a7894') for x in range(120,860,90)]
# old woman's rooftop
def b9(c):
    hull(c); glow(c,540,700,800,'ffb45a',.4)
def roof(c,t,face_=True):
    row(c,CX,1040-R0,R0,-.27,.27,1.3,31)
    grad(c,-M,1040,W+2*M,1100,[(0,'d07a5a',1),(1,'3a1830',1)]); rect(c,-M,1010,W+2*M,44,'f0b48a')
    for i in range(-1,9): rect(c,i*150,1060,70,600,'8a3f48',.35)
    for x,y in((120,985),(270,985),(820,985),(960,985)): lantern(c,x,y,1.5,t)
def f9(c,t,u):
    k=sm((t-at(10)-1.0)/.75); a=PI*(1-k)
    c.save(); c.translate(540,700); c.rotate(a); c.scale(.62+.38*k,.62+.38*k); c.translate(-540,-700)
    c.rectangle(-900,-900,3000,3700); fill(c,'123644'); glow(c,540,700,900,'ffb45a',.4); ground(c,CX,1040-R0,R0); 
    rect(c,-900,1040,3000,2000,'5a2a40'); roof(c,t)
    with at_(c,470,640,1.3): oldw(c,t,(.5,.85),.2)
    line(c,[(655,960),(870,1190),(800,1050)],100,'2a8a72'); mirror(c,790,800,150,.1+.05*math.sin(t*1.6),lambda c,r:starless(c,r,t),sk='e8b894'); c.restore()
def starless(c,r,t): grad(c,-r,-r,2*r,2*r,[(0,'123a48',1),(1,'1f5a68',1)]); [glow(c,x*r,y*r,r*.4,'ffb347',.8) for x,y in((-.5,.3),(.1,.5),(.5,.1),(-.1,-.2),(.4,-.5))]
def b10(c):
    grad(c,-M,-M,W+2*M,720+M,[(0,'8a4a4a',1),(1,'2a6a72',1)]); grad(c,-M,720,W+2*M,H,[(0,'5a3a9a',1),(1,'1a1246',1)])
def f10(c,t,u):
    b=sm((t-at(11)-.9)/.3)
    c.save(); c.rectangle(-M,-M,W+2*M,720+M); c.clip(); glow(c,540,300,700,'ffc07a',.5)
    with at_(c,540,370,1.35,PI): oldw(c,t,(0,.75),.12,'smile')
    c.restore(); c.save(); c.rectangle(-M,720,W+2*M,H); c.clip(); glow(c,540,1050,600,'a8a0ff',.4)
    with at_(c,540,1080,1.3): hero(c,t,(0,-.75 if b>.5 else .6),0,'o',1,1.12)
    c.restore(); rect(c,-M,712,W+2*M,16,'fff4dc')
    if b: glow(c,540,720,260*b,'fff0b0',.9*(1-.4*b)); star(c,540,720,30*b)
# lantern letters from a 5x5 dot font
FONT={'W':'10001 10001 10101 11011 10001','E':'11111 10000 11110 10000 11111','A':'01110 10001 11111 10001 10001','R':'11110 10001 11110 10010 10001','I':'111 010 010 010 111','V':'10001 10001 10001 01010 00100','D':'11110 10001 10001 10001 11110','6':'11111 10000 11111 10001 11111','0':'11111 10001 10001 10001 11111','Y':'10001 01010 00100 00100 00100','S':'11111 10000 11111 00001 11111','G':'11111 10000 10011 10001 11111','O':'11111 10001 10001 10001 11111',' ':'00 00 00 00 00'}
def dots(s,cx,y,g):
    w=sum(len(FONT[q].split()[0])+1 for q in s)-1; x=cx-(w-1)*g/2; o=[]
    for q in s:
        rows=FONT[q].split()
        o+=[(x+i*g,y+j*g) for j,rw in enumerate(rows) for i,b in enumerate(rw) if b=='1']; x+=(len(rows[0])+1)*g
    return o
def rooftop(c):
    grad(c,*ALL,[(0,'4a2a4a',1),(1,'24122e',1)])
    for j in range(-1,17):
        for i in range(-2,11): rr(c,i*120+(j%2)*60,j*120-30,112,112,8); fill(c,'6a3c58' if (i*3+j)%4 else '7a4862',.55)
    
b11=rooftop
def f11(c,t,u):
    q=np.random.RandomState(4)
    P=[(q.uniform(60,1020),q.uniform(690,1230)) for _ in range(38)]
    c.save(); c.translate(540,-40)
    # skirt hem and boots seen from her side
    poly(c,[(-250,-100),(250,-100),(330,440),(-330,440)]); c.set_source(lg(c,-300,0,300,0,[(0,'3fae8a',1),(1,'14504e',1)])); c.fill(); [line(c,[(x*.75,0),(x,430)],8,'14504e',.6) for x in range(-280,300,80)]
    line(c,[(-325,440),(325,440)],26,'ff9ac0')
    for x in(-90,90): rr(c,x-70,440,140,190,60); fill(c,'7a3424'); rr(c,x-70,560,140,70,34); fill(c,'4a1c18')
    c.restore()
    for i,(x,y) in enumerate(sorted(P,key=lambda p:p[1])):
        k=sm((t-at(12)-.35-i*.045)/.2)
        if k: lantern(c,x,y,1.7*k,t)
def f12b(c,t,al=1): pass
def b12(c): b6(c)
BACK0=at(14)-1.05
def f12(c,t,u):
    q=np.random.RandomState(14)
    T=at(13)
    for i in range(NX):
        for j in range(NY):
            d=t-(BACK0+q.uniform(0,.5)); x,y=i*PW,j*PH-90
            if d>0:
                rect(c,x,y,PW+1,PH+1,'241c66'); c.save(); c.rectangle(x,y,PW,PH); c.clip(); r=np.random.RandomState(i*20+j); [star(c,x+r.uniform(20,160),y+r.uniform(20,150),r.uniform(4,9)) for _ in range(3)]; c.restore()
                if d<.12: rect(c,x,y,PW,PH,'eaf6ff',.8*(1-d/.12))
    n=None
    if T-.1<=t<T+.75: n='3'; s=t-T+.1
    elif T+.75<=t<T+1.45: n='2'; s=t-T-.75
    elif T+1.45<=t<BACK0+.3: n='1'; s=t-T-1.45
    if n: k=1+.35*math.exp(-s*9); ell(c,540,690,190*k,190*k,'0a0c24',.88); arcl(c,540,690,165*k,0,7,14,GOLD); text(c,540,785,n,260*k,'fff6dc')
CUT=at(14)+2.75
L1=dots('WE',540,190,44); L2=dots('ARRIVED',540,455,22.5); L3=dots('60 YEARS',540,635,20.5); L4=dots('AGO',540,815,44)
def planet(c,x,y,r,t):
    glow(c,x,y,r*1.7,'7af0ff',.6); c.save(); c.new_path(); c.arc(x,y,r,0,7); c.clip(); c.set_source(lg(c,x-r,y-r,x+r,y+r,[(0,'7af0ff',1),(.5,'2a9ae0',1),(1,'123a8a',1)])); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
    for a,b,p,q,h in((-.45,-.35,.42,.26,.3),(-.2,.05,.25,.34,-.4),(.45,.25,.34,.30,.5),(.3,-.55,.3,.15,.1),(-.5,.62,.3,.14,0)): ell(c,x+a*r+t*3,y+b*r,p*r,q*r,'58c86a',1,h); ell(c,x+a*r-10+t*3,y+b*r-8,p*r*.7,q*r*.6,'9ae87a',.8,h)
    for a,b,p in((-.2,-.62,.5),(.3,-.1,.42),(-.45,.3,.4),(.2,.62,.5)): ell(c,x+a*r+t*9,y+b*r,p*r,.05*r,'ffffff',.8,-.12); ell(c,x+a*r+.15*r+t*9,y+b*r+.06*r,p*r*.6,.04*r,'ffffff',.7,-.12)
    ell(c,x+r*.35,y+r*.35,r*1.25,r*1.25,'000000',0); c.restore(); arcl(c,x,y,r,0,7,5,'c8fbff',.8)
def f13(c,t,u):
    if t<CUT:
        T=at(14)
        for i,(P,s,d) in enumerate(((L1,1.2,0),(L2,.68,.12),(L3,.62,.85),(L4,1.2,1.45))):
            k=sm((t-T-d+.1)/.3)
            for x,y in P: ell(c,x,y,6,6,'2a1430',.7)
            if k: [lantern(c,x,y,s*k,t) for x,y in P]
    else:
        v=t-CUT; rect(c,*ALL,'0e2638')
        for n,(R,s) in enumerate(((1130,2.0),(800,1.25),(575,.8))):
            c.new_path(); c.arc(540,640,R,0,7); c.set_source_rgba(*hx(['1c3a4e','2a5264','38697a'][n])); c.fill(); arcl(c,540,640,R,0,7,16-4*n,'b8e0e0',.7)
            row(c,540,640,R-6,-PI,PI-.1,s*.95,40+n)
        ell(c,540,640,395,395,'0a1224'); arcl(c,540,640,395,0,7,30,'d8c08a'); [ell(c,540+395*math.cos(a),640+395*math.sin(a),8,8,'7a5a3a') for a in np.arange(24)*PI/12]
        c.save(); c.new_path(); c.arc(540,640,380,0,7); c.clip(); q=np.random.RandomState(2); [ell(c,540+q.uniform(-380,380),640+q.uniform(-380,380),2.5,2.5,'ffffff',.8) for _ in range(60)]; planet(c,540,680,300,v); c.restore()
        if v<.2: rect(c,*ALL,'fff6dc',.7*(1-v/.2))
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,rooftop]; FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13]
Z=[(1.0,1.10,540,800),(1,1.05,540,520),(1,1.06,540,640),(1,1.04,540,600),(1,1.05,540,650),(1.12,1.0,540,700),(1.12,1.0,540,420),(1,1.08,540,520),(1,1.05,540,700),(1,1.05,540,700),(1,1.08,540,720),(1,1.05,540,900),(1,1.03,540,690),(1,1.03,540,640)]
FOG=[.03]*14; MUTE=set(); FADE_IN=set(); FADE_OUT=set()
def extra_zoom(s,t): return .10*sm((t-CUT)/2.5) if s==13 else 0
