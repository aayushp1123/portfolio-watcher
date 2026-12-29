# Parts that tell one kind of building from another: churches, schools, hospitals, firehouses, factories, corner stores, and empty houses.
exec(open('land.py').read().split('L=sys.argv[1:]')[0])
CHK=1

C.update(ply=('9c7748',.85,0),ply2=('8a6a42',.9,0),cmu=('8f8f8a',.95,0),mortar=('6d6c68',.98,0),rust=('6b3a22',.9,.3),roll=('9aa0a4',.45,.7),bumper=('121212',.95,0),brickr=('6a2c20',.92,0),brickd=('4a2018',.92,0),limes=('b9b09c',.85,0),limed=('9b927f',.88,0),oak=('4a2a14',.6,0),glaz=('24485e',.12,.2),ruby=('8a1a1e',.15,.1),gold2=('b8862c',.3,.8),cop=('5f9a84',.7,.2),sl8=('30353b',.75,0),alu=('d6d8d8',.35,.5),alug=('2f6a4a',.45,.3),alur=('8a2a2a',.45,.3),lit=('fff2d6',.4,0),emr=('c3141a',.4,0),wht=('e9e9e4',.5,0),leaf=('2f5a2a',.95,0),leafd=('4a3a24',.95,0),pal=('8a6a42',.9,0),mach=('b3202a',.35,.2),ice=('dfe9ee',.4,.1),dkm=('1b1d1f',.4,.6),wd1=('6f2222',.55,0))
rg=random.Random(3)
def bricks(m,x0,x1,z0,z1,y,d,bw=.40,bh=.135):   # courses of real blocks, each a little out of line
    r=0; z=z0
    while z<z1-.02:
        x=x0-(bw/2 if r%2 else 0)
        while x<x1-.02:
            a=max(x0,x); b=min(x1,x+bw)
            if b-a>.04: soft(m if rg.random()<.8 else m,(a+b)/2,y+rg.uniform(-.006,.006),z+bh/2,b-a-.012,d,bh-.012,.004)
            x+=bw
        z+=bh; r+=1
def plywood(): # sheets screwed over a broken window, warped, with a strap board
    for k,(x,w) in enumerate(((-.34,.62),(.30,.66))):
        o=soft(mt('ply' if k else 'ply2'),x,-.075-.015*k,.0,w,.022,1.86,.004,ry=rg.uniform(-.012,.012),rx=rg.uniform(-.01,.012)); [soft(mt('ply2'),x-w/2+w*(i+.5)/7,-.0875-.015*k,rg.uniform(-.3,.3),.006,.003,rg.uniform(.7,1.5),.001) for i in range(7)]
        [lathe(mt('dkm'),[(.0,.004),(.012,.002),(.013,0)],x+sx*(w/2-.05),-.087-.015*k,z,1,8) for sx in(-1,1) for z in(-.8,-.3,.3,.8)]
    soft(mt('pal'),0,-.115,.28,1.42,.03,.12,.006,ry=.03)
def blockup(): # doorway walled shut with concrete block
    soft(mt('mortar'),0,-.02,1.18,1.18,.05,2.36,.002); bricks(mt('cmu'),-.59,.59,0,2.36,-.06,.10,.40,.197)
def ivy(): # dead and living creeper climbing an empty house, 2.6 m wide, 5 m tall
    for v in range(9):
        x=rg.uniform(-1.1,1.1); p=[(x,-.03,0)]
        for k in range(12): p.append((p[-1][0]+rg.uniform(-.16,.16),-.03-rg.random()*.03,p[-1][2]+rg.uniform(.25,.5)))
        tube(mt('leafd'),smoothpath(p,2),.010,5)
        for q in p:
            for i in range(9): X,Z=q[0]+rg.gauss(0,.14),max(.05,q[2]+rg.gauss(0,.16)); a=rg.random()*6.28; s=rg.uniform(.04,.085); y=-.05-rg.random()*.07; c,d=math.cos(a)*s,math.sin(a)*s; mesho([(X,y,Z),(X+c-d*.5,y-.02,Z+d+c*.5),(X+c*1.6,y-.005,Z+d*1.6),(X+c+d*.5,y-.02,Z+d-c*.5)],[[0,1,2],[0,2,3]],mt('leaf' if rg.random()<.62 else 'leafd'),False)
