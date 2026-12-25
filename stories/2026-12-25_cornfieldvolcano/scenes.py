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
LV='ff5a1f'; HOT='ffd23f'; ASH='4a3550'; ROCK='3a2438'; SOIL='7a4a2e'
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def farmer(c,x,y,s,t=0,scared=0,up=0):
    host(c,x,y,s,t,scared,up); c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,-150,84,17,'e8c26a'); c.new_path(); c.move_to(-46,-150); c.curve_to(-42,-215,42,-215,46,-150); c.close_path(); fill(c,'f3d488'); rect(c,-45,-163,90,11,'b5442e'); c.restore()
def corn(c,x,y,s,t=0,lean=0):
    c.save(); c.translate(x,y); c.rotate(lean+.05*math.sin(t*2+x)); c.scale(s,s); line(c,[(0,0),(0,-130)],9,'4f8f3a')
    for d,yy in((1,-30),(-1,-50),(1,-75),(-1,-92)): c.new_path(); c.move_to(0,yy); c.curve_to(d*30,yy-46,d*56,yy-30,d*66,yy+4); c.curve_to(d*44,yy-14,d*22,yy-10,0,yy+12); c.close_path(); fill(c,'68ad48' if d>0 else '5a9c40')
    ell(c,9,-84,11,27,YE,1,.25); line(c,[(0,-130),(-10,-152)],5,'e8c26a'); line(c,[(0,-130),(10,-152)],5,'e8c26a'); c.restore()
def cornrow(c,y,s,step,t=0,skip=None,seed=1,lean=0):
    r=np.random.RandomState(seed); x=-M
    while x<W+M:
        if not(skip and skip[0]<x<skip[1]): corn(c,x,y+r.uniform(-6,6),s*r.uniform(.9,1.1),t,lean*(1 if x>540 else -1))
        x+=step
def plume(c,x,y,t,s=1,n=26,top=700,col=('5c4560','75587a','8f6f88'),drift=120):
    for i in sorted(range(n),key=lambda i:-((i/n+t*.22)%1)):
        f=(i/n+t*.22)%1; ell(c,x+math.sin(i*2.4)*(22+150*f)*s+drift*f*f,y-top*f,(34+150*f)*s,(30+125*f)*s,col[i%3],min(1,(1-f)*2.2))
def bombs(c,x,y,t,s=1,n=16,v=1):
    for i in range(n):
        f=(i/n*3.7+t*.75)%1; a=math.sin(i*3.1); px=x+a*430*f*s; py=y-(760*f-820*f*f)*s*v*(.65+.35*math.cos(i*1.9)**2); q=(9+(i%4)*5)*s
        ell(c,px-a*14*s,py+14*s,q*.7,q*.7,HOT,.5); ell(c,px,py,q,q,LV if i%2 else HOT)
def cone(c,x,y,w,h,t=0,hot=1,seed=2,col=ROCK,glowing=1):
    r=np.random.RandomState(seed); cw=w*.2; n=8
    l=[(x-w+(w-cw)*(i/n)**.8+r.uniform(-1,1)*w*.012,y-h*(i/n)) for i in range(n+1)]; g=[(x+cw+(w-cw)*(1-(1-i/n)**.8)+r.uniform(-1,1)*w*.012,y-h*(1-i/n)) for i in range(n+1)]
    if glowing and hot: glow(c,x,y-h,w*1.1,'ff8a3a',.6*hot)
    poly(c,l+g); fill(c,col); poly(c,[(x-w,y)]+l[1:]+[(x-cw*.2,y-h),(x-w*.12,y-h*.6),(x-w*.3,y)]); fill(c,'5a3a50',.75)
    if hot:
        for k,(d,e) in enumerate(((-.5,.95),(.12,1.0),(.62,.8))):
            p=[(x+cw*d*.6+w*d*(j/9)*.95+9*math.sin(j*1.7+k),y-h+h*e*(j/9)) for j in range(10)]; line(c,p,w*.06,LV,hot); line(c,p,w*.024,HOT,hot*(.75+.25*math.sin(t*6+k)))
    ell(c,x,y-h,cw,cw*.24,HOT if hot else '20121f',1); ell(c,x,y-h+cw*.04,cw*.75,cw*.15,'fff2b0' if hot else '140a14',1)
