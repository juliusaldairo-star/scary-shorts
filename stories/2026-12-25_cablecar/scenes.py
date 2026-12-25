from lib import *
DK='05060f'; RED='ff3b30'; ICE='bfe4ff'; VIO='2a2350'
STOP=L[3]['end']-.35; OFF=L[4]['end']+.02
KN=[at(6)-.75,at(7)-1.15,at(8)-.75,at(9)-.85]
def shake(t):
    s=0
    for k,a in zip(KN,(6,5,11,13)):
        for j in(0,.24,.48):
            d=t-k-j
            if 0<=d<.25: s+=a*math.exp(-d*16)*math.cos(d*70)
    return s
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def nsky(c,hor,moon=None,seed=1):
    c.set_source(lg(c,0,-M,0,hor,[(0,'0a0820',1),(.55,'221d4c',1),(1,'57508f',1)])); c.rectangle(-M,-M,W+2*M,hor+2*M); c.fill()
    r=np.random.RandomState(seed)
    for _ in range(150):
        c.arc(r.uniform(-M,W+M),r.uniform(-M,hor*.7),r.uniform(.8,2.4),0,7); fill(c,'e8e6ff',r.uniform(.2,.8))
    if moon: x,y,q=moon; glow(c,x,y,q*5,'c9c6ff',.35); c.arc(x,y,q,0,7); fill(c,'ecebff')
def peak(c,x,y,w,h,seed,rock='1d1a3d',snow='a9a8dc'):
    r=np.random.RandomState(seed); n=9
    l=[(x-w*(1-i/n)+r.uniform(-1,1)*w*.03*(0<i<n),y-h*(i/n)**1.15) for i in range(n+1)]; g=[(x+w*(i/n)+r.uniform(-1,1)*w*.03*(0<i<n),y-h*(1-i/n)**1.15) for i in range(1,n+1)]
    poly(c,l+g); fill(c,rock); top=(x,y-h)
    m=[(x-w*.02,y-h*.80),(x+w*.07,y-h*.62),(x+w*.10,y-h*.45),(x+w*.2,y-h*.52),(x+w*.27,y-h*.3)]
    poly(c,l[4:]+[q for q in g if q[1]<y-h*.28]+m[::-1]+[(x-w*.1,y-h*.55),(x-w*.17,y-h*.36),(x-w*.28,y-h*.5)]); fill(c,snow)
    poly(c,[top]+[q for q in g if q[1]<y-h*.28]+m[::-1]); fill(c,'5d5a9c',.6)
def mountains(c,hor,k=1):
    peak(c,180,hor,480*k,430*k,3,'2c2858','8482bd'); peak(c,860,hor,560*k,560*k,5,'252150','9c9bd2'); peak(c,470,hor+30,430*k,300*k,8,'1d1a42','7c7ab8')
def hill(c,y):
    c.move_to(-M,y+30); c.curve_to(300,y-50,700,y+70,W+M,y-10); c.line_to(W+M,H+M); c.line_to(-M,H+M); c.close_path(); c.set_source(lg(c,0,y,0,H,[(0,'5a579a',1),(.6,'2a2757',1),(1,'121028',1)])); c.fill()
def flakes(c,t,n,seed=0,sp=1,x0=-M,x1=W+M,y0=-M,y1=H+M,a=.75,sz=1):
    r=np.random.RandomState(seed)
    for i in range(n):
        x,y,z=r.uniform(),r.uniform(),r.uniform(.4,1); xx=x0+((x*(x1-x0)+t*60*z*sp+20*math.sin(t+i))%(x1-x0)); yy=y0+((y*(y1-y0)+t*230*z*sp)%(y1-y0))
        c.arc(xx,yy,(1.5+3.5*z)*sz,0,7); fill(c,'eeeeff',a*z)
def text(c,x,y,s,size,col='f4f6ff',a=1,w=None,mid=False,font='Anton'):
    c.select_font_face(font); c.set_font_size(size); e=c.text_extents(s)
    if w and e[2]>w: c.set_font_size(size*w/e[2]); e=c.text_extents(s)
    c.move_to(x-(e[2]/2+e[0] if mid else 0),y); c.set_source_rgba(*hx(col,a)); c.show_text(s)
