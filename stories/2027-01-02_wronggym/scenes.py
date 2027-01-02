from lib import *
NV='1f2747'; WHT='fffaf0'; RED='e63946'; YEL='ffd23f'; MINT='3ddc97'; ORG='ff7f3f'; DEN='2f5d9b'
# --- basics
def grad(c,y0,y1,a,b): c.set_source(lg(c,0,y0,0,y1,[(0,a,1),(1,b,1)])); c.rectangle(-M,y0,W+2*M,y1-y0+2); c.fill()
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    if rx<=0 or ry<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def rr(c,x,y,w,h,r,col,a=1):
    c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path(); fill(c,col,a)
def txt(c,x,y,s,size,col,a=1,left=False,maxw=None):
    if a<=0: return
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s)
    if maxw and e[2]>maxw: c.set_font_size(size*maxw/e[2]); e=c.text_extents(s)
    c.move_to(x if left else x-e[2]/2-e[0],y); c.text_path(s); fill(c,col,a)
def bez(c,p,w,col,a=1):
    c.new_path(); c.set_line_cap(1); c.set_line_join(1); c.set_line_width(w); c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_source_rgba(*hx(col,a)); c.stroke()
def pop(t,t0,d=.22):
    k=cl((t-t0)/d); return 0 if k<=0 else sm(k)*(1+.22*math.sin(k*math.pi))
def at_scale(c,x,y,k,f,rot=0):
    if k<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); f(); c.restore()
def bubble(c,x,y,s,w,col=WHT,tc=NV,size=60,tx=-60,ty=120):
    poly(c,[(x+tx*.35-30,y+40),(x+tx,y+ty),(x+tx*.35+34,y+40)]); fill(c,col); rr(c,x-w/2,y-62,w,124,36,col); txt(c,x,y+24,s,size,tc,maxw=w-50)
# --- people: full figures, y = ground, about 520 units tall
def limb(c,a,b,l,bend,w0,w1,col,col2=None,cut=1):
    """two-part limb from a to b, returns nothing; col2 = colour after the middle joint"""
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1,math.hypot(dx,dy)); h=math.sqrt(max(0,l*l-(d/2)**2)); m=((a[0]+b[0])/2-dy/d*h*bend,(a[1]+b[1])/2+dx/d*h*bend)
    line(c,[m,b],w1,col2 or col); line(c,[a,m],w0,col); return m
def face(c,x,y,skin,hair,eyes,mouth,look,tilt,band,cap,beard,pony,t,brow=0,bald=False,glasses=False,bun=False):
    c.save(); c.translate(x,y); c.rotate(tilt)
    if pony: bez(c,[(-40,-50),(-120,-60),(-120,30),(-90,50+8*math.sin(t*5))],38,hair)
    if bun: ell(c,0,-82,34,30,hair)
    ell(c,-62,4,13,17,skin); ell(c,62,4,13,17,skin); ell(c,0,0,64,70,skin)
    if beard: c.new_path(); c.move_to(-64,4); c.curve_to(-66,90,66,90,64,4); c.curve_to(40,30,24,20,0,20); c.curve_to(-24,20,-40,30,-64,4); c.close_path(); fill(c,hair)
    if not bald: c.new_path(); c.move_to(-67,-2); c.curve_to(-78,-92,-20,-90,4,-82); c.curve_to(54,-94,78,-60,67,-2); c.curve_to(58,-44,34,-42,0,-42); c.curve_to(-34,-42,-58,-40,-67,-2); fill(c,hair)
    if band: c.save(); c.rotate(-.02); rr(c,-69,-48,138,24,8,band); c.restore()
    if cap: c.new_path(); c.move_to(-70,-30); c.curve_to(-72,-104,72,-104,70,-30); c.close_path(); fill(c,cap); rr(c,(-20 if look[0]>=0 else -96),-42,116,20,10,cap); ell(c,0,-88,9,7,NV)
    bl=(t+x*.01)%3.3<.11
    for d in(-1,1):
        ex=d*25
        if eyes=='happy': bez(c,[(ex-13,4),(ex-6,-12),(ex+6,-12),(ex+13,4)],6,NV)
        elif eyes=='shut' or bl: bez(c,[(ex-13,-4),(ex-6,5),(ex+6,5),(ex+13,-4)],6,NV)
        elif eyes=='star':
            poly(c,[((19 if i%2==0 else 8)*math.sin(i*math.pi/5)+ex,-4-(19 if i%2==0 else 8)*math.cos(i*math.pi/5)) for i in range(10)]); fill(c,YEL)
        else:
            q=18 if eyes=='wide' else 13; ell(c,ex,-3,q,q+2,'ffffff'); ell(c,ex+look[0]*6,-2+look[1]*6,6.5,7.5,NV)
        line(c,[(ex-14,-27-(6 if eyes=='wide' else 0)+d*brow),(ex+14,-27-(6 if eyes=='wide' else 0)-d*brow)],6,hair)
        if glasses: c.new_path(); c.arc(ex,-3,21,0,7); c.set_line_width(4); c.set_source_rgba(*hx(NV)); c.stroke()
    ell(c,look[0]*4,16,8,7,'000000',.13)
    if mouth=='flat': line(c,[(-14,38),(14,38)],6,'8a3b33')
    elif mouth=='smile': c.new_path(); c.arc(0,28,22,.2,2.94); c.close_path(); fill(c,'8a2f33')
    elif mouth=='o': ell(c,0,40,12,16,'7a2a2c')
    elif mouth=='grit': rr(c,-22,28,44,20,7,'ffffff'); [line(c,[(k,30),(k,46)],2.5,'b9a7a0') for k in(-11,0,11)]
    elif mouth=='chew': ell(c,0,38,14+4*math.sin(t*14),7+4*math.cos(t*14),'8a3b33')
    elif mouth=='yell': c.new_path(); c.arc(0,30,26,0,math.pi); c.close_path(); fill(c,'7a2a2c'); ell(c,0,46,13,7,'ff8c8c')
    c.restore()
