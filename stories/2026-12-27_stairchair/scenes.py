from lib import *
# --- drawing kit
def grad(c,y0,y1,a,b,x0=-M,x1=W+M):
    c.set_source(lg(c,0,y0,0,y1,[(0,a,1),(1,b,1)])); c.rectangle(x0,y0,x1-x0,y1-y0+1); c.fill()
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    if rx<=0 or ry<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def rrp(c,x,y,w,h,r):
    c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def rr(c,x,y,w,h,r,col,a=1): rrp(c,x,y,w,h,r); fill(c,col,a)
def txt(c,x,y,s,size,col,a=1):
    if a<=0: return
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.text_path(s); fill(c,col,a)
def bez(c,p,w,col,a=1):
    c.new_path(); c.set_line_cap(1); c.set_line_width(w); c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_source_rgba(*hx(col,a)); c.stroke()
def pop(t,t0,d=.25):
    k=cl((t-t0)/d); return 0 if k<=0 else sm(k)*(1+.2*math.sin(k*math.pi))
def at_scale(c,x,y,k,f):
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); f(); c.restore()
DK='2a2438'; WHT='fff8ea'; RED='d1495b'; GOLD='ffd58a'
ROSA=dict(top='e9a23b',leg='6d4c7d',skirt=True,hair='f3eee6',skin='f1bd98',style='bun',glasses=True,scarf='c8384f')
STU=dict(top='2a9d8f',leg='33415c',hair='2b2026',skin='b97a52',style='curl')
QUI=dict(top='5f7f4f',leg='4b4038',hair='a9a39b',skin='eab48e',style='bald',stache=True)
NAR=dict(top='c65b8a',leg='33415c',hair='6b3b2a',skin='f3c6a4',style='long')
BIG=dict(top='4d6fae',leg='2f2f45',hair='1f1a22',skin='8a5638',style='short')
RD=dict(top='f07f4f',leg='4b6b4f',hair='b5482a',skin='f7cfb2',style='long')
def fig(c,x,y,s,t,d=1,pose='stand',ph=0,hands=(None,None),look=(0,0),eyes='open',mouth='smile',top='e9a23b',leg='444444',skirt=False,hair='ffffff',skin='f1bd98',style='short',glasses=False,scarf=None,stache=False,bag=False,tilt=0,blanket=False):
    """whole person, feet at y; about 410 units tall"""
    c.save(); c.translate(x,y); c.scale(d*s,s); br=2.5*math.sin(t*2+x*.01); sit=pose=='sit'; dy=34 if sit else 0
    shoe='3b2f3f'; bob=abs(math.sin(ph))*7 if pose=='walk' else 0; dy-=bob
    for k in(-1,1):
        if sit: line(c,[(k*28,-92),(k*30,-16)],30,leg if not skirt else skin); ell(c,k*32,-8,25,13,shoe)
        else:
            q=math.sin(ph+(0 if k>0 else math.pi)) if pose=='walk' else 0; lift=max(0,math.cos(ph+(0 if k>0 else math.pi)))*22 if pose=='walk' else 0
            fx_=k*24+q*34; line(c,[(k*24,-140-bob),(fx_,-20-lift)],34,leg if not skirt else skin); ell(c,fx_+(8 if pose=='walk' else k*4),-9-lift,28,13,shoe)
    c.save(); c.translate(0,dy+br*.4)
    # torso / coat
    if skirt:
        b=-92 if sit else -62
        c.new_path(); c.move_to(-40,-296); c.curve_to(-66,-280,-66,-180,-80,b); c.curve_to(-40,b+14,40,b+14,80,b); c.curve_to(66,-180,66,-280,40,-296); c.close_path(); fill(c,top)
        line(c,[(0,-280),(0,b+8)],4,'000000',.13)
        for yy_ in(-230,-185,-140): ell(c,12,yy_,5,5,'7b4a1c')
    else:
        rr(c,-60,-298,120,176,44,top); rect(c,-56,-160,112,30,top); rr(c,-56,-150,112,30,12,leg)
    if sit and not skirt: rr(c,-60,-152,120,60,26,leg)
    if blanket:
        c.new_path(); c.move_to(-84,-170); c.curve_to(-40,-186,40,-186,84,-170); c.line_to(92,-62); c.curve_to(40,-48,-40,-48,-92,-62); c.close_path(); fill(c,'4f9da6')
        for k in(-56,-18,20,58): line(c,[(k,-174),(k*1.08,-58)],7,'ffe3b0',.8)
        line(c,[(-86,-112),(86,-112)],7,'ffe3b0',.8)
    # head
    c.save(); c.translate(0,-352); c.rotate(tilt); lx=look[0]*13; ly=look[1]*9
    if style=='long': rr(c,-62,-52,124,122,50,hair)
    if style=='bun': ell(c,0,-70,30,28,hair)
    rect(c,-17,34,34,30,skin); ell(c,-55,4,11,15,skin); ell(c,55,4,11,15,skin); ell(c,0,0,56,58,skin)
    if style=='bun': c.new_path(); c.move_to(-58,4); c.curve_to(-70,-76,70,-76,58,4); c.curve_to(44,-34,-20,-40,-58,4); fill(c,hair)
    elif style=='curl':
        for a in range(9): b=math.pi*(1.0+a/8); ell(c,52*math.cos(b),-10+50*math.sin(b),22,22,hair)
        ell(c,0,-42,42,20,hair)
    elif style=='bald':
        ell(c,-54,-8,12,24,hair); ell(c,54,-8,12,24,hair)
    elif style=='long': c.new_path(); c.move_to(-60,14); c.curve_to(-72,-78,72,-78,60,14); c.curve_to(48,-30,10,-34,-60,14); fill(c,hair)
    else: c.new_path(); c.move_to(-58,-4); c.curve_to(-66,-76,66,-76,58,-4); c.curve_to(40,-32,-40,-32,-58,-4); fill(c,hair)
    ell(c,-32+lx,20+ly,11,7,'e8736b',.4); ell(c,32+lx,20+ly,11,7,'e8736b',.4)
    bl=(t+x*.013)%3.7<.12
    for k in(-1,1):
        ex=k*21+lx; ey=-2+ly
        if eyes=='happy': bez(c,[(ex-10,ey+4),(ex-4,ey-8),(ex+4,ey-8),(ex+10,ey+4)],5,DK)
        elif eyes=='tired' or bl: bez(c,[(ex-10,ey),(ex-4,ey+6),(ex+4,ey+6),(ex+10,ey)],5,DK)
        else: ell(c,ex,ey,6.5,8 if eyes=='open' else 10,DK); ell(c,ex+2,ey-3,2.2,2.6,'ffffff')
        if glasses: c.new_path(); c.arc(ex,ey,17,0,7); c.set_line_width(4); c.set_source_rgba(*hx('6a4a5a')); c.stroke()
        bw=-26+ly-(5 if eyes in('wide','happy') else 0)
        line(c,[(ex-9,bw+(4 if eyes=='tired' and k<0 else 0)),(ex+9,bw+(4 if eyes=='tired' and k>0 else 0))],4.5,hair if style!='bun' else 'cfc6bb')
    if glasses: line(c,[(lx-4,-2+ly),(lx+4,-2+ly)],4,'6a4a5a')
    ell(c,lx*1.3,13+ly,6,5,'c9785c',.7)
    if stache: bez(c,[(lx-24,28+ly),(lx-10,14+ly),(lx+10,14+ly),(lx+24,28+ly)],12,hair)
    my=31+ly+(5 if stache else 0)
    if mouth=='smile': bez(c,[(lx-13,my-3),(lx-6,my+7),(lx+6,my+7),(lx+13,my-3)],5,'8a3b33')
    elif mouth=='grin': c.new_path(); c.arc(lx,my-5,15,.1,3.04); c.close_path(); fill(c,'8a3b33')
    elif mouth=='o': ell(c,lx,my+1,7,9,'8a3b33')
    elif mouth=='sad': bez(c,[(lx-11,my+4),(lx-5,my-4),(lx+5,my-4),(lx+11,my+4)],5,'8a3b33')
    else: line(c,[(lx-9,my),(lx+9,my)],5,'8a3b33')
    c.restore()
    if scarf: rr(c,-42,-306,84,26,13,scarf); rr(c,10,-294,26,74,10,scarf); line(c,[(12,-236),(34,-236)],5,'ffd58a')
    # arms
    sw=math.sin(ph)*26 if pose=='walk' else 0; sh='000000'
    for k,h in((-1,hands[0]),(1,hands[1])):
        a_=(k*50,-268); h=h or ((k*42,-150) if sit else (k*72-k*4+sw*k,-158)); el=((a_[0]+h[0])/2+k*20,(a_[1]+h[1])/2+16)
        if bag and k==1:
            line(c,[h,(h[0],h[1]+34)],5,'7b5a3c'); poly(c,[(h[0]-40,h[1]+34),(h[0]+40,h[1]+34),(h[0]+34,h[1]+118),(h[0]-34,h[1]+118)]); fill(c,'c9935a')
            line(c,[(h[0]-14,h[1]+36),(h[0]-26,h[1]-12)],13,'e7c27d'); ell(c,h[0]+16,h[1]+28,16,16,'7fb069')
            poly(c,[(h[0]-40,h[1]+34),(h[0]+40,h[1]+34),(h[0]+36,h[1]+76),(h[0]-37,h[1]+76)]); fill(c,'c9935a')
        line(c,[a_,el,h],31,sh,.10); line(c,[a_,el,h],27,top); ell(c,*h,15,15,skin)
    c.restore(); c.restore()
