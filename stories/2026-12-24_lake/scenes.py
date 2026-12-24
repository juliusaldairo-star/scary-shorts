from lib import *
# --- backgrounds
def b0(c):
    sky(c,1000,moon=(250,420,62)); trees(c,1000,60,150,'0c1a22',2); water(c,1000,mx=250); rect(c,-M,996,W+2*M,7,'070e14')
    house(c,680,1002,.5); trees(c,1004,90,190,'060c12',5,30,(560,800))
    r=np.random.RandomState(8)
    for _ in range(120):
        x=r.uniform(-M,W+M); h=r.uniform(120,360)*(.45+abs(x-540)/800); c.move_to(x,H+M); c.curve_to(x,H-h*.5,x+r.uniform(-20,20),H-h,x+r.uniform(-50,50),H-h-40); c.set_line_width(r.uniform(3,7)); c.set_source_rgba(*hx('020508')); c.stroke()
def b1(c):
    sky(c,1240,moon=(870,300,48),seed=4); trees(c,1240,220,430,'0b1820',7,60); house(c,540,1244,2.1); trees(c,1250,200,420,'050a10',9,60,(170,910)); water(c,1240); rect(c,-M,1234,W+2*M,12,'04080d')
def b2(c):
    sky(c,900,moon=(790,330,50),seed=6); trees(c,900,50,120,'0b1820',12); house(c,470,902,.28); water(c,900,mx=790)
    for x,w in((-M,M+130),(950,W)): wood(c,x,-M,w,H+2*M,3)
    wood(c,-M,-M,W+2*M,M+150,4); wood(c,-M,1290,W+2*M,H,5); wood(c,530,150,22,1140,6); wood(c,130,690,820,22,7)
def bw(c,bright=1):
    wood(c,-M,-M,W+2*M,H+2*M,21,'0f1217','07090d'); glow(c,540,760,900,'ff9a2e',.3)
    lit(c,190,300,700,900,1,False); wood(c,150,1200,780,52,22,'1c1512','0c0908')
    for q in((150,260,40,990),(890,260,40,990),(150,260,780,40)): rect(c,*q,'0b0a0c')
def b5(c):
    sky(c,960,moon=(540,430,120),seed=9); trees(c,960,60,170,'0c1a22',14); water(c,960,mx=540)
def ruinwall(c,x,y,w,h,ox,oy,ow,oh,seed=2,col='05080d'):
    r=np.random.RandomState(seed); p=[(x,y+h)]; n=16; 
    for i in range(n+1):
        f=i/n; p+=[(x+w*f,y+h*.34*abs(f-.42)**1.1*1.7+r.uniform(-1,1)*h*.028)]
    p+=[(x+w,y+h)]; c.set_fill_rule(1); poly(c,p); c.rectangle(ox,oy,ow,oh); fill(c,col); c.set_fill_rule(0)
def b6(c):
    sky(c,1330,moon=(600,740,130),seed=10,bot='2b4650'); trees(c,1330,160,330,'0c1920',15,50)
    ruinwall(c,170,420,760,960,430,640,240,330); rect(c,412,964,276,20,'0d1218')
    rect(c,-M,1320,W+2*M,H,'04070b'); r=np.random.RandomState(4)
    for _ in range(16):
        x=r.uniform(-20,W); a=r.uniform(-.5,.5); l=r.uniform(120,340); y=1360+r.uniform(0,60); line(c,[(x,y),(x+l*math.sin(a),y-l*math.cos(a)*.7)],r.uniform(10,22),'04070b')
def b7(c):
    sky(c,700,bot='2b4650',seed=11,moon=(820,250,60)); trees(c,700,120,260,'0c1920',16,44); rect(c,-M,690,W+2*M,60,'070b10')
    rect(c,-M,-M,M+90,900,'05070b'); rect(c,990,-M,W,900,'05070b'); wood(c,-M,740,W+2*M,560,31,'5a4a3e','2c231e'); wood(c,-M,1300,W+2*M,H,32,'16110f','070606')
    glow(c,760,820,620,'b9d3dc',.22)
def b8(c):
    sky(c,960,moon=(300,330,56),seed=12); trees(c,960,60,150,'0b1820',18); house(c,640,962,.42); trees(c,964,80,170,'060c12',19,30,(540,750)); water(c,960,mx=300)