def guy(c,x,y,s,t=0,shirt=MINT,skin='f2b98f',hair='5b3a29',hands=((-95,-215),(95,-215)),feet=((-38,0),(38,0)),hip=(0,-205),sh=(0,-372),w=66,arm=30,pants='34406b',short=True,
        eyes='open',mouth='flat',look=(0,0),tilt=0,band=None,cap=None,beard=False,pony=False,sleeve=False,bend=(1,-1),kb=(1,-1),overall=None,brow=0,bald=False,glasses=False,bun=False,sweat=False,hd=(0,0),shoe='ffffff',lanyard=False):
    c.save(); c.translate(x,y); c.scale(s,s); b=2.5*math.sin(t*3+x)
    for i,d in enumerate((-1,1)):
        f=feet[i]; limb(c,(hip[0]+d*28,hip[1]),(f[0],f[1]-22),95,kb[i],56,(36 if short else 50),pants,skin if short else pants); rr(c,f[0]-32+6*(1 if look[0]>=0 else -1),f[1]-28,66,28,13,shoe); rect(c,f[0]-28+6*(1 if look[0]>=0 else -1),f[1]-7,58,7,NV)
    sx,sy=sh[0],sh[1]+b
    c.new_path(); c.move_to(hip[0]-54,hip[1]+12); c.line_to(hip[0]+54,hip[1]+12); c.curve_to(sx+w*1.0,hip[1]-60,sx+w+14,sy+40,sx+w-4,sy); c.curve_to(sx+30,sy-22,sx-30,sy-22,sx-w+4,sy); c.curve_to(sx-w-14,sy+40,sx-w*1.0,hip[1]-60,hip[0]-54,hip[1]+12); c.close_path(); fill(c,shirt)
    if overall:
        c.new_path(); c.move_to(hip[0]-56,hip[1]+14); c.line_to(hip[0]+56,hip[1]+14); c.line_to(sx+w*.72,sy+72); c.line_to(sx-w*.72,sy+72); c.close_path(); fill(c,overall)
        for d in(-1,1): line(c,[(sx+d*w*.58,sy+80),(sx+d*w*.5,sy+2)],17,overall); ell(c,sx+d*w*.56,sy+84,7,7,YEL)
    line(c,[(sx,sy-4),(sx+hd[0]*.5,sy-34)],38,skin)
    if lanyard: line(c,[(sx-26,sy-6),(sx,sy+76),(sx+26,sy-6)],6,RED); rr(c,sx-22,sy+74,44,56,6,WHT); rect(c,sx-13,sy+84,26,20,'9fb3c8')
    face(c,sx+hd[0],sy-86+hd[1],skin,hair,eyes,mouth,look,tilt,band,cap,beard,pony,t,brow,bald,glasses,bun)
    for i,d in enumerate((-1,1)):
        if hands[i] is None: continue
        a=(sx+d*(w-8),sy+18); h=hands[i]; L_=max(98,math.hypot(h[0]-a[0],h[1]-a[1])/2+2); m=limb(c,a,h,L_,bend[i],arm*1.25,arm,shirt if sleeve else skin,skin)
        ell(c,*a,arm*.8,arm*.8,shirt if (sleeve or overall) else skin); ell(c,*h,arm*.55+8,arm*.55+8,skin)
    if sweat:
        for j in range(4): q=(t*1.3+j/4)%1; e=-1 if j%2 else 1; ell(c,sx+hd[0]+e*(70+46*q),sy-130+hd[1]-30*math.sin(q*3)+60*q*q,7,11,'57c4f5',1-q*.7)
    c.restore()
