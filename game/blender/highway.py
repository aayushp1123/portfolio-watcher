# Highway furniture: concrete median barrier, tall twin-bracket lamp, overhead sign gantry, and the frame of a roadside billboard
LIB=1
exec(open('street3.py').read())
C.update(conc=('b4b0a6',.85,0),concd=('8d897f',.9,0),galv=('8f969c',.42,.8),lens=('ffe9b0',.3,0),aluback=('a4a9ad',.4,.75),catw=('5b6167',.55,.6))
def hw_barrier():   # 3.05 m precast piece, sloped foot, drain slots, lifting eyes, chipped top
    pr=[(-.30,0),(-.30,.075),(-.135,.33),(-.085,.80),(-.07,.815),(.07,.815),(.085,.80),(.135,.33),(.30,.075),(.30,0)];random.seed(3)
    xs=[-1.525,-1.505,-1.0,-.6,-.2,.2,.6,1.0,1.505,1.525];V=[];F=[];n=len(pr)
    for i,x in enumerate(xs):
        e=.985 if i in(0,len(xs)-1) else 1
        for y,z in pr:V.append((x,y*e,z*e-(.018*random.random() if z>.79 else 0)))
    for i in range(len(xs)-1):
        for j in range(n-1):F.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1))
    F+=[tuple(range(n)),tuple(range(len(V)-1,len(V)-n-1,-1))];mesho(V,F,mt('conc'),False)
    for x in(-.8,.8):
        for y in(-.302,.302):soft(mt('concd'),x,y,.045,.42,.012,.07,.004)
        tube(mt('galv'),smoothpath([(x-.06,0,.80),(x-.05,0,.85),(x+.05,0,.85),(x+.06,0,.80)]),.009,6)
    for x in(-1.523,1.523):soft(mt('concd'),x,0,.42,.012,.05,.55,.004)
def hw_lamp():      # 11.8 m tapered pole, arm reaching over the road along -Y
    g=mt('galv');cyl(g,0,0,5.8,.115,11.6,14,r2=.07);soft(g,0,0,.03,.42,.42,.05,.01);[cyl(g,a*.16,b*.16,.07,.016,.09,6) for a in(-1,1) for b in(-1,1)];soft(g,0,-.112,.62,.12,.02,.24,.008)
    tube(g,smoothpath([(0,0,11.3),(0,-.5,11.72),(0,-1.6,11.92),(0,-3.0,11.95)]),.042,10);tube(g,smoothpath([(0,0,10.7),(0,-.6,11.25),(0,-1.4,11.86)]),.024,8)
    soft(g,0,-3.35,11.96,.30,.78,.13,.05);soft(mt('lens'),0,-3.42,11.885,.21,.50,.05,.02)
def hw_gantry():    # box truss over the carriageway, 19.6 m between the posts, signs hang on the -Y side
    g=mt('galv');W=9.8
    for x in(-W,W):
        for y in(-.45,.45):cyl(g,x,y,3.75,.13,7.5,14)
        [tube(g,[(x,-.45,z),(x,.45,z+1.1)],.035,8) for z in(.6,2.0,3.4,4.8)];soft(mt('conc'),x,0,.18,.7,1.5,.36,.03)
    for y in(-.45,.45):
        for z in(6.25,7.45):cyl(g,0,y,z,.07,2*W+.3,10,ry=math.pi/2)
        for i in range(14):
            a=-W+i*1.4;tube(g,[(a,y,6.25 if i%2 else 7.45),(a+1.4,y,7.45 if i%2 else 6.25)],.03,6)
    for i in range(15):a=-W+i*1.4;tube(g,[(a,-.45,7.45),(a,.45,7.45)],.026,6);tube(g,[(a,-.45,6.25),(a,.45,6.25)],.026,6)
    for cx,w,h,z in((0,6.0,2.0,6.7),(4.3,1.5,1.5,6.75)):
        soft(mt('aluback'),cx,-.62,z,w+.06,.05,h+.06,.02);[soft(g,cx+x*w,-.555,z,.09,.07,h+.3,.01) for x in(-.38,0,.38)]
    soft(mt('catw'),0,-1.05,5.45,6.4,.55,.04,.01);[tube(mt('catw'),[(x,-.5,6.25),(x,-1.28,5.47)],.022,6) for x in(-3,-1,1,3)]
    for x in(-2,0,2):soft(mt('dark') if 'dark' in C else mt('catw'),x,-1.22,5.56,.55,.16,.16,.04)
for n in('hw_barrier','hw_lamp','hw_gantry'):reset();MATS.clear();globals()[n]();export(n,[('',1)],ao=.5)