def chair(c,x,y,s,col=RED,part='all',a=1):
    dk={RED:'a8344a','3d7ea6':'2c6085','e0a030':'b57a1c','5a9a68':'41784d'}.get(col,'7a4a30')
    c.save(); c.translate(x,y); c.scale(s,s)
    if part!='front':
        ell(c,0,-4,100,16,'000000',.18)
        for k in(-1,1): line(c,[(k*56,-130),(k*56,-26)],15,dk); line(c,[(k*62,-300),(k*58,-130)],18,col)
        for yy_ in(-286,-238,-190): bez(c,[(-62,yy_),(-30,yy_-10),(30,yy_-10),(62,yy_)],20,col)
        poly(c,[(-62,-140),(62,-140),(82,-108),(-82,-108)]); fill(c,col); rr(c,-83,-110,166,18,6,dk)
    if part!='back':
        for k in(-1,1): line(c,[(k*73,-96),(k*75,-6)],17,col)
    c.restore()
def lamp(c,x,y,s,on=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if on: glow(c,0,-420,430,'ffc95e',.55*on)
    line(c,[(0,-10),(0,-380)],11,'5a4634'); ell(c,0,-8,52,12,'5a4634'); poly(c,[(-46,-480),(46,-480),(84,-370),(-84,-370)]); fill(c,'ffe2a0' if on else 'b9a78a')
    if on: ell(c,0,-370,84,10,'fff6d8')
    c.restore()
def tea(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    rr(c,-110,-120,220,18,8,'9a6a42'); line(c,[(-84,-104),(-92,-4)],14,'7d5232'); line(c,[(84,-104),(92,-4)],14,'7d5232')
    c.new_path(); c.arc(-84,-168,24,0,7); c.set_line_width(11); c.set_source_rgba(*hx('f4f1e6')); c.stroke()
    line(c,[(10,-160),(50,-196)],15,'f4f1e6'); ell(c,-30,-164,54,44,'f4f1e6'); ell(c,-30,-206,28,8,'d9705f'); ell(c,-30,-216,8,8,'d9705f'); ell(c,-30,-160,20,14,'d9705f',.8)
    rr(c,58,-156,42,36,9,'f4f1e6'); 
    for i in range(3):
        q=(t*.5+i/3)%1; ell(c,58+10*math.sin(q*6+i),-210-90*q,8+13*q,10+13*q,'ffffff',.32*(1-q)*min(1,q*6))
    c.restore()
def window(c,x,y,w,h,kind):
    sky_={'snow':('6f8fae','c3d5e2'),'dusk':('6b6a9e','f0a987'),'sun':('8ed2ee','fdf0c4')}[kind]
    rr(c,x-18,y-18,w+36,h+36,8,WHT); c.save(); c.rectangle(x,y,w,h); c.clip(); c.set_source(lg(c,0,y,0,y+h,[(0,sky_[0],1),(1,sky_[1],1)])); c.paint()
    r=np.random.RandomState(4); X=x
    while X<x+w:
        q=r.uniform(60,100); hh=r.uniform(.2,.5)*h; rect(c,X,y+h-hh,q-5,hh,{'snow':'7d95ab','dusk':'5b5078','sun':'9cc3c4'}[kind]); 
        if kind=='snow': rect(c,X,y+h-hh-9,q-5,11,'f4f8fb')
        for i in range(int(hh/40)): rect(c,X+q*.2,y+h-hh+16+i*40,q*.2,18,'ffe0a0',.8); rect(c,X+q*.56,y+h-hh+16+i*40,q*.2,18,'ffe0a0',.35)
        X+=q
    c.restore(); rect(c,x+w/2-6,y,12,h,WHT); rect(c,x,y+h*.45,w,12,WHT); rr(c,x-34,y+h+14,w+68,22,6,WHT)
def snow(c,x,y,w,h,t,n=26):
    r=np.random.RandomState(7); c.save(); c.rectangle(x,y,w,h); c.clip()
    for i in range(n): a,b,v,q=r.uniform(size=4); ell(c,x+a*w+12*math.sin(t*1.3+i),y+((b+t*(.08+.1*v))%1)*h,3+4*q,3+4*q,'ffffff',.9)
    c.restore(); rect(c,x+w/2-6,y,12,h,WHT); rect(c,x,y+h*.45,w,12,WHT)
FL=1160
def well(c,a,b,wain,floor,st,win='snow',num='2',wx=100,sx=700,flip=False):
    """stairwell: window, floor number, stairs climbing away on one side"""
    grad(c,-M,FL,a,b); rect(c,-M,FL-270,W+2*M,270,wain); rect(c,-M,FL-282,W+2*M,14,WHT,.7)
    window(c,wx,190,300,380,win)
    c.save()
    if flip: c.translate(W,0); c.scale(-1,1)
    for i in range(12):
        X=sx+i*72; Y=FL-(i+1)*62; rect(c,X,Y,W+M-X+200,FL-Y,st); rect(c,X-8,Y,W+M-X+200,13,WHT,.55); rect(c,X,Y+13,8,49,'000000',.14)
    for i in range(0,9): X=sx+i*72+24; Y=FL-(i+1)*62; line(c,[(X,Y),(X,Y-170)],8,'4a3a3a')
    line(c,[(sx+20,FL-225),(sx+20+72*8,FL-225-62*8)],20,'7a4a30')
    c.restore()
    grad(c,FL,H+M,floor[0],floor[1])
    for j in range(6): line(c,[(-M,FL+18+j*j*24),(W+M,FL+18+j*j*24)],4,'000000',.10)
    for i in range(-9,10): line(c,[(540+i*105,FL),(540+i*270,H+M)],4,'000000',.10)
    if num: ell(c,540,350,74,74,WHT,.9); txt(c,540,395,num,112,wain)
def beam(c,x,y,w,tx,t,a=.2,col='fff0c0'):
    c.set_source(lg(c,0,y,0,FL+60,[(0,col,a),(1,col,a*.25)])); poly(c,[(x,y),(x+w,y),(tx+230,FL+50),(tx-230,FL+50)]); c.fill()
    r=np.random.RandomState(2)
    for i in range(26):
        p=((r.uniform()+t*r.uniform(.01,.035))%1); q=r.uniform(-.45,.45); cx_=(x+w/2)*(1-p)+tx*p; ell(c,cx_+q*(w*(1-p)+420*p)+8*math.sin(t+i),y+(FL-y)*p,3.2,3.2,'fff6da',.6*math.sin(p*math.pi))
def note(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rect(c,-44,-30,92,68,'000000',.15); rect(c,-46,-34,92,68,'fffdf2'); 
    for j in(-14,4): line(c,[(-30,j),(30,j)],5,'8a7a9a')
    ell(c,0,20,6,6,RED); c.restore()
def door(c,x,y,w,h,col,o,inside='ffdf9a',hinge=1):
    """o = 0 shut .. 1 open; y = floor"""
    rr(c,x-16,y-h-16,w+32,h+16,6,WHT); rect(c,x,y-h,w,h,inside)
    if o>0: glow(c,x+w/2,y-h/2,w*1.7,'ffd070',.4*o)
def leaf(c,x,y,w,h,col,o,hinge=1):
    ww=w*(1-.78*o); X=x if hinge>0 else x+w; e=X+hinge*ww; k=22*o
    poly(c,[(X,y-h),(e,y-h-k),(e,y+k),(X,y)]); fill(c,col); poly(c,[(X,y-h),(e,y-h-k),(e,y+k),(X,y)]); fill(c,'000000',.12*o)
    for a_,b_ in((.1,.45),(.53,.9)): poly(c,[(X+hinge*ww*.18,y-h+h*a_),(X+hinge*ww*.82,y-h+h*a_),(X+hinge*ww*.82,y-h+h*b_),(X+hinge*ww*.18,y-h+h*b_)]); fill(c,'000000',.12)
    ell(c,e-hinge*16,y-h*.48,8,10,'ffd166')
# --- cutaway building (scenes 1 and 10)
FH=202; B0=1262; fy=lambda f:B0-(f-1)*FH; XA,XB=430,800
def spot(p):
    """p: 0 = front door, 1 = foot of stairs, 2 = floor 2, ... 5 = floor 5"""
    if p<1: return 900-(900-XA)*p,fy(1),-1
    f=int(min(p,4.999)); q=p-f; a,b=(XA,XB) if f%2 else (XB,XA); return a+(b-a)*q,fy(f)-FH*q,(1 if f%2 else -1)
def building(c,warm):
    c.set_source(lg(c,0,-M,0,H,[(0,'f7a072' if warm else '55708f',1),(1,'ffe3b0' if warm else 'a9bfd0',1)])); c.paint()
    if warm: glow(c,150,60,420,'fff0b0',.8)
    top=fy(6); rr(c,10,top-26,1060,B0-top+50,6,'8c4f3f' if warm else '4a5468'); poly(c,[(-20,top-20),(1100,top-20),(1040,top-80),(40,top-80)]); fill(c,'6e3b35' if warm else '3b4458')
    if not warm: poly(c,[(-20,top-34),(1100,top-34),(1040,top-90),(40,top-90)]); fill(c,'f3f8fb')
    cw=['ffd9a0','ffc9a3','fbe3a6','ffd3b5','ffe6b8'] if warm else ['8ea2b5','8599ae','90a5b6','8498ac','8da1b3']
    for f in range(1,6):
        y=fy(f); rect(c,34,y-FH,1012,FH,cw[f-1]); rect(c,34,y-52,1012,52,'000000',.07)
        if warm: glow(c,620,y-FH+60,330,'fff3c4',.5)
        dx=868 if f%2 else 292
        if f>1:
            rect(c,dx-7,y-158,96,158,WHT); rect(c,dx,y-151,82,151,['','','3d7ea6','5a9a68','c8553d','a05195'][f]); ell(c,dx+68,y-74,5,6,'ffd166'); 
        wx=dx-140 if f%2 else 0
    # elevator
    rect(c,52,fy(6)+0,186,B0-fy(6),'5d6470' if not warm else 'b98a6a')
    for f in range(1,6):
        y=fy(f); rect(c,72,y-172,146,172,'c3cad2' if not warm else 'e6d3b8'); line(c,[(145,y-170),(145,y)],5,'6a717c')
        if not warm: line(c,[(82,y-160),(208,y-12)],13,'ffcf4a'); line(c,[(208,y-160),(82,y-12)],13,'ffcf4a')
    # floors then stairs
    for f in range(1,7): rect(c,34,fy(f)-1,1012,12,'6e4a3c' if warm else '46506a')
    for f in range(1,5):
        x0,x1=(XA,XB) if f%2 else (XB,XA); y=fy(f); n=11; d=(x1-x0)/n
        for i in range(n):
            X=x0+d*i; Y=y-FH*(i+1)/n; rect(c,min(X,X+d),Y,abs(d)+1,30,'a8694a' if warm else '5c6982'); rect(c,min(X,X+d),Y,abs(d)+1,6,'ffe9c9' if warm else 'cbd7e2')
        line(c,[(x0,y-74),(x1,y-FH-74)],8,'7a4a30' if warm else '3b4458')
        for i in range(0,n+1,2): line(c,[(x0+d*i,y-FH*i/n),(x0+d*i,y-74-FH*i/n)],4,'7a4a30' if warm else '3b4458')
    rect(c,868-9,B0-170,100,170,WHT); rect(c,868,B0-161,82,161,'d9793f' if warm else '6b4a4a'); rect(c,884,B0-146,50,52,'fff0b8' if warm else 'a9bfd0')
    rect(c,-M,B0+10,W+2*M,H,'7ba35f' if warm else 'dfe9f1')
def tag(c,x,y,s,label='HOME',col='d1495b',tail=1):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-22,30),(22,30),(0,66)]); fill(c,col); rr(c,-96,-44,192,80,20,col); txt(c,0,20,label,60,WHT); c.restore()
# --- backgrounds
def b0(c): well(c,'46668a','86a3bb','3f5b7c',('b9a58f','6e5d5a'),'5f7896','snow',None,wx=70,sx=790)
def b1(c): building(c,False)
def b2(c): grad(c,-M,H+M,'3e5878','8fa9bf'); window(c,120,240,300,380,'snow')
def b3(c): well(c,'4d7c8a','a3c4c1','3f6673',('c0a78c','6e5a50'),'5c8790','snow','2')
def b4(c): well(c,'5a4a78','c08a8a','4c3f68',('a87b62','583c40'),'6d5880','dusk','3',wx=680,flip=True,sx=770)
def b5(c): well(c,'a8574a','eeb07e','8a4440',('b98058','63402f'),'98544a','dusk','4')
def b6(c):
    grad(c,-M,FL,'f0b45c','fbdc9c'); rect(c,-M,FL-240,W+2*M,240,'d98c4a'); rect(c,-M,FL-252,W+2*M,14,WHT,.8); grad(c,FL,H+M,'a5603f','5f3428'); poly(c,[(250,FL+30),(830,FL+30),(1010,H),(70,H)]); fill(c,'c8553d'); poly(c,[(290,FL+44),(790,FL+44),(950,H),(130,H)]); fill(c,'e08a5a')