def metalawn(): # ribbed aluminium awning over a rowhouse door
    for i in range(12): x=-.77+i*.14; o=soft(mt('alu' if i%2 else 'alug'),x,-.52,.22,.135,1.12,.018,.004,rx=.42); soft(mt('alu' if i%2 else 'alug'),x,-1.04,-.10,.132,.014,.16,.004)
    [bar(mt('alu'),(x,-.02,-.35),(x,-.98,-.02),.022) for x in(-.80,.80)]; soft(mt('alu'),0,-.03,.46,1.72,.06,.05,.01)
def dish(): # satellite dish on a wall arm
    o=lathe(mt('contw'),[(.0,.0),(.12,.012),(.22,.045),(.29,.085),(.30,.09),(.22,.055),(.0,.01)],0,-.34,.12,1,26); o.rotation_euler=(math.radians(65),0,.4); tube(mt('gsteel'),smoothpath([(0,0,-.2),(0,-.20,-.2),(0,-.30,.08)]),.018,8); tube(mt('gsteel'),[(0,-.33,.02),(.16,-.62,.16)],.009,6); soft(mt('dkm'),.17,-.64,.17,.06,.10,.05,.01)
def steelsash(): # factory window: a wall of small panes, one vent open, one cracked out
    W,H=2.3,2.5; soft(mt('limes'),0,-.06,-H/2-.06,W+.2,.20,.12,.01); soft(mt('brickd'),0,-.04,H/2+.10,W+.2,.12,.22,.01)
    for i in range(7): soft(mt('dkm'),-W/2+i*W/6,-.03,0,.034,.06,H,.004)
    for j in range(7): soft(mt('dkm'),0,-.03,-H/2+j*H/6,W,.06,.034,.004)
    for i in range(6):
        for j in range(6):
            if rg.random()<.10: continue
            soft(mt('glaz'),-W/2+(i+.5)*W/6,-.012,-H/2+(j+.5)*H/6,W/6-.03,.008,H/6-.03,.001,rx=rg.uniform(-.02,.02),rz=rg.uniform(-.02,.02))
    o=soft(mt('dkm'),0,-.17,.62,W/3,.03,.05,.004); [soft(mt('dkm'),x,-.12,.45,.03,.20,.44,.004,rx=-.3) for x in(-W/6,W/6)]
def dock(): # truck dock: roll-up door, dented slats, bumpers, steel edge, light and numbers board
    soft(mt('cmu'),0,-.55,.55,3.6,1.1,1.1,.02); soft(mt('dkm'),0,-1.10,1.02,3.6,.04,.16,.006); [soft(mt('bumper'),x,-1.16,.80,.26,.12,.5,.03) for x in(-1.2,1.2)]; [soft(mt('roll'),0,-.05-.008*(i%2),1.12+i*.115,2.7,.05,.108,.018) for i in range(24)]
    for x in(-1.42,1.42): soft(mt('dkm'),x,-.07,2.55,.14,.14,2.9,.01)
    soft(mt('roll'),0,-.20,4.08,3.0,.42,.42,.06); soft(mt('wht'),0,-.10,4.55,.7,.04,.42,.01); [soft(mt('cmu'),1.75+.0,-1.0+.3*k,.14+.19*k,.55,.32,.28+.0*k,.01) for k in range(4)]
def stack(): # brick smokestack, 24 m, iron bands
    lathe(mt('brickr'),[(1.7,0),(1.7,2.2),(1.5,2.3),(1.05,22.2),(1.25,22.5),(1.32,23.2),(1.18,24.0),(.8,24.0),(.8,20)],0,0,0,1,28).rotation_euler=(math.pi/2,0,0); [ring(mt('rust'),0,0,z,1.52-(z-2.3)*.0225,.035,rx=0) for z in range(4,22,3)]; [soft(mt('dkm'),0,-1.56+(k*.34)*.0225,2.6+k*.34,.42,.05,.03,.004) for k in range(56)]
