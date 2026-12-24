from lib import *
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
def lab(c,x,y,s,size,col,a=1):
    c.new_path(); c.select_font_face(CAPF); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); c.set_source_rgba(*hx(col,a)); c.show_text(s); c.new_path()
def stars(c,n,y1,seed,a=1):
    r=np.random.RandomState(seed)
    for _ in range(n): c.arc(r.uniform(-M,W+M),r.uniform(-M,y1),r.uniform(1,3.2),0,7); fill(c,'eaf2ff',a*r.uniform(.25,.95))
def snow(c,t,n,seed,a=.8,y1=H):
    r=np.random.RandomState(seed)
    for _ in range(n):
        x,y,v,q=r.uniform(-M,W+M),r.uniform(0,y1),r.uniform(45,130),r.uniform(2,6); ell(c,x+24*math.sin(t*.7+y),(y+v*t)%y1,q,q,'ffffff',a*r.uniform(.3,1))
def wire(c,x0,x1,y,h_,col,seed=1):
    r=np.random.RandomState(seed); xs=np.arange(x0,x1,150)
    for x in xs: line(c,[(x-10,y),(x+r.uniform(-14,14),y-h_)],11,col); line(c,[(x+14,y),(x-20,y-h_*.8)],8,col)
    for f in(.35,.7):
        p=[(x,y-h_*f+10*math.sin(x*.03+f*9)) for x in np.arange(x0,x1,18)]; line(c,p,3.5,col)
        for q in p[::3]: line(c,[(q[0]-6,q[1]-7),(q[0]+6,q[1]+7)],3,col); line(c,[(q[0]+6,q[1]-7),(q[0]-6,q[1]+7)],3,col)
def tree(c,x,y,h_,k,t):
    r=np.random.RandomState(int(x)); 
    if k>0: glow(c,x,y-h_*.5,h_*1.3,'ffb84a',.55*k)
    rect(c,x-6,y-14,12,20,'4a2e1c')
    for j in range(3): w=h_*(.34-.08*j); yy=y-10-j*h_*.27; poly(c,[(x-w,yy),(x+w,yy),(x,yy-h_*.45)]); fill(c,['1f5a3a','27704a','2f8558'][j])
    for i in range(7):
        a=r.uniform(-.8,.8); q=r.uniform(.05,.75); lx,ly=x+a*h_*.3*(1-q),y-14-q*h_*.85; f=.8+.2*math.sin(t*7+i*2)
        if k>0: glow(c,lx,ly,22,'ffd36b',.9*k*f); ell(c,lx,ly,4.5,6,'fff3c0',k)
def lantern(c,x,y,s,k,t):
    if k>0: glow(c,x,y,170*s,'ffab40',.65*k*(.9+.1*math.sin(t*8+x)))
    c.new_path(); c.arc(x,y-30*s,14*s,math.pi,0); c.set_line_width(4*s); c.set_source_rgba(*hx('2a1c14')); c.stroke(); rect(c,x-19*s,y-32*s,38*s,8*s,'2a1c14'); rect(c,x-16*s,y-24*s,32*s,44*s,mix('3a2c20','ffcf6b',k)); rect(c,x-19*s,y+20*s,38*s,8*s,'2a1c14'); ell(c,x,y,5*s,10*s,'fff6d8',k)
def note(c,x,y,s,a,col='ffe6a8'):
    ell(c,x,y,13*s,10*s,col,a,-.3); line(c,[(x+11*s,y-3*s),(x+11*s,y-50*s)],4*s,col,a); line(c,[(x+11*s,y-50*s),(x+30*s,y-36*s)],6*s,col,a)