run=lambda p,r=78,l=70:((r*math.sin(p),-l*max(0,math.cos(p))),(r*math.sin(p+math.pi),-l*max(0,math.cos(p+math.pi))))
HERO=dict(shirt=MINT,band=RED,hair='5b3a29',skin='f2b98f',pants='5a4fcf')
BOSS=dict(shirt='ff9f5a',overall=DEN,pants=DEN,short=False,cap=YEL,hair='3a2a24',skin='d9976b',beard=True,w=96,arm=46,sleeve=True,shoe='7a4a2b')
M2=dict(shirt='ff9f5a',overall=DEN,pants=DEN,short=False,cap=YEL,hair='c96f2e',skin='f6c6a2',beard=True,w=100,arm=48,sleeve=True,shoe='7a4a2b')
M3=dict(shirt='ff9f5a',overall=DEN,pants=DEN,short=False,cap=YEL,hair='241c1c',skin='8a5638',w=104,arm=50,sleeve=True,shoe='7a4a2b')
RUN=dict(shirt='ff5da2',hair='d9a441',skin='e9b08a',pants='2b2f4a',glasses=True)
def granny(c,x,y,s,t,**k): guy(c,x,y,s,t,**{**dict(shirt='b57edc',pants='7a4fa3',hair='e4e6ee',skin='f4c9a8',glasses=True,bun=True,short=False,sleeve=True,eyes='happy',mouth='smile',arm=27,w=58,shoe='c0527a'),**k})
# --- objects, y = bottom
def sofa(c,x,y,s,rot=0,col='d1495b',dk='a83246',front=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    for k in(-215,200): rect(c,k,-26,18,26,'5a3a24')
    rr(c,-215,-215,430,170,38,dk); rr(c,-196,-200,190,130,26,col); rr(c,6,-200,190,130,26,col)
    if front: sofa_front(c,col,dk)
    c.restore()
def sofa_front(c,col='d1495b',dk='a83246'):
    rr(c,-200,-98,198,56,18,col); rr(c,2,-98,198,56,18,col); rr(c,-214,-52,428,36,10,dk); rr(c,-256,-150,74,134,32,col); rr(c,182,-150,74,134,32,col)
def box(c,x,y,w,h,label=None): rect(c,x,y-h,w,h,'d9a066'); rect(c,x,y-h,w,8,'e9ba85'); rect(c,x+w*.42,y-h,w*.16,h*.4,'f0d3a2'); label and txt(c,x+w/2,y-h*.2,label,h*.22,'9b5f2e',maxw=w*.8)
def treadmill(c,x,y,s,t,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-230,-52,440,52,20,NV); rr(c,-216,-60,400,20,10,'4b5578')
    for i in range(7): q=-200+((i*60-t*420)%400); line(c,[(q,-50),(max(-205,q-16),-50)],5,'aab4d6')
    poly(c,[(160,-40),(206,-40),(246,-318),(214,-318)]); fill(c,'8c97b8'); rr(c,176,-368,104,64,14,NV); rr(c,186,-358,70,36,6,MINT); line(c,[(226,-296),(120,-280)],16,'8c97b8'); c.restore()
def runner(c,x,y,s,t,**k):
    p=t*11; a=math.sin(p); guy(c,x,y-58*s-abs(math.cos(p))*12*s,s,t,**{**RUN,**dict(feet=run(p,70,64),hands=((-64-50*a,-262-26*a),(64+50*a*-1,-262+26*a)),look=(.8,0),mouth='smile',sh=(14,-372),kb=(-1,-1),bend=(-1,-1)),**k})
def sandwich(c,x,y,s,rot=0,bite=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-44,-30,88,20,9,'e8b56b'); rr(c,-48,-13,96,9,4,'63c05a'); rr(c,-44,-6,88,8,3,'ff6f61'); rr(c,-47,1,94,7,3,YEL); rr(c,-44,7,88,18,8,'e8b56b'); c.restore()
def cash(c,x,y,s,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-52,-28,104,56,7,'58b368'); rr(c,-44,-20,88,40,5,'8fdc97'); ell(c,0,0,13,13,'58b368'); c.restore()
def wheel(c,x,y,r,t,sp=12): ell(c,x,y,r,r,'20243a'); ell(c,x,y,r*.5,r*.5,'c9d0e0'); [line(c,[(x,y),(x+r*.42*math.cos(t*sp+k),y+r*.42*math.sin(t*sp+k))],6,'7c86a3') for k in(0,2.09,4.19)]
def city(c,y,seed,cols,h0=200,h1=520):
    r=np.random.RandomState(seed); x=-M
    while x<W+M:
        w=r.uniform(130,210); h=r.uniform(h0,h1); col=cols[r.randint(len(cols))]; rect(c,x,y-h,w+2,h,col)
        for j in range(int(h/64)):
            for i in range(3): rect(c,x+w*(.14+.28*i),y-h+22+j*64,w*.16,32,'fff3c9',.75)
        x+=w
# --- backgrounds
def b0(c):
    grad(c,-M,1180,'45b7e8','c9f0f5'); ell(c,880,260,90,90,'fff1a8'); ell(c,200,330,120,38,'ffffff',.8); ell(c,280,305,90,44,'ffffff',.8)
    city(c,1120,4,['f7a072','f4d58d','8fc0a9','e88873'],260,620); rect(c,-M,1120,W+2*M,90,'e3dccb'); rect(c,-M,1210,W+2*M,H,'59607c'); [rect(c,-60+i*260,1560,150,22,'f4f1de') for i in range(5)]
def b1(c):
    grad(c,-M,1180,'ffb703','ffd97a'); rect(c,20,250,1040,930,'b5533c')
    r=np.random.RandomState(2)
    for j in range(23):
        for i in range(10): rect(c,20+i*106+(j%2)*50,252+j*40,100,35,['bf5b43','ad4c37','b9573f'][r.randint(3)]) if 20+i*106+(j%2)*50<960 else None
    rect(c,-M,1180,W+2*M,H,'7d8597'); rect(c,-M,1180,W+2*M,26,'a9b1c2')
    rect(c,250,640,580,540,'3a3f5c'); [rect(c,262,652+i*40,556,32,'8d99ae') for i in range(8)]; rr(c,90,330,900,210,24,NV); rr(c,106,346,868,178,16,YEL); txt(c,540,478,'WE LIFT HEAVY THINGS',112,NV,maxw=800)
def b2(c):
    grad(c,-M,1160,'5b6fb5','8fa2dc'); [rect(c,-M,120+i*150,W+2*M,8,'5165a8') for i in range(7)]; rect(c,-M,1160,W+2*M,H,'b9a88f')
    for y in(420,): rect(c,-M,y,W+2*M,24,'c9703a'); [box(c,x,y,w,h,l) for x,w,h,l in((-20,210,190,'FRAGILE'),(210,160,130,None),(390,230,170,'PLATES'),(650,170,210,None),(840,220,150,'BOOKS'))]
    for i in(-10,1040): rect(c,i,100,30,1060,'c9703a')
def b3(c): grad(c,-M,H+M,'f28482','f6bd60')
def b4(c):
    grad(c,-M,1180,'84dcc6','c5f5e6'); rect(c,-M,1180,W+2*M,H,'c98b5a'); [rect(c,-M+i*170,1180,6,H,'b37846') for i in range(8)]; rect(c,-M,1160,W+2*M,24,WHT)
    rr(c,620,190,300,220,6,'8a5a36'); rect(c,640,210,260,180,'fff3d6'); ell(c,770,330,90,50,'7cc47f'); ell(c,840,255,22,22,YEL)
def b5(c): grad(c,-M,1180,'7b6cf6','ffb3c6'); ell(c,230,330,80,80,'fff1a8'); rect(c,-M,1180,W+2*M,H,'4a4e69')
def b6(c):
    grad(c,-M,1160,'ffd6a5','fff0d1'); rect(c,-M,1160,W+2*M,H,'8fbf9f'); [line(c,[(x,-M),(x,1160)],14,'ffc98a') for x in range(-40,W+M,110)]; rect(c,-M,1146,W+2*M,18,WHT)
    rect(c,700,180,280,330,WHT); rect(c,718,198,244,294,'a5e3f5'); rect(c,836,198,8,294,WHT); ell(c,540,1260,600,90,'f28482')
def b7(c):
    grad(c,-M,H+M,'e63976','ff9aa8')
    for i in range(16):
        a=i*math.pi/8; poly(c,[(540,700),(540+1700*math.cos(a),700+1700*math.sin(a)),(540+1700*math.cos(a+.2),700+1700*math.sin(a+.2))]); fill(c,'ffffff',.13)
def b8(c): grad(c,-M,1140,'4cc9f0','d8f6fb'); city(c,1140,9,['f2b5a7','f6e7b4','a9d6c5'],180,420); rect(c,-M,1140,W+2*M,H,'59607c'); rect(c,-M,1140,W+2*M,40,'e3dccb')
def b9(c): grad(c,-M,1180,'9b5de5','d7b8f7'); rect(c,-M,1180,W+2*M,H,'5f3dc4')
def b10(c):
    grad(c,-M,1160,'00b4b6','7fe6dc'); rect(c,-M,1160,W+2*M,H,'39405e'); rr(c,60,210,960,520,18,'e9fbff'); rr(c,76,226,928,488,10,'bdeef5')
    for x in(200,560,900): poly(c,[(x-60,714),(x+80,226),(x+130,226),(x-10,714)]); fill(c,'ffffff',.45)
    txt(c,540,170,'ACTUAL GYM',104,WHT); rect(c,40,930,330,20,NV); rect(c,40,1060,330,20,NV); [rect(c,x,930,16,230,NV) for x in(40,354)]
    for y in(930,1060):
        for i in range(3): X=70+i*98; rect(c,X,y-30,76,12,'8c97b8'); rr(c,X-6,y-48,24,48,6,[RED,YEL,ORG][i]); rr(c,X+58,y-48,24,48,6,[RED,YEL,ORG][i])
def b11(c):
    grad(c,-M,1180,'ffd23f','fff0a6'); city(c,1120,14,['f28482','84a59d','f6a04d'],200,460); rect(c,-M,1120,W+2*M,90,'e3dccb'); rect(c,-M,1210,W+2*M,H,'59607c')
def b12(c):
    grad(c,-M,1180,'f7c59f','fde8d0'); rect(c,-M,1180,W+2*M,H,'a86a45'); rect(c,-M,1164,W+2*M,20,WHT)
    rect(c,60,190,560,470,WHT); c.save(); c.rectangle(80,210,520,430); c.clip(); grad(c,210,640,'3aa7dd','bfeaf5'); city(c,660,21,['e88873','f4d58d','8fc0a9'],60,230); c.restore(); rect(c,334,210,12,430,WHT)
    rect(c,770,330,250,850,'2a9d8f'); rect(c,790,350,210,830,'35b8a8'); ell(c,975,800,13,13,YEL); rr(c,820,400,150,130,14,WHT); txt(c,895,506,'4',112,NV)
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12]
# --- moving parts
def f0(c,t,u):
    b=8*math.sin(t*5); k=pop(t,2.1); ell(c,540,1262,190,24,'000000',.2)
    Y=576+b
    c.save(); c.translate(540,Y); c.scale(1.3,1.3); rr(c,-215,-215,430,170,38,'a83246'); c.restore()
    granny(c,500,Y-62,.92,t,feet=((-50,20),(50,20)),hip=(0,-100),sh=(0,-262),hands=((-30+10*math.sin(t*12),-165),(34-10*math.sin(t*12),-165)))
    c.save(); c.translate(540,Y); c.scale(1.3,1.3); sofa_front(c); c.restore()
    rr(c,450,Y-214,104,80,14,MINT); line(c,[(440,Y-172),(512+8*math.sin(t*12),Y-222)],7,'5b6380'); line(c,[(566,Y-172),(494-8*math.sin(t*12),Y-222)],7,'5b6380')
    ny=.5 if t<1.9 else 0
    guy(c,540,1260,1.25,t,**HERO,hands=((-150,-534+b*.8),(150,-534+b*.8)),feet=((-60,0),(60,0)),hip=(0,-196),eyes='wide' if t>2 else 'open',mouth='smile' if t<2 else 'grit',look=(0,0 if t>2 else -.4),sweat=True,arm=32)
    def card():
        rr(c,-130,-85,260,170,18,WHT); rr(c,-130,-85,260,54,18,RED); txt(c,0,50,'GYM',92,NV)
        if k>0: q=cl(k); line(c,[(-100,-60),(-100+200*q,-60+120*q)],22,RED); line(c,[(100,-60),(100-200*q,-60+120*q)],22,RED)
    at_scale(c,205,900,max(.001,pop(t,.9)),card,-.14)
