exec(open('street2.py').read().split("def out(n")[0])
C.update(slat=('8a5a34',.6,0),binb=('20302a',.45,.3),grate=('2b2d2f',.5,.8),doorpaint=('ffffff',.45,0),brassd=('c39a4a',.28,1),granite=('c9c7c1',.6,0),granited=('55565a',.55,0),lawn=('4f7a34',1,0),sedge=('6f9440',1,0),cglass=('9fc4cf',.05,.1),green=('1f9d55',.4,0),whitep=('f0efea',.4,0),cafe=('3a3d40',.5,.3),mulch=('4a3526',1,0))
_lathe=lathe
def lathe(m,prof,x,y,z,sd,seg=28): o=_lathe(m,prof,0,0,0,sd,seg); o.location=(x,y,z); return o   # turns about its own foot, not the world's
def flat(m,pts,z0,z1,b=.02):   # any outline, given thickness; top and sides
    a=sum(pts[i-1][0]*pts[i][1]-pts[i][0]*pts[i-1][1] for i in range(len(pts))); pts=pts if a>0 else pts[::-1]; n=len(pts)
    return mesho([(x,y,z) for z in(z0,z1) for x,y in pts],[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[list(range(n,2*n))],m,False)
def bollard(): m=mt('gsteel'); lathe(m,[(.085,0),(.085,.03),(.06,.05),(.06,.80),(.066,.81),(.066,.87),(.055,.90),(.001,.915)],0,0,0,1,20).rotation_euler=(math.pi/2,0,0); ring(mt('white'),0,0,.72,.061,.006,rx=0)
def bench2():   # park bench: curled iron ends, timber slats that follow the seat, facing -Y
    i,w=mt('iron'),mt('slat')
    for x in(-.82,0,.82):
        tube(i,smoothpath([(x,-.26,.0),(x,-.24,.22),(x,-.20,.40),(x,.0,.41),(x,.17,.40),(x,.24,.62),(x,.31,.88)]),.018,8); tube(i,smoothpath([(x,.26,0),(x,.20,.2),(x,.15,.39)]),.018,8)
        if x: tube(i,smoothpath([(x,-.25,.40),(x,-.29,.56),(x,-.22,.64),(x,-.02,.63),(x,.23,.62)]),.016,8)
        [soft(i,x,y,.015,.06,.09,.03,.008) for y in(-.26,.26)]
    [soft(w,0,-.23+k*.082,.435-.006*math.sin(k),1.86,.066,.032,.01) for k in range(5)]; [soft(w,0,.19+k*.030,.52+k*.085,1.86,.028,.070,.009,rx=-.32) for k in range(5)]
def streetbin():
    b,g=mt('binb'),mt('grate'); L=lambda p,mm:setattr(lathe(mm,p,0,0,0,1,28),'rotation_euler',(math.pi/2,0,0)); L([(.27,.03),(.29,.06),(.29,.10),(.25,.10)],b); L([(.31,.84),(.33,.86),(.33,.92),(.29,.93),(.21,1.02),(.20,1.03),(.19,.98)],b); L([(.24,.08),(.24,.86)],mt('black'))
    [soft(b,math.cos(a)*.285,math.sin(a)*.285,.47,.014,.034,.78,.004,rz=a) for a in np.arange(0,6.28,.196)]; [ring(b,0,0,z,.29,.008,rx=0) for z in(.3,.62)]
def bikerack():
    for y in(-.0,): tube(mt('gsteel'),smoothpath([(-.38,y,0),(-.38,y,.55),(-.30,y,.82),(0,y,.90),(.30,y,.82),(.38,y,.55),(.38,y,0)]),.026,12); [lathe(mt('gsteel'),[(.07,0),(.07,.012),(.03,.016)],x,0,0,1,16).__setattr__('rotation_euler',(math.pi/2,0,0)) for x in(-.38,.38)]
def treepit():
    soft(mt('mulch'),0,0,.02,1.16,1.16,.07,.02); [soft(mt('granite'),x,y,.05,sx,sy,.10,.012) for x,y,sx,sy in((0,-.64,1.4,.12),(0,.64,1.4,.12),(-.64,0,.12,1.16),(.64,0,.12,1.16))]
# a door in three pieces so the hand can work it: the panelled leaf, fixed hardware, and the knob that turns
def doorleaf():
    m=mt('doorpaint'); soft(m,.575,0,1.2,1.14,.036,2.39,.004)
    for s in(-1,1):
        for x,z,w,h in((.30,.52,.36,.62),(.85,.52,.36,.62),(.30,1.30,.36,.66),(.85,1.30,.36,.66),(.30,2.02,.36,.42),(.85,2.02,.36,.42)):
            y=s*.018
            for q in((x,z+h/2,w,.022),(x,z-h/2,w,.022)): soft(m,q[0],y,q[1],q[2]+.02,.022,q[3],.006)
            for q in((x-w/2,z,.022,h),(x+w/2,z,.022,h)): soft(m,q[0],y,q[1],q[2],.022,q[3],.006)
            soft(m,x,y,z,w-.10,.016,h-.10,.007)
def doorhw():
    b=mt('brassd'); [cyl(b,.0,.0,z,.012,.11,10) for z in(.25,1.2,2.15)]
    for s in(-1,1):
        cyl(b,1.04,s*.024,1.30,.030,.014,24,rx=math.pi/2); soft(b,1.04,s*.034,1.30,.008,.012,.026,.003); cyl(b,1.04,s*.022,1.05,.036,.010,28,rx=math.pi/2); soft(b,.575,s*.021,.13,1.04,.004,.20,.003)
    soft(b,.575,-.022,1.0,.28,.008,.070,.003); soft(mt('black'),.575,-.027,1.0,.22,.004,.034,.001); lathe(b,[(.0,0),(.010,.001),(.012,.004),(.004,.012),(.0,.014)],.575,-.02,1.56,1,16)
def doorknob():   # turns about its own axis, which runs through the origin along Y
    b=mt('brassd')
    for s in(-1,1): o=lathe(b,[(.013,.018),(.012,.040),(.018,.046),(.029,.056),(.031,.066),(.027,.077),(.014,.083),(.0,.084)],0,0,0,1,26); o.rotation_euler=(0 if s>0 else math.pi,0,0)
    [soft(mt('black'),0,s*.0845,0,.003,.001,.012,.0004) for s in(-1,1)]
P={'pave':[(-72,4),(-72,0),(-71,-7),(-56,-98),(-78,-102),(-93,-106),(-106,-104),(-114,-98),(-120,-89),(-126,-60),(-131,-27),(-133,-13),(-136,6),(-135,30),(-138,50),(-134,62),(-127,67),(-114,72),(-86,76)],
 'fount':[(-98,-9),(-83,-7),(-80,-6),(-78,-21),(-72,-53),(-81,-54),(-91,-56),(-93,-40),(-96,-24)],'pool':[(-101,-1),(-103,11),(-84,15),(-82,2)],
 'lawn':[(-109,50),(-90,53),(-85,17),(-103,14)],'bedn':[(-107,-36),(-109,-36),(-113,-34),(-115,-31),(-118,-28),(-120,-24),(-121,-21),(-119,-18),(-117,-17),(-110,-16)],
 'beds':[(-115,16),(-113,1),(-118,0),(-121,0),(-124,1),(-125,3),(-125,6),(-124,10),(-123,13),(-120,17),(-118,19),(-116,20)],
 'grass2':[(-127,20),(-133,50),(-130,53),(-128,52),(-125,51),(-123,49),(-120,46),(-118,41),(-118,35),(-121,30),(-123,26)],'grass3':[(-85,68),(-85,66),(-87,64),(-91,59),(-96,61),(-107,59),(-112,56),(-116,59),(-119,63)]}
def smooth(p,n=4):   # closed outline through the surveyed corners
    q=[];N=len(p)
    for i in range(N):
        a,b,c,d=[Vector(p[(i+k-1)%N]) for k in range(4)]
        for j in range(n): t=j/n; q.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return q
def dilworth():   # x east, y north, metres from City Hall; outlines from open map data, look from the reference picture
    F=lambda k:[(x,-y) for x,y in P[k]]; g,d=mt('granite'),mt('granited'); flat(g,F('pave'),-.1,.075)
    ins=lambda x,y,p:sum((a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0] for a,b in zip(p,p[1:]+p[:1]))%2; pv=F('pave'); solid=[F(k) for k in P if k!='pave']; random.seed(8)
    for i in range(420):   # long dark inlay strips
        l=random.uniform(3,11); x=-134+random.random()*74; y=-74+random.random()*176; dx=.148; ok=all(ins(x-dx*t*l*-1,y+t*l,pv) and not any(ins(x+dx*t*l,y+t*l,s) for s in solid) for t in(-.5,-.25,0,.25,.5))
        if ok: o=box(d,x,y,.077,.16,l,.006); o.rotation_euler=(0,0,-.148)
    for k in('fount','pool'):
        p=F(k); n=len(p); [tube(d,[(*p[i],.085),(*p[(i+1)%n],.085)],.07,6) for i in range(n)]
    for k in('bedn','beds'):   # curved granite seat wall with a planted slope inside
        p=smooth(F(k)); n=len(p); cx=sum(a[0] for a in p)/n; cy=sum(a[1] for a in p)/n; inn=[(cx+(x-cx)*.93,cy+(y-cy)*.93) for x,y in p]; V=[(x,y,.07) for x,y in p]+[(x,y,.50) for x,y in p]+[(x,y,.50) for x,y in inn]+[(x,y,.40) for x,y in inn]; mesho(V,[[r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i] for r in range(3) for i in range(n)],g,False)
        flat(mt('sedge'),inn,.3,.42)
    flat(mt('lawn'),F('lawn'),0,.12)
    for k in('grass2','grass3'): flat(mt('sedge'),F(k),0,.16); p=F(k); n=len(p); [tube(g,[(*p[i],.10),(*p[(i+1)%n],.10)],.10,5) for i in range(n)]
    for (ax,ay),(bx,by) in(((-103.5,8),(-97,48)),((-108,-17),(-113.5,-51))):   # two swept glass roofs over the station entrances
        A,B=Vector((ax,ay)),Vector((bx,by)); u=(B-A).normalized(); v=Vector((-u.y,u.x)); L=(B-A).length; N=16; K=6; pt=lambda i,j:(A+u*(L*i/N)+v*((j/K-.5)*(3.2+3.6*math.sin(math.pi*.5*i/N)))); hgt=lambda i,j:.25+5.2*(i/N)**1.7+.55*math.sin(math.pi*j/K)*(i/N)
        mesho([(*pt(i,j),hgt(i,j)) for i in range(N+1) for j in range(K+1)],[[i*(K+1)+j,i*(K+1)+j+1,(i+1)*(K+1)+j+1,(i+1)*(K+1)+j] for i in range(N) for j in range(K)],mt('cglass'))
        for i in range(N+1): tube(mt('gsteel'),[(*pt(i,j),hgt(i,j)-.03) for j in range(K+1)],.035 if i%4 else .07,6)
        for j in(0,K):
            tube(mt('gsteel'),[(*pt(i,j),hgt(i,j)) for i in range(N+1)],.075,8); [tube(mt('gsteel'),[(*pt(i,j),.07),(*pt(i,j),hgt(i,j))],.05,8) for i in range(4,N+1,3)]
            mesho([(*pt(i,j),z) for i in range(4,N+1) for z in(.12,max(.2,hgt(i,j)-.1))],[[2*i,2*i+2,2*i+3,2*i+1] for i in range(N-4)],mt('cglass'))
        for i in range(8): q=A+u*(L*(.30+.075*i)); o=box(d,q.x,q.y,.12+.0*i,.9,3.4,.05); o.rotation_euler=(0,0,math.atan2(u.y,u.x))
        q=B+u*1.6+v*3.2; cyl(mt('gsteel'),q.x,q.y,1.9,.07,3.8,14); o=lathe(mt('green'),[(.0,-.05),(.55,-.05),(.58,0),(.55,.05),(.0,.05)],q.x,q.y,4.2,1,30); o.rotation_euler=(0,0,math.pi/2); [text('T',mt('whitep'),q.x+s*.056,q.y,3.93,.62,math.pi/2,s*math.pi/2) for s in(-1,1)]
    for i in range(30): t=i/29; x,y=-132.6-2.0*t*0+(-1.6*abs(t-.5)*0),20-52*t; x=-131.4-3.0*min(1,t*1.5); lathe(mt('gsteel'),[(.09,0),(.09,.74),(.08,.80),(.0,.82)],x,y,.07,1,14).rotation_euler=(math.pi/2,0,0)
    for x,y in((-76,58),(-88,60),(-100,62),(-79,2.5),(-106,2),(-126,24),(-127,-14),(-112,-14),(-83,-14),(-86,-56),(-108,-55),(-120,60),(-122,42)):
        tube(mt('grate'),[(x,y,.07),(x,y,8.4)],.075,12); [soft(mt('grate'),x+dx*.35,y,z,.62,.16,.10,.03,ry=.2*dx) for z,dx in((8.2,1),(8.2,-1),(7.6,1))]; [soft(lampmat(),x+dx*.42,y,z-.062,.40,.12,.012,.004,ry=.2*dx) for z,dx in((8.2,1),(8.2,-1),(7.6,1))]
    # glass cafe at the south end of the lawn
    x,y=-101,-57.5; soft(mt('cafe'),x,y,3.35,9.5,5.2,.28,.05); soft(mt('cafe'),x,y,.16,8.6,4.4,.18,.02); [box(mt('cafe'),x+sx*4.2,y+sy*2.1,1.75,.16,.16,3.2) for sx in(-1,-.33,.33,1) for sy in(-1,1)]; [box(mt('cglass'),x,y+s*2.1,1.8,8.3,.03,3.0) for s in(-1,1)]; [box(mt('cglass'),x+s*4.2,y,1.8,.03,4.1,3.0) for s in(-1,1)]; soft(mt('slat'),x,y,.72,5.2,.9,1.05,.03); text('PARK CAFE PHILLY',mt('whitep'),x,y+2.65,3.24,.30,math.pi/2,math.pi); text('PARK CAFE PHILLY',mt('whitep'),x,y-2.65,3.24,.30,math.pi/2,0)
    for i in range(9):   # movable tables and chairs beside the lawn
        tx,ty=-80+random.uniform(-2,2),-22-i*3.6; lathe(mt('grate'),[(.22,0),(.22,.02),(.03,.04),(.03,.70),(.36,.71),(.36,.73),(.0,.735)],tx,ty,.075,1,22).rotation_euler=(math.pi/2,0,0)
        for k in range(3):
            a=k*2.1+i; cx,cy=tx+math.cos(a)*.72,ty+math.sin(a)*.72; soft(mt('green'),cx,cy,.52,.42,.42,.03,.012,rz=a); soft(mt('green'),cx+math.cos(a)*.2,cy+math.sin(a)*.2,.80,.03,.40,.34,.012,rz=a); [tube(mt('grate'),[(cx+p*.17,cy+q*.17,.52),(cx+p*.2,cy+q*.2,.075)],.011,6) for p in(-1,1) for q in(-1,1)]
def tent():   # pop-up canopy
    g=mt('gsteel'); G_=mt('green'); [tube(g,[(x,y,0),(x,y,2.15)],.024,8) for x in(-1.5,1.5) for y in(-1.5,1.5)]; [tube(g,[(x,y,2.12),(0,0,3.05)],.016,6) for x in(-1.5,1.5) for y in(-1.5,1.5)]
    n=10; pr=lambda t:3.12-1.0*t+.10*math.sin(math.pi*t)*-1
    for q in range(4):
        a=q*math.pi/2; R_=lambda x,y:(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)); V=[];F_=[]
        for i in range(n+1):
            t=i/n
            for j in range(9): s=(j/8-.5)*2; V.append((*R_(1.55*t,1.55*t*s),pr(t)-.05*t*(1-s*s)))
        V+=[(*R_(1.56,1.55*(j/8-.5)*2),pr(1)-.05*(1-((j/8-.5)*2)**2)-.24-.02*(j%2)) for j in range(9)]; F_=[[i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1] for i in range(n+1) for j in range(8)]; o=mesho(V,F_,G_); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.008
    text('PHLY',mt('whitep'),0,-1.572,1.92,.17,math.pi/2,0)