def gatehouse(): # hospital emergency canopy with lit board, sliding glass doors and bollards
    soft(mt('wht'),0,-3.2,3.75,9,6.6,.55,.08); soft(mt('emr'),0,-6.54,3.75,9.02,.06,.40,.01); soft(mt('lit'),0,-3.2,3.46,7.6,5.4,.03,.01)
    for x in(-3.9,3.9): lathe(mt('wht'),[(.42,0),(.42,.3),(.28,.4),(.28,3.45)],x,-5.6,0,1,24).rotation_euler=(math.pi/2,0,0)
    soft(mt('dkm'),0,-.10,2.78,4.6,.22,.24,.02); [soft(mt('alu'),x,-.10,1.35,.09,.16,2.7,.01) for x in(-2.25,-1.12,0,1.12,2.25)]; [soft(mt('glaz'),x,-.09,1.36,1.02,.03,2.55,.004) for x in(-1.69,-.56,.56,1.69)]; [soft(mt('alu'),x,-.16,1.1,.05,.06,.5,.01) for x in(-.12,.12)]; soft(mt('dkm'),0,-1.0,.012,3.6,1.5,.024,.004)
    for x in(-2.9,-1.5,1.5,2.9): lathe(mt('yellow'),[(.10,0),(.10,.95),(.06,1.03),(.0,1.05)],x,-6.2,0,1,18).rotation_euler=(math.pi/2,0,0)
    for x in(-4.0,4.0): soft(mt('emr'),x,-.12,1.9,.62,.10,.62,.03); soft(mt('wht'),x,-.18,1.9,.40,.03,.13,.006); soft(mt('wht'),x,-.18,1.9,.13,.03,.40,.006)
def schoolentry(): # carved stone school doorway: steps, three pairs of oak doors, transoms, pediment, lamps, flagpole
    s,d=mt('limes'),mt('limed'); [soft(s,0,-.35-.34*(4-k),.075+k*.15,7.0-.0*k,.9+.68*(4-k),.15,.012) for k in range(5)]
    for x in(-3.15,-1.12,1.12,3.15): soft(s,x,-.34,2.55,.48,.56,3.6,.02); soft(d,x,-.36,.92,.60,.66,.36,.02); soft(d,x,-.36,4.28,.62,.68,.26,.02); [soft(d,x+q*.12,-.635,2.55,.05,.03,3.0,.01) for q in(-1,0,1)]
    soft(s,0,-.34,4.78,7.1,.74,.76,.03); soft(d,0,-.40,5.22,7.5,.92,.16,.03); mesho([(-3.7,-.8,5.3),(3.7,-.8,5.3),(0,-.8,6.7),(-3.7,0,5.3),(3.7,0,5.3),(0,0,6.7)],[[0,1,2],[0,2,5,3],[1,4,5,2]],s,False); lathe(d,[(.0,.10),(.42,.08),(.50,.0)],0,-.80,5.82,-1,28)
    for x in(-2.13,0,2.13):
        soft(mt('glaz'),x,-.06,3.72,1.5,.03,.72,.004); [soft(mt('oak'),x+q*.38,-.09,3.72,.05,.06,.74,.006) for q in(-2,-1,0,1,2)]
        for q in(-1,1):
            soft(mt('oak'),x+q*.38,-.08,2.05,.74,.07,2.5,.01); soft(mt('glaz'),x+q*.38,-.122,2.62,.36,.012,.72,.004); [soft(mt('oak'),x+q*.38,-.125,z,.48,.03,h,.012) for z,h in((1.15,.44),(1.78,.44))]; tube(mt('gold2'),smoothpath([(x+q*.10,-.13,1.75),(x+q*.10,-.19,1.78),(x+q*.10,-.19,2.15),(x+q*.10,-.13,2.18)]),.014,8)
    for x in(-2.13,2.13)[:0]: pass
    for x in(-3.15,3.15): lathe(mt('dkm'),[(.03,0),(.05,.05),(.17,.12),(.19,.55),(.08,.70),(.0,.78)],x,-.86,3.2,1,8).rotation_euler=(math.pi/2,0,0); ball(mt('lit'),x,-.86,3.55,.12,.12,.18,3)
    lathe(mt('alu'),[(.20,0),(.20,.12),(.07,.2),(.045,9),(.10,9.05),(.0,9.25)],5.2,-3.2,0,1,16).rotation_euler=(math.pi/2,0,0)
