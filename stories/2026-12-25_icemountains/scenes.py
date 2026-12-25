from lib import *
def mix(a,b,k):
    k=cl(k); return ''.join('%02x'%int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in(0,2,4))
def grad(c,y0,y1,st):
    c.set_source(lg(c,0,y0,0,y1,[(o,h,1) for o,h in st])); c.rectangle(-M,y0,W+2*M,y1-y0+2); c.fill()
def ell(c,x,y,rx,ry,col,a=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); fill(c,col,a)
def lab(c,x,y,s,size,col,a=1):
    if a<=0: return
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.text_path(s); c.set_line_join(1); c.set_line_width(size*.16); c.set_source_rgba(*hx('0c2233',.85*a)); c.stroke_preserve(); c.set_source_rgba(*hx(col,a)); c.fill()
def curve(c,y,amp,f,ph,col,a=1,x0=-M,x1=W+M,bot=H+M):
    c.new_path(); c.move_to(x0,bot); x=x0
    while x<=x1: c.line_to(x,y+amp*(math.sin(x*f+ph)+.45*math.sin(x*f*2.3+ph*1.7))); x+=12
    c.line_to(x1,bot); c.close_path(); fill(c,col,a)

NV='10303a'; CR='fff4dc'; CO='ff6b3d'; YE='ffd23f'
def arrow(c,x0,y0,x1,y1,col,w=9,a=1):
    b=math.atan2(y1-y0,x1-x0); line(c,[(x0,y0),(x1,y1)],w,col,a)
    for k in(-.5,.5): line(c,[(x1,y1),(x1-34*math.cos(b+k),y1-34*math.sin(b+k))],w,col,a)

def host(c,x,y,s,t=0,scared=0,up=0):
    """our explorer: yellow helmet with lamp, big eyes, orange jacket; y = waist"""
    c.save(); c.translate(x,y); c.scale(s,s)
    c.new_path(); c.move_to(-46,0); c.curve_to(-50,-70,-30,-88,0,-88); c.curve_to(30,-88,50,-70,46,0); c.close_path(); fill(c,CO); rect(c,-6,-86,12,86,CR,.8)
    w=.25*math.sin(t*16) if scared else .1*math.sin(t*3)
    for d in(-1,1):
        if up or scared: e=(d*78,-120+20*w*d); line(c,[(d*40,-66),e],22,CO); ell(c,e[0]+d*3,e[1]-10,14,14,'f0b48a')
        else: line(c,[(d*40,-66),(d*56,-14)],22,CO)
    ell(c,0,-128,48,46,'f0b48a'); r=17 if scared else 13
    for d in(-1,1): ell(c,d*19,-126,r,r+2,'ffffff'); ell(c,d*19+3*math.sin(t*1.7),-124,6,7,NV)
    if scared: ell(c,0,-99,9,11,'5a2018')
    else: c.new_path(); c.arc(0,-108,12,.3,2.84); c.set_line_width(5); c.set_source_rgba(*hx('5a2018')); c.stroke()
    c.new_path(); c.arc(0,-142,52,math.pi,0); c.close_path(); fill(c,YE); rect(c,-62,-146,124,12,'e0a91e'); ell(c,0,-172,13,13,'fffbe0'); glow(c,0,-172,60,'fff2b0',.5); c.restore()
IC='bfeaf2'; IN='2b2a63'; PK='ff8f6b'
def peak(c,x,y,w,h,seed,rock,lit_,snow=None):
    r=np.random.RandomState(seed); n=10; j=lambda i:r.uniform(-1,1)*(0<i<n)
    l=[(x-w*(1-i/n)+j(i)*w*.045,y-h*(i/n)**1.2) for i in range(n+1)]; g=[(x+w*(i/n)+j(i)*w*.045,y-h*(1-i/n)**1.2) for i in range(1,n+1)]
    poly(c,l+g); fill(c,rock)
    m=[(x+w*.02,y-h*.8),(x-w*.06,y-h*.6),(x+w*.03,y-h*.42),(x-w*.08,y-h*.2),(x-w*.02,y)]
    poly(c,l+m); fill(c,lit_)
    for k in(.35,.62): poly(c,[(x+w*.03,y-h*(1-k)),(x+w*k*.75,y-h*(1-k)*.55),(x+w*k*.5,y-h*(1-k)*.35)]); fill(c,lit_,.35)