def hills(c,y,col='c77a5a',ph=0): curve(c,y,34,.005,ph,col)
def field(c,y): grad(c,y,H+M,[(0,'8a5432'),(1,'3f2418')]); [curve(c,y+30+i*i*9+i*42,4,.01,i,'6b3d24',.5,bot=y+44+i*i*9+i*42) for i in range(9)]
def day(c,y,top='4fb4dc',bot='ffe6b8'): grad(c,-M,y+40,[(0,top),(1,bot)])
def dusk(c,y): grad(c,-M,y+40,[(0,'3b2350'),(.55,'b5485a'),(1,'ffb060')])
def houseM(c,x,y,s,roof='c4452d',wall='f4dfc0'):
    rect(c,x-60*s,y-80*s,120*s,82*s,wall); poly(c,[(x-76*s,y-78*s),(x,y-136*s),(x+76*s,y-78*s)]); fill(c,roof); rect(c,x-14*s,y-46*s,28*s,48*s,'6b4a30'); rect(c,x+26*s,y-58*s,22*s,22*s,'5cc4e8')
def ashfall(c,t,n,a=.7,y1=1260):
    r=np.random.RandomState(4)
    for i in range(n): ell(c,(r.uniform()*1240+t*70)%1240-80,(r.uniform()*y1+t*(130+i%5*30))%y1,5,4,'d9c6d0' if i%3 else '8f6f88',a)
def person(c,x,y,s,t,col,hat='e8c26a'):
    st=14*math.sin(t*9+x*.1); c.save(); c.translate(x,y-abs(math.sin(t*9+x*.1))*6); c.scale(s,s); line(c,[(-6,-40),(-6+st,0)],12,NV); line(c,[(6,-40),(6-st,0)],12,NV); rr(c,-22,-96,44,62,14); fill(c,col); ell(c,0,-114,20,20,'c98a62'); ell(c,0,-126,34,7,hat); ell(c,0,-132,18,12,hat); c.restore()
def b0(c): dusk(c,800); hills(c,800,'8a3f50'); field(c,870)
def b1(c): day(c,640); ell(c,860,330,70,70,YE); glow(c,860,330,300,'fff2b0',.6); hills(c,620,'9cba6a'); hills(c,680,'7ba354',2); field(c,740)
def b2(c): day(c,560,'8a9fb5','ffd9a8'); hills(c,560,'8aa060'); field(c,640)
def b3(c): day(c,900,'6a5f8a','ffc890'); hills(c,900,'9c7a58'); field(c,1000)
def b4(c): dusk(c,1000); hills(c,1000,'7a3a4c'); field(c,1080)
def b5(c): grad(c,-M,1000,[(0,'241630'),(.6,'7a3048'),(1,'e8703a')]); hills(c,940,'4a2438'); rect(c,-M,1050,W+2*M,H,'2c1a28')
def b6(c): grad(c,-M,1000,[(0,'5a3a60'),(1,'ffb878')]); hills(c,860,'8a4a50'); field(c,1000)
def b7(c): day(c,900,'5cc4e8','ffeccc'); hills(c,900,'9cba6a'); hills(c,980,'7ba354',2); field(c,1090)
def b8(c): day(c,790,'5cc4e8','ffeccc'); hills(c,720,'7ba354'); cone(c,850,760,300,300,0,0,3,'6a5a70',0)
def b9(c): day(c,1100,'4fb4dc','ffe6b8'); hills(c,1080,'9cba6a'); field(c,1180)
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
def jolt(c,t,a): c.translate(a*math.sin(t*47),a*math.cos(t*39))
def f0(c,t,u):
    jolt(c,t,5); plume(c,560,420,t+2,1.15,top=620); bombs(c,560,430,t+1,1.15,20)
    cone(c,560,1010,430,590,t); cornrow(c,1000,1.05,72,t,(200,920),2)
    for i in range(9): f=(i/9+t*.5)%1; a=-1 if i%2 else 1; corn(c,560+a*(260+330*f),900-420*f+560*f*f,.8,t,a*f*4)
    ell(c,560,1030,470,44,'5a3420'); cornrow(c,1130,1.35,96,t,(330,1000),3,.1); farmer(c,185,1200,1.75,t,1,1); lab(c,540,200,'UNDER A CORNFIELD',122,CR)
