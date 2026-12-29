# The steak pavilion (red posts, crown sign) and the gabled convenience store with bollards. Own names and signs. Front faces -Y, metres.
LIB=1
exec(open('street3.py').read())
C.update(redp=('b3121c',.38,0),cream=('e9e2d2',.7,0),stucco=('efe4c9',.9,0),whitet=('eceae4',.45,0),steel=('b9bec2',.28,.9),steeld=('6d7276',.4,.8),brickw=('8a3b2c',.88,0),stoneb=('8c7f6d',.9,0),stonec=('a39580',.9,0),roofm=('7f8a90',.45,.55),
 paneg=('9fc4cf',.05,.1),navy=('14264f',.4,0),gold=('e2a41c',.35,.35),greenj=('1f8a4c',.3,0),redj=('c81e28',.25,0),pinkb=('d8325a',.4,0),conc=('b4b0a6',.85,0),asph=('3b3c3e',.95,0),paintw=('e6e4dc',.6,0),paintb=('2456a8',.6,0),yell=('e8b41a',.5,0),floort=('cfc9bd',.35,0),woodc=('7a4c2a',.5,0),blackp=('17181a',.5,0),orange=('e4661b',.4,0),
 p1=('c8321f',.5,0),p2=('e3a81c',.5,0),p3=('2f6fb5',.5,0),p4=('3a9150',.5,0),p5=('e9e6dc',.5,0),p6=('7a3f8a',.5,0),mustard=('e0a818',.35,0),ketchup=('b0151a',.35,0),bun=('c98a45',.8,0),paperw=('f0ece2',.7,0))
glow=lambda n,h,e=1.0:mat(n,h,.4,0,e)
B=lambda m,x,y,z,sx,sy,sz,b=.01,**k:soft(mt(m) if isinstance(m,str) else m,x,y,z,sx,sy,sz,min(b,sx*.4,sy*.4,sz*.4),**k)
F=math.pi/2
def picnic(x,y,r=0):
    c,s=math.cos(r),math.sin(r); W=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
    for j in range(5): p=W(0,-.30+j*.15); B('redp',*p,.745,1.55,.138,.04,.012,rz=r)
    for sd in(-1,1):
        for j in(0,1): p=W(0,sd*(.62+j*.14)); B('redp',*p,.445,1.55,.13,.035,.01,rz=r)
        a,b=W(sd*.55,-.72),W(sd*.55,.72); tube(mt('redp'),[(*a,.42),(*b,.42)],.022,8); tube(mt('redp'),[(*W(sd*.55,-.5),.02),(*W(sd*.55,-.2),.72)],.022,8); tube(mt('redp'),[(*W(sd*.55,.5),.02),(*W(sd*.55,.2),.72)],.022,8)
    for i,(m,a) in enumerate((('mustard',-.12),('ketchup',.0),('paperw',.14))):
        p=W(a,.05)
        if i<2: lathe(mt(m),[(.028,0),(.03,.01),(.03,.12),(.012,.15),(.006,.19),(.001,.19)],*p,.765,1,14).rotation_euler=(F,0,0)
        else: B('steeld',*p,.80,.10,.08,.07); B('paperw',*p,.83,.085,.065,.07)
def crown(x,y,z,s=1):
    g=mt('gold'); n=48; V=[];Fc=[]
    for i in range(n):
        a=i/n*math.tau; k=abs(((i/n*8)%1)-.5)*2; h=.34+.62*(k**1.3)*(1 if int(i/n*8+.5)%2==0 else .72)
        for r,zz in((.92,0),(1.02+.14*k,h),(.98+.14*k,h),(.88,0)): V.append((x+math.cos(a)*r*s,y+math.sin(a)*r*.42*s,z+zz*s))
    for i in range(n):
        j=(i+1)%n
        for q in range(4): Fc.append((i*4+q,j*4+q,j*4+(q+1)%4,i*4+(q+1)%4))
    mesho(V,Fc,g)
    for zz,r in((.03,.03),(.20,.022)):
        tube(g,[(x+math.cos(a/40*math.tau)*.95*s,y+math.sin(a/40*math.tau)*.40*s,z+zz*s) for a in range(41)],r*s,8)
    for i in range(8):
        a=(i+0)/8*math.tau; h=.96 if i%2==0 else .78; ball(mt('redj'),x+math.cos(a)*1.17*s,y+math.sin(a)*.49*s,z+(h+.09)*s,.11*s,.11*s,.11*s,3)
    for i in range(16):
        a=i/16*math.tau; ball(mt('greenj' if i%2 else 'redj'),x+math.cos(a)*.955*s,y+math.sin(a)*.405*s,z+.115*s,.05*s,.035*s,.06*s,2)