def arch(m,x,y,z,w,h,d,t,point=1.0,n=12): # pointed arch rib
    P=[(x-w/2,y,z),(x-w/2,y,z+h)]+[(x-w/2+w/2*math.sin(math.pi/2*k/n)**1.0*1.0,y,z+h+w*.62*point*(math.sin(math.pi/2*k/n))) for k in range(1,n+1)]; P2=[(2*x-a,b,c) for a,b,c in P[::-1]][1:]; tube(m,P+P2,t,8)
def churchfront(): # stone gothic front, 11 m wide: gable, rose window, triple door, buttresses, corner spire
    s,d=mt('limed'),mt('limes'); 
    mesho([(-5,-.0,0),(5,0,0),(5,0,9),(0,0,14.5),(-5,0,9),(-5,-.7,0),(5,-.7,0),(5,-.7,9),(0,-.7,14.5),(-5,-.7,9)],[[5,6,7,8,9],[0,5,9,4],[6,1,2,7],[7,2,3,8],[8,3,4,9]],s,False)
    for i in range(24): z=.35+i*.36; w=5 if z<9 else 5*(14.5-z)/5.5; [soft(s,-w+(k+.5)*(2*w/11)+(.2 if i%2 else 0),-.71,z,2*w/11-.03,.05+rg.random()*.03,.33,.015) for k in range(11) if abs(-w+(k+.5)*(2*w/11))>1.95 or z>4.9 and not(6.1<z<10.6)]
    for q in(-1,1): o=soft(d,q*2.6,-.78,11.9,7.6,.42,.34,.03,ry=q*.832); 
    lathe(d,[(.0,0),(.30,.02),(.30,.26),(.0,.3)],0,-.75,14.6,1,12); soft(d,0,-.75,15.4,.16,.16,1.5,.02); soft(d,0,-.75,15.65,.7,.16,.16,.02)
    for r in(1.95,1.72): ring(d,0,-.82,8.35,r,.11,rx=math.pi/2)
    lathe(mt('glaz'),[(.0,.03),(1.7,.03)],0,-.72,8.35,-1,40)
    for k in range(12): a=k*math.pi/6; bar(d,(math.cos(a)*.36,-.82,8.35+math.sin(a)*.36),(math.cos(a)*1.72,-.82,8.35+math.sin(a)*1.72),.075); o=ring(d,math.cos(a+.26)*1.32,-.82,8.35+math.sin(a+.26)*1.32,.29,.035,rx=math.pi/2); lathe(mt('ruby' if k%2 else 'gold2'),[(.0,.02),(.26,.02)],math.cos(a+.26)*1.32,-.76,8.35+math.sin(a+.26)*1.32,-1,16)
    ring(d,0,-.82,8.35,.36,.06,rx=math.pi/2); [soft(d,0,-.5-.36*(3-k),.09+k*.17,5.4,1.0+.72*(3-k),.17,.015) for k in range(4)]
    for x,w,h in((0,2.0,2.9),(-2.75,1.05,2.3),(2.75,1.05,2.3)):
        for q in range(3 if x==0 else 2): arch(d,x,-.78-.10*q,.7,w+.3*q,h,.2,.10)
        for q in(-1,1): soft(mt('wd1'),x+q*w/4,-.74,.7+h/2+.1,w/2-.04,.08,h+.2,.012); [soft(mt('dkm'),x+q*w/4,-.79,.7+z,w/2-.12,.02,.07,.006) for z in(.5,h*.55,h-.2)]; ring(mt('gold2'),x+q*.10,-.81,1.75,.055,.010,rx=math.pi/2)
        mesho([(x-w/2,-.76,.7+h+.15)]+[(x-w/2+w*k/14,-.76,.7+h+.15+w*.62*math.sin(math.pi*k/14)) for k in range(1,14)]+[(x+w/2,-.76,.7+h+.15)],[list(range(15))],mt('glaz'),False)
    for x in(-5.1,5.1):
        for k,(z,dp,w) in enumerate(((0,1.5,.95),(3.4,1.2,.85),(6.6,.9,.75))): soft(s,x,-.25-dp/2,z+1.7,w,dp,3.4,.03); o=soft(d,x,-.25-dp/2-.02,z+3.4,w+.08,dp+.12,.14,.03,rx=.35)
        lathe(d,[(.42,0),(.46,.2),(.0,2.6)],x,-.6,10.2,1,4).rotation_euler=(math.pi/2,0,math.pi/4)