def f1(c,t,u):
    p=at(2)-.1; g=sm((t-p)/.5)
    guy(c,300,1240,1.28,t,**BOSS,hands=((-120,-215),(120+20*(1-g),-290)),mouth='smile',look=(.8,.1))
    guy(c,790,1240,1.15,t,**HERO,hands=((-120-60*g,-300-20*g),(95,-215)),eyes='star' if t>p else 'open',mouth='smile',look=(-.8,-.7 if t<p else 0))
    cash(c,700-160*g,900-16*math.sin(g*3.1),1.1,-.15)
    def rec(): rr(c,-140,-95,280,190,12,WHT); txt(c,0,0,'1 YEAR',84,NV); txt(c,0,74,'PAID',64,RED)
    at_scale(c,560,640,pop(t,at(2)+.75),rec,.1)
def f2(c,t,u):
    for x,k,tt in((250,BOSS,0),(540,M3,1),(830,M2,2)): guy(c,x,1180,1.35 if x==540 else 1.25,t+tt,**k,hands=((48,-282),(-48,-300)),bend=(1,-1),mouth='flat',look=(0 if x!=830 else -.3,.2),brow=5)
    ell(c,560,1262,370,26,'000000',.2); kk=pop(t,at(3)+2.35,.3); dy=-420*(1-cl((t-at(3)-2.1)/.28))**2
    if t>at(3)+2.1: sofa(c,600,1262+dy,1.25)
    guy(c,175,1290,.92,t,**HERO,look=(.8,-.8) if t<at(3)+2.1 else (.9,.3),eyes='wide',mouth='o' if t<at(3)+2.3 else 'smile')