def b7(c): well(c,'e88f6e','ffd9b0','cf6f58',('b98058','6b4030'),'d98068','sun','2',wx=100,sx=760)
def b8(c):
    grad(c,-M,FL,'7a9a6a','cfdca6'); rect(c,-M,FL-240,W+2*M,240,'5f7f56'); rect(c,-M,FL-252,W+2*M,14,WHT,.7); grad(c,FL,H+M,'a87b56','5d4032')
    # open doorway into his kitchen
    rr(c,410,150,640,FL-150,8,WHT); rect(c,436,176,588,FL-176,'ffe09a'); rect(c,436,930,588,FL-930,'d9a066')
    for i in range(7): line(c,[(436+i*98,930),(400+i*112,FL)],3,'000000',.10)
    window(c,500,250,190,220,'sun'); rr(c,760,250,220,150,8,'c98f52'); rect(c,868,250,5,150,'000000',.2); glow(c,730,470,330,'fff3c0',.8); line(c,[(730,176),(730,330)],5,'6a4a3a'); poly(c,[(690,330),(770,330),(810,390),(650,390)]); fill(c,RED)
def b9(c):
    grad(c,-M,FL,'8fd0b5','e3f3cf'); rect(c,-M,FL-240,W+2*M,240,'5fae95'); rect(c,-M,FL-252,W+2*M,14,WHT,.8); grad(c,FL,H+M,'c79a72','7b5642')
    for i in range(8): X=170-i*62; Y=FL-(i+1)*62; rect(c,-M-200,Y,X+M+200,62+i*62,'74bfa6'); rect(c,-M-200,Y,X+8+M+200,12,WHT,.7)
    line(c,[(160,FL-215),(-100,FL-475)],20,'7a4a30')
    rr(c,380,280,560,FL-280,10,'d9dfe2'); rect(c,430,330,460,FL-330,'4a3a3a'); c.set_source(lg(c,0,330,0,FL,[(0,'fff4d0',1),(1,'f3c98a',1)])); c.rectangle(430,330,460,FL-330); c.fill()
    rect(c,430,FL-70,460,70,'c98f6a'); rr(c,520,430,280,330,10,'e9f4f4'); poly(c,[(560,740),(700,450),(750,450),(610,740)]); fill(c,'ffffff',.8); line(c,[(470,860),(850,860)],16,'b98a5a')