BG=[b0,b1,b2,bw,bw,b5,b6,b7,b8,bw]
# --- animated foreground, t = absolute time, u = scene progress
def f0(c,t,u):
    fl=.88+.12*math.sin(t*9)*math.sin(t*3.1); lit(c,655,905,50,62,fl)
    for i in range(18): 
        w=(26-i*.6)*(1+.35*math.sin(t*3+i*1.7)); x=680+6*math.sin(t*2+i); line(c,[(x-w,1016+i*17),(x+w,1016+i*17)],4,'ffab4a',.5*(1-i/18))
def f1(c,t,u):
    lit(c,420,760,240,300,1,False); a=sm((t-at(2)+.15)/.5)
    c.save(); c.rectangle(420,760,240,300); c.clip()
    if a>0: man(c,515,1062,.72,wave(t),col=INK) if a>=1 else (c.push_group(),man(c,515,1062,.72,wave(t)),c.pop_group_to_source(),c.paint_with_alpha(a))
    c.restore(); rect(c,412,752,256,9,INK); rect(c,412,1058,256,12,INK); rect(c,537,760,6,300,INK,.9)
    for i in range(16): 
        w=(100-i*3)*(1+.2*math.sin(t*3+i*1.7)); line(c,[(540-w,1262+i*24),(540+w,1262+i*24)],6,'ffab4a',.3*(1-i/16))
def f2(c,t,u):
    lit(c,455,842,28,36,1,False); r=sm((t-starts[2]-.25)/.5)
    man(c,540,1560,1.75,(1-r)*2.3+r*wave(t) if r>0 else None,col='020407')
def f3(c,t,u):
    c.save(); c.rectangle(190,300,700,900); c.clip(); man(c,425,1210,1.62,wave(t)); c.restore(); rect(c,533,300,14,900,'0b0a0c')
    n=(t-at(4))/(L[4]['end']-at(4))*5
    for i in range(5):
        k=sm((n-i)*2.5+.6); x=340+i*100; c.arc(x,215,26,0,7); fill(c,'1b2430'); 
        if k>0: glow(c,x,215,70,'b9d3dc',.4*k); c.arc(x,215,26,0,7); fill(c,'dfe6df',k)
def f4(c,t,u):
    p=sm((t-at(6)+.05)/.16); c.save(); c.rectangle(190,300,700,900); c.clip(); man(c,370,1210,1.55,None,point=p); c.restore(); rect(c,190,300,8,900,'0b0a0c')
def f5(c,t,u):
    y=1150+7*math.sin(t*1.7); x=430+120*u; ph=math.sin(t*2.6); c.save(); c.translate(x,y); c.rotate(.02*math.sin(t*1.3))
    line(c,[(20,-60),(-120-50*ph,70)],9,'03060a'); c.move_to(-280,-52); c.curve_to(-190,60,190,60,290,-62); c.curve_to(150,-28,-150,-28,-280,-52); fill(c,'03060a')
    a=.22*ph; hx_,hy=-30+190*math.sin(-a)*.6,-215; line(c,[(-30,-30),(hx_,hy+60)],78,'03060a'); c.arc(hx_-2,hy-2,38,0,7); fill(c,'03060a'); line(c,[(hx_,hy+60),(70-40*ph,-80)],24,'03060a'); line(c,[(-30,-24),(80,-50)],34,'03060a')
    line(c,[(70-40*ph,-80),(200+80*ph,66)],10,'03060a'); c.restore()
    for i in range(12): w=(300-i*12)*(1+.08*math.sin(t*3+i)); line(c,[(x-w,y+62+i*16),(x+w,y+62+i*16)],7,'03070c',.42*(1-i/12))
def f6(c,t,u): pass
GL=dict(I=[[(.5,0),(.5,1)]],W=[[(0,0),(.25,1),(.5,.35),(.75,1),(1,0)]],A=[[(0,1),(.5,0),(1,1)],[(.2,.62),(.82,.6)]],S=[[(.95,.1),(.4,0),(.05,.25),(.9,.65),(.6,1),(0,.9)]],N=[[(0,1),(.05,0),(.92,1),(1,0)]],E=[[(.95,0),(0,.04),(.03,1),(1,.96)],[(.02,.5),(.75,.47)]],V=[[(0,0),(.5,1),(1,0)]],R=[[(0,1),(.03,0),(.9,.1),(.85,.45),(.05,.52),(1,1)]],G=[[(.95,.12),(.45,0),(0,.4),(.1,.9),(.7,1),(.95,.6),(.5,.58)]],T=[[(0,.03),(1,0)],[(.5,0),(.47,1)]],Y=[[(0,0),(.5,.5)],[(1,0),(.35,1)]],O=[[(.5,0),(.05,.3),(.1,.85),(.55,1),(.95,.65),(.85,.12),(.45,.02)]],U=[[(0,0),(.08,.85),(.5,1),(.9,.85),(1,0)]])
_r=np.random.RandomState(5); STR=[]
for txt,y0,h,w,sp in (("I WAS NEVER",850,125,52,24),("WAVING AT YOU",1050,125,46,20)):
    x=540-(len(txt)*(w+sp)-sp)/2
    for ch in txt:
        for q in GL.get(ch,[]): STR.append([(x+a*w+_r.uniform(-5,5),y0+b*h+_r.uniform(-7,7)) for a,b in q])
        x+=w+sp
