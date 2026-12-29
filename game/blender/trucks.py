exec(open('vehicles.py').read())
def cab(x0,x1,top,W=1.10,z0=.42): # a rounded cab with a sloped screen, side glass and mirrors
    prof=lambda x:(lambda e:[(W*(1-.10*e)*.98,z0),(W*(1-.08*e),.9),(W*(1-.08*e),1.45),(W*(1-.09*e)*.985,1.62),(W*(1-.10*e)*.86,top-.12-.05*e),(0,top-.03*e)])(max(0,(x-(x1-.38))/.38)**2.2)
    warp=lambda x,y,z:x-(max(0,z-1.35)*.30+max(0,z-1.35)**2*.05)*max(0,min(1,(x-(x1-.9))/.9))**1.5
    B=Body(x0,x1,prof,warp,bulge=(.10,.0),r=(0,.5,.4,.12,.24)); a,b=x0+.42,x1-.42
    P=mt('paint'); shell(B,P,.07,.09,[(x1-.95,.45,.55)],[(a,b,3.12,3.80)],[(1,-.86,.86,3.05,3.80),(-1,0,0,0,0)])
    fe=lambda q,v:B.E(1,q,v); g,F=mt('glass'),mt('frame'); patch(B,fe,-.86,.86,3.05,3.80,g,-.004,14,8); ringp(B,fe,dense(rrect(-.92,.92,2.98,3.88,.08,.1),8),dense(rrect(-.83,.83,3.08,3.77,.07,.09),8),F)
    for sd in(1,-1):
        f=lambda x,v:B.S(x,v,sd); patch(B,f,a,b,3.12,3.80,g,-.004,8,5); ringp(B,f,dense(rrect(a-.04,b+.04,3.06,3.86,.08,.09),6),dense(rrect(a+.02,b-.02,3.15,3.77,.06,.08),6),F)
        seam(B,f,path((a-.08,.1),(a-.08,3.95),(b+.07,3.95),(b+.07,1.2),(b-.02,.1),n=12)); soft(mt('chrome'),*B.off(f,a+.12,2.5,.02),.18,.02,.03,.009)
        c=B.S(b+.02,3.2,sd); tube(mt('trim'),smoothpath([(c[0],c[1],2.35),(c[0]+.16,sd*1.36,2.42),(c[0]+.18,sd*1.40,2.2),(c[0]+.18,sd*1.40,1.62),(c[0],c[1],1.55)]),.014); soft(mt('trim'),c[0]+.18,sd*1.40,1.98,.09,.20,.44,.04); soft(mt('chrome'),c[0]+.132,sd*1.40,1.98,.01,.16,.38,.03)
        blob(B,fe,rrect(min(sd*.62,sd*.96),max(sd*.62,sd*.96),1.05,1.75,.07,.16),mt('trim'),.004,.0); blob(B,fe,rrect(min(sd*.65,sd*.88),max(sd*.65,sd*.88),1.12,1.66,.06,.14),mt('headlight'),.01,.02); blob(B,fe,rrect(min(sd*.89,sd*.95),max(sd*.89,sd*.95),1.12,1.66,.02,.1),mt('signal'),.01,.012)
        soft(mt('trim'),x1-.95+.0,sd*(W-.10),.40,.6,.2,.06,.02); wheel(x1-.95,sd*(W-.16),.45,sd,.27,2)
    blob(B,fe,dense(rrect(-.55,.55,.95,2.35,.06,.12),6),mt('black'),.004,.0)
    for i in range(6): patch(B,fe,-.52,.52,1.1+i*.21,1.18+i*.21,mt('chrome') if i%2 else mt('trim'),.016,10,1,.008)
    soft(mt('trim'),x1+.10,0,.52,.24,2.1*W/1.1,.30,.08); soft(mt('plate'),x1+.225,0,.52,.01,.31,.155,.005)
    for s_ in(1,-1): tube(mt('black'),[B.off(fe,s_*.1-.1,3.07,.03),B.off(fe,s_*.1+.45,3.30,.025)],.010)
    for y in(-.4,0,.4): ball(mt('signal'),x1-.62,y,top+.01,.05,.04,.03)
    seatrow(x0+.75,1.05,(.45,-.45)); soft(mt('interior'),x1-.62,0,1.42,.4,1.8,.26,.08); o=ring(mt('black'),x1-.92,.45,1.52,.21,.016); o.rotation_euler=(0,-.7,0); box(mt('black'),(x0+x1)/2,0,.46,x1-x0-.1,1.9,.04)
def frame(x0,x1):
    for y in(-.42,.42): box(mt('black'),(x0+x1)/2,y,.62,x1-x0,.09,.2)