def b10(c): building(c,True)
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10]
# --- foreground
def f0(c,t,u):
    snow(c,70,190,300,380,t); beam(c,70,190,300,540,t,.42); glow(c,540,900,560,'ffd58a',.45)
    chair(c,540,1190,2.35); note(c,540,868,1.9,-.08+.03*math.sin(t*2))
    t0=L[0]['start']+1.75
    for i,(x,y,tx,ty,p,ro) in enumerate(((-150,560,75,760,STU,.25),(1230,600,1000,640,NAR,-.25),(-150,1200,80,1290,BIG,.2),(1230,1300,1000,1270,RD,-.2),(1000,-80,900,330,QUI,-2.9))):
        if i==4: continue
        k=sm((t-t0-i*.28)/.35); X=x+(tx-x)*k; Y=y+(ty-y)*k
        c.save(); c.translate(X,Y); c.rotate(ro); fig(c,0,330,1.25,t,eyes='wide',mouth='o',look=(.9 if x<0 else -.9,.3),**p); c.restore()
def f1(c,t,u):
    r=np.random.RandomState(5)
    k=sm((t-L[1]['start']-.15)/.25); c.save(); c.translate(145,fy(1)-215); c.rotate(-.05+.05*math.sin(t*3)); c.scale(max(k,.001),max(k,.001)); rr(c,-104,-46,208,92,12,'ffcf4a'); txt(c,0,-4,'OUT OF',42,DK); txt(c,0,36,'ORDER',42,DK); c.restore()
    s=L[1]['start']+1.75; pp=cl((t-s-.3)/1.5)*.8; X,Y,d=spot(pp); k=pop(t,s); ph=t*9 if 0<pp<.8 else 0
    at_scale(c,X,Y,k,lambda:fig(c,0,0,.40,t,d=d,pose='walk' if ph else 'stand',ph=ph,look=(.5,-.5),eyes='open',mouth='flat',bag=True,**ROSA))
    if t>s+.2 and t<s+2.3: 
        a=min(1,(t-s-.2)*5,(s+2.3-t)*5); ell(c,X,Y-250,56,46,WHT,a); txt(c,X,Y-228,'82',62,DK,a)
    h=L[1]['start']+3.75; k=pop(t,h)
    if k>0:
        glow(c,909,fy(5)-80,230,'ffd070',.8*min(1,k)); rect(c,868,fy(5)-151,82,151,'ffd98a',.6)
        q=sm((t-h)/.7); n=int(q*22)
        for i in range(n): x_,y_,_=spot(1+4*i/21); ell(c,x_,y_-20,8,8,'ffe08a')
        tag(c,909,fy(5)-215,k*(1+.03*math.sin(t*5)))
    c.save()
    for i in range(70):
        a,b,v,q=r.uniform(size=4); ell(c,a*W+20*math.sin(t+i),((b+t*(.05+.08*v))%1)*1500-60,2.5+4*q,2.5+4*q,'ffffff',.75)
    c.restore()