def f7(c,t,u):
    k=cl((t-at(11)+.05)/1.6)*len(STR)
    for i,q in enumerate(STR):
        f=cl(k-i)
        if f<=0: break
        n=f*(len(q)-1); m=int(n); p=q[:m+1]
        if m<len(q)-1: g=n-m; p=p+[(q[m][0]+(q[m+1][0]-q[m][0])*g,q[m][1]+(q[m+1][1]-q[m][1])*g)]
        if len(p)<2: continue
        line(c,[(a+4,b+5) for a,b in p],9,'b59a80',.7); line(c,p,11,'080504'); line(c,[(a+7,b-6) for a,b in p],2.5,'080504',.8)
def f8(c,t,u):
    k=t-at(13)+.1; on=0 if k<0 else (.3 if .1<k<.2 else 1)
    if on:
        lit(c,620,884,42,50,on)
        for i in range(16): w=(24-i*.6)*(1+.35*math.sin(t*3+i*1.7)); line(c,[(641-w,976+i*17),(641+w,976+i*17)],4,'ffab4a',.5*(1-i/16))
    ruinwall(c,-300,-700,1700,2900,170,240,740,1010,3); man(c,380,1470,1.35,None,col='010204')
def f9(c,t,u):
    c.save(); c.rectangle(190,300,700,900); c.clip()
    r=sm((t-starts[9])/1.6); dx=(1-r)*-60; c.translate(dx,0)
    c.move_to(330,1210); c.curve_to(350,900,350,700,430,610); c.curve_to(480,570,560,570,600,620); c.curve_to(660,720,650,950,690,1210); c.close_path(); fill(c,INK)
    c.save(); c.translate(500,455); c.rotate(-.3+.05*math.sin(t*.9)); c.scale(.62,1); c.arc(0,0,135,0,7); c.restore(); fill(c,INK); line(c,[(505,560),(515,650)],58,INK)
    line(c,[(400,660),(310,900),(345,1210)],40,INK)
    a=.2*math.sin((t-starts[9])*2.1)-.06; el=(705,850); hx_,hy=el[0]+math.sin(a)*390,el[1]-math.cos(a)*390
    line(c,[(610,660),el],36,INK); line(c,[el,(hx_,hy)],27,INK); c.arc(hx_,hy,27,0,7); fill(c,INK)
    for k in(-.62,-.3,0,.3,.6): line(c,[(hx_,hy),(hx_+math.sin(a+k)*70,hy-math.cos(a+k)*70),(hx_+math.sin(a+k*.7)*128,hy-math.cos(a+k*.7)*128)],9,INK)
    o=sm((t-L[15]['end']-.25)/.25)
    if o>0:
        for ex,ey in((462,470),(530,448)): glow(c,ex,ey,34,'ffffff',.5*o); c.save(); c.translate(ex,ey); c.scale(1,o); c.arc(0,0,9,0,7); c.restore(); fill(c,'fdfbf0')
    c.restore(); rect(c,190,300,8,900,'0b0a0c')
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
# zoom start,end,focus
Z=[(1,1.24,680,960),(1,1.22,540,900),(1.03,1.1,540,900),(1,1.07,540,750),(1.0,1.1,540,700),(1,1.09,540,900),(1.12,1.0,540,900),(1.0,1.1,540,950),(1.0,1.14,600,900),(1.0,1.2,520,560)]
FOG=[.5,.35,.14,.05,.05,.7,.55,.2,.4,.05]

MUTE={11}      # line indexes with no caption (text is drawn in the scene)
FADE_IN={1,2,3,5,6,7,8}; FADE_OUT={0,1,2,4,5,6,7}
def extra_zoom(s,t): return .16*sm((t-at(6)+.05)/.14) if s==4 else 0