def soldier(c,x,y,s,side,t,joy=.6,la=0,ra=0,reach=0,sing=0,i=0,legs=1,walk=0,look=0):
    """side 0 = khaki, 1 = grey-blue; la/ra raise arms; reach = -1/1 stretches that arm out level"""
    co,dk,cp=(('8a7a4a','6a5c36','7a6b40') if side==0 else ('66788c','4c5c70','5a6b80')); sk=['e8b894','d9a07a','f0c6a4'][i%3]; hr=['4a2e1c','8a5a2c','2a1c14'][(i+side)%3]
    bob=4*math.sin(t*2.2+i)*joy; c.save(); c.translate(x,y+bob); c.scale(s,s)
    if legs:
        for d in(-1,1): w=26*math.sin(t*6)*walk*d; line(c,[(d*40,10),(d*42+w,190)],58,mix(dk,'000000',.25)); blob(c,[(d*42+w-38,226),(d*42+w-32,170),(d*42+w+32,170),(d*42+w+38,226),(d*42+w,240)],'2a1f18')
    for d,a in((-1,la),(1,ra)):
        if reach==d: line(c,[(d*82,-205),(d*150,-150)],52,dk); line(c,[(d*150,-150),(d*232,-150)],44,co); ell(c,d*254,-150,24,24,sk); continue
        ex,ey=d*(128+24*a),-118-110*a; hxx,hy=d*(118+70*a),0-360*a+8*math.sin(t*4+i)*a
        line(c,[(d*82,-205),(ex,ey)],52,dk); line(c,[(ex,ey),(hxx,hy)],44,co); ell(c,hxx,hy-12*a,25,27,sk)
    blob(c,[(-112,60),(-108,-140),(-86,-222),(0,-240),(86,-222),(108,-140),(112,60)],co); rect(c,-108,-62,216,26,'4a3420'); rect(c,-16,-66,32,34,'c9a45a')
    for yy in(-190,-145,-100,-10): ell(c,0,yy,7,7,'d8b86a')
    for d in(-1,1): rect(c,d*58-24,-170,48,44,dk,.8)
    blob(c,[(-62,-250),(0,-232),(62,-250),(58,-206),(0,-192),(-58,-206)],'b0433a' if side==0 else '3d6a58'); rect(c,(26 if side else -52),-212,28,78,'b0433a' if side==0 else '3d6a58')
    ell(c,0,-335,76,86,sk)
    for d in(-1,1): ell(c,d*76,-332,13,18,sk); poly(c,[(d*76,-372),(d*62,-372),(d*66,-338),(d*74,-342)]); fill(c,hr)
    if side==0: blob(c,[(-84,-378),(-104,-420),(-50,-452),(50,-452),(104,-420),(84,-378),(0,-388)],cp); blob(c,[(-72,-382),(0,-396),(72,-382),(60,-364),(0,-372),(-60,-364)],mix(cp,'000000',.4)); ell(c,0,-408,11,11,'d8b86a')
    else: blob(c,[(-82,-376),(-80,-432),(-40,-450),(40,-450),(80,-432),(82,-376),(0,-386)],cp); rect(c,-81,-398,162,20,'a03a34'); ell(c,0,-420,8,8,'f0f0f0'); ell(c,0,-388,7,7,'e8d060')
    for d in(-1,1):
        if sing or joy>.9: c.new_path(); c.arc(d*28,-334,12,math.pi,0); c.set_line_width(6); c.set_line_cap(1); c.set_source_rgba(*hx('20140f')); c.stroke()
        else: ell(c,d*28+look*6,-338,8,10,'20140f')
        ell(c,d*46,-308,14,9,'e8705a',.4)
    if i%2: blob(c,[(-34,-306),(0,-318),(34,-306),(20,-296),(0,-302),(-20,-296)],hr)
    if sing: o=.55+.45*math.sin(t*5+i*2); ell(c,0,-282,15,8+15*o,'5a1f22')
    else: c.new_path(); c.move_to(-26,-290); c.curve_to(-18,-290+26*joy,18,-290+26*joy,26,-290); c.set_line_width(6); c.set_source_rgba(*hx('6a2a22')); c.stroke()
    c.restore()
NT=[(0,'060d24'),(.55,'142a55'),(1,'3d5f92')]
def ground(c,y,seed=5): hill(c,y,16,seed,'9fb6d6'); hill(c,y+70,20,seed+3,'c3d4ea'); hill(c,y+330,22,seed+5,'a4b8d4')
# --- backgrounds
def b0(c):
    grad(c,-M,1000,NT); stars(c,190,800,1); hill(c,930,40,2,'1f3a66'); r=np.random.RandomState(3)
    for x in(90,210,890,1010): line(c,[(x,960),(x+r.uniform(-20,20),760)],16,'16294a'); line(c,[(x,850),(x+44,790)],9,'16294a'); line(c,[(x,820),(x-38,770)],8,'16294a')
    ground(c,970); wire(c,-40,1120,1130,120,'2a3a58')
def para(c,y,cols=('8a7a66','a08e78','75675a')):
    r=np.random.RandomState(7)
    rect(c,-M,y+30,W+2*M,H,mix(cols[2],'000000',.45))
    for j in range(17):
        for i in range(-1,9): x=i*150+(j%2)*75; ell(c,x+60,y+j*64+20,84,40,r.choice(cols)); 
    for i in range(-1,9): ell(c,i*150+60,y-6,82,20,'eef4fc')