def f3(c,t,u):
    t0=starts[3]; q=(t-t0)*2.0; n=q*1.6   # steps climbed
    fl=min(4,1+int((t-t0)/ .62)); run_,rise=124,78; off=(n%1)
    for i in range(0,8):  # wall signs, one per floor
        pass
    for k in range(-3,15):
        x=-150+(k-off)*run_; y=1390-(k-off)*rise; rect(c,x,y,run_+2,H+200-y,'7a4069'); rect(c,x,y,run_+2,16,'f9dcc4')
    rx=[(0,1330-130),(W,1330-130-rise/run_*W)]; line(c,[(-60,1060),(W+60,1060-(W+120)*rise/run_)],22,'5d2f52')
    for k in range(-2,13): x=(k-off)*run_; yb=1060-(x+60)*rise/run_; line(c,[(x,yb),(x,yb+240)],9,'5d2f52')
    rr(c,90,210,300,250,24,NV); txt(c,240,290,'FLOOR',66,YEL); txt(c,240,430,str(fl),130,WHT)
    def st(x): return 1390-((x+150)/run_)*rise
    ph=q*math.pi*1.6; f=lambda a:((-34+44*math.sin(a),-46*max(0,math.cos(a))-20*math.sin(a)),(34-44*math.sin(a),-46*max(0,-math.cos(a))+20*math.sin(a)))
    xb,xa=815,290; b=6*math.sin(ph*2)
    guy(c,xb,st(xb)+26,1.1,t,**M3,feet=f(ph),hands=((-190,-250),(-130,-232)),mouth='smile',look=(-.8,.2),bend=(1,1),kb=(-1,-1))
    sofa(c,545,870+b,1.12,-.5)
    guy(c,xa,st(xa)+26,1.1,t,**HERO,feet=f(ph+1),hands=((20,-262),(128,-262)),mouth='grit',eyes='wide',look=(.8,-.5),bend=(-1,-1),kb=(-1,-1),sweat=True,sh=(-4,-366))
    at_scale(c,790,1130,pop(t,at(5)),lambda:(poly(c,[((230 if i%2 else 165)*math.sin(i*math.pi/10),(150 if i%2 else 108)*math.cos(i*math.pi/10)) for i in range(20)]),fill(c,YEL),txt(c,0,30,'LEG DAY',82,NV)),-.08)