def alps(c,y,k=1,far=1,ht=1):
    if far:
        for x,w,h,s in((60,260,330,1),(360,230,400,2),(640,250,360,3),(960,280,430,4)): peak(c,x,y,w,h*k*ht,s,'5b5aa6','7d83c9')
    for x,w,h,s in((-20,260,380,5),(250,270,560,6),(540,250,450,7),(800,300,640,8),(1080,230,430,9)): peak(c,x,y,w,h*k*ht,s,IN,PK if s%2==0 else 'f2a48c')
def snow(c,y,ph=0,col='ffffff'): curve(c,y,5,.006,ph,col,bot=y+24)
def ice(c,y0,y1,a=1): c.set_source(lg(c,0,y0,0,y1,[(0,'e4fbff',a),(.12,'a9e2ee',a),(.6,'5fb2d6',a),(1,'2f78b0',a)])); c.rectangle(-M,y0,W+2*M,y1-y0+2); c.fill()
def cracks(c,y0,y1,seed=3,n=16):
    r=np.random.RandomState(seed)
    for _ in range(n):
        x,y=r.uniform(-M,W+M),r.uniform(y0+40,y1-60); p=[(x,y)]
        for _ in range(4): x+=r.uniform(-50,50); y+=r.uniform(15,50); p.append((x,y))
        line(c,p,r.uniform(2,5),'ffffff',r.uniform(.12,.35))
    for _ in range(60): ell(c,r.uniform(-M,W+M),r.uniform(y0+30,y1),*(r.uniform(2,7),)*2,'ffffff',.3)
def pole(c,y): grad(c,-M,y+20,[(0,'5cc4e8'),(1,'ffe9d2')]); ell(c,870,y-190,58,58,YE); glow(c,870,y-190,260,'fff2b0',.6)
def under(c,y=430,base=1260): pole(c,y); ice(c,y,base+60); cracks(c,y,base); rect(c,-M,base,W+2*M,H,'1d1c48')
def flakes(c,t,n,y1):
    r=np.random.RandomState(1)
    for i in range(n): x=(r.uniform()*1240+t*160*(1+i%3*.4))%1240-80; ell(c,x,(r.uniform()*y1+t*40)%y1,4,4,'ffffff',.8)
def tractor(c,x,y,s,t):
    c.save(); c.translate(x,y+2*math.sin(t*18)); c.scale(s,s); rr(c,-150,-150,190,110,18); fill(c,CO); rr(c,40,-110,110,70,14); fill(c,'e0562a'); rect(c,-134,-134,70,50,'dff6ff'); rect(c,-54,-134,70,50,'dff6ff'); rect(c,100,-150,12,42,NV)
    rr(c,-165,-46,330,60,30); fill(c,NV); [ell(c,-130+i*65,-16,20,20,'8aa0aa') for i in range(5)]
    for i in range(12): a=(t*200+i*30)%360; rect(c,-160+a*.88,8,12,9,'5a6470')
    line(c,[(-110,-150),(-110,-250)],6,NV); poly(c,[(-110,-250),(-40,-232+5*math.sin(t*9)),(-110,-212)]); fill(c,'d8344a'); c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def plane(c,x,y,s,t):
    c.save(); c.translate(x,y+4*math.sin(t*2)); c.scale(s,s); poly(c,[(-150,-14),(-190,-84),(-150,-84),(-104,-24)]); fill(c,CO); rr(c,-160,-36,310,66,33); fill(c,'ffffff'); rect(c,-150,2,290,10,CO); [ell(c,-70+i*42,-12,11,11,'5cc4e8') for i in range(4)]; poly(c,[(-40,6),(40,6),(-10,62),(-60,62)]); fill(c,'c9d6de')
    ell(c,152,0,8,6+44*abs(math.sin(t*40)),NV,.6); c.restore()