def f2(c,t,u):
    snow(c,120,240,300,380,t)
    v=(t-starts[2]); sp=1.75; off=v*sp%1; st=150; sh=104
    for i in range(-3,10):
        X=-150+(i-off)*st; Y=1250-(i-off)*sh; rect(c,X,Y,W*2,H,'5b7592' if (i+int(v*sp))%2 else '64809d'); rect(c,X-10,Y,W*2,18,'dbe6ee')
    for i in range(-3,10):
        X=-150+(i-off)*st+70; Y=1250-(i-off)*sh; line(c,[(X,Y),(X,Y-300)],11,'3b3a50')
    base=lambda x:1250-(x+150)/st*sh
    g=lambda x:base(x)-300
    line(c,[(-200,g(-200)),(1300,g(1300))],30,'6a4636')
    X=470; Y=base(X)-22; tir=t>L[2]['start']+1.9
    fig(c,X,Y,1.35,t,pose='walk',ph=v*sp*math.pi,look=(.8,.35 if not tir else .8),eyes='tired',mouth='flat' if not tir else 'sad',hands=((-60,-170),(120,-190)),bag=True,tilt=.08+.03*math.sin(v*sp*math.pi),**ROSA)
    n=int(1+89*cl((t-L[2]['start'])/2.0)); rr(c,640,190,340,230,34,DK,.85); txt(c,810,268,'STEP',58,'a9bfd0'); txt(c,810,390,str(n),124,'ffd58a')