def rear(x,W=1.12):
    for sd in(1,-1):
        for i,m in enumerate(('taillight','signal','taillight')): cyl(mt(m),x-.02,sd*(W-.14-i*.13),.66,.05,.04,14,ry=math.pi/2)
    soft(mt('trim'),x+.02,0,.5,.08,2*W-.1,.14,.03); soft(mt('plate'),x-.025,0,.66,.01,.31,.155,.004)
def boxtruck():
    cab(1.75,3.55,2.42); frame(-3.5,2.4); P=mt('paint'); L,H,W=5.3,2.55,1.16; x=-.92
    soft(P,x,0,.86+H/2,L,2*W,H,.05)
    for sd in(1,-1):
        for i in range(26): box(P,x-L/2+.2+i*(L-.4)/25,sd*(W+.004),.86+H/2,.03,.012,H-.24)
        for z in(.93,.86+H-.06): box(mt('chrome'),x,sd*(W+.006),z,L-.06,.016,.07)
        for i in range(5): box(mt('signal'),x-L/2+.3+i*1.15,sd*(W+.016),.93,.09,.01,.035)
        soft(mt('trim'),.6,sd*.86,.52,.9,.3,.34,.05); wheel(-2.35,sd*(1.10-.14),.45,sd,.27,2); wheel(-2.35,sd*(1.10-.44),.45,sd,.27,2)
        box(mt('black'),-2.35,sd*.96,1.0,1.15,.36,.03); box(mt('black'),-2.98,sd*.96,.55,.02,.3,.6)
    for i in range(9): box(mt('cream'),x-L/2-.012,0,1.0+i*.265,.02,2*W-.24,.25)
    for y in(-1,1): box(mt('chrome'),x-L/2-.02,y*(W-.06),.86+H/2,.03,.08,H-.1)
    box(mt('chrome'),x-L/2-.04,0,1.02,.03,.5,.05); rear(x-L/2-.03)
def garbage():
    cab(2.3,4.0,2.55,1.14); frame(-3.7,3); P=mt('paint')
    prof=lambda x:[(1.12,.95),(1.22,1.3),(1.24,2.1),(1.2,2.7),(1.0,3.0),(0,3.12)]
    B=Body(-2.6,2.05,prof,bulge=(.0,.0),r=(0,.4,.5,.4,.4)); shell(B,P,.2,.14)
    for x in(-2.3,-1.4,-.5,.4,1.3,1.95):
        for sd in(1,-1): tube(P,[B.off(lambda a,v:B.S(a,v,sd),x,v,.02) for v in np.linspace(.05,4.98,22)],.045,6)
    prof2=lambda x:(lambda t:[(1.14,.72+.0*t),(1.22,1.2),(1.23,1.8),(1.2,2.5-.55*t),(1.0,2.95-.75*t),(0,3.05-.8*t)])(max(0,min(1,(-2.6-x)/1.35)))
    H=Body(-3.95,-2.6,prof2,bulge=(.0,.0),r=(0,.4,.5,.4,.4)); shell(H,P,.12,.14,cutE=[(-1,-.80,.80,.9,2.9)]); re=lambda q,v:H.E(-1,q,v); ringp(H,re,dense(rrect(-.86,.86,.82,2.98,.06,.1),8),dense(rrect(-.78,.78,.93,2.87,.06,.1),8),mt('yellow'))
    box(mt('black'),-3.2,0,1.5,1.3,1.9,1.3); o=box(mt('trim'),-3.72,0,1.65,.05,1.86,1.0,ry=.5)
    for y in(-.55,-.1,.35,.65): ball(mt('black'),-3.75,y,1.18,.22,.24,.2)
    for sd in(1,-1):
        tube(mt('chrome'),[(-3.0,sd*1.27,1.2),(-3.7,sd*1.27,2.1)],.045); tube(mt('trim'),[(-2.6,sd*1.27,.8),(-3.2,sd*1.27,1.35)],.065); tube(mt('yellow'),smoothpath([(-3.99,sd*1.05,1.1),(-4.07,sd*1.05,1.2),(-4.07,sd*1.05,1.9),(-3.99,sd*1.05,2.0)]),.02); box(mt('trim'),-4.0,sd*.95,.62,.35,.42,.04)
        for x in(-1.35,-2.45):
            wheel(x,sd*(1.12-.14),.45,sd,.27,2); 
        box(mt('black'),-1.9,sd*.98,1.0,2.3,.38,.03)
        c=B.off(lambda a,v:B.S(a,v,sd),-.1,2.1,.05); text('PHLY SANITATION',mt('white'),c[0],c[1]+sd*.02,1.95,.30,math.pi/2,0 if sd<0 else math.pi)
    for y in(-.8,.8): ball(mt('signal'),-3.6,y,2.5,.07,.07,.08)
    rear(-4.0,1.1)
for a in sys.argv[1:]:
    reset(); MATS.clear(); {'truck':boxtruck,'garbage':garbage}[a](); export('v_'+a,[('',.5),('_mid',.14),('_lo',.02)],ao=.7)