def f1(c,t,u):
    q=t-at(1); b=sm((q-3.6)/.2)
    if b: jolt(c,t,7*b)
    cornrow(c,800,.9,66,t,None,2); cornrow(c,930,1.15,84,t,(330,760),3); farmer(c,540,1060,2.0,t,b>.5,0); 
    if b<.5: a=.5*math.sin(t*4); line(c,[(660,1080),(770+40*a,760)],16,'8a5a34'); poly(c,[(735+40*a,770),(845+40*a,760),(840+40*a,800)]); fill(c,'8a94a0')
    cornrow(c,1220,1.5,110,t,(250,860),4)
    for i in range(3):
        f=(q*1.3+i/3)%1; c.new_path(); c.arc(540,1235,90+520*f,math.pi*1.12,math.pi*1.88); c.set_line_width(16*(1-f)+2); c.set_source_rgba(*hx(HOT,.9*b*(1-f))); c.stroke()
    lab(c,540,290,'1943',230,CR,sm((q-.7)/.25)*(1-b)); lab(c,540,300,'RUMBLE',190*(1+.04*math.sin(t*30)),CO,b)
def crackp(k,n=15): 
    r=np.random.RandomState(7); x0,x1=540-620*k,540+620*k; return [(x0+(x1-x0)*i/n,880+r.uniform(-34,34)) for i in range(n+1)]
def f2(c,t,u):
    q=t-at(2); jolt(c,t,5); k=sm((q+.1)/1.0); cornrow(c,760,.95,70,t,None,2,.15)
    p=crackp(k); wd=46*k; up=[(a,b-wd*(1-abs(i/7.5-1))-4) for i,(a,b) in enumerate(p)]; dn=[(a,b+wd*(1-abs(i/7.5-1))+4) for i,(a,b) in enumerate(p)]
    poly(c,up+dn[::-1]); fill(c,'1a0c10'); glow(c,540,890,460*k+1,'ff7a30',.55*k); s=sm((q-1.5)/.6)
    for i in range(34):
        f=(i/34+t*.45)%1; ell(c,140+((i*173)%800)+50*math.sin(t*2+i),880-560*f,(18+80*f),(16+70*f),('a99aa8','c2b4bf','8f8090')[i%3],s*.85*min(1,(1-f)*2))
    farmer(c,250,1170,1.55,t,1,1); cornrow(c,1240,1.3,100,t,(60,560),4,.15); lab(c,540,250,'THE GROUND OPENS',118,CR,sm((q-.7)/.2)); lab(c,740,1130,'HISSSS',130+8*math.sin(t*20),YE,sm((q-2.0)/.2))