def f3(c,t,u):
    snow(c,100,190,300,380,t); beam(c,100,190,300,380,t,.34); b=t>=L[4]['start']-.12
    if not b:
        glow(c,380,950,420,'ffd58a',.45); k=pop(t,L[3]['start']+.75); chair(c,380,FL+50,1.6*k if k else .001); 
        at_scale(c,380,970,pop(t,L[3]['start']+2.75),lambda:note(c,0,0,1.6,-.08))
        q=sm((t-starts[3])/1.6); X=1010-250*q; fig(c,X,FL+80,1.35,t,d=-1,pose='walk' if q<1 else 'stand',ph=t*8 if q<1 else 0,eyes='open' if q<.4 else 'wide',mouth='flat' if q<.5 else 'o',look=(.8,.4),bag=True,**ROSA)
    else:
        c.set_source_rgba(*hx('2f4b58',.55)); c.paint(); k=max(.001,pop(t,L[4]["start"]-.12)); c.save(); c.translate(540,690); c.rotate(-.035+.01*math.sin(t*2)); c.scale(k,k)
        rect(c,-398,-330,816,700,'000000',.25); rect(c,-410,-345,820,700,'fffbea')
        for j in range(6): line(c,[(-350,-120+j*88),(350,-120+j*88)],3,'9fc3d6',.8)
        txt(c,0,-150,'FOR ROSA.',150,RED); e=L[4]; a=sm((t-e['start']-.75)/.3); a2=sm((t-e['start']-1.3)/.3)
        txt(c,0,40,'SIT AS LONG',138,DK,a); txt(c,0,215,'AS YOU LIKE',138,DK,a2)
        hk=max(.001,sm((t-e["start"]-1.75)/.25)); c.save(); c.translate(0,295); c.scale(hk,hk); ell(c,-15,-10,17,17,RED); ell(c,15,-10,17,17,RED); poly(c,[(-31,-3),(31,-3),(0,36)]); fill(c,RED); c.restore()
        rr(c,-90,-380,180,56,4,'ffe08a',.85); c.restore()
def f4(c,t,u):
    on=pop(t,L[5]['start']+2.5,.2); on=min(1,on); k=pop(t,L[5]['start']+.85)
    if k: chair(c,610,FL+50,1.5*k,'3d7ea6')
    lk=pop(t,L[5]['start']+2.35)
    if lk: lamp(c,850,FL+45,1.5*lk,on,t); glow(c,610,1000,620,'ffc95e',.32*on)
    q=sm((t-starts[4])/1.3); fig(c,60+240*q,FL+80,1.35,t,pose='walk' if q<1 else 'stand',ph=t*8 if q<1 else 0,look=(.9,.2 if not on else -.2),eyes='wide' if not on else 'happy',mouth='o' if not on else 'grin',bag=True,**ROSA)
def f5(c,t,u):
    s=L[6]['start']; glow(c,420,900,620,'ffd58a',.4)
    chair(c,380,FL+50,1.6,'5a9a68','back'); bk=t>s+.75; tk=pop(t,s+1.75); w=t>s+2.1
    fig(c,380,FL+48,1.42,t,pose='sit',look=(.5,.1) if not tk else (.9,.3),eyes='happy' if bk else 'open',mouth='grin' if w else 'smile',hands=((-34,-150),(34,-150)) if not w else ((-34,-150),(78,-180)),blanket=bk,**ROSA)
    if tk: tea(c,700,FL+70,1.55*tk,t)