def b0(c): under(c); alps(c,1262,1,ht=1.05)
def b1(c): pole(c,820); snow(c,820); c.set_source(lg(c,0,830,0,H,[(0,'ffffff',1),(1,'9fdcea',1)])); c.rectangle(-M,840,W+2*M,H); c.fill()
def b2(c): under(c,470)
def b3(c): under(c,330)
def b4(c): under(c,560)
def b5(c): grad(c,-M,H+M,[(0,'ffe9d2'),(.5,'ffd2b8'),(1,'e8a08c')])
def b6(c): ice(c,-M,H+M); cracks(c,-M,900,5,14)
def b7(c):
    grad(c,-M,H+M,[(0,'0d1038'),(1,'2b2a63')]); r=np.random.RandomState(3)
    for _ in range(160): ell(c,r.uniform(-M,W+M),r.uniform(-M,1100),*(r.uniform(1,4),)*2,'ffffff',r.uniform(.3,1))
    ell(c,250,330,120,120,'5cc4e8'); ell(c,220,300,50,34,'7fc77a'); ell(c,300,370,40,30,'7fc77a'); glow(c,250,330,260,'5cc4e8',.35)
    ell(c,540,1750,1100,760,'d9d6cf'); 
    for x,y,q in((160,1120,60),(860,1160,90),(420,1450,120),(980,1420,70),(60,1500,90)): ell(c,x,y,q,q*.35,'b8b4ad'); ell(c,x,y+q*.08,q*.85,q*.26,'c9c5bd')
def b8(c): grad(c,-M,H+M,[(0,'2b2a63'),(1,'4a4590')]); rect(c,-M,1180,W+2*M,H,'1d1c48'); glow(c,280,700,420,'ffe9b8',.4); glow(c,800,700,420,'ffe9b8',.4)
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8]
def f0(c,t,u):
    snow(c,430,1); x=(t*300)%1500-200; c.save(); c.rectangle(-M,440,W+2*M,820); c.clip(); poly(c,[(x,440),(x+120,440),(x+330,1260),(x+30,1260)]); fill(c,'ffffff',.16); c.restore()
    host(c,300,430,1.05,t,1); flakes(c,t,30,420)
    lab(c,540,195,'HIDDEN MOUNTAINS',122,CR); k=sm((t-at(0)-3.6)/.25); lab(c,540,560,'NEVER SEEN',150,YE,k)
def f1(c,t,u):
    q=t-at(1); snow(c,820,1); x=140+430*u; tractor(c,x,850,1.35,t); host(c,x+300,858,1.35,t); flakes(c,t,70,1250); lab(c,540,330,'1958',240,CR,sm((q-.4)/.25)); lab(c,540,1110,'NOTHING BUT ICE',118,'ffffff',sm((q-4.0)/.25))
def f2(c,t,u):
    q=t-at(2); snow(c,470,1); tractor(c,330,482,.75,0); host(c,640,474,.92,t,q>1.4); c.save(); c.rectangle(-M,480,W+2*M,790); c.clip()
    k=sm((q-1.2)/1.6)
    if k>0: c.push_group(); alps(c,1262,1,0); c.pop_group_to_source(); c.paint_with_alpha(.38*k)
    for i in range(5):
        f=(q*.75+i/5)%1; c.new_path(); c.arc(480,490,60+760*f,.15,math.pi-.15); c.set_line_width(14*(1-f)+3); c.set_source_rgba(*hx(YE,.95*(1-f))); c.stroke()
    c.restore(); rr(c,70,130,940,150,24); fill(c,CR); p=[]
    for i in range(120): x=90+i*7.55; tt=q-(119-i)*.022; a=(58 if 1.4<tt<2.7 else 5); p.append((x,205+a*math.sin(tt*46)*math.cos(tt*17)))
    line(c,p,7,CO); lab(c,540,660,'SOMETHING HUGE',134,YE,sm((q-1.6)/.2))
