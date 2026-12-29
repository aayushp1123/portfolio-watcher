exec(open('vehicles.py').read())
reset(); MATS.clear()
hump=curve([(-6.1,3.02),(-5.6,3.10),(-4.4,3.22),(-3.6,3.12),(-1.6,3.10),(1.5,3.13),(3.2,3.26),(4.6,3.24),(5.3,3.08),(5.95,2.98)])
def prof(x):
    e=max(0,(abs(x)-5.62)/.38); k=1-.10*e**2.2; h=hump(x); lift=.10*e**2 if x<0 else 0
    return [(1.235*k,.36+lift),(1.285*k,.80),(1.29*k,1.42),(1.275*k,2.42),(1.10*k,2.90-.03*e),(0,h-.04*e)]
def warp(x,y,z):
    if x>4.4: # raked screen
        t=(x-4.4)/1.6; q=max(0,z-1.05); return x-t*t*(q*.24+q*q*.085)
    if x<-5.2: t=(-5.2-x)/.8; q=max(0,z-1.5); return x+t*q*.10
    return x
B=Body(-6.0,6.0,prof,warp,bulge=(.16,.05),r=(0,.5,.5,.10,.30)); P=mt('busbody'); W=[(3.55,.50,.60),(-2.75,.50,.60)]
vz=lambda z:2+(z-1.42)/1.0
win=[(4.55,5.38),(2.35,3.70),(1.05,2.23),(-.25,.93),(-1.55,-.37),(-2.85,-1.67),(-4.05,-2.97),(-5.05,-4.17)]
doors=[(4.42,5.40),(-.42,.92)] # kerb side (-y): two pairs of glass doors
cut=[]; 
for a,b in win: cut.append((a+.05,b-.05,2.03,2.93,1))
kerb=[w for w in win if not any(w[0]<d[1] and w[1]>d[0] for d in doors)]
for a,b in kerb: cut.append((a+.05,b-.05,2.03,2.93,-1))
for a,b in doors: cut.append((a+.05,b-.05,.28,2.95,-1))
cutE=[(1,-.90,.90,1.72,2.98),(-1,-.0,.0,2,2.1)]
shell(B,P,.075,.09,W,cut,cutE)
def window(a,b,v0,v1,sd,split=True):
    f=lambda x,v:B.S(x,v,sd); o=dense(rrect(a,b,v0,v1,.12,.12),6); i=dense(rrect(a+.055,b-.055,v0+.055,v1-.055,.09,.09),6); ringp(B,f,o,i,mt('frame')); g=blob(B,f,dense(rrect(a+.05,b-.05,v0+.05,v1-.05,.09,.09),6),mt('glass'),.0,.0)
    if split: patch(B,f,a+.05,b-.05,v0+(v1-v0)*.70,v0+(v1-v0)*.70+.035,mt('frame'),.006,8,1)
for a,b in win: window(a,b,1.98,2.99,1,b-a>.9)
for a,b in kerb: window(a,b,1.98,2.99,-1,b-a>.9)
for a,b in doors:
    f=lambda x,v:B.S(x,v,-1); o=dense(rrect(a-.03,b+.03,.12,3.0,.06,.06),10); i=dense(rrect(a+.03,b-.03,.18,2.94,.05,.05),10); ringp(B,f,o,i,mt('trim')); m=(a+b)/2
    for p,q in((a+.02,m-.008),(m+.008,b-.02)):
        ringp(B,f,dense(rrect(p,q,.2,2.92,.05,.05),10),dense(rrect(p+.05,q-.05,.33,2.85,.05,.05),10),mt('frame'),di=.0); blob(B,f,dense(rrect(p+.045,q-.045,.32,2.86,.05,.05),10),mt('glass'),.0,.0)
        y=-1.24; tube(mt('chrome'),[(p+(.09 if p>m else q-p-.09),y+.06,.95),(p+(.09 if p>m else q-p-.09),y+.09,1.0),(p+(.09 if p>m else q-p-.09),y+.09,1.75),(p+(.09 if p>m else q-p-.09),y+.06,1.8)],.014)
