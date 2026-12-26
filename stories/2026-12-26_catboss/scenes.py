from lib import *
# --- small drawing kit for this story
def grad(c,y0,y1,a,b):
    c.set_source(lg(c,0,y0,0,y1,[(0,a,1),(1,b,1)])); c.rectangle(-M,y0,W+2*M,y1-y0+2); c.fill()
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    if rx<=0 or ry<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def rr(c,x,y,w,h,r,col,a=1):
    c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path(); fill(c,col,a)
def txt(c,x,y,s,size,col,a=1,left=False):
    if a<=0: return
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x if left else x-e[2]/2-e[0],y); c.text_path(s); fill(c,col,a)
def bez(c,p,w,col,a=1):
    c.new_path(); c.set_line_cap(1); c.set_line_join(1); c.set_line_width(w); c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_source_rgba(*hx(col,a)); c.stroke()
def pop(t,t0,d=.22):
    k=cl((t-t0)/d); return 0 if k<=0 else sm(k)*(1+.22*math.sin(k*math.pi))
def at_scale(c,x,y,k,f):
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); f(); c.restore()
FUR='8d97a8'; FD='667085'; WHT='f7f3ea'; NV='22304a'; TIE='e8483f'; EYE='b9e04a'
def head(c,x,y,s,look=(0,0),lid=.38,tilt=0,closed=False,blink=0):
    """our cat: grey tabby with white muzzle and a permanently unimpressed stare"""
    c.save(); c.translate(x,y); c.rotate(tilt); c.scale(s,s)
    for d in(-1,1):
        poly(c,[(d*34,-78),(d*112,-172),(d*122,-34)]); fill(c,FUR); poly(c,[(d*58,-86),(d*102,-140),(d*106,-58)]); fill(c,'eaa6a6')
    ell(c,0,0,132,104,FUR)
    for k in(-34,0,34): line(c,[(k,-98+abs(k)*.12),(k*.8,-58)],13,FD)
    for d in(-1,1):
        line(c,[(d*126,4),(d*92,12)],11,FD); line(c,[(d*118,34),(d*88,34)],11,FD)
    for d in(-1,1): ell(c,d*26,46,42,34,WHT)
    closed=closed or blink
    for d in(-1,1):
        ex=d*54; ey=-8
        if closed: bez(c,[(ex-30,ey),(ex-14,ey+20),(ex+14,ey+20),(ex+30,ey)],8,NV); continue
        c.save(); c.translate(ex,ey); c.scale(36,34); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.save(); c.clip()
        rect(c,ex-40,ey-40,80,80,EYE); ell(c,ex+look[0]*17,ey+4+look[1]*14,11,24,'14202e'); ell(c,ex+look[0]*17-5,ey-4+look[1]*14,5,6,'ffffff')
        rect(c,ex-40,ey-40,80,74*lid+4,FD); c.restore()
        line(c,[(ex-35,ey-36+74*lid),(ex+35,ey-36+74*lid)],6,NV) if lid<.95 else None
    poly(c,[(-15,26),(15,26),(0,42)]); fill(c,'e07f86')
    bez(c,[(0,42),(-2,60),(-24,64),(-32,54)],6,NV); bez(c,[(0,42),(2,60),(24,64),(32,54)],6,NV)
    for d in(-1,1):
        for k in(-1,0,1): line(c,[(d*62,46+k*9),(d*158,42+k*24)],3,'ffffff',.85)
    c.restore()