def f6(c,t,u):
    s=L[7]['start']; ds=[(60,250,'3d7ea6',1,STU,s+1.25),(770,250,'c8553d',-1,NAR,s+1.65),(415,250,'5a9a68',1,BIG,s+2.05)]
    for x,w,col,hg,p,a in ds:
        o=sm((t-a)/.55); door(c,x,FL,w,660,col,o)
        if o>.05: 
            c.save(); c.rectangle(x,300,w,FL-300); c.clip(); k=sm((t-a-.15)/.4); fig(c,x+w/2+hg*(120*(1-k)+14),FL+4,1.28,t,look=(0 if x==415 else hg*.8,.6),eyes='happy' if t>a+.7 else 'wide',mouth='smile',hands=((None,(88,-330+18*math.sin(t*9))) if x!=415 else (None,None)),**p); c.restore()
        leaf(c,x,FL,w,660,col,o,hg)
    q=sm((t-s-.35)/.35); chair(c,540,FL+130,1.25,RED,'back'); fig(c,540,FL+130-(1-q)*50,1.12,t,pose='sit' if q>.5 else 'stand',look=(-.9 if s+1.2<t<s+1.75 else .9 if s+1.75<=t<s+2.3 else 0,-.3),eyes='open' if t<s+1.3 else 'wide' if t<s+2.3 else 'happy',mouth='smile' if t<s+2.2 else 'grin',**ROSA); 
def book(c,x,y,s,t):
    c.save(); c.translate(x,y); c.rotate(.05*math.sin(t*2)); c.scale(s,s)
    for d in(-1,1): poly(c,[(0,-44),(d*84,-56),(d*84,40),(0,52)]); fill(c,'fffbea' if d<0 else 'f3ecd6'); [line(c,[(d*14,-26+j*20),(d*70,-34+j*20)],4,'8aa0b5') for j in range(3)]
    poly(c,[(-90,-52),(-84,-56),(-84,40),(0,52),(84,40),(84,-56),(90,-52),(90,50),(0,62),(-90,50)]); fill(c,'3d7ea6'); c.restore()
def f7(c,t,u):
    beam(c,100,190,300,400,t,.3); s=L[8]['start']; q=sm((t-starts[7])/.9)
    chair(c,330,FL+50,1.5,RED,'back'); fig(c,330,FL+48,1.36,t,pose='sit',look=(.8,.3),eyes='open' if q<1 else 'happy',mouth='grin',hands=(None,(70,-190)) if q<1 else (None,(105,-215+8*math.sin(t*5))),**ROSA)
    X=1180-450*q; fig(c,X,FL+70,1.36,t,d=-1,pose='walk' if q<1 else 'stand',ph=t*9 if q<1 else 0,look=(.6,.5),eyes='open',mouth='smile',hands=((-40,-190),(66,-196)),**STU); book(c,X-28,FL+70-205*1.36,1.15,t)
    k=pop(t,s+1.25); at_scale(c,560,600,k,lambda:(poly(c,[(-60,30),(-10,40),(-70,96)]),fill(c,WHT),rr(c,-150,-66,300,124,34,WHT),txt(c,0,26,'7 x 8 = ?',72,DK)))
def board(c,x,y,s,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-100,-100,200,200,8,'6b4028')
    for i in range(8):
        for j in range(8): rect(c,-88+i*22,-88+j*22,22,22,'f3dcae' if (i+j)%2 else '9a6238')
    c.restore()
def f8(c,t,u):
    s=L[10]['start']; hi=sm((t-s-2.15)/.4)
    # table with three red chairs and one empty place
    chair(c,560,1010,.95); chair(c,905,1010,.95)
    ell(c,730,905,250,56,'000000',.10); line(c,[(730,890),(730,1080)],34,'8a5a38'); ell(c,730,1084,80,16,'8a5a38'); ell(c,730,876,240,52,'8a5a38'); ell(c,730,864,240,52,'b87b4b')
    for x,y in((610,858),(850,858),(730,884)): ell(c,x,y,40,11,WHT)
    chair(c,890,1150,1.12)
    gx,gy=610,1150
    if hi>0:
        glow(c,gx,gy-150,250,'ffffff',.7*hi); c.save(); c.translate(gx,gy); c.scale(1.12,1.12); c.set_dash([18,14],t*30); 
        c.new_path(); c.rectangle(-68,-300,136,170); c.move_to(-82,-128); c.line_to(82,-128); c.line_to(82,-96); c.line_to(-82,-96); c.close_path(); c.move_to(-74,-96); c.line_to(-74,-4); c.move_to(74,-96); c.line_to(74,-4)
        c.set_line_width(9); c.set_source_rgba(*hx(RED,hi)); c.stroke(); c.set_dash([]); c.restore(); txt(c,gx,gy-180,'?',150,RED,hi)
    q=sm((t-starts[8])/.9); X=600-370*sm((t-starts[8]-.1)/1.1); mv=0<(t-starts[8]-.1)<1.1
    shy=t>s+2.4
    fig(c,X,FL+95,1.5,t,d=-1 if mv else 1,pose='walk' if mv else 'stand',ph=t*8 if mv else 0,look=(.2,.4) if not shy else (-.7,.5),eyes='open',mouth='smile',hands=((-52,-190),(52,-190)),**QUI); board(c,X,FL+95-190*1.5,1.15,-.06+.02*math.sin(t*2)); ell(c,X-112,FL-170,20,24,QUI['skin']); ell(c,X+112,FL-184,20,24,QUI['skin'])