def b1(c): grad(c,-M,1000,NT); stars(c,170,700,2); hill(c,800,40,4,'1f3a66'); hill(c,880,20,6,'6f8cb8'); para(c,1000,('6a6f7a','7d828c','5a5f6a'))
def b2(c): grad(c,-M,1100,NT); stars(c,170,700,4); hill(c,780,40,4,'1f3a66'); glow(c,540,900,700,'ffab40',.25)
def b3(c): grad(c,-M,1000,NT); stars(c,200,800,6); hill(c,900,30,7,'1f3a66'); ground(c,960,9)
def b4(c): grad(c,-M,1000,NT); stars(c,200,800,8); glow(c,540,900,700,'ffcf80',.3); hill(c,900,30,3,'1f3a66'); ground(c,980,4)
def b5(c):
    grad(c,-M,1000,[(0,'2a4a80'),(.6,'7a9ccc'),(1,'f4d8c0')]); hill(c,900,36,3,'8aa4c8'); ground(c,980,4); wire(c,-40,1120,985,80,'6a7a98')
def b6(c): grad(c,-M,H+M,[(0,'2a1c12'),(.5,'5a3e28'),(1,'1c120a')])
def b7(c): grad(c,-M,1000,[(0,'20283a'),(.6,'4a566c'),(1,'8a90a0')]); hill(c,900,36,5,'4a566c'); hill(c,975,16,5,'8a94a8'); hill(c,1045,20,8,'a4aec0'); hill(c,1300,22,10,'8a94a8'); wire(c,-40,1120,1130,130,'2a3040')
def b8(c): grad(c,-M,H+M,[(0,'2a1a10'),(.5,'4a2e1a'),(1,'1a0f08')]); wood(c,-M,-M,W+2*M,H+2*M,5,'5a3820','2a180c'); glow(c,840,200,700,'ffb84a',.4)
def b9(c): grad(c,-M,1050,NT); stars(c,230,900,9); hill(c,960,30,2,'1f3a66'); ground(c,1020,6)
BG=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9]
# --- animated foreground
def flash(c,x,y,k): 
    if k>0: glow(c,x,y,520,'ffb070',.75*k); glow(c,x,y,160,'fff0d0',.9*k)
def f0(c,t,u):
    for a,x in((.45,150),(1.0,900),(1.65,420),(2.5,1000),(3.1,240)): flash(c,x,930,max(0,1-(t-a)*3) if t>=a else 0)
    k=sm((t-at(0)-4.3)/.8); 
    if k>0: glow(c,540,240,300,'fff3c8',.5*k); 
    if k>0:
        for q in range(4): a=q*math.pi/2; poly(c,[(540+math.cos(a)*70*k,240+math.sin(a)*70*k),(540+math.cos(a+.785)*14,240+math.sin(a+.785)*14),(540+math.cos(a-.785)*14,240+math.sin(a-.785)*14)]); fill(c,'fffbe6',k)
        ell(c,540,240,14,14,'ffffff',k)
    snow(c,t,60,3,.8)
def f1(c,t,u):
    q=t-at(1)
    for i in range(7):
        k=sm((q-2.5-i*.24)/.4); x=80+i*155
        if i%2: tree(c,x,1000,210,k,t)
        else: lantern(c,x,965,1.25,k,t)
    for i in range(9):
        p=(t*.28+i*.111)%1; note(c,140+(i*233)%820+40*math.sin(t*2+i),930-p*560,1.1,min(1,p*5)*(1-p))
    snow(c,t,50,5,.7)
def f2(c,t,u):
    for j,(i,x) in enumerate(((0,190),(1,540),(2,890))): soldier(c,x,1200+(10 if j%2 else 0),1.2,0,t,1,0,0,0,1,i,0)
    para(c,1190); 
    for x in(365,715): lantern(c,x,1150,1.2,1,t)
    for i in range(10): p=(t*.4+i*.1)%1; note(c,120+(i*217)%860+40*math.sin(t*2+i),740-p*560,1.2,min(1,p*5)*(1-p))
    snow(c,t,50,5,.7)