def tie(c,x,y,s,col=TIE):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-20,0),(20,0),(12,26),(-12,26)]); fill(c,col); poly(c,[(-12,26),(12,26),(27,112),(0,142),(-27,112)]); fill(c,col); poly(c,[(-16,48),(15,40),(18,56),(-18,65)]); fill(c,'ffd2a0'); c.restore()
def blk(t): return 1 if (t%3.1)<.11 else 0
def cat(c,x,y,s,t,look=(0,0),lid=.38,tilt=0,paw=None,tied=True,tail=1,closed=False,front=True):
    """sitting, facing us; y = floor; paw = (dx,dy) reach in cat units"""
    c.save(); c.translate(x,y); c.scale(s,s); w=34*math.sin(t*2.1)
    bez(c,[(tail*96,-36),(tail*230,-10),(tail*250,-120+w),(tail*(186+w*.6),-190+w)],40,FUR); bez(c,[(tail*238,-116+w),(tail*234,-140+w),(tail*(216+w*.3),-168+w),(tail*(186+w*.6),-190+w)],40,FD)
    c.new_path(); c.move_to(-132,0); c.curve_to(-160,-120,-96,-270,0,-270); c.curve_to(96,-270,160,-120,132,0); c.close_path(); fill(c,FUR)
    for d in(-1,1):
        for k in(-150,-112,-74): line(c,[(d*(122-(k+74)*.22),k),(d*(84-(k+74)*.22),k+8)],12,FD)
    ell(c,0,-118,58,104,WHT)
    for d in(-1,1):
        if paw and d==(1 if paw[0]>0 else -1): continue
        line(c,[(d*42,-90),(d*42,-22)],48,FUR); ell(c,d*44,-14,34,22,WHT)
    if tied: tie(c,0,-226,1)
    if paw:
        d=1 if paw[0]>0 else -1; line(c,[(d*60,-170),(paw[0],paw[1])],46,FUR); ell(c,paw[0]+d*10,paw[1],32,27,WHT)
    c.restore(); head(c,x,y-318*s,s,look,lid,tilt,closed,blk(t))
def person(c,x,y,s,t=0,shirt='2a9d8f',hair='5b3a29',skin='f2b98f',eyes='flat',mouth='flat',hands=((-70,-20),(70,-20)),look=(0,0),glasses=False,bun=False,tieC=None,brow=0,legs=0):
    """bust to waist, y = waist"""
    c.save(); c.translate(x,y+3*math.sin(t*2+x)); c.scale(s,s)
    if bun: ell(c,0,-392,42,40,hair)
    if legs:
        for d in(-1,1): rect(c,-96 if d<0 else 6,-10,90,legs,'2b3a55'); rr(c,(-116 if d<0 else 6),legs-30,110,44,20,'1b2436')
    rect(c,-24,-232,48,50,skin); ell(c,0,-190,24,12,'000000',.12)
    c.new_path(); c.move_to(-104,0); c.curve_to(-112,-130,-104,-194,-30,-200); c.curve_to(-14,-184,14,-184,30,-200); c.curve_to(104,-194,112,-130,104,0); c.close_path(); fill(c,shirt)
    if tieC: poly(c,[(-13,-190),(13,-190),(18,-80),(0,-58),(-18,-80)]); fill(c,tieC)
    ell(c,-80,-286,15,20,skin); ell(c,80,-286,15,20,skin); ell(c,0,-290,82,88,skin)
    c.new_path(); c.move_to(-88,-288); c.curve_to(-98,-400,-30,-406,4,-392); c.curve_to(64,-408,98,-360,88,-288); c.curve_to(76,-340,40,-338,-10,-336); c.curve_to(-50,-334,-76,-330,-88,-288); fill(c,hair)
    for d in(-1,1):
        ex=d*32
        if eyes=='shut': bez(c,[(ex-15,-288),(ex-6,-278),(ex+6,-278),(ex+15,-288)],6,NV)
        elif eyes=='happy': bez(c,[(ex-15,-280),(ex-6,-296),(ex+6,-296),(ex+15,-280)],6,NV)
        else:
            q=19 if eyes=='wide' else 15; ell(c,ex,-286,q,q+2,'ffffff'); ell(c,ex+look[0]*7,-285+look[1]*7,7.5,8.5,NV)
            if eyes=='tired': rect(c,ex-20,-306,40,18,skin); line(c,[(ex-16,-288),(ex+16,-288)],4,NV); bez(c,[(ex-13,-262),(ex-5,-257),(ex+5,-257),(ex+13,-262)],4,'b98563')
        line(c,[(ex-17,-318-brow+d*brow*.4),(ex+17,-318-brow-d*brow*.4)],7,hair)
        if glasses: c.new_path(); c.arc(ex,-286,25,0,7); c.set_line_width(5); c.set_source_rgba(*hx(NV)); c.stroke()
    ell(c,0,-262,9,8,'000000',.12)
    if mouth=='flat': line(c,[(-18,-238),(18,-238)],6,'8a3b33')
    elif mouth=='smile': c.new_path(); c.arc(0,-250,24,.25,2.89); c.close_path(); fill(c,'8a3b33')
    elif mouth=='sad': bez(c,[(-20,-230),(-8,-244),(8,-244),(20,-230)],6,'8a3b33')
    elif mouth=='o': ell(c,0,-236,11,14,'8a3b33')
    for d,h in zip((-1,1),hands):
        if h is None: continue
        ax,ay=d*86,-150; ex_,ey_=(ax+h[0])/2+d*26,(ay+h[1])/2+24
        line(c,[(ax,ay),(ex_,ey_),h],42,shirt); ell(c,*h,25,25,skin)
    c.restore()