def f3(c,t,u):
    q=t-at(3); k=sm((q+.1)/.8); c.save(); c.rectangle(-M,336,W+2*M,926); c.clip(); c.translate(0,330*(1-k)); alps(c,1262,1,ht=1.12); c.restore(); snow(c,330,1); host(c,540,328,1.0,t,1,1); flakes(c,t,24,320)
    j=sm((q-2.2)/.3); lab(c,540,470,'34 MILLION YEARS',132,YE,j); lab(c,540,580,'UNDER ICE',104,CR,j)
def f4(c,t,u):
    q=t-at(4); f=cl((q-.5)/3.0); x=80+800*f; c.save(); c.rectangle(-M,566,(x if f<1 else W+M)+M,700); c.clip(); alps(c,1262,1); c.restore(); snow(c,560,1)
    p=[(xx,1262-12) for xx in ()]
    if 0<f<1: poly(c,[(x-14,330),(x+14,330),(x+70,1262),(x-70,1262)]); fill(c,'7dffb0',.35); line(c,[(x,560),(x,1262)],6,'7dffb0',.9)
    plane(c,x,300,1.25,t); lab(c,540,150,'RADAR',120,CR,sm((q-1.2)/.25)); lab(c,230,650,'PEAKS',104,YE,sm((q-3.5)/.2)); lab(c,560,760,'VALLEYS',96,YE,sm((q-4.5)/.2))
def f5(c,t,u):
    q=t-at(5); k=sm((q-.6)/2.0); 
    for x0,ic in((40,0),(560,1)):
        c.save(); rr(c,x0,330,480,900,40); c.clip()
        if ic: ice(c,330,1230); cracks(c,330,1230,8,10)
        else: grad(c,330,1230,[(0,'5cc4e8'),(1,'ffe9d2')])
        h=560 if ic else 560-430*k; w=230 if ic else 230+120*k; cx=x0+240
        if ic: peak(c,cx,1140,w,h,6,IN,PK)
        else:
            j=.0+k; c.push_group(); peak(c,cx,1140,w,h,6,IN,PK); c.pop_group_to_source(); c.paint_with_alpha(1-j)
            c.new_path(); c.move_to(cx-w-30,1140); c.curve_to(cx-w*.5,1140-h*.2,cx-w*.4,1140-h,cx,1140-h); c.curve_to(cx+w*.4,1140-h,cx+w*.5,1140-h*.2,cx+w+30,1140); c.close_path(); fill(c,'a86a72',j)
            for i in range(34): xx=x0+(i*137+t*200)%560-40; yy=340+(i*83+t*900)%800; line(c,[(xx,yy),(xx-12,yy+46)],5,'ffffff',.55)
        rect(c,x0,1138,480,120,'1d1c48' if ic else '7a4a5a'); c.restore()
        if ic: 
            for i in range(7): a=t*1.5+i; ell(c,cx+190*math.cos(i*2.4),640+300*math.sin(i*1.7)*.8,7+4*math.sin(a),7+4*math.sin(a),'ffffff',.8)
    lab(c,280,280,'WIND + RAIN',88,CR,sm((q-.4)/.2)); lab(c,800,280,'UNDER ICE',88,CR,sm((q-2.6)/.2)); lab(c,800,480,'FROZEN IN TIME',76,YE,sm((q-3.2)/.25))