def tailtable():  # folding table with trays, buns, cups and foil
    soft(mt('whitep'),0,0,.74,1.83,.76,.045,.018); [tube(mt('gsteel'),smoothpath([(x,-.30,.72),(x*1.12,-.30,.02),(x*1.12,.30,.02),(x,.30,.72)]),.014,8) for x in(-.68,.68)]; random.seed(3)
    for x in(-.6,-.1): soft(mt('chrome'),x,.08,.79,.44,.32,.06,.015); [ball(mt('slat'),x-.14+i*.09,.02+j*.11,.83,.045,.05,.032,3) for i in range(4) for j in range(2)]
    for i in range(14): lathe(mt('hyd'),[(.026,0),(.040,.115),(.043,.118),(.038,.114),(.024,.01)],.28+(i%5)*.10,-.22+(i//5)*.13,.763,1,14).rotation_euler=(math.pi/2,0,0)
    [lathe(mt('bloomy' if i%2 else 'hyd'),[(.032,0),(.034,.12),(.012,.16),(.008,.20),(.0,.205)],-.8+i*.07,-.27,.763,1,14).__setattr__('rotation_euler',(math.pi/2,0,0)) for i in range(3)]
def cooler():
    soft(mt('green'),0,0,.20,.66,.38,.36,.04); soft(mt('whitep'),0,0,.41,.69,.41,.075,.03); tube(mt('whitep'),smoothpath([(-.35,0,.30),(-.38,-.0,.40),(-.38,.0,.48),(0,0,.50),(.38,0,.48),(.38,0,.40),(.35,0,.30)]),.012,8); soft(mt('grate'),0,-.205,.36,.10,.02,.07,.008)
def grill():
    k=mt('black'); L=lambda p,mm=k:setattr(lathe(mm,p,0,0,0,1,30),'rotation_euler',(math.pi/2,0,0)); L([(.0,.52),(.16,.53),(.26,.62),(.29,.76),(.30,.78),(.28,.78)]); L([(.28,.775),(.0,.775)],mt('grate')); [tube(mt('gsteel'),[(math.cos(a)*.18,math.sin(a)*.18,.58),(math.cos(a)*.34,math.sin(a)*.34,.02)],.012,8) for a in(.5,2.6,4.7)]
    [soft(mt('slat'),-.12+i*.08,-.10+(i%2)*.16,.795,.035,.13,.03,.014) for i in range(4)]; [cyl(mt('mulch'),.10-i*.12,.0,.79,.045,.02,14) for i in range(3)]; L([(.30,.0),(.29,.04),(.20,.15),(.04,.19),(.0,.19)])
    for o in list(bpy.context.scene.objects)[-1:]: o.location=(.0,.40,.86); o.rotation_euler=(math.pi/2-1.25,0,0)
def cornhole():
    for y,s in((-3.6,1),(3.6,-1)):
        o=soft(mt('slat'),0,y,.20,.61,1.22,.02,.004,rx=-.16*s); q=soft(mt('green'),0,y,.215,.55,1.14,.012,.003,rx=-.16*s); cyl(mt('black'),0,y+s*-.38,.215+.062+.004,.076,.006,24,rx=-.16*s); [soft(mt('slat'),x,y-s*.5,.14,.04,.06,.28,.004) for x in(-.26,.26)]
    random.seed(1); [soft(mt('hyd' if i%2 else 'green'),random.uniform(-.25,.25),3.4+random.uniform(-.4,.4),.25,.15,.15,.035,.016,rz=random.random()*3,rx=.16) for i in range(4)]
def campuslamp():   # campus walk lamp with a long banner
    g=mt('iron'); base(g,.6); tube(g,[(0,0,.5),(0,0,3.6)],.05,12); lathe(lampmat(),[(.09,3.65),(.15,3.78),(.15,4.02),(.10,4.12)],0,0,0,1,20).rotation_euler=(math.pi/2,0,0); L=lathe(g,[(.17,4.10),(.12,4.2),(.02,4.28),(.0,4.32)],0,0,0,1,20); L.rotation_euler=(math.pi/2,0,0); [tube(g,[(0,0,z),(.68,0,z)],.012,6) for z in(3.35,2.0)]
    V=[(.08+.56*i/6,.012*math.sin(i*1.1+j*.8),3.34-1.33*j/8) for j in range(9) for i in range(7)]; o=mesho(V,[[j*7+i,j*7+i+1,(j+1)*7+i+1,(j+1)*7+i] for j in range(8) for i in range(6)],mt('banner')); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006
C['banner']=('ffffff',.7,0)
def bluephone(): soft(mt('usps'),0,0,1.25,.30,.24,2.5,.03); soft(mt('chrome'),0,-.125,1.35,.22,.015,.34,.006); cyl(mt('hyd'),0,-.137,1.28,.028,.014,16,rx=math.pi/2); lathe(lampmat(),[(.07,0),(.08,.02),(.07,.12),(.0,.15)],0,0,2.5,1,18).rotation_euler=(math.pi/2,0,0); text('HELP',mt('whitep'),0,-.124,1.75,.11,math.pi/2,0)
def out(n,ao=.5,k=1): export(n,[('',k)],ao=ao)
if __name__!='__main__': sys.argv=['x','none']
none=lambda:None
L=sys.argv[1:] if len(sys.argv)>1 else 'bollard bench2 streetbin bikerack treepit doorleaf doorhw doorknob dilworth tent tailtable cooler grill cornhole campuslamp bluephone'.split()
for n in ([] if globals().get("LIB") else L): reset(); MATS.clear(); globals()[n](); out(n,.6)