# --- phone close-up
def phonebg(c,dark):
    c.set_source(lg(c,0,0,0,H,[(0,'0b0a1e',1),(.6,'17143a' if not dark else '0d0b20',1),(1,'05050f',1)])); c.rectangle(-M,-M,W+2*M,H+2*M); c.fill()
    r=np.random.RandomState(4)
    for _ in range(34): glow(c,r.uniform(-M,W+M),r.uniform(-M,900),r.uniform(20,70),'9a96e0',.10 if dark else .2)
    if dark: glow(c,930,140,520,RED,.35)
    glow(c,540,720,900,ICE,.28)
def phone(c,t,t0,head,body):
    bz=(t-t0); jx=5*math.sin(bz*150) if 0<=bz<.4 else 0
    c.save(); c.translate(540+jx+4*math.sin(t*1.1),730+5*math.sin(t*1.5)); c.rotate(-.035+.006*math.sin(t*.9))
    # palm and fingers behind the phone
    c.move_to(150,1300); c.curve_to(120,900,230,520,330,430); c.curve_to(420,520,470,900,560,1300); c.close_path(); fill(c,'1b1530')
    rr(c,-335,-560,670,1130,64); fill(c,'03030a'); rr(c,-335,-560,670,1130,64); c.set_line_width(5); c.set_source_rgba(*hx('6f7fb5',.8)); c.stroke()
    rr(c,-308,-532,616,1074,44); c.set_source(lg(c,0,-532,0,542,[(0,'15233f',1),(1,'0a1122',1)])); c.fill()
    text(c,-268,-468,'23:47',40,'b8c8ea'); rr(c,190,-500,72,34,8); c.set_line_width(4); c.set_source_rgba(*hx('b8c8ea')); c.stroke(); rect(c,196,-494,22,22,'ff5a4d')
    c.arc(0,-385,46,0,7); fill(c,'3a4a72'); c.arc(0,-398,17,0,7); fill(c,'9fb2dc'); c.arc(0,-344,30,math.pi,2*math.pi); fill(c,'9fb2dc')
    text(c,0,-290,'UNKNOWN NUMBER',42,'9fb2dc',mid=True)
    k=sm((t-t0)/.18)
    if k>0:
        hgt=170+len(body)*108; c.save(); c.translate(0,-245+30*(1-k)); 
        rr(c,-280,0,560,hgt,40); fill(c,'e9f1ff',k); text(c,0,112,head,96,'c0182a',k,mid=True)
        for i,b in enumerate(body): text(c,0,222+i*108,b,84,'10162a',k,w=510,mid=True)
        c.restore()
    c.restore()
    # thumb and finger tips over the edges
    for i in range(4): y=690+i*118+5*math.sin(t*1.5); line(c,[(905,y+20),(860,y)],74,'2a2140'); line(c,[(905,y+4),(866,y-14)],20,'5a5486',.45)
    line(c,[(-60,1290),(150,1130),(222,1010)],116,'2a2140'); line(c,[(120,1105),(196,985)],22,'5a5486',.4)
def b0(c): phonebg(c,0)
def b3(c): phonebg(c,1)
def f0(c,t,u): flakes(c,t,26,2,.7,a=.25,sz=2.2); phone(c,t,.03,'RULE ONE',['IF THE CABLE','CAR STOPS,','TURN OFF','YOUR LIGHT'])
def f3(c,t,u): phone(c,t,at(5)-.55,'RULE TWO',['IF SOMETHING','KNOCKS,','DO NOT','ANSWER'])
# --- car from outside
def person(c,x,y,s,col=DK): # seated bust from the front
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-88,0); c.curve_to(-96,-110,-80,-165,-26,-182); c.line_to(26,-182); c.curve_to(80,-165,96,-110,88,0); c.close_path(); fill(c,col)
    rect(c,-19,-212,38,45,col); c.save(); c.translate(0,-250); c.scale(.8,1); c.arc(0,0,54,0,7); c.restore(); fill(c,col)
    c.move_to(-50,-262); c.curve_to(-46,-335,46,-335,50,-262); c.close_path(); fill(c,col); c.arc(0,-322,15,0,7); fill(c,col); c.restore() # knitted hat