def f6(c,t,u):
    q=t-at(6); Y=lambda x:1180-.62*(x+80)-26*math.sin(x*.011); p=[(x,Y(x)) for x in range(-M,W+M+1,20)]
    poly(c,p+[(W+M,H+M),(-M,H+M)]); fill(c,IN); poly(c,[(a,b+90) for a,b in p]+[(W+M,H+M),(-M,H+M)]); fill(c,'1d1c48')
    k=sm(q/1.6); X=-80+1240*k; w=[(x,y-24) for x,y in p if x<=X]
    if len(w)>1:
        line(c,w,86,'1668b8'); line(c,[(a,b-16) for a,b in w],46,'2f9be0')
        for i in range(26): x=-80+((i*97+t*420)%1240); 
        for i in range(26):
            x=-80+((i*97+t*420)%1240)
            if x<X-40: line(c,[(x,Y(x)-34+(i%4)*9),(x+52,Y(x+52)-34+(i%4)*9)],7,'e4fbff',.9)
    for i in range(4): x=130+i*270; y=330-i*95+16*math.sin(t*4+i); arrow(c,x,y-60,x,y+130-i*8,'ffffff',18,.95*sm((q-2.0-.1*i)/.2))
    a=sm((q-.9)/.3); arrow(c,520,1075,860,865,YE,24,a); lab(c,300,650,'ICE PUSHES',96,'ffffff',sm((q-2.2)/.2)); lab(c,640,1225,'WATER GOES UP',112,YE,a)
def moonrock(c,x,y,s): poly(c,[(x-60*s,y+34*s),(x-70*s,y-10*s),(x-24*s,y-52*s),(x+34*s,y-44*s),(x+70*s,y),(x+48*s,y+38*s)]); fill(c,'b8b4ad'); poly(c,[(x-70*s,y-10*s),(x-24*s,y-52*s),(x+4*s,y-12*s),(x-30*s,y+14*s)]); fill(c,'e6e3dc'); ell(c,x+28*s,y,11*s,8*s,'8f8b85')
def f7(c,t,u):
    q=t-at(7); y=1010-26*abs(math.sin(t*2.4)); s=2.1; host(c,560,y,s,t,0,1); ell(c,560,y-132*s,86*s,84*s,'bfeaf2',.28); c.new_path(); c.arc(560,y-132*s,86*s,0,7); c.set_line_width(9); c.set_source_rgba(*hx('ffffff',.9)); c.stroke()
    k=sm((q-.7)/.3); 
    if k>0: glow(c,755,y-320,190,'fff2b0',.7*k); moonrock(c,755,y-325,1.25*k)
    lab(c,620,250,'MOON ROCKS',130,CR,sm((q-1.2)/.2)); 
    if q>1.5: line(c,[(890,330),(925,370),(1000,275)],22,'7dffb0',sm((q-1.5)/.15))
def f8(c,t,u):
    q=t-at(8); 
    for x,n in((280,'MOON'),(800,'HIDDEN MOUNTAINS')):
        rect(c,x-150,820,300,360,'6d68b8'); rect(c,x-170,800,340,34,'8d88d6'); rr(c,x-140,470,280,332,20); fill(c,'dff6ff',.16); rr(c,x-140,470,280,332,20); c.set_line_width(6); c.set_source_rgba(*hx('ffffff',.75)); c.stroke()
    lab(c,280,960,'MOON',96,CR); lab(c,800,940,'HIDDEN',80,CR); lab(c,800,1035,'MOUNTAINS',62,CR)
    for x,y,s in((230,765,.9),(335,765,.9),(282,700,.9)): moonrock(c,x,y,s)
    host(c,540,1180,1.25,t,q>1.2); k=sm((q-1.3)/.2); lab(c,800,710,'0',250*max(.05,k)*(1+.04*math.sin(t*5)),YE,k); lab(c,540,280,'NOT ONE ROCK',140,CR,sm((q-1.6)/.25))
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8]
Z=[(1.05,1.0,540,700),(1,1.04,540,800),(1,1.04,540,600),(1,1.05,560,760),(1,1.03,540,700),(1,1.02,540,760),(1,1.03,540,760),(1,1.05,560,700),(1,1.04,540,720)]
FOG=[0]*9
MUTE=set(); FADE_IN={5,6,7,8}; FADE_OUT={4,5,6,7}
def extra_zoom(s,t): return 0