def mug(c,x,y,s,rot=0,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.arc(48,-52,26,0,7); c.set_line_width(13); c.set_source_rgba(*hx('f2a63b')); c.stroke()
    rr(c,-50,-104,100,104,14,'f2a63b'); ell(c,0,-102,50,13,'ffd08a'); ell(c,0,-101,40,9,'5a3420'); txt(c,0,-34,'ME',44,WHT); c.restore()
def plant(c,x,y,s):
    for k in(-.8,-.4,0,.4,.8): c.save(); c.translate(x,y-90*s); c.rotate(k); ell(c,0,-90*s,24*s,96*s,['3fa06b','2f8558'][int(k*5)%2]); c.restore()
    poly(c,[(x-54*s,y-100*s),(x+54*s,y-100*s),(x+40*s,y),(x-40*s,y)]); fill(c,'d9764a')
def window(c,x,y,w,h,a='bfe6f7',b='eaf7e4',city=True,seed=3):
    rect(c,x-14,y-14,w+28,h+28,WHT); c.save(); c.rectangle(x,y,w,h); c.clip(); c.set_source(lg(c,0,y,0,y+h,[(0,a,1),(1,b,1)])); c.paint()
    if city:
        r=np.random.RandomState(seed); X=x
        while X<x+w:
            q=r.uniform(50,95); hh=r.uniform(.25,.7)*h; rect(c,X,y+h-hh,q-6,hh,'8fb8cf')
            for i in range(int(hh/34)):
                for j in(.22,.6): rect(c,X+q*j,y+h-hh+14+i*34,q*.17,16,'dff1f5',.8)
            X+=q
    c.restore(); rect(c,x+w/2-5,y,10,h,WHT)
def bubble(c,x,y,s,w,col='ffffff',tc=NV,size=58,tail=-1):
    poly(c,[(x+tail*w*.25,y+40),(x+tail*w*.25+tail*10,y+92),(x+tail*w*.1,y+40)]); fill(c,col); rr(c,x-w/2,y-54,w,108,34,col); txt(c,x,y+22,s,size,tc)
# --- backgrounds
def b0(c):
    grad(c,-M,1180,'ffd166','ffbf5c'); rect(c,-M,1180,W+2*M,H,'a4583f'); window(c,70,170,330,440); window(c,680,170,330,440,seed=8)
    rect(c,-M,1168,W+2*M,16,'fff0cf')
def b1(c):
    grad(c,-M,H+M,'6c5ce7','a29bfe'); rr(c,40,150,1000,1100,40,'1c2438'); rr(c,80,190,920,1010,18,'2c3650')
def b2(c):
    grad(c,-M,H+M,'2ec4b6','7be0c9'); rr(c,70,130,940,740,30,WHT); rr(c,70,130,940,90,30,NV); rect(c,70,180,940,42,NV); txt(c,110,196,'TO: THE WHOLE COMPANY',52,'ffd166',1,True)
    rr(c,-20,960,1120,340,36,'e6e9f0'); 
    for j in range(4):
        for i in range(11): rr(c,8+i*98,984+j*74,86,62,12,'ffffff')
def b3(c):
    grad(c,-M,1100,'ff8fa3','ffc2cf'); rect(c,-M,1100,W+2*M,H,'7a3b69'); rr(c,130,140,560,330,20,WHT); line(c,[(180,410),(300,340),(400,370),(620,200)],12,'e8483f'); line(c,[(180,180),(180,420),(640,420)],6,NV)
def b4(c):
    grad(c,-M,1180,'a8e063','dff5a8'); rect(c,-M,1180,W+2*M,H,'4c8c4a'); window(c,90,160,380,460,'fff3b0','ffe08a',seed=5); poly(c,[(90,620),(470,620),(900,1180),(300,1180)]); fill(c,'fff6c4',.35)
def b5(c):
    c.set_source(lg(c,-M,0,540,0,[(0,'4ea8de',1),(1,'72c3ee',1)])); c.rectangle(-M,-M,540+M,1250+M); c.fill(); c.set_source(lg(c,540,0,W,0,[(0,'3b8fc6',1),(1,'56a9dc',1)])); c.rectangle(540,-M,540+M,1250+M); c.fill()
    poly(c,[(-M,1240),(540,1060),(W+M,1240),(W+M,H+M),(-M,H+M)]); fill(c,'e9c46a'); window(c,90,240,330,420,seed=11); window(c,660,240,330,420,seed=12); plant(c,130,1240,1.25)
def b6(c):
    grad(c,-M,1000,'f4a261','ffd6a5'); rect(c,-M,1000,W+2*M,H,'b5654a'); rect(c,-M,992,W+2*M,14,WHT); rr(c,330,70,420,96,14,NV); txt(c,540,142,'PERFORMANCE REVIEW',46,WHT); 
def b7(c):
    grad(c,-M,H+M,'1d2b5e','4a4e9e'); window(c,620,170,340,400,'1a2452','e58f7b',seed=6); rr(c,60,560,960,420,50,'8a5a44')
def b8(c):
    grad(c,-M,1180,'90dbf4','caf0f8'); rect(c,-M,1180,W+2*M,H,'e07a5f'); 
    for j in range(5):
        for i in range(9): rect(c,-M+i*140+(j%2)*70,1184+j*150,68,148,'f2cc8f',.55)
    rect(c,-M,1168,W+2*M,14,WHT)
def panel(c,y0,a,b,fl,door):
    c.save(); c.rectangle(-M,y0,W+2*M,590); c.clip(); grad(c,y0,y0+590,a,b); rect(c,-M,y0+500,W+2*M,90,fl)
    rect(c,400,y0+60,300,440,'fff8e7'); rect(c,418,y0+78,264,422,'bfe6c8'); c.save(); c.rectangle(418,y0+78,264,422); c.clip(); ell(c,550,y0+520,200,90,'7cc47f'); c.restore(); rect(c,418,y0+500,264,90,fl); poly(c,[(418,y0+78),(330,y0+110),(330,y0+530),(418,y0+500)]); fill(c,door); ell(c,346,y0+320,9,12,'ffd166'); c.restore()
def b9(c):
    rect(c,-M,-M,W+2*M,H+2*M,NV); panel(c,60,'f6bd60','f9dc9c','b5654a','c8553d'); panel(c,670,'84a59d','cfe3dc','5f7f78','c8553d')
    for y,s in((60,'BEFORE'),(670,'NOW')): rr(c,40,y+34,250 if s=='BEFORE' else 170,92,18,NV); txt(c,165 if s=='BEFORE' else 125,y+106,s,68,'ffd166')
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
# --- animated foreground
def desk(c,y,col='7b4b32',top='9c6444'): rect(c,-M,y,W+2*M,34,top); rect(c,-M,y+34,W+2*M,H,col)
def f0(c,t,u):
    rr(c,330,330,470,640,90,'4a2c4f'); rr(c,362,362,406,560,70,'6b3f73')
    cat(c,565,985,1.32,t,look=(-.5*sm((t-1.4)*3),.35*sm((t-1.4)*3)))
    desk(c,975); rr(c,390,1010,360,120,14,'ffd166'); txt(c,570,1104,'THE BOSS',84,NV); mug(c,880,978,1)
    person(c,190,1290,1.05,t,legs=700,eyes='flat',look=(.9*(1-sm((t-1.6)*4)),-.5*(1-sm((t-1.6)*4))),brow=6)
W1=[dict(shirt='e76f51',hair='2b2b2b',skin='c98a62',glasses=True),dict(shirt='457b9d',hair='d9a441',skin='f6c9a4',bun=True),dict(shirt='3d405b',hair='b0b0b0',skin='f0b48a',tieC='e8483f')]
def f1(c,t,u):
    c.save(); rr(c,104,214,872,600,16,'ffd9a0'); c.rectangle(104,214,872,600); c.clip(); plant(c,190,830,1.7); k=1+.1*u
    head(c,560,610,2.0*k,(0,0),.36); ell(c,560,900,300,120,FUR); c.restore()
    e=L[2]; q=cl((t-e['start'])/(e['end']-.9-e['start'])); m=int(q*59); rr(c,760,236,196,76,16,'e8483f'); txt(c,858,296,'%02d:%02d'%(m,(int(t*37)%60) if q<1 else 59),56,WHT)
    b=t>at(3)-.05
    for i,p in enumerate(W1):
        x=104+i*298; c.save(); rr(c,x,838,276,336,14,['bde0fe','ffc8dd','cdeac0'][i]); c.rectangle(x,838,276,336); c.clip()
        person(c,x+138,1190,.84,t+i,eyes='wide' if not b else ('happy' if i==2 else 'flat'),mouth='o' if not b else ('smile' if i==2 else 'flat'),look=(0,-.8),hands=(None,None),**p); c.restore()
        if b and i==2: c.new_path(); c.rectangle(x,838,276,336); c.set_line_width(12); c.set_source_rgba(*hx('ffd166')); c.stroke()
    at_scale(c,800,800,pop(t,at(3)+.35),lambda:bubble(c,0,0,'LEADERSHIP!',350,'ffd166',NV,66,1))
def f2(c,t,u):
    n=int(cl((t-at(4)-.9)/(L[5]['end']-at(4)-.9))*152); c.save(); c.rectangle(80,226,920,634); c.clip()
    for i in range(n): r_=i//19; txt(c,118+(i%19)*46,310+r_*70,'J',64,NV,1,True)
    c.restore()
    for i,(s,x,y,w,col) in enumerate((('GREAT POINT!',330,330,430,'ffd166'),('SO TRUE!',760,500,330,'ff8fa3'),('GENIUS.',400,680,310,'a8e063'))):
        at_scale(c,x,y,pop(t,at(6)+.3+i*.38),lambda:bubble(c,0,0,s,w,col,NV,68,-1 if i%2==0 else 1))
    walk=cl((t-starts[2])/(L[4]['end']-starts[2])); X=-60+700*walk; g=t*9 if walk<1 else 0
    for i,(dx,ph) in enumerate(((-150,0),(-100,3.1),(110,3.1),(160,0))):
        lift=max(0,math.sin(g+ph))*34; line(c,[(X+dx,930),(X+dx+10*math.sin(g+ph),1140-lift)],46,FUR if i%2 else FD); ell(c,X+dx+12,1150-lift,36,22,WHT)
    w=20*math.sin(t*2.4); bez(c,[(X-190,880),(X-300,860),(X-300,740+w),(X-250,690+w)],38,FUR)
    ell(c,X,890,225,92,FUR)
    for k in range(-3,3): line(c,[(X+k*50,806+abs(k)*3),(X+k*50+8,862)],13,FD)
    tie(c,X+190,900,.9); head(c,X+225,820,.88,(.1,.4),.36,.03*math.sin(g),False,blk(t))
def f3(c,t,u):
    a=sm((t-at(7)-2.1)/.35); f=cl((t-at(7)-2.35)/.85)
    cry=t>at(8)-.1
    person(c,890,930,1.12,t,legs=290,shirt='577590',hair='3a2a20',skin='d99f77',glasses=True,eyes='shut' if cry else 'wide',mouth='smile' if cry else 'o',look=(-.8,.3),hands=(None,None),tieC='ffd166')
    if cry:
        for d in(-1,1):
            for j in range(3): q=((t*1.1+j/3+.15*d)%1); ell(c,880+d*(38+8*q),612+150*q,10,14,'5ec8f2',1-q*.6)
    cat(c,330,920,1.12,t,look=(.9 if f<.9 else 0,.3 if f<.9 else 0),paw=(120+150*a if f<1 or t<at(8) else 120,-60),lid=.38)
    rect(c,-M,900,790+M,40,'c9834f'); rect(c,-M,940,770+M,H,'a4633a')
    for i in range(6):
        if f<=0: x,y,ro=(640+i*2,886-i*11,0)
        else: x,y,ro=640+a*120+f*(130+40*i),886-i*11-260*math.sin(min(1,f*1.0)*math.pi)*(.3+.12*i)+f*f*480,f*(1.2+i*.7)
        c.save(); c.translate(x,y); c.rotate(ro); 
        if f<=0: rr(c,-95,-9,190,14,3,'ffffff' if i%2 else 'd9e2ec')
        else: rr(c,-80,-52,160,104,6,'ffffff'); txt(c,0,16,'BUDGET',44,'e8483f')
        c.restore()
    if f<=0: rr(c,560,828-0,170,56,8,'e8483f'); txt(c,645,872,'BUDGET',46,WHT)
    at_scale(c,840,370,pop(t,at(8)+1.4),lambda:bubble(c,0,0,'FINALLY!',340,'ffffff',NV,76,1))
def f4(c,t,u):
    h=cl((t-at(9)-.2)/2.0)*19; X,Y=790,390; ell(c,X,Y,170,170,NV); ell(c,X,Y,150,150,WHT)
    for i in range(12): b=i*math.pi/6; line(c,[(X+124*math.sin(b),Y-124*math.cos(b)),(X+138*math.sin(b),Y-138*math.cos(b))],8,NV)
    b=h*math.pi/6; line(c,[(X,Y),(X+72*math.sin(b),Y-72*math.cos(b))],14,NV); b=h*2*math.pi; line(c,[(X,Y),(X+112*math.sin(b),Y-112*math.cos(b))],8,'e8483f')
    txt(c,X,Y+262,'%d HOURS'%h,84,NV)
    ap=sm((t-at(9)-2.0)/.5)
    person(c,170,1090+(1-ap)*500,.95,t,shirt='3d405b',hair='b0b0b0',skin='f0b48a',tieC='e8483f',eyes='happy',mouth='smile',hands=(None,(60,-90)),look=(.8,.6))
    if ap>.1: rr(c,196,950+(1-ap)*500,96,120,8,'ffd166'); [line(c,[(212,976+j*24+(1-ap)*500),(274,976+j*24+(1-ap)*500)],6,NV) for j in range(4)]
    desk(c,1080,'8d5a97','b07fba'); br=1+.035*math.sin(t*2.6)
    c.save(); c.translate(590,1085); ell(c,40,-88*br,270,108*br,FUR)
    for k in range(-2,4): line(c,[(40+k*52,-188*br+abs(k)*9),(48+k*52,-126*br)],14,FD)
    bez(c,[(300,-60),(390,-10),(200,-6),(30,-22)],40,FUR); bez(c,[(130,-14),(90,-14),(60,-18),(30,-22)],40,FD); c.restore()
    head(c,420,1000,.98,closed=True,tilt=-.12); tie(c,350,1066,.8)
    for i in range(3): q=(t*.45+i/3)%1; txt(c,470+q*90+20*math.sin(q*6),880-q*250,'Z',50+60*q,NV,(1-q)*min(1,q*6))
def f5(c,t,u):
    k=pop(t,at(11)-.05,.3); jx=1+.0*u
    ell(c,560,1215,310,40,'000000',.16)
    poly(c,[(290,880),(830,880),(800,820),(320,820)]); fill(c,'8f6238')
    if k>0:
        c.save(); c.rectangle(-M,-M,W+2*M,960+M); c.clip(); cat(c,560,1105+(1-k)*400,1.12,t,look=(0,0),closed=t>at(11)+.75,tail=1); c.restore()
    poly(c,[(270,880),(850,880),(820,1210),(300,1210)]); fill(c,'c98f56'); poly(c,[(270,880),(300,880),(326,1210),(300,1210)]); fill(c,'b57c45')
    poly(c,[(270,880),(180,960),(212,990),(290,915)]); fill(c,'dba66c'); poly(c,[(850,880),(940,960),(908,990),(832,915)]); fill(c,'dba66c')
    rr(c,390,980,340,130,12,'ffd166'); txt(c,560,1080,'MR. CAT, CEO',58,NV)
def f6(c,t,u):
    s0=at(13); a=sm((t-s0-.95)/.35); sl=sm((t-s0-1.2)/.62); fall=max(0,t-s0-1.82)
    sm_=s0+2.05
    rr(c,250,300,460,640,90,'3d405b')
    look=(-.0,.0) if t<s0+.95 else ((.95,.75) if t<s0+1.25 else (0,0))
    cat(c,470,935,1.3,t,look=look,lid=.4,paw=(105+215*sl*(1 if fall<.5 else .5)*1,-36) if a>0 and fall<.7 else None,tail=-1)
    rect(c,-M,930,870+M,40,'7b4b32'); rect(c,-M,970,850+M,H,'5e3724')
    if t<sm_: x=690+190*sl; mug(c,x+90*min(fall,1),932+(0 if fall<=0 else 1900*fall*fall),1.05,fall*4)
    else:
        q=t-sm_
        for i in range(9):
            b=-.5-i*.27; v=420+60*(i%3); x=930+v*math.cos(b)*q; y=1100+v*math.sin(b)*q*1.5+1500*q*q
            if y<1300: c.save(); c.translate(x,y); c.rotate(q*9+i); poly(c,[(-34,-24),(36,-14),(8,36)]); fill(c,'f2a63b'); c.restore()
        at_scale(c,880,720,pop(t,sm_,.16),lambda:(poly(c,[((150 if i%2 else 95)*math.sin(i*math.pi/9),(150 if i%2 else 95)*math.cos(i*math.pi/9)) for i in range(18)]),fill(c,'e8483f'),txt(c,0,24,'SMASH',62,WHT)))
def f7(c,t,u):
    A=t>at(15)-.05; j=5*math.sin(t*60) if A and t<at(15)+1.2 else 0
    person(c,360,1050,1.35,t,shirt='9ad1d4',eyes='wide' if A else 'shut',mouth='flat',hands=(None,None),look=(.5,-.2) if A else (0,0))
    rr(c,-M,960,W+2*M,H,50,'ef6f6c'); rr(c,-M,960,W+2*M,90,40,'fbe3d2')
    for i in range(9): ell(c,40+i*130,1120+(i%2)*70,20,20,'ffb3a7')
    c.save(); cat(c,700,1010,.98,t,look=(-.9,-.1),lid=.4); c.restore()
    c.save(); c.translate(250+j,360); rr(c,-190,-110,380,210,36,'0f1730'); txt(c,0,42,'5:00' if A else '4:59',150,'ff6b5e'); txt(c,150,-60,'AM',36,'ff6b5e'); c.restore()
def f8(c,t,u):
    s=at(17)-.12; k=sm((t-s)/.28); c.save(); c.translate(-1200*k,0)
    person(c,300,1190,1.2,t,eyes='tired',mouth='flat',hands=((-60,-30),(150,-120)),look=(.8,.4)); ell(c,486,1040,120,22,'cfd6df'); ell(c,486,1032,104,15,'eef2f6'); poly(c,[(420,1028),(552,1028),(534,980),(438,980)]); fill(c,'e8483f'); ell(c,486,980,56,14,'8a5a3a'); 
    rect(c,130,1190,1100,H,'9c6444'); rect(c,130,1170,1100,28,'c9834f'); cat(c,800,1172,1.12,t,look=(-.9,.25),lid=.42); c.restore()
    if k>0:
        c.save(); c.translate(1200*(1-k),0); rect(c,430,190,380,1000,WHT); rect(c,456,216,328,974,'a7e08f'); ell(c,700,1040,190,120,'5fb36a'); ell(c,620,330,56,56,'ffe08a'); rect(c,456,1120,328,70,'7cc47f')
        poly(c,[(456,216),(300,260),(300,1250),(456,1190)]); fill(c,'c8553d'); ell(c,326,760,13,18,'ffd166')
        person(c,170,1130,1.12,t,legs=130,eyes='tired',mouth='flat',hands=(None,(130,-150)),look=(.9,.2)); cat(c,800,1255,1.0,t,look=(0,0) if t<s+1.2 else (-.9,0),lid=.42); c.restore()
def f9(c,t,u):
    for y,ti in((60,False),(670,True)):
        c.save(); c.rectangle(-M,y,W+2*M,590); c.clip(); person(c,215,y+590,.92,t,shirt='2a9d8f',eyes='tired',mouth='flat',hands=(None,(130,-190)),look=(.9,.1))
        cat(c,800,y+555,.92,t,look=(0,0),lid=.4,tied=ti); c.restore()
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1.12,1.0,560,650),(1,1.05,540,600),(1,1.04,540,700),(1,1.06,540,750),(1,1.06,560,900),(1.0,1.1,560,950),(1,1.05,540,700),(1,1.05,540,750),(1,1.03,540,900),(1,1.03,540,665)]
FOG=[0]*10
MUTE=set(); FADE_IN=set(); FADE_OUT=set()
def extra_zoom(s,t):
    if s==6: return .1*sm((t-at(13)-1.2)/.3)*(1-sm((t-at(13)-1.9)/.1))
    return 0