def f4(c,t,u):
    y=t>at(7)-.05; z=t>at(8)-.05; w=.05*math.sin(t*4); ell(c,330,1262,230,24,'000000',.18)
    c.save(); c.translate(330,1250); c.rotate(-.14+w); rr(c,-175,-1010,350,700,26,'f4f7fb'); rr(c,-175,-1010,350,700,26,'cfe0ea',.35); rect(c,-175,-775,350,10,'9fb6c6'); rr(c,120,-970,18,150,8,'8aa0b2'); rr(c,120,-740,18,190,8,'8aa0b2')
    for a,b_,k in((-90,-880,RED),(-40,-640,YEL),(40,-560,ORG)): rr(c,a-26,b_-26,52,52,8,k)
    line(c,[(-175,-420),(175,-420)],20,ORG); c.restore()
    guy(c,345,1260,1.18,t,**HERO,hands=((-165,-420),(92,-196)),hip=(-14,-170),sh=(20,-312),hd=(26,14),feet=((-70,0),(60,0)),eyes='star' if z else 'wide',mouth='smile' if z else 'grit',look=(.8,0),sweat=not z,bend=(1,-1))
    sh=5*math.sin(t*50) if y and not z else 0
    guy(c,835+sh,1260,1.25,t,**BOSS,hands=((-215,-345) if t>at(6)+1 else (-110,-215),(135,-250)),mouth='yell' if (at(6)+1.1<t and not z) else 'flat',look=(-.8,-.2),brow=7,bend=(1,-1))
    if not z: at_scale(c,770,450,pop(t,at(7)-.05),lambda:bubble(c,0,0,'MIND THE WALL!',500,WHT,RED,78,40,118),-.04)
    if z:
        for i in range(4): q=((t-at(8))*.8+i/4)%1; x=330+[-190,190,-120,150][i]; yy=620-q*260; ell(c,x-13,yy,17,17,RED,1-q); ell(c,x+13,yy,17,17,RED,1-q); poly(c,[(x-28,yy+8),(x+28,yy+8),(x,yy+40)]); fill(c,RED,1-q)
def f5(c,t,u):
    v=t*620
    for i in range(7): x=((i*230-t*130)%1610)-260; h=170+70*((i*37)%4); rect(c,x,1180-h-160,170,h+160,['8d7be0','a78bea','7f6bd8'][i%3]); [rect(c,x+24+70*a,1180-h-130+70*b,40,36,'ffe9a8',.8) for a in(0,1) for b in range(int(h/70)+1)]
    rect(c,-M,1160,W+2*M,26,'e3dccb')
    for i in range(6): x=((i*300-v)%1800)-320; rect(c,x,1420,170,20,'f4f1de')
    o=sm((t-at(9)-.5)/2.1); X=520+300*o; j=4*math.sin(t*23)
    rr(c,X,470+j,900,620,18,ORG); rect(c,X,800+j,900,60,WHT); rr(c,X+6,500+j,110,580,10,'4b2b2b'); rect(c,X-16,1082+j,920,26,NV); wheel(c,X+230,1130,82,t,16); wheel(c,X+430,1130,82,t,16)
    c.save(); c.translate(X+80,1078+j); c.scale(.98,.98); c.restore()
    guy(c,X+84,1080+j,1.0,t,**M2,hands=((-215,-450+40*math.sin(t*11)),(110,-215)),mouth='smile',eyes='happy',look=(-.8,0),bend=(1,-1))
    for i in range(4): q=(t*1.8+i/4)%1; ell(c,X-20-190*q,1140-60*q,24+50*q,20+40*q,'e9e6f5',.55*(1-q))
    p=t*15; a=math.sin(p); guy(c,230-20*o,1290-abs(math.cos(p))*26,1.14,t,**HERO,feet=run(p,98,95),hip=(-8,-205),sh=(36,-364),hd=(14,0),hands=((-60-70*a,-270),(150-70*a*-1+20,-300)),look=(.9,-.1),mouth='o',eyes='wide',kb=(-1,-1),bend=(-1,-1),sweat=True)