fe=lambda q,v:B.E(1,q,v); re=lambda q,v:B.E(-1,q,v)
# front: one big screen with the sign glass above it, all in one black frame
o=dense(rrect(-.985,.985,1.66,3.62,.10,.16),10); i=dense(rrect(-.925,.925,1.74,2.97,.08,.12),10)
ringp(B,fe,dense(rrect(-.985,.985,1.66,3.04,.10,.10),10),i,mt('frame')); blob(B,fe,dense(rrect(-.93,.93,1.735,2.975,.08,.12),10),mt('glass'),.0,.0)
patch(B,fe,-.97,.97,2.99,3.62,mt('frame'),.006,16,6); patch(B,fe,-.86,.86,3.06,3.52,mt('glass'),.012,16,6)
# lower front: colour band, lettering plate, lamps, bumper, bike rack
patch(B,fe,-1,1,1.06,1.52,mt('busblue'),.004,20,5); 
for sd in(1,-1): patch(B,lambda x,v:B.S(x,v,sd),5.1,6.0,1.06,1.52,mt('busblue'),.004,8,5)
patch(B,fe,-.42,.42,1.06,1.52,mt('busred'),.007,10,5)
xf=B.E(1,0,1.3)[0]+.012; text('PHLY',mt('white'),xf,0,1.03,.19,math.pi/2,math.pi/2)
for s in(1,-1):
    blob(B,fe,rrect(min(s*.60,s*.78),max(s*.60,s*.78),1.12,1.42,.08,.13),mt('headlight'),.01,.025); blob(B,fe,rrect(min(s*.81,s*.95),max(s*.81,s*.95),1.14,1.40,.06,.12),mt('signal'),.01,.02); patch(B,fe,min(s*.57,s*.98),max(s*.57,s*.98),1.07,1.47,mt('trim'),.0055,6,4)
    soft(mt('trim'),5.9,s*1.16,.47,.5,.26,.34,.07,rz=-s*.35)
soft(mt('trim'),6.13,0,.47,.24,2.2,.34,.08); soft(mt('black'),6.255,0,.47,.02,2.0,.07,.01); soft(mt('plate'),6.262,0,.60,.01,.32,.12,.004)
for z in(.80,.97): tube(mt('chrome'),smoothpath([(6.2,-.62,z),(6.42,-.60,z),(6.46,0,z),(6.42,.60,z),(6.2,.62,z)]),.014)
for y in(-.45,-.15,.15,.45): tube(mt('chrome'),smoothpath([(6.2,y,.62),(6.44,y,.70),(6.47,y,.99),(6.44,y,1.12)]),.011)
for y in(-.16,.16): tube(mt('steelx') if 0 else mt('chrome'),[(6.18,y,.5),(6.3,y,.72)],.018)
for s,y in((1,.05),(-1,-.75)): # wipers
    p=[B.off(fe,q,v,.03) for q,v in((y,1.70),(y+.32,1.95),(y+.62,2.12))]; tube(mt('black'),p,.012); tube(mt('black'),[B.off(fe,y+.42,1.86,.022),B.off(fe,y+.72,2.42,.022)],.010)
# mirrors
tube(mt('trim'),smoothpath([(5.72,1.18,2.45),(5.95,1.42,2.52),(6.12,1.50,2.40),(6.12,1.50,2.28)]),.018); soft(mt('trim'),6.12,1.50,2.08,.13,.24,.40,.06); soft(mt('chrome'),6.05,1.50,2.08,.02,.19,.33,.03)
tube(mt('trim'),smoothpath([(5.7,-1.2,1.36),(5.85,-1.38,1.42),(5.92,-1.42,1.6)]),.018); soft(mt('trim'),5.92,-1.43,1.80,.13,.22,.42,.06); soft(mt('chrome'),5.85,-1.43,1.80,.02,.17,.35,.03)
# roof stripe, side lettering and the made-up keystone mark
n=26
for sd in(1,-1):
    f=lambda x,v:B.S(x,v,sd)
    for k in range(n): a=5.55-(11.3)*k/n; patch(B,f,a-11.3/n-.002,a,3.18,3.66,grad(k,n),.004,3,5)
    q=[B.off(f,x,3.42,.011) for x in(3.6,2.2)]; m=(q[0]+q[1])/2; nrm=B.off(f,2.9,3.42,.1)-B.off(f,2.9,3.42,0); rx=math.atan2(abs(nrm[1]),nrm[2]); text('PHLY TRANSIT',mt('white'),m[0],m[1],m[2],.235,rx,0 if sd<0 else math.pi)
    text('8215',mt('black'),-5.0*1,sd*1.292,1.22,.11,math.pi/2,0 if sd<0 else math.pi)
    c=B.off(f,4.15,3.42,.012); k=.14; e1=np.array((-sd,0,0.));e2=B.off(f,4.15,3.6,.012)-B.off(f,4.15,3.24,.012);e2/=np.linalg.norm(e2); key=[(-.55,-1),(.55,-1),(1,.45),(.7,.45),(.7,.9),(-.7,.9),(-.7,.45),(-1,.45)]; outward(mesho([c+(e1*a+e2*b)*k*.9 for a,b in key],[list(range(8))],mt('white'),False),5)
    # shut lines, access doors, marker lamps, skirt rail
    for x in(-5.35,-4.15,-1.6,-.35,.95,2.3,4.42): seam(B,f,path((x,.05),(x,1.94)))
    seam(B,f,path((-5.9,1.0),(-3.5,1.0),n=20)); seam(B,f,path((-2.0,1.0),(2.85,1.0),n=30)); seam(B,f,path((4.25,1.0),(5.6,1.0)))
    for x in(-4.8,-1.2,.3,4.7): seam(B,f,path((x,.15),(x+.42,.15),(x+.42,.85),(x,.85),(x,.15),n=6),.004)
    for x in(5.0,0.2,-5.2): blob(B,f,rrect(x-.06,x+.06,1.62,1.70,.03,.03),mt('signal'),.004,.01)
    blob(B,f,rrect(5.25,5.38,3.32,3.44,.03,.03),mt('signal'),.008,.014)
    for x in np.arange(-5.7,-5.2,.045): patch(B,f,x,x+.022,2.35,2.95,mt('black'),.003,1,4)