def steeple(): # belfry and copper spire that stands on a roof
    s,d=mt('limed'),mt('limes'); soft(s,0,0,2.2,3.4,3.4,4.4,.05); soft(d,0,0,4.5,3.8,3.8,.3,.05)
    for a in range(4):
        for q in(-1,1):
            c,t=math.cos(a*math.pi/2),math.sin(a*math.pi/2); x,y=q*1.45,-1.45; soft(s,x*c-y*t,x*t+y*c,6.3,.5,.5,3.4,.03)
        x,y=0,-1.5; [setattr(soft(mt('dkm'),x*c-y*t,x*t+y*c,5.0+k*.28,2.3,.10,.05,.01,rx=0),'rotation_euler',(.0,0,a*math.pi/2)) for k in range(9)]
    soft(d,0,0,8.1,3.9,3.9,.34,.05); lathe(mt('cop'),[(1.95,0),(1.6,.7),(.9,4.5),(.0,10.5)],0,0,8.25,1,8).rotation_euler=(math.pi/2,0,math.pi/8); lathe(mt('gold2'),[(.0,0),(.16,.12),(.0,.3)],0,0,18.7,1,14).rotation_euler=(math.pi/2,0,0); soft(mt('gold2'),0,0,19.5,.09,.09,1.3,.01); soft(mt('gold2'),0,0,19.7,.6,.09,.09,.01)
    for a in range(4): c,t=math.cos(a*math.pi/2+math.pi/4),math.sin(a*math.pi/2+math.pi/4); lathe(d,[(.26,0),(.30,.12),(.0,1.7)],c*2.45,t*2.45,8.25,1,4).rotation_euler=(math.pi/2,0,math.pi/4)
def engine(): # firehouse bay: red panelled overhead door, limestone surround, lamps, hose bib, number stone
    s=mt('limes'); [soft(s,x,-.14,2.1,.5,.36,4.2,.03) for x in(-2.15,2.15)]; soft(s,0,-.14,4.45,4.9,.40,.6,.03); soft(mt('limed'),0,-.20,4.82,5.2,.56,.14,.02); soft(mt('emr'),0,-.36,4.45,2.4,.05,.40,.01)
    for r in range(6):
        for c in range(4): X,Z=-1.41+c*.94,.35+r*.66; soft(mt('emr'),X,-.05,Z,.92,.05,.64,.008); soft(mt('glaz') if r==3 else mt('emr'),X,-.085,Z,.70,.03,.42,.012)
    for x in(-2.15,2.15): lathe(mt('emr'),[(.04,0),(.13,.06),(.15,.34),(.05,.44),(.0,.48)],x,-.42,3.1,1,12).rotation_euler=(math.pi/2,0,0)