def f6(c,t,u):
    g=dict(hip=(0,-170),feet=((-45,0),(45,0)),sh=(0,-330)); ell(c,645,1245,400,26,'000000',.15)
    c.save(); c.translate(660,1240); c.scale(1.55,1.55); rr(c,-215,-215,430,170,38,'2b7a9b'); c.restore()
    for i,(x,k,s) in enumerate(((455,BOSS,.98),(665,HERO,.95),(880,M3,.98))):
        ph=math.sin(t*3.2+i*1.9); mx,my=(18,-352 if ph>0 else -250); my=-250-118*sm(cl(ph*2)); best=t>at(11)-.1 and i==1
        guy(c,x,1235-25,s,t,**{**k,**g},hands=(None,(20,my)),eyes='happy' if (i!=1 or best) else 'open',mouth='smile' if best else 'chew',look=(0,0)); sandwich(c,x+20*s,1210+(my-8)*s,.95)
    c.save(); c.translate(660,1240); c.scale(1.55,1.55); rr(c,-214,-48,428,36,10,'2b7a9b'); rr(c,-256,-130,58,118,26,'3a95bb'); rr(c,198,-130,58,118,26,'3a95bb'); c.restore()
    granny(c,175,1270,1.12,t,hands=((-20,-262),(130,-262)),look=(.8,0)); rr(c,110,958,250,18,9,'8c97b8'); [sandwich(c,x,y,.9) for x,y in((175,936),(290,936),(232,884))]
    at_scale(c,600,560,pop(t,at(11)),lambda:bubble(c,0,0,'BEST GYM EVER!',480,RED,WHT,76,60,130),-.03)
def f7(c,t,u):
    g=pop(t,at(12)+.55,.4); A=30+52*g; b=10*math.sin(t*6)*g
    ell(c,540,1262,230,26,'000000',.2)
    guy(c,540,1260,1.42,t,**{**HERO,'arm':A,'w':66+34*g},hands=((-190,-470-b),(190,-470+b)) if t<at(13)-.1 else ((-190,-470-b),(150,-330)),bend=(1,-1),mouth='smile',eyes='happy' if g>.5 else 'open')
    if g>.2:  # biceps
        pass
    def cert():
        rr(c,-215,-150,430,300,10,'c98b2f'); rect(c,-193,-128,386,256,WHT); txt(c,0,-60,'EMPLOYEE',76,NV); txt(c,0,-4,'OF THE MONTH',50,RED); ell(c,0,62,42,42,YEL); txt(c,0,82,'#1',50,NV)
    at_scale(c,770,880,pop(t,at(13)-.05),cert,.07)
    r=np.random.RandomState(5)
    for i in range(46):
        x,v,ph=r.uniform(0,W),r.uniform(260,520),r.uniform(0,9); y=((t-starts[7])*v+r.uniform(0,1500))%1500-150
        if t>at(12)+.5: at_scale(c,x+30*math.sin(t*3+ph),y,1,lambda:rect(c,-11,-7,22,14,[YEL,MINT,WHT,'6bd0ff'][i%4]),t*4+ph)
def f8(c,t,u):
    a=sm((t-at(14)-.55)/.95); X=1180-990*a+0; j=3*math.sin(t*23)*(1-a)
    rr(c,X,330+j,900,720,20,ORG); rect(c,X,980+j,900,30,WHT); txt(c,X+500,610+j,'MOVING',230,WHT,maxw=670); txt(c,X+500,860+j,'COMPANY',230,YEL,maxw=670); txt(c,X+500,960+j,'WE LIFT HEAVY THINGS',68,NV,maxw=600)
    rect(c,X-10,1044+j,920,30,NV); wheel(c,X+190,1110,84,-X/84,1); wheel(c,X+700,1110,84,-X/84,1)
    s=t>L[14]['end']-.05
    guy(c,165,1290,1.0,t,**{**HERO,'arm':64,'w':92},eyes='wide',mouth='o' if s else 'flat',look=(.8,-.7),hd=(0,10 if s else 0))