def f3(c,t,u):
    q=t-at(3); k=sm((q-.2)/2.6); h=60+500*k; plume(c,430,1060-h,t,.75,top=560); bombs(c,430,1060-h,t,.7); cone(c,430,1070,140+270*k,h,t); 
    bx=890; b=sm((q-2.6)/.4); 
    if b>0:
        y0=1070; hh=560*b; rect(c,bx-90,y0-hh,180,hh,'8fd0e0'); rect(c,bx-90,y0-hh,180,12,'ffffff')
        for i in range(10):
            yy=y0-(i+1)*56+14
            if yy>y0-hh: [rect(c,bx-70+j*50,yy,34,28,'2a5f86') for j in range(3)]
        lab(c,bx,y0-hh-40,'10 STORIES',70,YE,b)
    cornrow(c,1130,1.0,80,t,(60,800),3); farmer(c,130,1220,1.2,t,1,1); lab(c,540,210,'NEXT DAY',160,CR,sm((q-.2)/.2))
def f4(c,t,u):
    q=t-at(4); k=sm((q-.2)/1.7); h=300+440*k; plume(c,560,1120-h,t,1,top=600); bombs(c,560,1120-h,t,1); cone(c,560,1130,300+170*k,h,t); cornrow(c,1190,.6,50,t,(130,1000),3); host(c,130,1225,.8,t,1,1)
    line(c,[(80,1120),(80,1120-h)],10,YE); [line(c,[(54,yy),(106,yy)],10,YE) for yy in(1120,1120-h)]; lab(c,250,1050-h*.6,'%d FT'%int(328*sm((q-.2)/2.2)),120,YE); lab(c,540,200,'1 WEEK',170,CR,sm((q-.1)/.2))
def f5(c,t,u):
    q=t-at(5); plume(c,540,470,t,1.3,top=560); bombs(c,540,470,t,1); cone(c,540,960,470,490,t); k=sm((q-1.3)/2.2)
    for i,(x,s) in enumerate(((90,1.25),(300,1.0),(480,1.2),(700,1.05),(900,1.3),(1040,1.0))): houseM(c,x,1160+(i%2)*40,s,('c4452d','a8563a','d06a3a')[i%3])
    c.new_path(); c.move_to(-M,1300)
    for x in range(-M,W+M+1,14): c.line_to(x,1215-150*k+16*math.sin(x*.021+t*1.3)+9*math.sin(x*.05-t))
    c.line_to(W+M,1300); c.close_path(); c.set_source(lg(c,0,1040,0,1290,[(0,'ffb02e',k),(.25,LV,k),(1,'7a1f1c',k)])); c.fill()
    if k>.02: rect(c,-M,1285,W+2*M,H,'4a1a20',k)
    ashfall(c,t,90); n=min(9,max(1,int(1+q/.17))); lab(c,540,215,'%d YEAR%s'%(n,'S' if n>1 else ''),180,CR); lab(c,540,360,'2 TOWNS GONE',110,YE,sm((q-2.4)/.2))
def f6(c,t,u):
    q=t-at(6); cone(c,130,900,260,330,t); plume(c,130,570,t,.7,top=420); ed=230+70*u
    c.new_path(); c.move_to(-M,1240); c.line_to(-M,960)
    for i in range(12): c.line_to(-M+(ed+M)*i/11,960+60*(i/11)**2+10*math.sin(i*1.9+t*2))
    c.curve_to(ed+60,1060,ed+70,1160,ed+30,1240); c.close_path(); c.set_source(lg(c,0,950,0,1240,[(0,'ffb02e',1),(.3,LV,1),(1,'8a2420',1)])); c.fill()
    for i in range(12): ell(c,-20+i*(ed+20)/12,1010+(i*61)%200,34,17,'3a1a24',.8)
    for i,(dx,co) in enumerate(((0,'3a7ca5'),(110,'c4452d'),(220,'4f8f3a'),(330,'8a5aa8'))): person(c,470+dx+90*u,1210+(i%2)*14,1.35-.12*(i==2),t,co)
    x=905+90*u; line(c,[(x-60,1150),(x-130,1180)],10,'6b4a30'); rr(c,x-60,1110,150,60,10); fill(c,'8a5a34'); [rr(c,x-50+i*46,1070,42,42,8) or fill(c,('e8c26a','5cc4e8','c4452d')[i]) for i in range(3)]; ell(c,x+10,1192,34,34,'4a3020'); ell(c,x+10,1192,12,12,'e8c26a')
    ashfall(c,t,40,.5); lab(c,540,230,'SLOW LAVA',160,CR,sm((q-.6)/.2)); lab(c,640,900,'TIME TO LEAVE',104,YE,sm((q-2.0)/.2))