def bubble(c,x,y,w,h_,d,k,s,size):
    if k<=0: return
    c.save(); c.translate(x+d*w/2,y+h_/2); z=.6+.4*k; c.scale(z,z); r=34; c.new_path()
    for cx,cy,a in((w/2-r,-h_/2+r,-1),(w/2-r,h_/2-r,0),(-w/2+r,h_/2-r,1),(-w/2+r,-h_/2+r,2)): c.arc(cx,cy,r,a*math.pi/2,(a+1)*math.pi/2)
    c.close_path(); fill(c,'fffaf0',k); poly(c,[(-d*w*.3,h_/2-4),(-d*w*.3+d*60,h_/2-4),(-d*w*.36,h_/2+58)]); fill(c,'fffaf0',k)
    for j,l_ in enumerate(s): lab(c,0,(j-(len(s)-1)/2)*size*1.15+size*.38,l_,size,'2a1c30',k)
    c.restore()
def f3(c,t,u):
    q=t-at(3); soldier(c,130,1120,.74,0,t,1,.0,.75,0,0,1); soldier(c,950,1120,.74,1,t,1,.75,0,0,0,0)
    lantern(c,300,1210,1.,1,t); tree(c,770,1215,170,1,t); wire(c,360,740,1120,100,'2a3a58',4)
    bubble(c,1000,280,560,220,-1,sm((q-.7)/.3),['FROHE','WEIHNACHTEN!'],82); bubble(c,70,560,520,200,1,sm((q-2.1)/.3),['MERRY','CHRISTMAS!'],82)
    snow(c,t,60,7,.8)
def f4(c,t,u):
    q=t-at(4); w=sm((q-.2)/1.9); g=sm((q-2.25)/.3); 
    for x,sd,i in((60,0,2),(1020,1,1)): soldier(c,x,1040,.5,sd,t,.8,0,0,0,0,i,1)
    lantern(c,205,1150,.9,1,t); tree(c,880,1160,150,1,t); wk=1 if .02<w<.98 else 0; sh=4*math.sin(t*9)*g
    soldier(c,-120+w*430,1130,1.0,0,t,.5+.5*g,0,0,1 if g>.3 else 0,0,1,1,wk); soldier(c,1200-w*430,1130+0*sh,1.0,1,t,.5+.5*g,0,0,-1 if g>.3 else 0,0,0,1,wk)
    if g>.3: ell(c,540,980+sh,38,32,'e0ac86'); glow(c,540,980,300,'ffd98a',.45*g)
    snow(c,t,60,8,.8)
def item(c,k,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s)
    if k==0: ell(c,0,0,40,40,'d8b04a'); ell(c,0,0,29,29,'f0d080'); [ell(c,a,b,5,5,'8a6a20') for a,b in((-9,-9),(9,-9),(-9,9),(9,9))]
    elif k==1: rect(c,-62,-36,124,72,'5a2f1a'); [rect(c,-56+i*30,-30+j*32,26,27,'7a4326') for i in range(4) for j in range(2)]; rect(c,-66,-40,56,80,'c03a48')
    else: c.set_line_cap(1); c.set_line_width(34); c.move_to(-56,-10); c.curve_to(-20,26,20,26,56,-10); c.set_source_rgba(*hx('b0553a')); c.stroke(); c.set_line_width(8); c.move_to(-44,-10); c.curve_to(-16,12,16,12,44,-10); c.set_source_rgba(*hx('d98a68')); c.stroke()
    c.restore()
def f5(c,t,u):
    q=t-at(5); z=sm((t-at(6)+.1)/.3); 
    soldier(c,240,1110,1.0,0,t,1,0,0,1 if z<.5 else 0,0,1); soldier(c,840,1110,1.0,1,t,1,0,0,-1 if z<.5 else 0,0,2)
    if z<1:
        for j,s0 in enumerate((.55,1.05,1.75)):
            p=cl((q-s0)/.75); e=sm(p); d=1 if j%2==0 else -1; x=540-d*110+d*220*e; 
            if q>s0: item(c,j,x,900-150*math.sin(math.pi*p)-j*0-(230-90*j)*e*1.0,(1.15)*(1-z)*(1 if p<1 else 1))
    if z>0:
        p=((t-at(6))*.75)%2; p=p if p<1 else 2-p; x=330+420*p; y=1290-360*math.sin(math.pi*(((t-at(6))*.75)%1)); r_=46
        ell(c,x,1305,40,9,'5a6a88',.35); ell(c,x,y,r_,r_,'8a5530',z); ell(c,x-8,y-8,r_*.8,r_*.8,'a86a3e',z)
        for a in(0,1.05,2.1): b=a+t*5; line(c,[(x+r_*.9*math.cos(b),y+r_*.9*math.sin(b)),(x-r_*.9*math.cos(b),y-r_*.9*math.sin(b))],4,'5a3218',z)
    snow(c,t,40,9,.7)