# back: engine louvres, lamps, sign
patch(B,re,-.72,.72,.55,1.75,mt('trim'),.004,8,8)
for k in range(12): v=.62+k*.092; patch(B,re,-.66,.66,v,v+.05,mt('black'),.016,6,1,.01)
patch(B,re,-.80,.80,2.05,2.72,mt('frame'),.004,10,4); patch(B,re,-.74,.74,2.10,2.66,mt('glass'),.01,10,4); patch(B,re,-.5,.5,2.80,2.97,mt('frame'),.008,8,2)
for s in(1,-1):
    for v,m in((1.10,'taillight'),(1.42,'signal'),(1.74,'taillight'),(2.9,'taillight')): blob(B,re,rrect(min(s*.80,s*.93),max(s*.80,s*.93),v,v+.2,.05,.09),mt(m),.006,.02)
    soft(mt('trim'),-5.95,s*1.1,.47,.35,.24,.26,.06)
soft(mt('trim'),-6.08,0,.47,.18,2.15,.26,.06); soft(mt('plate'),-6.175,.0,.62,.01,.32,.15,.004)
# roof gear
soft(mt('busbody'),3.9,0,3.15,2.0,1.45,.32,.14,ry=.02,seg=5); soft(mt('busbody'),-4.4,0,3.12,2.0,1.55,.36,.15,seg=5); soft(mt('trim'),-4.4,0,3.297,1.1,1.0,.03,.012)
for i in range(9): soft(mt('black'),-4.85+i*.11,0,3.315,.03,.9,.012,.004)
for y in(-.5,-.25,0,.25,.5): ball(mt('signal'),5.02,y,3.175-abs(y)*.05,.05,.05,.03)
cyl(mt('trim'),4.6,.55,3.32,.05,.05); ball(mt('signal'),4.6,.55,3.37,.05,.05,.07); soft(mt('trim'),0,.0,3.12,.6,.6,.05,.02)
# inside: floor, lit ceiling, seats, poles, cab
box(mt('interior'),0,0,.62,11.3,2.3,.05); box(mt('cream'),0,0,2.80,11.0,2.0,.03)
for y in(-.72,.72): box(mt('glow'),-.1,y,2.76,10.2,.13,.03)
for x in(-5.0,-4.2,-3.4,-2.6,-1.8,1.5,2.3): 
    for y in(.62,1.02): soft(mt('seat'),x,y,1.08,.42,.38,.07,.03); soft(mt('seat'),x-.2,y,1.40,.07,.38,.62,.03,ry=-.12)
    if x not in(1.5,): 
        for y in(-.62,-1.02): soft(mt('seat'),x,y,1.08,.42,.38,.07,.03); soft(mt('seat'),x-.2,y,1.40,.07,.38,.62,.03,ry=-.12)
for x in(-4.6,-3,-1.1,1.1,2.8,4.2):
    for y in(-.42,.42): cyl(mt('pole'),x,y,1.7,.017,2.15,8)
for y in(-.5,.5): tube(mt('pole'),[(-5.2,y,2.45),(4.2,y,2.45)],.016)
box(mt('interior'),4.35,.75,1.35,.05,1.0,1.4); soft(mt('interior'),4.85,.62,1.18,.5,.5,.12,.05); soft(mt('interior'),4.6,.62,1.6,.12,.5,.8,.05,ry=-.12); soft(mt('interior'),5.55,.3,1.28,.45,1.9,.35,.12); ring(mt('black'),5.25,.62,1.52,.21,.018,rx=.0); soft(mt('interior'),4.95,-.32,1.2,.25,.25,1.1,.04)
for x,z,_ in W:
    for sd in(1,-1): wheel(x,sd*1.10,.50,sd,.30,2)
export('bus',[('',.45),('_lo',.07)],ao=1.0)