def f7(c,t,u):
    q=t-at(7); e=1-sm((q-1.6)/.35)
    if e>0: c.push_group(); plume(c,540,420,t,1.05,top=480); bombs(c,540,430,t,.9); c.pop_group_to_source(); c.paint_with_alpha(e)
    cone(c,540,1130,480,700,t,e); 
    if q>2.1: f=(q-2.1)/1.3; ell(c,540+30*f,400-120*f,26+30*f,22+24*f,'c2b4bf',max(0,1-f))
    host(c,170,1220,1.25,t,q<1.6,0); lab(c,540,210,'1952',200,CR,sm((q-.5)/.2)); lab(c,540,820,'SILENCE',150,YE,sm((q-2.0)/.25))
def f8(c,t,u):
    q=t-at(8); r=np.random.RandomState(5)
    # church towers above the lava
    rect(c,300,470,190,640,'d9b48a'); rect(c,300,470,60,640,'c29a70'); poly(c,[(285,472),(395,330),(505,472)]); fill(c,'b5744e'); rect(c,389,262,12,74,NV); rect(c,368,284,54,12,NV)
    for y in(540,730): rr(c,350,y,90,130,45); fill(c,'4a2c24'); 
    ell(c,395,600+0*t,26,28,'e0a91e'); rect(c,285,690,220,20,'b5744e'); rect(c,490,800,330,330,'cfa87c'); poly(c,[(490,802),(560,770),(620,810),(700,760),(760,815),(820,790),(820,850),(490,850)]); fill(c,'cfa87c'); rr(c,590,880,120,300,60); fill(c,'4a2c24')
    c.new_path(); c.move_to(-M,H+M); x=-M
    while x<=W+M: c.line_to(x,1010+r.uniform(-46,40)); x+=38
    c.line_to(W+M,H+M); c.close_path(); fill(c,'2a1c2c')
    for i in range(70): x,y=r.uniform(-M,W+M),r.uniform(1060,1800); s=r.uniform(20,60); poly(c,[(x-s,y+s*.4),(x-s*.4,y-s*.4),(x+s*.5,y-s*.3),(x+s,y+s*.4)]); fill(c,('3d2a40','4a3550','35243a')[i%3])
    host(c,890,1040,1.35,t,0,1); lab(c,540,200,'STILL STANDING',138,CR,sm((q-1.4)/.2))
def f9(c,t,u):
    q=t-at(9); k=sm((q-1.0)/1.3); h=60+740*k
    if k>0: cone(c,560,1190,120+400*k,h,t,0,2,'5a4560')
    cornrow(c,1190,.62,54,t,(60,1010) if k>.05 else None,3); farmer(c,130,1235,1.0,t,k>.2,k>.2); 
    lab(c,540,200,'CORNFIELD' if k<.3 else 'MOUNTAIN',160,CR); lab(c,560,860,'%s FT'%format(int(1390*sm((q-1.0)/2.2)),','),170,YE,sm((q-1.4)/.2))
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1.06,1.0,540,800),(1,1.05,540,850),(1,1.05,540,850),(1,1.02,540,800),(1,1.02,540,800),(1,1.04,540,800),(1,1.03,540,900),(1,1.03,540,700),(1,1.06,480,700),(1,1.03,540,800)]
FOG=[0]*10
MUTE=set(); FADE_IN={3,6,7,8,9}; FADE_OUT={2,5,6,7,8}
def extra_zoom(s,t): return 0