def f9(c,t,u):
    a=L[11]['start']; b=L[12]['start']; o=sm((t-a-1.7)/.8); w=230*(1-o)
    glow(c,660,760,520,'fff0b8',.5*o)
    for X,ww in((430,w),(890-w,w)):
        rect(c,X,330,ww,FL-330,'b9c4c8'); rect(c,X+ww*.12,350,ww*.1,FL-370,'dfe7e9')
        line(c,[(X,330),(X,FL)],4,'7f8b90')
    ell(c,660,240,40,40,DK); ell(c,660,240,28,28,'7fe08a' if t>a+1.5 else 'e8483f')
    k=pop(t,a+.75)
    at_scale(c,660,140,k,lambda:(rr(c,-190,-62,380,120,24,'ffd166'),txt(c,0,34,'FIXED!',100,DK)))
    tn=b+2.05; look2=t>b
    for p,x,y,s_ in((BIG,1015,FL+30,1.2),(NAR,905,FL+110,1.25)):
        cheer=t<b+.2; g=t>tn; fig(c,x,y-(abs(math.sin(t*7+x))*16 if cheer and t>a+.8 else 0),s_,t,look=(-.8,0),eyes='happy' if cheer and t>a+.8 else 'wide' if not g or t<tn+.8 else 'happy',mouth='grin' if cheer or t>tn+.8 else 'o',hands=((-70,-400),(70,-400)) if cheer and t>a+.8 else (None,None),**p)
    # elevator button
    q=cl((t-tn)/1.75); X=330-520*sm(q)*1.0; up=max(0,(200-X))*.0
    if t<tn: fig(c,330,FL+90,1.45,t,look=(.9,-.1) if t>b-.3 else (.6,-.3),eyes='open',mouth='smile' if t<b else 'flat',bag=True,tilt=.05 if t>b else 0,**ROSA)
    else:
        Y=FL+90-max(0,(230-X))*.9; fig(c,X,Y,1.45,t,d=-1,pose='walk',ph=(t-tn)*9,look=(.7,-.2),eyes='happy',mouth='grin',bag=True,**ROSA)
def f10(c,t,u):
    a=L[13]['start']; b=L[14]['start']
    # neighbours, chairs and lamps on the landings
    for f,x,col,p,q_,d in((2,900,RED,STU,985,-1),(3,330,'3d7ea6',NAR,410,-1),(4,900,'5a9a68',QUI,985,-1),(5,340,'e0a030',BIG,430,-1)):
        y=fy(f)
        chair(c,x,y,.40,col); 
        if f in(3,5): lamp(c,266,y,.36,1,t)
        fig(c,q_,y-(abs(math.sin(t*5+f))*5 if t>b else 0),.37,t,d=d,eyes='happy',look=(.6,.4),hands=(None,(84,-330+22*math.sin(t*8+f))),mouth='grin',**p)
    for f in range(2,6):
        for i in range(12): X=270+i*68; Y=fy(f)-FH+20+16*math.sin(i*math.pi/2.2)**2; ell(c,X,Y,7,8,['ffd166','ff9f80','fff6d0'][i%3]); 
    fig(c,700,B0,.38,t,eyes='happy',look=(.7,.2),hands=(None,(84,-330+22*math.sin(t*8))),mouth='grin',**RD)
    pp=cl((t-a+.2)/(b-a-.2)); p_=.95*sm(cl(pp*2.2)) if pp<.5 else .95+1.05*sm((pp-.5)*2); X,Y,d=spot(min(p_,2)); mv=.02<pp<.98
    if p_>=.95 and p_<1: d=1
    if pp>=.98: X,Y,d=900,fy(2),1
    fig(c,X,Y,.42,t,d=d,pose='walk' if mv else 'sit',ph=t*8 if mv else 0,eyes='happy',mouth='grin',look=(.6,-.1),bag=mv,**ROSA)
    # clock chip
    m=t>a+2.35; k=pop(t,a+.5) if not m else pop(t,a+2.35)
    if t<b-.1: at_scale(c,540,fy(6)-135,k,lambda:(rr(c,-215,-78,430,140,34,'d1495b' if m else DK),txt(c,0,36,'2 HOURS' if m else '10 MINUTES',104 if m else 80,WHT)))
    # HOME tag drops from the fifth floor to the front door
    q=cl((t-b-.75)/.75); q=q*q*(3-2*q); bo=math.sin(cl((t-b-1.5)/.5)*math.pi)*26
    y0,y1=fy(5)-215,B0-92; Yt=y0+(y1-y0)*q-bo
    if q>=1:
        glow(c,909,B0-80,300,'ffe08a',.45)
        for i in range(9):
            z=((t-b-1.5)*.45+i/9)%1; hx_=909+math.sin(i*2.4)*150; hy=B0-140-z*420; al=(1-z)*min(1,(t-b-1.5)*2); sz=11+6*(i%3); ell(c,hx_-sz*.5,hy,sz*.62,sz*.62,RED,al); ell(c,hx_+sz*.5,hy,sz*.62,sz*.62,RED,al); poly(c,[(hx_-sz*1.05,hy+sz*.25),(hx_+sz*1.05,hy+sz*.25),(hx_,hy+sz*1.5)]); fill(c,RED,al)
    tag(c,909,Yt,1.0+.12*sm((t-b-1.5)/.3)+.02*math.sin(t*5))
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,f10]
Z=[(1.0,1.07,540,900),(1.0,1.04,540,700),(1,1.05,500,800),(1,1.04,450,800),(1,1.05,600,900),(1,1.06,450,900),(1,1.05,540,900),(1,1.05,500,900),(1,1.03,540,900),(1,1.03,500,800),(1.0,1.03,540,800)]
FOG=[0]*11
MUTE=set(); FADE_IN=set(); FADE_OUT=set()
def extra_zoom(s,t):
    if s==8: return .16*sm((t-L[10]['start']-1.9)/.8)
    return 0