def tall(c,x,y,s,col=DK): # the other passenger: too tall, thin, head tilted
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-78,0); c.curve_to(-88,-200,-70,-300,-20,-322); c.line_to(20,-322); c.curve_to(70,-300,88,-200,78,0); c.close_path(); fill(c,col)
    line(c,[(0,-310),(8,-380)],24,col); c.save(); c.translate(14,-442); c.rotate(.22); c.scale(.6,1); c.arc(0,0,72,0,7); c.restore(); fill(c,col); c.restore()
def car(c,x,y,s,light,rot=0,t=0,inside=True,red=0,hint=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    line(c,[(0,0),(0,150)],13,'0c0b1c'); rr(c,-52,-16,104,32,12); fill(c,'0c0b1c')
    poly(c,[(-70,195),(-20,140),(20,140),(70,195)]); fill(c,'0c0b1c')
    rr(c,-190,190,380,370,46); fill(c,'141232'); rr(c,-190,190,380,370,46); c.set_line_width(5); c.set_source_rgba(*hx('6a67a8',.7)); c.stroke()
    rr(c,-176,186,352,20,10); fill(c,'dcdcff',.9) # snow on the roof
    rr(c,-166,238,332,175,22); c.set_source_rgba(*hx('080818')); c.fill()
    if red: rr(c,-166,238,332,175,22); fill(c,'ff3b30',.16*red)
    if light>0:
        glow(c,0,325,420,'8fd8ff',.35*light); rr(c,-166,238,332,175,22); c.set_source(lg(c,0,238,0,413,[(0,'d8f4ff',light),(1,'7fbfe6',light)])); c.fill()
    c.save(); rr(c,-166,238,332,175,22); c.clip()
    if inside: person(c,-62,425,.42)
    if hint: tall(c,82,430,.36,'9dcfe8')
    c.restore(); rect(c,-4,238,8,175,'141232'); rect(c,-190,440,380,14,'c22a35'); c.restore()
CABA,CABB=(-100,330),(1180,830)
def cy(x): return CABA[1]+(x-CABA[0])*(CABB[1]-CABA[1])/(CABB[0]-CABA[0])
def b1(c):
    nsky(c,1150,(820,230,58)); mountains(c,1170,1.25); 
    c.move_to(-M,1130); c.curve_to(300,1080,700,1260,W+M,1180); c.line_to(W+M,H+M); c.line_to(-M,H+M); c.close_path(); c.set_source(lg(c,0,1100,0,H,[(0,'7f7dc0',1),(.5,'45427f',1),(1,'1a1838',1)])); c.fill()
    trees(c,1250,70,170,'15132f',2,50); trees(c,1480,150,300,'0e0c24',5,70); trees(c,1800,260,460,'08071a',7,90)
    line(c,[CABA,CABB],5,'0b0a1a'); 
    line(c,[(1010,cy(1010)-20),(1010,1330)],24,'0d0c20'); line(c,[(950,cy(1010)-12),(1070,cy(1010)+20)],16,'0d0c20')
    # tiny lit station at the bottom
def f1(c,t,u):
    x=170+430*u; car(c,x,cy(x)+2,.86,1,.02*math.sin(t*1.6),t); flakes(c,t,90,1)
def b2(c):
    nsky(c,1500,(200,300,50),3); peak(c,180,1500,520,620,3,'2c2858','8482bd'); peak(c,930,1500,560,820,5,'252150','8f8dc6')
    hill(c,1240); trees(c,1400,120,230,'1b1940',11,50); trees(c,1560,120,260,'15132f',12,50); trees(c,1720,200,380,'0c0a20',15,70); trees(c,1960,300,480,'06051a',17,90)
def f2(c,t,u):
    g=min(t,STOP); x=540-(STOP-g)*95; d=t-STOP; rot=.02*math.sin(t*1.6) if d<0 else .16*math.exp(-d*.75)*math.sin(d*4.2+.1)
    line(c,[(-100,250+0),(1180,410)],8,'0b0a1a'); car(c,x,250+(x+100)*.125,1.72,0 if t>OFF else 1,rot,t,red=1 if t>OFF else 0,hint=1 if t<=OFF else 0); flakes(c,t,110,4,1.1,sz=1.3)
# --- inside
WIN=[(-40,470,330,560),(330,470,420,560),(790,470,330,560)]
def cabin(c,red=1):
    c.set_source(lg(c,0,0,0,H,[(0,'100e26',1),(.5,'1a1738',1),(1,'070612',1)])); c.rectangle(-M,-M,W+2*M,H+2*M); c.fill()
    c.save(); [rr(c,x,y,w,h,34) for x,y,w,h in WIN]; c.clip(); nsky(c,1000,seed=7); mountains(c,1050,.9); trees(c,1080,60,140,'12102b',4,40); c.restore()
    for x,y,w,h in WIN: rr(c,x,y,w,h,34); c.set_line_width(14); c.set_source_rgba(*hx('0b0a1c')); c.stroke()
    poly(c,[(-M,-M),(W+M,-M),(W+M,250),(900,400),(180,400),(-M,250)]); c.set_source(lg(c,0,0,0,400,[(0,'262247',1),(1,'15122e',1)])); c.fill()
    poly(c,[(350,110),(730,110),(690,310),(390,310)]); fill(c,'0d0b1f'); poly(c,[(350,110),(730,110),(690,310),(390,310)]); c.set_line_width(7); c.set_source_rgba(*hx('5a5594')); c.stroke()
    line(c,[(500,278),(580,278)],12,'8a86c4')
    rect(c,-M,1150,W+2*M,60,'2b2752'); rect(c,-M,1210,W+2*M,H,'0b0a1b')
    glow(c,960,330,600,RED,.42*red); c.arc(960,330,17,0,7); fill(c,'ffb0a8')
def winsnow(c,t):
    c.save(); [rr(c,x,y,w,h,34) for x,y,w,h in WIN]; c.clip(); flakes(c,t,60,6,.9,y0=450,y1=1050); c.restore()
def b4(c): cabin(c)
def dust(c,t,ks):
    r=np.random.RandomState(3)
    for k in ks:
        for i in range(40):
            d=t-k-(i%3)*.24; x=r.uniform(370,710); v=r.uniform(120,330); q=r.uniform(2,6)
            if 0<d<1.6: c.arc(x+10*math.sin(d*3+i),310+v*d+160*d*d,q,0,7); fill(c,'e6e4ff',.75*(1-d/1.6))
def f4(c,t,u):
    c.translate(0,shake(t)); winsnow(c,t); person(c,540,1330,1.7,'03030a')
    line(c,[(400,1040),(392,1290)],5,RED,.0); dust(c,t,KN[:2]) 
    for x,y in((519,908),(561,908)): c.save(); c.translate(x,y); c.scale(1,1 if (t%2.9)>.12 else .1); c.arc(0,0,12,0,7); c.restore(); fill(c,'dfe9ff'); c.arc(x,y-5,5,0,7); fill(c,'05060f')
def b5(c):
    c.set_source(lg(c,0,0,0,H,[(0,'1a0d20',1),(.5,'120e28',1),(1,'05050f',1)])); c.rectangle(-M,-M,W+2*M,H+2*M); c.fill(); glow(c,980,120,1000,RED,.4)
def f5(c,t,u):
    c.translate(0,shake(t)*1.4+3*math.sin(t*9))
    c.save(); c.translate(540,860); c.scale(1,1.22); c.arc(0,0,400,0,7); c.restore(); fill(c,'241a38')
    c.save(); c.translate(540,860); c.scale(1,1.22); c.arc(0,0,400,0,7); c.clip(); glow(c,900,560,520,RED,.45); c.restore()
    poly(c,[(110,700),(150,330),(330,120),(540,70),(750,120),(930,330),(970,700)]); fill(c,'2d2a66'); r=np.random.RandomState(2)
    for i in range(9): x=190+i*88; line(c,[(x,600),(540+(x-540)*.75,250)],9,'4d49a0',.7)
    rr(c,95,560,890,150,50); fill(c,'8d8ad6')
    for i in range(16): line(c,[(125+i*55,580),(125+i*55,690)],7,'6c68b8',.8)
    op=1+.18*sm((t-KN[2])/.2) if t>KN[2] else .85
    if (t%3.1)<.1 and t<KN[2]: op=.1
    for s in(-1,1):
        x=540+s*165; c.save(); c.translate(x,860); c.scale(1,.72*op); c.arc(0,0,92,0,7); c.restore(); fill(c,'f3f4ff')
        lx=14*math.sin(t*13)*.35; c.arc(x+lx,836,38,0,7); fill(c,'35539a'); c.arc(x+lx,834,19,0,7); fill(c,'04040c'); c.arc(x+lx+11,822,7,0,7); fill(c,'ffffff')
        line(c,[(x-90,770-(0 if s<0 else -0)),(x,745),(x+88,768)],17,'171029')
    line(c,[(532,900),(515,1000),(560,1010)],10,'150f26',.9)
    # mitten pressed over the mouth
    line(c,[(990,2020),(650,1230)],230,'3d397f'); line(c,[(700,1320),(640,1190)],250,'6f6bc4')
    line(c,[(400,1100),(640,1120)],170,'8d8ad6'); line(c,[(470,1010),(600,1050)],70,'8d8ad6'); line(c,[(385,1130),(560,1150)],10,'5c58b4',.8); line(c,[(490,1040),(610,1080)],8,'5c58b4',.8)
# --- speaker
def b6(c):
    c.set_source(lg(c,0,0,W,H,[(0,'2a2750',1),(.5,'1c1938',1),(1,'0a0918',1)])); c.rectangle(-M,-M,W+2*M,H+2*M); c.fill(); glow(c,960,120,900,RED,.35)
    rr(c,180,300,720,900,46); fill(c,'0c0b1d'); rr(c,170,285,720,900,46); fill(c,'34315f'); rr(c,170,285,720,900,46); c.set_line_width(6); c.set_source_rgba(*hx('7672b8',.8)); c.stroke()
    for x,y in((215,330),(845,330),(215,1140),(845,1140)): c.arc(x,y,17,0,7); fill(c,'8c88cc'); line(c,[(x-10,y-7),(x+10,y+7)],5,'1c1938')
    c.arc(530,680,285,0,7); fill(c,'14122b')
    for i in range(-8,9):
        for j in range(-8,9):
            x,y=530+i*32+(16 if j%2 else 0),680+j*30
            if math.hypot(x-530,y-680)<262: c.arc(x,y,9.5,0,7); fill(c,'05050f')
    text(c,530,1080,'CONTROL ROOM',62,'c9c6f5',mid=True)
def talk(t): return any(l['start']<=t<=l['end'] for i,l in enumerate(L) if i in(10,12,13,14))
def f6(c,t,u):
    on=talk(t) or at(9)+.9<t<at(9)+1.9; c.arc(530,1130,13,0,7); fill(c,'5dffa0' if on else '27483a')
    if on:
        glow(c,530,1130,90,'5dffa0',.6)
        for k in range(3):
            q=(t*1.5+k/3)%1; c.arc(530,680,290+230*q,0,7); c.set_line_width(9*(1-q)+1); c.set_source_rgba(*hx('5dffa0',.5*(1-q))); c.stroke()
# --- what the rescuer saw, from outside through the window
def b7(c):
    nsky(c,1500,seed=12); peak(c,930,1500,560,820,5,'252150','8f8dc6'); peak(c,60,1500,460,560,3,'2c2858','8482bd'); hill(c,1330); trees(c,1640,160,300,'15132f',12,50); trees(c,1960,300,560,'06051a',17,90)
    rr(c,60,330,960,1010,90); fill(c,'141232'); rr(c,60,330,960,1010,90); c.set_line_width(9); c.set_source_rgba(*hx('6a67a8',.8)); c.stroke()
    rr(c,90,312,900,46,22); fill(c,'e4e4ff'); rr(c,130,440,820,720,50); fill(c,'07071a'); rect(c,60,1215,960,30,'c22a35')
def f7(c,t,u):
    a=sm((t-starts[7]-.1)/.4); b=sm((t-at(14)+.05)/1.0); bx=330+355*b+6*math.sin(t*3); c.save(); rr(c,130,440,820,720,50); c.clip()
    glow(c,bx,800,520,'fff3c8',.95*a); c.arc(bx,800,300,0,7); fill(c,'ffeec0',.30*a)
    person(c,330,1180,1.25,'0a0a1c'); tall(c,700,1200,1.22,'0a0a1c')
    if b>.5:
        for e in(-19,21): c.arc(717+e+5,1200-1.22*446+e*.22,7,0,7); fill(c,'ffffff',(b-.5)*2)
    c.restore(); flakes(c,t,60,9,sz=1.3)
    # rescuer hanging upside down from the roof, seen from behind, headlamp beam
    c.save(); c.translate(160+55*b,300); c.scale(1,1); sw=6*math.sin(t*2)
    line(c,[(0,-420),(sw,-130)],10,'0b0a1a'); rr(c,-95+sw,-190,190,250,60); fill(c,'b23a1e'); rect(c,-95+sw,-80,190,22,'ffe08a'); c.arc(sw,100,66,0,7); fill(c,'e9e6ff'); c.arc(sw,100,66,0,7); c.set_line_width(6); c.set_source_rgba(*hx('3a366e')); c.stroke()
    line(c,[(70+sw,20),(140+sw,140),(125+sw,230)],40,'b23a1e'); c.arc(125+sw,245,30,0,7); fill(c,'1a1836'); glow(c,30+sw,130,130,'fff3c8',.9); c.arc(30+sw,130,16,0,7); fill(c,'ffffff'); c.restore()
# --- last scene
def b8(c): cabin(c,.75)
def f8(c,t,u):
    winsnow(c,t); q=sm((t-at(16)-.2)/1.9); e=L[16]['end']; o=sm((t-e-.12)/.18)
    X,Y=690,1230-70*q
    if q>0:
        c.push_group(); tall(c,X,Y,1.95,'02020a'); rr(c,X-153,Y-90,306,1000,40); fill(c,'02020a'); 
        glow(c,X-20,Y-520,360,ICE,.55*q)
        # its own phone, lighting it from below
        c.save(); c.translate(X-20,Y-520); c.rotate(.12); rr(c,-55,-92,110,184,16); fill(c,'0a0f1e'); rr(c,-46,-82,92,164,12); fill(c,'dff2ff'); c.restore()
        for i in range(4): line(c,[(X+46-i*3,Y-560+i*34),(X-10,Y-552+i*34)],12,'02020a')
        line(c,[(X+150,Y-240),(X+110,Y-430),(X+44,Y-505)],34,'02020a')
        c.pop_group_to_source(); c.paint_with_alpha(q)
    if o>0:
        for dx,dy in((-22,-868),(44,-854)): glow(c,X+27+dx,Y+dy,70,'ffffff',.7*o); c.save(); c.translate(X+27+dx,Y+dy); c.scale(1,o); c.arc(0,0,13,0,7); c.restore(); fill(c,'ffffff')
    rect(c,178,1330,304,900,'1a1730'); person(c,330,1370,1.75,'1a1730'); g=sm((t-at(15)+.45)/.15)
    glow(c,330,1190,420,ICE,.55*g)
    c.save(); c.translate(330,930); c.scale(.8,1); c.arc(0,10,80,0,7); c.restore(); fill(c,'4a4a72',.9)
    for x in(300,360): c.arc(x,930,15,0,7); fill(c,'f3f6ff'); c.arc(x+(7*q),930+(7*(1-q)),7,0,7); fill(c,'05060f')
    line(c,[(308,985),(352,985)],6,'0a0a1c'); rr(c,268,1110,124,180,18); fill(c,'0a0f1e')
    line(c,[(170,1370),(210,1260),(270,1230)],54,'100e22'); line(c,[(490,1370),(450,1260),(392,1230)],54,'100e22')
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8]; FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8]
Z=[(1.0,1.08,540,650),(1,1.12,560,700),(1,1.08,540,700),(1,1.07,540,650),(1,1.12,540,600),(1,1.1,540,850),(1,1.1,530,680),(1,1.07,560,800),(1,1.1,560,700)]
FOG=[.05,.35,.3,.05,.1,.05,.05,.2,.12]
MUTE={0,5}   # the phone shows these lines
FADE_IN={1,2,4}; FADE_OUT={0,1,2,3}
def extra_zoom(s,t): return .14*sm((t-L[16]['end']-.12)/.16) if s==8 else 0