def cornerstore(): # what stands outside a corner store: ice chest, gumball machines, milk crates, newspaper rack
    soft(mt('ice'),-.9,-.42,.62,1.5,.72,1.16,.05); soft(mt('alu'),-.9,-.79,.62,1.3,.03,.92,.02); [tube(mt('dkm'),smoothpath([(x,-.80,.5),(x,-.85,.54),(x,-.85,.80),(x,-.80,.84)]),.012,8) for x in(-.98,-.82)]; soft(mt('glaz'),-.9,-.81,1.02,1.1,.02,.10,.01)
    for k,x in enumerate((.35,.70)): soft(mt('mach'),x,-.32,.62,.28,.28,.34,.03); ball(mt('glaz'),x,-.32,.98,.17,.17,.18,3); lathe(mt('mach'),[(.16,0),(.12,.06),(.0,.09)],x,-.32,1.13,1,18).rotation_euler=(math.pi/2,0,0); tube(mt('dkm'),[(x,-.32,.02),(x,-.32,.45)],.03,10); lathe(mt('dkm'),[(.17,0),(.17,.03),(.04,.05)],x,-.32,0,1,20).rotation_euler=(math.pi/2,0,0); [ball(mt(['emr','gold2','cop','lit'][i%4]),x+rg.uniform(-.10,.10),-.32+rg.uniform(-.10,.10),.93+rg.uniform(-.05,.05),.026,.026,.026,2) for i in range(26)]
    for k in range(3): 
        for z in(.02,.10,.18,.26): soft(mt('cop' if k%2 else 'emr'),1.25,-.34,.0+k*.29+z,.36,.36,.03,.006)
        for a in(-1,1):
            for b_ in(-1,1): soft(mt('cop' if k%2 else 'emr'),1.25+a*.165,-.34+b_*.165,k*.29+.14,.03,.03,.27,.005)
def stepgable(): # stepped brick parapet with stone caps, one 5 m rowhouse wide, sits on the roof line
    for k,(w,h) in enumerate(((5.0,.5),(3.7,.45),(2.3,.45),(1.0,.4))): z=sum((.5,.45,.45,.4)[:k]); bricks(mt('brickr'),-w/2,w/2,z,z+h,-.02,.22,.42,.15); soft(mt('brickd'),0,.02,z+h/2,w-.02,.16,h-.02,.004); [soft(mt('limes'),q*(w/2-((w-(3.7,2.3,1.0,0)[k])/4)),0,z+h+.04,(w-(3.7,2.3,1.0,0)[k])/2+.10,.34,.08,.015) for q in((-1,1) if k<3 else (0,))]
    lathe(mt('limes'),[(.0,.05),(.26,.04),(.30,.0)],0,-.13,.75,-1,24)
def peakgable(): # pointed timber gable with shingles and a small sash, one bay house wide
    m=mt('sl8'); mesho([(-2.4,-.12,0),(2.4,-.12,0),(0,-.12,2.5),(-2.4,1.6,0),(2.4,1.6,0),(0,1.6,2.5)],[[0,1,2],[0,2,5,3],[1,4,5,2]],mt('siding2'),False)
    for r in range(11): z=r*.22; w=2.4*(1-z/2.5); n=max(1,int(w*2/.26)); [soft(mt('siding2'),-w+(i+.5)*2*w/n,-.15-.012*(i%2),z+.12,2*w/n-.012,.03,.25,.004,rx=.08) for i in range(n) if not(abs(-w+(i+.5)*2*w/n)<.55 and .35<z<1.5)]
    for q in(-1,1): soft(mt('trim'),q*1.28,-.24,1.36,3.72,.22,.16,.02,ry=q*.805); soft(m,q*1.30,.66,1.44,3.76,1.9,.06,.01,ry=q*.805)
    soft(mt('trim'),0,-.17,1.02,.98,.10,1.18,.02); soft(mt('glaz'),0,-.225,1.02,.76,.02,.96,.004); [soft(mt('trim'),x,-.235,1.02,w,.02,h,.004) for x,w,h in((0,.03,.96),(0,.76,.04))]; soft(mt('trim'),0,-.20,-.05,5.0,.34,.16,.02)
L=sys.argv[1:]
for n in L: reset(); MATS.clear(); globals()[n](); export(n,[('',1),('_lo',.14)] if n in('stepgable','ivy','peakgable','cornerstore','churchfront','schoolentry','engine','steelsash','blockup','plywood') else [('',1)],ao=3 if n in('churchfront','steeple','stack','gatehouse','schoolentry') else .8)