def signbox(x,y,z,w,h,d,face,rim,rz=0): B(rim,x,y,z,w+.12,d,h+.12,.05,rz=rz); c,s=math.cos(rz),math.sin(rz); B(face,x+s*d*.5,y-c*d*.5,z,w,.03,h,.02,rz=rz)
def steakcorner():
    B('conc',0,0,.045,15,10,.09,.02)
    ol=[(-7.3,4.7),(-7.3,-3.0),(-5.4,-4.8),(5.4,-4.8),(7.3,-3.0),(7.3,4.7)]
    flat(mt('whitet'),ol,3.02,3.10); flat(mt('whitet'),[(a*1.012,b*1.015) for a,b in ol],3.10,3.42)
    # standing-seam metal roof falling to the edge
    ins=[(-4.7,4.7),(-4.7,.4),(-3.2,-.9),(3.2,-.9),(4.7,.4),(4.7,4.7)]; o2=[(a*1.03,b*1.035) for a,b in ol]; V=[(a,b,3.42) for a,b in o2]+[(a,b,3.98) for a,b in ins]; mesho(V,[(i,i+1,7+i,6+i) for i in range(5)],mt('roofm'),False)
    for i in range(5):
        a,b,c,d=o2[i],o2[i+1],ins[i],ins[i+1]; n=max(2,int(math.dist(a,b)/.5))
        for k in range(n+1): t=k/n; tube(mt('roofm'),[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,3.44),(c[0]+(d[0]-c[0])*t,c[1]+(d[1]-c[1])*t,4.0)],.016,6)
    for x,y in((-7.05,4.4),(-7.05,.8),(-7.05,-2.8),(-5.2,-4.5),(-1.8,-4.55),(1.8,-4.55),(5.2,-4.5),(7.05,-2.8),(7.05,.8),(7.05,4.4)): B('redp',x,y,1.55,.15,.15,2.95,.012); B('redp',x,y,.13,.24,.24,.09,.01); B('redp',x,y,2.96,.26,.26,.10,.01)
    # kitchen: steel counters, open windows, grill, lit ceiling
    X0,X1,Y0,Y1=-4.6,4.6,.3,4.7
    B('brickw',0,Y1-.1,1.55,9.2,.2,2.95); [B('brickw',sx*4.5,Y1-1.0,1.55,.2,1.9,2.95) for sx in(-1,1)]
    B('steel',0,Y0,.55,9.2,.10,.95); B('steel',0,Y0-.12,1.05,9.3,.5,.05,.015); [B('steel',sx*4.55,1.55,.55,.10,2.5,.95) for sx in(-1,1)]; [B('steel',sx*4.6,1.55,1.05,.40,2.5,.05,.015) for sx in(-1,1)]
    for i in range(18): B('steeld',-4.35+i*.51,Y0-.055,.55,.012,.012,.86,.004)
    for x in(-4.55,-1.55,1.55,4.55): B('redp',x,Y0,2.0,.11,.11,1.9,.01)
    B('whitet',0,Y0,2.72,9.2,.14,.62,.02)
    mn=glow('menuglow','fff3d6',1.2)
    for x,h,l in((-3.05,'WHO\'S NEXT?',('CHEESESTEAK   14','PIZZA STEAK   15','MUSHROOM STEAK 15')),(0,'ORDER HERE',('ROAST PORK   13','CHEESE FRIES   7','BIRCH BEER   3')),(3.05,'WIT OR WITOUT',('WHIZ','AMERICAN','PROVOLONE'))):
        B(mn,x,Y0-.085,2.72,2.7,.03,.54,.01); text(h,mt('redp'),x,Y0-.108,2.90,.13,F,0,.004); [text(t,mt('blackp'),x,Y0-.108,2.76-i*.105,.085,F,0,.003) for i,t in enumerate(l)]
    B('steeld',0,3.6,.50,7.6,.9,.90); B('blackp',0,3.55,.96,5.2,.72,.03); B('steel',0,3.7,2.55,7.4,1.15,.55,.05); B('steel',0,4.52,1.75,8.6,.05,1.2)
    random.seed(4)
    for i in range(34): B('woodc',-2.3+random.random()*4.6,3.3+random.random()*.5,.985+random.random()*.02,.12+random.random()*.1,.07,.025,.008,rz=random.random()*3)
    for i in range(10): B('bun',3.0+(i%5)*.17,3.45+(i//5)*.32,1.0,.13,.28,.09,.035)
    lt=glow('striplight','fff6e2',2); [B(lt,x,1.9,3.0,2.2,.16,.05,.01) for x in(-3,0,3)]; [B(lt,x,-2.6,3.0,2.4,.14,.04,.01) for x in(-4.6,0,4.6)]
    for i in range(6): lathe(mt('mustard' if i%2 else 'ketchup'),[(.032,0),(.035,.01),(.035,.14),(.012,.17),(.006,.21),(.001,.21)],-1.2+i*.10,Y0-.2,1.075,1,14).rotation_euler=(F,0,0)
    for x in(-2.4,2.2): B('steel',x,Y0-.17,1.16,.18,.13,.17); B('paperw',x,Y0-.17,1.26,.14,.10,.06)
    # upper floor with the round corner turret
    B('brickw',0,2.7,5.35,9.0,3.9,2.8); B('whitet',0,2.7,6.85,9.3,4.2,.22,.04)
    lathe(mt('cream'),[(2.35,3.75),(2.35,4.1),(2.25,4.15),(2.25,6.7),(2.42,6.78),(2.5,6.95),(2.42,7.08),(.05,7.55),(.001,7.56)],0,.9,0,1,56).rotation_euler=(F,0,0)
    def win(x,y,z,rz):
        c,s=math.cos(rz),math.sin(rz); P=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
        B('whitet',*P(0,.0),z,1.0,.12,1.65,.015,rz=rz); B('blackp',*P(0,-.055),z,.82,.03,1.46,.004,rz=rz); B('paneg',*P(0,-.072),z,.80,.012,1.44,.003,rz=rz); B('whitet',*P(0,-.085),z,.84,.04,.05,.006,rz=rz); B('whitet',*P(0,-.085),z,.03,.03,1.46,.005,rz=rz); B('whitet',*P(0,-.08),z-.86,1.12,.2,.07,.01,rz=rz)
    for a in(-1.05,-.35,.35,1.05): win(math.sin(a)*2.27,.9-math.cos(a)*2.27,5.35,a)
    for sx in(-1,1):
        for y in(2.2,3.7): win(sx*4.52,y,5.35,sx*F)
        win(sx*3.4,.74,5.35,0)
    # the big sign
    sg=glow('signface','fbf3ee',.9); signbox(0,-4.35,4.55,6.0,1.25,.34,sg,'pinkb'); text("DOM'S",mt('pinkb'),-1.75,-4.56,4.55,.78,F,0,.045); text('CROWN',mt('navy'),.20,-4.555,4.72,.24,F,0,.02); text('CORNER',mt('navy'),.20,-4.555,4.42,.22,F,0,.02); text('STEAKS',mt('pinkb'),1.85,-4.56,4.55,.60,F,0,.045)
    [tube(mt('steeld'),[(x,-4.3,3.4),(x,-4.3,4.0)],.04,8) for x in(-2.5,2.5)]; [tube(mt('steeld'),[(x,-4.2,5.1),(x,-1.9,3.8)],.03,8) for x in(-2.4,0,2.4)]
    crown(0,-4.35,5.24,1.15)
    signbox(6.6,-3.55,4.75,1.7,2.0,.28,sg,'redp',.76); text("DOM'S",mt('pinkb'),6.6+.146*.69+.0,-3.55-.146*.725-.02,5.32,.42,F,.76,.02); text('STEAKS',mt('pinkb'),6.71,-3.665,4.92,.36,F,.76,.02); text('OPEN 24 HRS',mt('navy'),6.71,-3.665,4.10,.20,F,.76,.02)
    c,s=math.cos(.76),math.sin(.76)
    for i in range(12):
        for j in range(2):
            if (i+j)%2: a=-.78+i*.142; B('blackp',6.6+a*c+s*.158,-3.55+a*s-c*.158,4.42+j*.142,.142,.012,.142,.002,rz=.76)
    [tube(mt('steeld'),[(6.6+a*c,-3.55+a*s,3.4),(6.6+a*c,-3.55+a*s,3.9)],.04,8) for a in(-.5,.5)]
    for x,y,r in((-5.3,-2.3,.0),(-2.2,-3.0,0),(2.2,-3.0,0),(5.3,-2.3,0),(-6.0,1.4,F),(6.0,1.4,F)): picnic(x,y,r)
    for x in(-3.9,3.9): lathe(mt('redp'),[(.27,.09),(.29,.12),(.29,.92),(.31,.94),(.31,1.0),(.16,1.13),(.001,1.14)],x,-4.45,0,1,28).rotation_euler=(F,0,0)
def jawnmart():
    # building y 4..17, lot y -18..4
    flat(mt('asph'),[(-14,-18),(14,-18),(14,1.2),(-14,1.2)],-.02,.035); flat(mt('conc'),[(-14,1.2),(14,1.2),(14,4.4),(-14,4.4)],0,.15)
    for x in range(-12,13,3): B('paintw',x,-1.9,.038,.11,5.4,.008,.002)
    for x in range(-12,12,3):
        if x!=0: B('conc',x+1.5,.35,.10,1.8,.16,.13,.03)
    B('paintb',1.5,-1.9,.037,2.8,5.2,.006,.002); 
    for x in(-10.5,-8.8,-7.1,-3.2,-1.7,1.7,3.2,7.1,8.8,10.5): lathe(mt('whitep'),[(.115,.15),(.115,1.02),(.10,1.09),(.06,1.14),(.001,1.155)],x,1.65,0,1,24).rotation_euler=(F,0,0)
    fl=mt('floort'); flat(fl,[(-13,4.4),(13,4.4),(13,17),(-13,17)],0,.155)
    st='cream'
    B(st,0,16.9,2.2,26,.2,4.1); [B(st,sx*12.9,10.6,2.2,.2,12.8,4.1) for sx in(-1,1)]; B('whitet',0,10.6,4.32,25.6,12.6,.06)
    # front: stone base, piers, glass bays, door in the middle
    piers=[-12.9,-9.4,-5.9,-2.3,2.3,5.9,9.4,12.9]
    for x in piers: B('whitet',x,4.3,2.25,.42,.42,4.2,.02); B('whitet',x,4.3,.35,.56,.56,.42,.03)
    random.seed(9)
    for a,b in zip(piers,piers[1:]):
        if a==-2.3: continue
        w=b-a-.42; cx=(a+b)/2; z=.15
        for r in range(4):
            x=a+.21
            while x<b-.215: q=min(b-.21-x,.26+random.random()*.34); B(random.choice(('stoneb','stonec')),x+q/2,4.3,z+.105,q-.012,.30+random.random()*.05,.20,.02); x+=q
            z+=.205
        B('whitet',cx,4.27,1.0,w,.42,.07,.01); B('paneg',cx,4.32,2.0,w,.02,1.94,.003); [B('steeld',cx+k*w/3,4.32,2.0,.05,.09,1.95,.006) for k in(-1.5,-.5,.5,1.5)]; B('steeld',cx,4.32,2.98,w,.10,.06,.006)
    B('paneg',-1.75,4.32,1.55,.72,.02,2.8,.003); B('paneg',1.75,4.32,1.55,.72,.02,2.8,.003); [B('steeld',x,4.32,1.6,.07,.12,2.9,.008) for x in(-2.1,-1.38,1.38,2.1)]; B('steeld',0,4.32,2.45,4.2,.12,.09,.008); B('paneg',0,4.32,2.74,4.1,.02,.5,.003); B('steeld',0,4.32,3.0,4.2,.12,.07,.008)
    for sx in(-1,1): # open door leaves
        B('steeld',sx*1.34,3.75,1.30,.05,1.05,2.26,.01); B('paneg',sx*1.34,3.75,1.35,.02,.90,1.95,.003); tube(mt('steel'),[(sx*1.26,3.35,.95),(sx*1.26,3.35,1.55)],.014,8)
    B(st,0,4.3,3.72,25.6,.36,1.35,.02); B('whitet',0,4.24,3.06,26,.52,.16,.02); B('whitet',0,4.2,4.46,26.4,.62,.2,.03)
    # inside skins: painted walls and a tiled ceiling that take the light of the strips
    iw=glow('storewall','77746a'); B(iw,0,16.78,2.2,25.6,.03,4.1,.004); [B(iw,sx*12.78,10.6,2.2,.03,12.4,4.1,.004) for sx in(-1,1)]; ic=glow('storeceil','6b6b68'); B(ic,0,10.6,4.27,25.5,12.4,.03,.004)
    for i in range(1,42): B('steel',-12.75+i*.61,10.6,4.252,.022,12.4,.008,.002,seg=1)
    for i in range(1,20): B('steel',0,4.5+i*.61,4.252,25.5,.022,.008,.002,seg=1)
    # main hipped roof and the big front gable
    mesho([(-13.5,3.7,4.55),(13.5,3.7,4.55),(13.5,17.4,4.55),(-13.5,17.4,4.55),(-8,10.5,7.4),(8,10.5,7.4)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],mt('roofm'),False)
    for i in range(55):
        x=-13.4+i*.496; t=max(.02,min(1,(13.5-abs(x))/5.5)); tube(mt('roofm'),[(x,3.7,4.57),(x,3.7+6.8*t,4.57+2.85*t)],.018,6)
    G=6.1; mesho([(-G,3.55,4.4),(G,3.55,4.4),(0,3.55,8.0),(-G,3.9,4.4),(G,3.9,4.4),(0,3.9,8.0)],[(0,1,2),(3,5,4),(0,3,4,1)],mt(st),False)
    mesho([(-G-.5,3.1,4.25),(0,3.1,8.18),(G+.5,3.1,4.25),(-G-.5,9.5,4.25),(0,9.5,8.18),(G+.5,9.5,4.25),(-G-.5,3.1,4.43),(0,3.1,8.38),(G+.5,3.1,4.43),(-G-.5,9.5,4.43),(0,9.5,8.38),(G+.5,9.5,4.43)],[(0,1,4,3),(1,2,5,4),(6,9,10,7),(7,10,11,8),(0,6,7,1),(1,7,8,2)],mt('roofm'),False)
    for sx in(-1,1): tube(mt('whitet'),[(sx*(G+.5),3.08,4.32),(0,3.08,8.26)],.10,8)
    tube(mt('whitet'),[(math.cos(a/24*math.pi)*1.75,3.5,5.15+math.sin(a/24*math.pi)*1.75) for a in range(25)],.07,8); B('whitet',0,3.5,5.12,3.7,.12,.14,.02)
    # the pretzel over the door, and the name
    pz=[(-.55,-.52),(-.30,-.62),(.05,-.30),(.42,.12),(.86,.36),(.98,-.05),(.70,-.42),(.0,-.55),(-.70,-.42),(-.98,-.05),(-.86,.36),(-.42,.12),(-.05,-.30),(.30,-.62),(.55,-.52)]; tube(mt('bun'),smoothpath([(a*.95,3.42-.05*math.sin(i*1.4),5.98+b*.95) for i,(a,b) in enumerate(pz)],6),.13,12)
    random.seed(2); [ball(mt('whitep'),(random.random()-.5)*1.7,3.29,5.7+random.random()*.6,.022,.015,.022,1) for _ in range(14)]
    sf=glow('signlit','f6f4ee',.8); B(sf,0,4.05,3.80,5.6,.12,1.0,.03); text('JAWNMART',glow('letters','e4661b',1.0),0,3.97,3.80,.82,F,0,.07)
    text('1401',mt('whitep'),0,4.25,2.74,.30,F,0,.01)
    for x,l in((-7.65,('2 FOR 5','SOFT','PRETZELS')),(7.65,('HOAGIES','COFFEE','GAS & GO')),(11.15,('ICE','COLD','DRINKS'))): B('paperw',x,4.24,2.05,1.1,.012,1.35,.003); [text(t,mt('orange' if i==0 else 'navy'),x,4.228,2.42-i*.34,.24 if len(t)<8 else .185,F,0,.004) for i,t in enumerate(l)]
    for x in(-4.2,4.2,10.9): B('blackp',x,3.6,.62,.62,.62,.94,.05); B('blackp',x,3.6,1.18,.66,.66,.24,.06); B('steeld',x,3.27,1.18,.34,.03,.14,.01)
    # inside: tiled floor lines, aisles, cooler wall, counter, coffee bar, strip lights
    for i in range(1,43): B('conc',-13+i*.61,10.7,.156,.008,12.4,.004,.001)
    for i in range(1,21): B('conc',0,4.4+i*.61,.156,25.6,.008,.004,.001)
    ls=glow('storelight','fffaf0',2); [B(ls,x,y,4.24,2.3,.28,.06,.01) for x in(-9.5,-5,0,5,9.5) for y in(6.4,9.6,12.8)]
    P=['p1','p2','p3','p4','p5','p6']
    def goods(x,y,z,w,rz,dep=.22):
        c,s=math.cos(rz),math.sin(rz); a=-w/2+.05
        while a<w/2-.08: q=.10+random.random()*.13; h=.14+random.random()*.16; B(random.choice(P),x+(a+q/2)*c,y+(a+q/2)*s,z+h/2,q-.012,dep,h,.006,rz=rz,seg=1); a+=q+(.0 if random.random()<.85 else .1)
    for ax in(-9.2,-6.2,-3.2):
        B('steeld',ax,10.2,.30,.9,5.6,.20,.02); B('whitet',ax,10.2,.95,.05,5.6,1.2,.01)
        for z in(.42,.80,1.18):
            for sd in(-1,1): B('whitet',ax+sd*.24,10.2,z-.015,.42,5.6,.03,.005); goods(ax+sd*.24,10.2,z,5.5,F)
        B('orange',ax,7.36,1.66,.8,.03,.26,.01)
    for i in range(9):
        x=-11.6+i*1.5; B('steeld',x,16.35,1.35,1.46,.9,2.35,.02)if False else None; B('blackp',x,16.7,1.35,1.44,.08,2.2,.01); [B('steel',x+k*.73,16.05,1.3,.06,.08,2.3,.01) for k in(-1,1)]; B('steel',x,16.05,2.48,1.5,.10,.12,.01); B('paneg',x,16.04,1.32,1.38,.012,2.2,.002); B(glow('coolerlight','eaf6ff',1.5),x,16.2,2.38,1.3,.05,.04,.005)
        for z in(.30,.80,1.30,1.80):
            B('steel',x,16.4,z,1.38,.5,.02,.004)
            for k in range(9): lathe(mt(P[(i+int(z*2)+k//5)%6]),[(.056,0),(.058,.20),(.022,.29),(.001,.315)],x-.60+k*.15,16.25,z+.012,1,8).rotation_euler=(F,0,0)
    B('woodc',7.0,8.2,.62,5.0,.8,.92,.03); B('whitet',7.0,8.2,1.11,5.2,.95,.06,.02); B('orange',7.0,7.79,.72,5.0,.02,.16,.004)
    for x in(5.8,8.2): B('blackp',x,8.1,1.34,.40,.05,.30,.02,rx=-.25); B('blackp',x,8.15,1.17,.3,.26,.06,.01); B('steeld',x+.5,8.05,1.18,.16,.2,.1,.01)
    for z in(1.0,1.45,1.9,2.35): B('whitet',9.0,12.4,z,6.6,.4,.03,.005); goods(9.0,12.4,z+.015,6.5,0)
    B('steeld',9.0,12.65,1.45,6.7,.06,2.4,.01)
    B('woodc',11.9,6.6,.60,1.0,3.6,.90,.03); B('whitet',11.9,6.6,1.08,1.05,3.7,.05,.02)
    for i in range(4): B('steel',12.0,5.3+i*.62,1.38,.42,.36,.52,.03); B('blackp',11.78,5.3+i*.62,1.33,.03,.12,.06,.01); lathe(mt('paperw'),[(.03,0),(.042,.11),(.001,.111)],11.62,5.3+i*.62,1.11,1,14).rotation_euler=(F,0,0)
    text('HOAGIES',mt('orange'),9.0,12.60,2.75,.42,F,0,.03); text('COLD DRINKS',mt('navy'),-5.6,16.0,2.86,.42,F,0,.03)
for n in(sys.argv[1:] if sys.argv[1:]!=['none'] else []) or('steakcorner','jawnmart'):reset();MATS.clear();globals()[n]();export(n,[('',1)],ao=.7 if n=='steakcorner' else .08)