def f9(c,t,u):
    y0=-620*(1-sm((t-starts[9]+.1)/.6)); c.save(); c.translate(0,y0)
    rect(c,70,-200,420,1290,WHT); poly(c,[(70,1090)]+[(70+i*30,1090+(24 if i%2 else 0)) for i in range(15)]+[(490,1090)]); fill(c,WHT)
    txt(c,280,200,'GYM FEES',88,RED)
    for i,m in enumerate('JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()): txt(c,105,285+i*66,m,52,NV,1,True); txt(c,350,285+i*66,'- $40',52,RED,1,True)
    c.restore()
    guy(c,790,1260,1.32,t,**BOSS,hands=((-95,-330+12*math.sin(t*9)),(125,-330-12*math.sin(t*9))),mouth='smile',eyes='happy')
    for x,rk in((790-125,-1),(790+165,1)):
        for k in(-.5,0,.5): cash(c,x+rk*10+60*math.sin(k),800-40*math.cos(k)+rk*12*math.sin(t*9),1.0,k+1.57)
    def tag(): rr(c,-190,-62,380,124,20,YEL); txt(c,0,30,'THANKS!',88,NV)
    at_scale(c,790,480,pop(t,at(15)+1.3),tag,-.06)
BIG={**HERO,'arm':60,'w':92}
def f10(c,t,u):
    treadmill(c,800,1240,1.05,t); runner(c,775,1240,1.0,t)
    guy(c,480,1265,1.14,t,**BIG,look=(-.8,0) if t<at(17)+.3 else (.9,.1),mouth='smile',eyes='open')
    w=sm((t-at(17))/.3); guy(c,190,1265,1.05,t,shirt=RED,pants=NV,short=False,hair='2b2024',skin='c98a62',pony=True,lanyard=True,arm=30,w=58,sleeve=True,hands=((-90,-215),(95+40*w,-215-175*w)),mouth='smile',eyes='happy' if t<at(17) else 'open',look=(.8,0),bend=(1,-1))
def f11(c,t,u):
    u2=(t-starts[11])/(starts[12]-starts[11]); X=250+330*u2; p=t*7; b=10*abs(math.sin(p))
    rr(c,-M,420,300,790,0.1,'00a5a7'); rect(c,40,620,150,590,'0b6f74'); txt(c,110,560,'GYM',110,WHT)
    guy(c,120,1240,.98,t,shirt=RED,pants=NV,short=False,hair='2b2024',skin='c98a62',pony=True,lanyard=True,arm=30,w=58,sleeve=True,hands=((-70,-440),(70,-440)),mouth='o',eyes='wide',look=(.9,-.4),bend=(-1,1))
    Y=1262-b-560*1.04; treadmill(c,X+36,Y,1.02,t); runner(c,X+3,Y,.87,t,mouth='smile')
    guy(c,X,1262-b,1.04,t,**BIG,feet=run(p,60,50),hands=((-130,-556),(130,-556)),mouth='smile',look=(.8,0),kb=(-1,-1))
def f12(c,t,u):
    g=sm((t-at(20)-1.55)/.45); eat=t>L[20]['end']+.25
    treadmill(c,330,1240,1.12,t); p=t*11; a=math.sin(p); h=(64+50*a,-262+26*a); H_=(h[0]+(240-h[0])*g,h[1]+(-318-h[1])*g)
    runner(c,300,1240,1.05,t,hands=((-64-50*a,-262-26*a),H_ if not eat else (64-50*a,-262+26*a)),look=(.9,0),eyes='happy' if g>.5 else 'open',bend=(-1,-1))
    hx2,hy2=(-170,-345)
    if eat: q=sm((t-L[20]['end']-.25)/.3); hx2,hy2=hx2+(-22-hx2)*q,hy2+(-420-hy2)*q
    guy(c,800,1265,1.16,t,**BIG,hands=((-110-60*g,-215-130*g) if not eat else (hx2,hy2),(120,-215)),eyes='happy' if eat else 'open',mouth='chew' if eat and t>L[20]['end']+.55 else 'smile',look=(-.8,0),bend=(1,-1) if not eat else (1,-1))
    if g>0.02 and not eat: q=sm((t-at(20)-2.0)/.3); x0=300+H_[0]*1.05; y0=1240-61+H_[1]*1.05; x1,y1=800+(-170)*1.16,1265+(-345)*1.16; sandwich(c,x0+(x1-x0)*q,y0-20+(y1-y0)*q,1.15*cl(g*3))
    if eat: sandwich(c,800+hx2*1.16,1265+(hy2-10)*1.16,1.15)
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12]
Z=[(1,1.05,540,760),(1,1.04,540,700),(1,1.05,540,800),(1,1.02,540,800),(1,1.05,560,800),(1,1.02,540,800),(1,1.05,600,900),(1,1.07,540,750),(1,1.04,540,700),(1,1.04,540,700),(1,1.04,540,800),(1,1.02,540,700),(1,1.04,540,800)]
FOG=[0]*13
MUTE=set(); FADE_IN=set(); FADE_OUT=set()
def extra_zoom(s,t): return 0