def f6(c,t,u):
    q=t-starts[6]; c.save(); c.translate(540,690); c.rotate(-.03+.01*math.sin(t*.8)); rect(c,-450,-420,900,860,'000000',.35); rect(c,-460,-440,900,860,'f0e4cc')
    c.save(); c.rectangle(-415,-395,810,690); c.clip(); c.set_source(lg(c,0,-395,0,295,[(0,'b89a70',1),(1,'e8d4ac',1)])); c.paint(); c.push_group()
    ell(c,0,330,700,150,'f0e0c0')
    for x,sd,i in((-290,0,0),(-98,1,1),(98,0,2),(290,1,3)): soldier(c,x,235,.78,sd,0,.75,0,0,0,0,i,1)
    c.pop_group_to_source(); c.paint(); rect(c,-420,-400,820,700,'b08040',.42); c.restore()
    lab(c,-10,385,'CHRISTMAS 1914',64,'6a4a2c'); c.restore()
    k=max(0,1-abs(q-.7)*4) if q<1.2 else 0; rect(c,-M,-M,W+2*M,H+2*M,'ffffff',.9*k)
def f7(c,t,u):
    q=t-at(8)
    for i,x in enumerate((130,330,750,950)):
        k=1-sm((q-1.1-i*.22)/.3)
        if i%2: tree(c,x,1240,170,k,t)
        else: lantern(c,x,1205,1.1,k,t)
    for a,x in((1.9,200),(2.25,880),(2.6,520)): flash(c,x,930,max(0,1-(q-a)*2.6) if q>=a else 0)
    snow(c,t,60,3,.6)
def f8(c,t,u):
    q=t-at(9); c.save(); c.translate(540,680); c.rotate(.035); rect(c,-360,-470,740,960,'000000',.35); rect(c,-375,-485,740,960,'f0e6cc'); lab(c,-5,-350,'ORDER 1915',104,'3a2a1c'); rect(c,-300,-300,590,6,'3a2a1c')
    r=np.random.RandomState(3)
    for j in range(11): rect(c,-300,-240+j*58,r.uniform(380,590),13,'8a7a60',.75)
    k=sm((q-1.15)/.16)
    if k>0: c.save(); c.rotate(-.24); z=1.7-.7*k; c.scale(z,z); c.rectangle(-330,-95,660,190); c.set_line_width(16); c.set_source_rgba(*hx('c0282c',k)); c.stroke(); lab(c,0,58,'FORBIDDEN',150,'c0282c',k); c.restore()
    c.restore()
def f9(c,t,u):
    k=sm((t-at(10)-.5)/1.2); tree(c,540,1190,330,.35+.65*k,t); glow(c,540,1000,620,'ffb84a',.3*k)
    y=250; glow(c,540,y,320,'fff3c8',.6*k)
    for q in range(4): a=q*math.pi/2; poly(c,[(540+math.cos(a)*80*k,y+math.sin(a)*80*k),(540+math.cos(a+.785)*15,y+math.sin(a+.785)*15),(540+math.cos(a-.785)*15,y+math.sin(a-.785)*15)]); fill(c,'fffbe6',k)
    ell(c,540,y,17,17,'ffffff',k)
    soldier(c,250,1130,1.0,0,t,.4+.5*k,0,0,0,0,1,1,0,1); soldier(c,830,1130,1.0,1,t,.4+.5*k,0,0,0,0,0,1,0,-1); lantern(c,405,1300,1.,.5+.5*k,t); lantern(c,690,1300,1.,.5+.5*k,t); snow(c,t,80,4,.85)
FG=[f0,f1,f2,f3,f4,f5,f6,f7,f8,f9]
Z=[(1,1.1,540,800),(1,1.08,540,900),(1,1.08,540,900),(1,1.05,540,800),(1,1.08,540,980),(1,1.05,540,950),(1,1.08,540,680),(1.08,1,540,900),(1,1.07,540,680),(1,1.14,540,950)]
FOG=[.35,.15,.1,.3,.25,.1,0,.6,0,.2]
MUTE=set(); FADE_IN={1,2,3,4,5,6,7,8,9}; FADE_OUT={0,1,2,3,4,5,7,8}
def extra_zoom(s,t): return 0
