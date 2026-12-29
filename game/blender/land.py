LIB=1; exec(open('street3.py').read()); LIB=0
_soft=soft
def soft(m,x,y,z,sx,sy,sz,b=.03,rx=0,ry=0,rz=0,seg=1): return _soft(m,x,y,z,sx,sy,sz,b,rx,ry,rz,seg)
C.update(trim=('e2d9c4',.8,0),mgold=('d8bd86',.8,0),mgoldd=('c4a468',.8,0),mroof=('3f7f86',.5,.1),mred=('a8402f',.6,0),mblue=('2c5a9a',.5,0),bronzeg=('5d8a72',.5,.6),benblue=('5f8aa8',.5,.3),wwgreen=('4f7a62',.5,.3),brred=('8a4038',.55,.3),pier=('a39d92',.9,0),asph=('2f3033',.95,0),timber=('b98d55',.7,0),timberd=('8a6238',.8,0),paver=('8d8478',.9,0),paverd=('6d665d',.9,0),reed=('6f9a3c',.9,0),reedl=('a8b45a',.9,0),leaf=('3f6f2c',.85,0),flowr=('c84a5e',.7,0),flowv=('8a6bb8',.7,0),contw=('e9ece8',.5,.2),conta=('2f8fa3',.5,.2),contr=('c8452f',.5,.2),awn=('e3a52f',.7,0),hamm=('3aa0a8',.8,0),rope=('d8cbb0',.9,0),chain=('17191b',.5,.6),hull=('1d2228',.5,.1),sail=('ece4d0',.9,0),limest=('cfc6b2',.85,0),serp=('7f9477',.85,0),brickr=('8a4a3a',.9,0),brickt=('a5694a',.9,0),slate2=('4c5560',.6,0),copper=('6fa390',.6,.2),stained=('24405c',.1,.3),clock=('f4efdf',.4,0),sandst=('b9a27c',.9,0))
def bar(m,a,b,w,h=None): # straight steel member
    a,b=Vector(a),Vector(b); d=b-a; o=box(m,0,0,0,d.length,w,h or w); o.location=(a+b)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('X','Z'); return o
def susp(col,span,side,top,deckz,wide,lattice): # suspension bridge along X, centred on mid span
    m=mt(col); T=(-span/2,span/2); hw=wide/2; end=span/2+side
    cz=lambda x:(deckz+7+(top-deckz-7)*(abs(x)/(span/2))**2) if abs(x)<=span/2 else deckz+4+(top-deckz-4)*((end-abs(x))/side)**1.55
    for t in T:
        box(mt('pier'),t,0,4,22,wide+16,16); box(mt('pier'),t,0,13,17,wide+10,4)
        for s in(-1,1):
            for x in(-3.4,3.4): bar(m,(t+x,s*(hw+3.5),14),(t+x*.62,s*(hw+.6),top),1.7,2.6)
            n=16
            for i in range(n):
                z0=14+(top-14)*i/n; z1=14+(top-14)*(i+1)/n; f=lambda z:(z-14)/(top-14); p=lambda x,z:(t+x*(1-.38*f(z)),s*(hw+3.5-2.9*f(z)),z); bar(m,p(-3.4,z0),p(3.4,z1),.45); bar(m,p(3.4,z0),p(-3.4,z1),.45); bar(m,p(-3.4,z1),p(3.4,z1),.55)
            lathe(m,[(2.2,0),(2.2,1.2),(1.2,2.4),(.0,3.2)],t,s*(hw+.6),top,1,16).rotation_euler=(math.pi/2,0,0)
        Y=lambda z:hw+3.5-2.9*(z-14)/(top-14)
        L=[15,deckz-6]+[deckz+9+(top-deckz-13)*k/lattice for k in range(lattice+1)]
        for z in L: box(m,t,0,z,4.6,Y(z)*2,2.6)
        for a,b in [(L[0],L[1])]+list(zip(L[2:],L[3:])): [bar(m,(t+x,-Y(a),a),(t+x,Y(b),b),1.0) and bar(m,(t+x,Y(a),a),(t+x,-Y(b),b),1.0) for x in(-1.6,1.6)]
    P=6.6; n=round(2*end/P); X=[-end+2*end*i/n for i in range(n+1)]
    for s in(-1,1):   # stiffening truss either side of the road, main cable, hangers
        y=s*hw
        for z in(deckz-4.2,deckz+2.6): box(m,0,y,z,2*end,.55,.6)
        for i in range(n): a,b=X[i],X[i+1]; bar(m,(a,y,deckz-4.2 if i%2 else deckz+2.6),(b,y,deckz+2.6 if i%2 else deckz-4.2),.34); box(m,a,y,deckz-.8,.3,.34,6.8)
        K=[(x,y,cz(x)) for x in [-end+2*end*i/120 for i in range(121)]]+[]; tube(m,K,.42,8)
        for i in range(0,n+1): x=X[i]; (cz(x)-deckz>3.4) and tube(m,[(x,y,deckz+2.6),(x,y,cz(x))],.075,5)
    box(mt('asph'),0,0,deckz,2*end,wide-1.2,.5); [box(m,x,0,deckz-3.2,.45,wide,1.5) for x in X[::2]]; [box(mt('white'),x,y,deckz+.26,3,.14,.02) for y in(-7,-3.5,3.5,7) for x in X[::2]]; [box(mt('yellow'),0,y,deckz+.26,2*end,.14,.02) for y in(-.15,.15)]
    for s in(-1,1):   # anchorages and approach viaduct
        box(mt('pier'),s*(end+16),0,(deckz-1)/2,36,wide+10,deckz-1); box(mt('limest'),s*(end+16),0,deckz-1.4,38,wide+12,1.6)
def ben(): susp('benblue',533.4,218.5,116,41,39,4)
def whitman(): susp('wwgreen',609.6,235,115,46,28,3)
def betsy(): # steel truss that deepens over its two river piers
    m=mt('brred'); main,side,dk,w=222,111,41,30; end=main/2+side; P=9.25; n=round(2*end/P); X=[-end+2*end*i/n for i in range(n+1)]; top=lambda x:dk+10+17*max(0,1-abs(abs(x)-main/2)/70)**1.2
    for t in(-main/2,main/2,-end,end): [box(mt('pier'),t,y,dk/2-3,7,8,dk-6) for y in(-w/2,w/2)]; box(mt('pier'),t,0,dk-7,8,w+9,4)
    for s in(-1,1):
        y=s*w/2; box(m,0,y,dk-1.5,2*end,.9,1.1); [bar(m,(a,y,top(a)),(b,y,top(b)),.9) for a,b in zip(X,X[1:])]
        for i,(a,b) in enumerate(zip(X,X[1:])): bar(m,(a,y,dk-1.5),(a,y,top(a)),.55); bar(m,(a,y,dk-1.5 if i%2 else top(a)),(b,y,top(b) if i%2 else dk-1.5),.6)
    for a,b in zip(X,X[1:]): bar(m,(a,-w/2,top(a)),(a,w/2,top(a)),.6); bar(m,(a,-w/2,top(a)),(b,w/2,top(b)),.3); box(m,a,0,dk-1.6,.5,w,1.4)
    box(mt('asph'),0,0,dk,2*end,w-1.4,.5); [box(mt('white'),x,y,dk+.26,3,.14,.02) for y in(-7,-3.5,3.5,7) for x in X]; box(mt('pier'),0,0,dk+.8,2*end,.5,1.1)
def ramp(m,dk,W,truss=0): # 450 m approach climbing from the street (x=450) to the deck (x=0): masonry arches first, then steel bents
    R_=450; y_=lambda x:dk*(lambda t:t*t*(3-2*t))(1-x/R_); X=[R_*i/60 for i in range(61)]; st=mt('limest'); g=mt(m)
    for (a,b) in zip(X,X[1:]):
        za,zb=y_(a),y_(b); mesho([(a,-W/2,za),(b,-W/2,zb),(b,W/2,zb),(a,W/2,za)],[[3,2,1,0]],mt('asph'),False); mesho([(a,-W/2,za-1.6),(b,-W/2,zb-1.6),(b,W/2,zb-1.6),(a,W/2,za-1.6)],[[0,1,2,3]],g,False)
        for s in(-1,1): bar(g,(a,s*W/2,za-.7),(b,s*W/2,zb-.7),.5,1.8); [bar(mt('gsteel'),(a,s*W/2,za+h),(b,s*W/2,zb+h),.08) for h in(.55,.95,1.35)]; bar(st,(a,s*W/2,za+.15),(b,s*W/2,zb+.15),.5,.4); [soft(mt('gsteel'),a+q*3.75,s*W/2,za+(zb-za)*q/2+.7,.10,.12,1.4,.01) for q in(0,1)]
        [bar(mt('white'),(a+1,y,za+(zb-za)*1/7.5+.03),(a+4,y,za+(zb-za)*4/7.5+.03),.14,.02) for y in(-W/4,W/4)]; [bar(mt('hazy'),(a,y,za+.03),(b,y,zb+.03),.12,.02) for y in(-.2,.2)]
    for x in np.arange(0,435,30):
        z=y_(x)-1.6
        if z<2: continue
        if z>14: # tall steel bents on stone feet
            for y in(-W*.40,W*.40): soft(st,x,y,1.4,5,5,2.8,.12); box(g,x,y,(z+2.8)/2,1.5,1.5,z-2.8)
            for a,b in((3,z*.5),(z*.5,z)): bar(g,(x,-W*.4,a),(x,W*.4,b),.5); bar(g,(x,W*.4,a),(x,-W*.4,b),.5)
            box(g,x,0,z-.9,1.8,W*.92,1.7)
        else: soft(st,x,0,z/2,3.4,W*.96,z,.1); soft(st,x,0,z-.4,4.2,W,.7,.08)
    n=30
    for s in(-1,1): # girders sag into arches between piers
        for x in np.arange(0,390,30):
            q=[(x+30*i/10,s*(W/2-.4),y_(x+30*i/10)-1.5-2.6*(1-math.sin(math.pi*i/10))) for i in range(11)]; [bar(g,a,b,.35,.5) for a,b in zip(q,q[1:])]; [bar(g,p,(p[0],p[1],y_(p[0])-1.4),.22) for p in q[1:-1:2]]
def ramp_ben(): ramp('benblue',41,39)
def ramp_whitman(): ramp('wwgreen',46,28)
def ramp_betsy(): ramp('brred',41,30)
C['hazy']=('d6a51f',.6,0)
def riverbridge(): # low stone-and-steel arch bridge, 90 m, x along the road
    p,g=mt('limest'),mt('gsteel'); N=3; W=26; S=30
    for k in range(N):
        x0=-45+k*S; n=18
        for s in(-1,1):
            A=[(x0+1.6+(S-3.2)*i/n,s*W/2,-4+7.6*math.sin(math.pi*i/n)) for i in range(n+1)]; V=[];[V.extend([(x,y,z),(x,y,4.4)]) for x,y,z in A]; o=mesho(V,[[2*i,2*i+2,2*i+3,2*i+1] for i in range(n)],p,False); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=1.0*s; [box(p,(a[0]+b[0])/2,s*(W/2+.12),(a[2]+b[2])/2+.35,.2,.3,.9) for a,b in zip(A,A[1:])]
        V=[(x0+1.6+(S-3.2)*i/n,y,-4+7.6*math.sin(math.pi*i/n)) for i in range(n+1) for y in(-W/2,W/2)]; mesho(V,[[2*i,2*i+2,2*i+3,2*i+1] for i in range(n)],p)
    for k in range(N+1): soft(p,-45+k*S,0,-.5,3.4,W+3,10,.4)
    for s in(-1,1):
        box(p,0,s*(W/2+.2),4.7,92,1.0,.7); [soft(p,-45+i*15,s*(W/2+.2),5.6,1.1,1.1,2.2,.1) for i in range(7)]; [tube(g,[(-45,s*(W/2+.2),z),(45,s*(W/2+.2),z)],.05,8) for z in(5.3,6.0)]; [box(g,-45+i*.9,s*(W/2+.2),5.5,.04,.04,1.0) for i in range(101)]
def crate(x,y,L,W,rz,seed): # timber planter with a diagonal brace, bursting with leaves
    G_=random.Random(seed); c,sn=math.cos(rz),math.sin(rz); R=lambda a,b:(x+a*c-b*sn,y+a*sn+b*c); t=mt('timber')
    def bx(m,a,b,z,sx,sy,sz,ry=0): p=R(a,b); o=soft(m,p[0],p[1],z,sx,sy,sz,.012); o.rotation_euler=(0,ry,rz); return o
    for i in range(5):
        for s in(-1,1): bx(t,0,s*W/2,.16+i*.16,L,.045,.15); bx(t,s*L/2,0,.16+i*.16,.045,W,.15)
    for sx in(-1,1):
        for sy in(-1,1): bx(mt('timberd'),sx*L/2,sy*W/2,.46,.10,.10,.92)
    for s in(-1,1): bx(mt('timberd'),0,s*(W/2+.035),.48,math.hypot(L,.66),.03,.12,ry=math.atan2(.66,L)*s); bx(t,0,s*W/2,.93,L+.12,.12,.04); bx(t,s*L/2,0,.93,.12,W+.12,.04)
    bx(mt('mulch'),0,0,.84,L-.08,W-.08,.04); plants(R,L-.2,W-.2,.86,int(L*W*16),G_)
def leafblade(m,p,a,h,w,bend,n=3):
    V=[]
    for k in range(n+1): t=k/n; r=bend*t*t; q=Vector((p[0]+math.cos(a)*r,p[1]+math.sin(a)*r,p[2]+h*t*(1-.25*t*bend/max(h,.01)))); s=Vector((-math.sin(a),math.cos(a),0))*w*(math.sin(math.pi*min(1,.12+t*.88)) if n>1 else 1-t); V+=[q+s,q-s]
    BL.setdefault(m,[]).append(V)
BL={}
def flushblades(): # thousands of leaves become one mesh per colour
    for m,L in BL.items():
        vs=[];fs=[]
        for V in L: b=len(vs); vs+=V; fs+=[[b+2*k,b+2*k+1,b+2*k+3,b+2*k+2] for k in range(len(V)//2-1)]
        me=bpy.data.meshes.new('bl'); me.from_pydata([tuple(v) for v in vs],[],fs); me.materials.append(mt(m)); o=bpy.data.objects.new('bl',me); bpy.context.collection.objects.link(o)
    BL.clear()
def plants(R,L,W,z,n,G_,tall=0):
    for i in range(n):
        a,b=G_.uniform(-L/2,L/2),G_.uniform(-W/2,W/2); p=(*R(a,b),z); k=G_.random()
        if tall or k<.3: [leafblade('reed' if G_.random()<.7 else 'reedl',p,G_.random()*6.28,G_.uniform(.5,1.0)*(1+tall*.4),.011,G_.uniform(.1,.45),4) for _ in range(9)]
        else:
            h=G_.uniform(.12,.5); [leafblade('leaf',(p[0]+G_.uniform(-.1,.1),p[1]+G_.uniform(-.1,.1),z+h*G_.random()),G_.random()*6.28,G_.uniform(.10,.2),.045,G_.uniform(.08,.2),3) for _ in range(9)]
            if k>.8: [leafblade('flowr' if k>.9 else 'flowv',(p[0]+G_.uniform(-.08,.08),p[1]+G_.uniform(-.08,.08),z+h+.12),G_.random()*6.28,.05,.03,.05,2) for _ in range(7)]
def stall(x,y,rz,col,name): # food stall made from a cargo container, hatch open, lights on
    objs=set(bpy.data.objects); m=mt(col); w,d,h=6.1,2.44,2.6
    soft(m,0,0,.09,w,d,.18,.02); soft(m,0,0,h-.06,w,d,.14,.02); [soft(m,sx*(w/2-.07),sy*(d/2-.07),h/2,.16,.16,h,.02) for sx in(-1,1) for sy in(-1,1)]
    def corr(x0,x1,y0,z0,z1,ax):
        n=int((x1-x0)/.14); V=[]
        for i in range(n+1): t=x0+(x1-x0)*i/n; o_=(.028 if (i//2)%2 else 0); V+=[((t,y0+o_*(1 if y0<0 else -1),z) if ax=='x' else (y0+o_*(1 if y0<0 else -1),t,z)) for z in(z0,z1)]
        mesho(V,[[2*i,2*i+2,2*i+3,2*i+1] for i in range(n)],m,False)
    corr(-w/2,w/2,d/2,.15,h-.1,'x'); corr(-d/2,d/2,-w/2,.15,h-.1,'y'); corr(-d/2,d/2,w/2,.15,h-.1,'y'); corr(-w/2,w/2,-d/2,.15,1.02,'x'); corr(-w/2,-2.1,-d/2,1.02,h-.1,'x'); corr(2.1,w/2,-d/2,1.02,h-.1,'x')
    soft(mt('timber'),0,-d/2-.18,1.05,4.2,.52,.05,.012); o=soft(mt('awn'),0,-d/2-.62,2.62,4.3,1.35,.05,.01); o.rotation_euler=(-.22,0,0); box(mt('timber'),0,.9,1.4,5.6,.03,2.2); soft(mt('chrome'),0,.55,.92,4.6,.6,.9,.02); soft(lampmat(),0,0,h-.17,4.8,.12,.03,.01)
    soft(mt('black'),0,.86,2.0,2.6,.03,.62,.01); [text(t,mt('whitep'),-.85+i*.85,.838,2.05,.12,math.pi/2,0) for i,t in enumerate(('FRIES 6','CRAB 9','ICE 5'))]; text(name,mt('whitep'),0,-d/2-.03,.62,.30,math.pi/2,0); [cyl(mt('hyd' if i%2 else 'bloomy'),-1.8+i*.12,-d/2-.2,1.15,.025,.15,12) for i in range(4)]
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(rz,4,'Z')
    bpy.context.view_layer.update()
    for q in set(bpy.data.objects)-objs: q.matrix_world=M@q.matrix_world
from mathutils import Matrix
def harbor(): # riverside walk: x toward the river, y along it, 120 m
    random.seed(12); g=mt('granite'); box(mt('paver'),-14,0,.03,30,120,.10)
    for i in range(-60,60,2): box(mt('paverd'),-7,i,.083,15,.035,.006)
    for i in range(8): box(mt('paverd'),-14+i*2,0,.083,.035,120,.006)
    for i in range(15): soft(g,2.2,-56+i*8,.32,1.5,7.94,.55,.03)     # low granite wall people sit on
    box(mt('mulch'),6.5,0,.14,7,120,.22); plants(lambda a,b:(6.5+a,b),6.2,118,.24,420,random,1); plants(lambda a,b:(4.2+a,b),1.6,118,.24,260,random)
    for i in range(41): # bollards joined by drooping chain
        y=-60+i*3; lathe(mt('chain'),[(.11,0),(.11,.86),(.13,.88),(.13,.96),(.0,1.0)],3.25,y,.2,1,16).rotation_euler=(math.pi/2,0,0)
        if i<40:
            for k in range(26): t=(k+.5)/26; z=.95-.34*(1-(2*t-1)**2); th=(k%2)*math.pi/2; tube(mt('chain'),[(3.25+math.cos(q)*.034*math.cos(th),y+3*t+math.sin(q)*.066,z+math.cos(q)*.034*math.sin(th)+math.sin(q)*.066*1.3*(2*t-1)*.35) for q in [j*math.pi/3 for j in range(7)]],.011,4)
    for i in range(9): crate(-13.8+(i%2)*.5,-52+i*13,3.4,1.5,math.pi/2,i)
    for i,(c,n) in enumerate((('contw','CRAB SHACK PHILLY'),('conta','WOODER ICE PHILLY'),('contr','BOARDWALK FRIES PHILLY'),('contw','TACOS PHILLY'),('conta','LEMONADE PHILLY'))): stall(-20.5,-30+i*13,math.pi/2,c,n)
    for i in range(8): # flag poles and lamp masts along the edge of the walk
        y=-52+i*15; tube(mt('gsteel'),[(1.1,y,0),(1.1,y,9)],.06,10); V=[(1.1+.95*a/5+.0,y+.06*math.sin(a*1.3+b*.8),8.8-3.6*b/10) for b in range(11) for a in range(6)]; mesho(V,[[b*6+a,b*6+a+1,(b+1)*6+a+1,(b+1)*6+a] for b in range(10) for a in range(5)],mt(('hamm','green','awn','busblue')[i%4]))
        tube(mt('iron'),[(1.1,y+6,0),(1.1,y+6,7.2)],.085,12); soft(mt('iron'),.5,y+6,7.2,1.3,.30,.10,.02); soft(lampmat(),.35,y+6,7.14,.8,.2,.02,.005)
    for i in range(6): # string lights over the walk
        y=-45+i*18; P=[(-18.5+19.5*k/20,y,5.6-1.1*math.sin(math.pi*k/20)) for k in range(21)]; tube(mt('iron'),P,.008,4); [ball(lampmat(),p[0],p[1],p[2]-.07,.045,.045,.06,1) for p in P[::1]]; tube(mt('timberd'),[(-18.5,y,0),(-18.5,y,5.7)],.08,8)
    for i in range(12): # hammocks slung between timber posts
        x,y=-26+(i%2)*3,-52+i*9; [tube(mt('timberd'),[(x,y+s*1.7,0),(x,y+s*1.75,2.1)],.075,8) for s in(-1,1)]; N=14; V=[]
        for k in range(N+1):
            t=k/N; c=1.45*(t*2-1); z=1.55-.85*math.sin(math.pi*t); wd=.08+.52*math.sin(math.pi*t)**.6
            V+=[(x+wd*(j/4-.5)*2*.62,y+c,z+.22*((j/4-.5)*2)**2*math.sin(math.pi*t)) for j in range(5)]
        mesho(V,[[a*5+b,a*5+b+1,(a+1)*5+b+1,(a+1)*5+b] for a in range(N) for b in range(4)],mt(('hamm','awn','contr','busblue')[i%4])); [tube(mt('rope'),[(x,y+s*1.45,1.55),(x,y+s*1.75,2.0)],.012,5) for s in(-1,1)]
    for b in range(3): # floating barges with decks, trees in boxes and a net lounge
        y=-34+b*30; box(mt('hull'),24,y,-.25,9.2,24.4,1.0); [box(mt('timber' if k%5 else 'timberd'),24,y-12+.16*k+.08,.29,9.1,.145,.06) for k in range(152)]; [bar(mt('gsteel'),(19.5,y-12,h),(28.5,y-12,h),.05) or 0 for h in(.8,1.3)]; [tube(mt('gsteel'),[(28.5,y-12+k*2.4,.3),(28.5,y-12+k*2.4,1.35)],.03,6) for k in range(11)]; [tube(mt('rope'),[(28.5,y-12,h),(28.5,y+12,h)],.015,5) for h in(.65,.95,1.3)]
        crate(26.6,y-8,3,1.2,math.pi/2,40+b); crate(26.6,y+8,3,1.2,math.pi/2,50+b); bar(mt('gsteel'),(10,y,.2),(19.6,y,.32),2.0,.10); [tube(mt('gsteel'),[(10,y+s*.95,1.2),(19.6,y+s*.95,1.32)],.03,6) for s in(-1,1)]
        for k in range(4): lathe(mt('contr'),[(1.45,2.35),(1.0,2.65),(.05,2.95)],22.3,y-9+k*6,0,1,8).rotation_euler=(math.pi/2,0,0); tube(mt('timberd'),[(22.3,y-9+k*6,.3),(22.3,y-9+k*6,2.95)],.03,8); lathe(mt('timber'),[(.55,.72),(.55,.76),(.0,.77)],22.3,y-9+k*6,.3,1,20).rotation_euler=(math.pi/2,0,0)
    flushblades()
def tallship(): # museum sailing ship, original, bow at +y
    N=26; hw=lambda t:5.2*math.sin(math.pi*min(1,.12+t*.94))**.62; V=[];R_=9
    for i in range(N+1):
        t=i/N; y=-34+68*t; sh=2.9+2.2*(2*t-1)**2; w=hw(t)
        for j in range(R_): a=j/(R_-1)*math.pi; V.append((math.cos(a)*w*(1 if j in(0,R_-1) else .98),y,sh-abs(math.sin(a))**.7*(sh+1.4)))
    F_=[[i*R_+j,i*R_+j+1,(i+1)*R_+j+1,(i+1)*R_+j] for i in range(N) for j in range(R_-1)]; mesho(V,F_,mt('hull')); k=[(-34+68*i/N,hw(i/N),2.9+2.2*(2*i/N-1)**2) for i in range(N+1)]
    for s in(-1,1): tube(mt('cream'),[(s*(w+.03),y,z-.9) for y,w,z in k],.16,6); tube(mt('timberd'),[(s*w,y,z+.05) for y,w,z in k],.13,6); [tube(mt('timberd'),[(s*w*.97,y,z),(s*w*.97,y,z+.95)],.05,5) for y,w,z in k[1:-1]]; tube(mt('timberd'),[(s*w*.97,y,z+.95) for y,w,z in k[1:-1]],.06,6)
    V=[];[V.extend([(-w*.98,y,z-.25),(w*.98,y,z-.25)]) for y,w,z in k]; mesho(V,[[2*i,2*i+2,2*i+3,2*i+1] for i in range(N)],mt('timber')); [soft(mt('timber'),0,y,3.6,3.4,5,2.0,.08) for y in(-20,-4)]; tube(mt('timberd'),[(0,30,5),(0,44,9.5)],.24,10)
    for y,h in((20,36),(1,40),(-18,32)):
        tube(mt('timberd'),[(0,y,2),(0,y,h)],.30,12)
        for q,z in enumerate((.36,.56,.74,.89)): w=9.5-q*1.9; tube(mt('timberd'),[(-w,y+.35,h*z),(w,y+.35,h*z)],.14,8); o=[(-w+2*w*i/20,y+.35+.05*math.sin(i*2.1),h*z+.18+.07*math.cos(i*1.7)) for i in range(21)]; tube(mt('sail'),o,.24,8)
        for s in(-1,1):
            for d in(-2,0,2): tube(mt('chain'),[(s*4.7,y+d,3.2),(0,y,h*.76)],.035,4)
            [tube(mt('chain'),[(s*(4.7*(1-t)),y-2*(1-t),3.2+(h*.76-3.2)*t),(s*(4.7*(1-t)),y+2*(1-t),3.2+(h*.76-3.2)*t)],.02,4) for t in [i/16 for i in range(1,14)]]
        tube(mt('chain'),[(0,y,h*.9),(0,y+17,5)],.03,4)
# ---- campuses: original pieces in each school's own building style ----
def quoinwall(m,x,y,z,w,d,h,s=None): soft(m,x,y,z+h/2,w,d,h,.05)
def arch(m,x,y,z,w,h,d=.35,pointed=True,seg=8,gl='stained',rz=0): # window with stone surround and tracery
    P=[(-w/2,0),(-w/2,h-w*.7)]+([(-w/2+w*.5*(i/seg),h-w*.7+w*.75*math.sin(math.pi/2*(i/seg))**.8) for i in range(1,seg+1)] if pointed else [(-w/2*math.cos(math.pi/2*i/seg),h-w*.7+w*.5*math.sin(math.pi/2*i/seg)) for i in range(1,seg+1)]); P=P+[(-a,b) for a,b in P[::-1][1:]]; c,s=math.cos(rz),math.sin(rz); W=lambda a,b,q:(x+a*c-q*s,y+a*s+q*c,z+b)
    mesho([W(a,b,.02) for a,b in P],[list(range(len(P)))],mt(gl),False); tube(m,[W(a,b,-.02) for a,b in P],.13,6); [tube(m,[W(a,0,0),W(a,h-w*.25*(1+abs(a)/w),0)],.05,5) for a in((0,) if w<1.6 else(-w/6,w/6))]; tube(m,[W(-w/2-.15,0,-.05),W(w/2+.15,0,-.05)],.12,6)
def pitched(m,x0,x1,y0,y1,z,h): # gable roof, ridge along x
    ym=(y0+y1)/2; o=.4; mesho([(x0-o,y0-o,z),(x1+o,y0-o,z),(x1+o,ym,z+h),(x0-o,ym,z+h),(x0-o,y1+o,z),(x1+o,y1+o,z)],[[0,1,2,3],[3,2,5,4]],m,False); mesho([(x0,y0,z),(x0,ym,z+h),(x0,y1,z),(x1,y0,z),(x1,ym,z+h),(x1,y1,z)],[[0,1,2],[3,4,5]],mt('limest'),False)
def belltower(): # slim modern bell tower on a round plaza: tall brick-and-stone fins around open bells
    b,l=mt('brickr'),mt('limest'); lathe(mt('granite'),[(11,0),(11,.14),(8.2,.14),(8.2,.46),(7.6,.46),(7.6,.16),(.0,.17)],0,0,0,1,64).rotation_euler=(math.pi/2,0,0)
    for a in range(4):
        c,s=math.cos(a*math.pi/2+.785),math.sin(a*math.pi/2+.785); o=soft(l,c*2.1,s*2.1,14.5,1.2,1.2,29,.10); o.rotation_euler=(0,0,.785); [setattr(soft(b,c*2.1,s*2.1,2.4+k*4.2,1.28,1.28,2.9,.04),'rotation_euler',(0,0,.785)) for k in range(6)]
    for z in(5,10.5,16,21.5,27,29): soft(l,0,0,z,3.8,3.8,.5,.06)
    for z in(23,24.8): 
        for x in(-.7,.7): lathe(mt('brassd'),[(.0,1.0),(.18,.98),(.30,.75),(.36,.35),(.55,.05),(.58,0),(.50,.02)],x,0,z,1,24).rotation_euler=(math.pi/2,0,0)
    for a in range(4):
        r=a*math.pi/2; o=lathe(mt('clock'),[(.0,0),(.95,0),(.95,.05)],math.sin(r)*1.95,-math.cos(r)*1.95,19,-1,32); o.rotation_euler=(0,0,r); [bar(mt('black'),(math.sin(r)*2.03,-math.cos(r)*2.03,19),(math.sin(r)*2.03+math.cos(r)*dx,-math.cos(r)*2.03+math.sin(r)*dx,19+dz),.07) for dx,dz in((.0,.75),(.45,.2))]
    lathe(mt('copper'),[(2.9,0),(2.6,.5),(.4,4.4),(.0,6.5)],0,0,29.2,1,4).rotation_euler=(math.pi/2,0,.0)
def collegiate(body,trimk,roof,w,name,tower=True,serp=False): # long hall with central tower, bays, dormers, pointed windows
    m,t=mt(body),mt(trimk); d=15; h=12.5; soft(m,0,0,h/2,w,d,h,.05); soft(t,0,0,.6,w+.5,d+.5,1.2,.08); soft(t,0,0,6.4,w+.25,d+.25,.35,.05); soft(t,0,0,h+.05,w+.5,d+.5,.5,.08); pitched(mt(roof),-w/2,w/2,-d/2,d/2,h+.3,6.5)
    n=int(w/4.2)
    for s in(-1,1):
        rz=0 if s<0 else math.pi
        for i in range(n):
            x=-w/2+w*(i+.5)/n
            if s<0 and tower and abs(x)<5: continue
            arch(t,x,s*(d/2+.03),1.7,2.2,3.9,rz=rz); arch(t,x,s*(d/2+.03),7.4,1.9,4.2,rz=rz)
            xb=-w/2+w*i/n
            if not(s<0 and tower and abs(xb)<5): soft(m,xb,s*(d/2+.45),4.6,.8,1.1,9.2,.06); soft(t,xb,s*(d/2+.40),9.4,.9,1.0,.5,.1,rx=.5*s*-1)
            if i%2==0: y=s*(d/2-1.6); soft(m,x,y,h+2.0,1.9,2.4,2.6,.04); o=mesho([(x-1.2,y-s*-1.35,h+3.3),(x+1.2,y-s*-1.35,h+3.3),(x,y-s*-1.35,h+4.9),(x-1.2,y-s*1.8,h+3.3),(x+1.2,y-s*1.8,h+3.3),(x,y-s*1.8,h+4.9)],[[0,2,5,3],[1,4,5,2],[0,1,2]],mt(roof),False); arch(t,x,y+s*1.24,h+1.2,1.1,1.9,rz=rz)
    if tower:
        H=27; soft(m,0,-d/2-.6,H/2,9,9,H,.06); [soft(m,sx*4.5,-d/2-.6+sy*4.5,H/2+.6,1.5,1.5,H+1.2,.12) for sx in(-1,1) for sy in(-1,1)]; [soft(t,0,-d/2-.6,z,9.5,9.5,.5,.08) for z in(6.4,13,20,H)]
        for k in range(4):
            r=k*math.pi/2; X=lambda a,q:(a*math.cos(r)-q*math.sin(r),-d/2-.6+a*math.sin(r)+q*math.cos(r)); [arch(t,*X(a,-4.54),21,1.7,5.0,rz=r) for a in(-1.8,1.8)]; arch(t,*X(0,-4.54),14.2,2.6,5.0,rz=r); [soft(t,*X(-3.6+j*1.44,-4.5),H+.9,.8,.5,1.3,.05,rz=r) for j in range(6)]
        for sx in(-1,1):
            for sy in(-1,1): o=lathe(t,[(.95,0),(.55,.5),(.12,3.6),(.0,4.2)],sx*4.5,-d/2-.6+sy*4.5,H+1.2,1,8); o.rotation_euler=(math.pi/2,0,0)
        y=-d/2-5.2; arch(t,0,y,.6,4.2,6.6,gl='black'); [soft(mt('granite'),0,y-.6-k*.35,.52-k*.16,6.4,.45,.16,.02) for k in range(4)]; [soft(mt('slat'),s*.95,y+.05,2.1,1.7,.12,3.0,.03) for s in(-1,1)]; text(name,mt('black'),0,y-.05,8.2,.62,math.pi/2,0)
    else: text(name,mt('black'),0,-d/2-.16,6.4,.40,math.pi/2,0)
def hall_gothic(): collegiate('limest','trim','slate2',46,'ST. JEROME HALL')
def hall_brick(): collegiate('brickr','limest','slate2',52,'QUAKER HALL',tower=False)
def hall_green(): collegiate('serp','limest','slate2',56,'COLLEGE HALL')
def hall_orange(): # buff brick block with a glass-roofed court, big arch, rows of round windows
    m,t=mt('brickt'),mt('sandst'); w,d,h=50,34,19; soft(m,0,0,h/2,w,d,h,.05); soft(t,0,0,.9,w+.6,d+.6,1.8,.1); [soft(t,0,0,z,w+.35,d+.35,.45,.06) for z in(6.6,12.6)]; soft(t,0,0,h,w+1.4,d+1.4,.9,.15); soft(t,0,0,h+1.2,w+.3,d+.3,1.4,.05); pitched(mt('cglass'),-14,14,-8,8,h+1.8,4)
    for s in(-1,1):
        for i in range(12):
            x=-w/2+w*(i+.5)/12
            if not(s<0 and abs(x)<5): arch(t,x,s*(d/2+.03),2.2,2.5,4.1,pointed=False,rz=0 if s<0 else math.pi)
            [arch(t,x,s*(d/2+.03),z,2.0,4.4,pointed=False,rz=0 if s<0 else math.pi) for z in(7.4,13.4)]
        for i in range(8): y=-d/2+d*(i+.5)/8; [arch(t,s*(w/2+.03),y,z,2.0,4.2,pointed=False,rz=s*math.pi/2) for z in(2.2,7.4,13.4)]
    for k in range(4): r=4.3-k*.4; tube(t,[(-r*math.cos(a),-d/2-.35+k*.09,2.6+r*math.sin(a)*1.05) for a in np.linspace(0,math.pi,20)],.24,8)
    arch(t,0,-d/2-.06,.2,5.6,6.2,pointed=False,gl='black'); [soft(mt('granite'),0,-d/2-1.0-k*.4,.52-k*.16,10,.5,.16,.02) for k in range(4)]; text('SCHUYLKILL TECH',mt('black'),0,-d/2-.26,9.7+-3.1,.70,math.pi/2,0)
def hall_mint(): # white classical former mint: temple front, long wings
    m,t=mt('limest'),mt('trim'); w,d,h=74,26,17; soft(m,0,0,h/2,w,d,h,.08); soft(t,0,0,1.5,w+1,d+1,3,.12); soft(t,0,0,h,w+1.2,d+1.2,1.1,.15); soft(m,0,0,h+1.3,w-2,d-2,1.8,.08)
    for i in range(6): lathe(t,[(1.0,0),(1.0,.4),(.82,.6),(.70,9.6),(.9,9.9),(1.05,10.1),(1.05,10.5)],-10+i*4,-d/2-4,3.4,1,24).rotation_euler=(math.pi/2,0,0)
    soft(t,0,-d/2-2.6,14.7,23.4,6,1.7,.1); mesho([(-11.9,y,15.5) if 0 else (x,y,z) for y in(-d/2-5.5,-d/2) for x,z in((-11.9,15.5),(11.9,15.5),(0,19.6))],[[0,1,2],[3,5,4],[0,2,5,3],[1,4,5,2]],t,False); [soft(mt('granite'),0,-d/2-6-k*.42,3.1-k*.24,23-.0*k,.46,.24,.02) for k in range(13)]; soft(mt('granite'),0,-d/2-3,1.6,23.4,5.8,3.3,.05)
    for s in(-1,1):
        for i in range(17):
            x=-w/2+w*(i+.5)/17
            if s<0 and abs(x)<11.5: continue
            [arch(t,x,s*(d/2+.03),z,1.9,zh,pointed=False,rz=0 if s<0 else math.pi) for z,zh in((3.7,5.4),(10.4,4.4))]
    arch(t,0,-d/2-.05,3.3,3.6,6.8,pointed=False,gl='black'); text('LIBERTY COMMUNITY COLLEGE',mt('black'),0,-d/2-5.63,14.7,.80,math.pi/2,0)
def temple(cx,cy,w,L,n,h,face,z0): # a Greek temple block: columns on the front, coloured frieze, tiled roof; face=+1 looks to +X
    g,gd=mt('mgold'),mt('mgoldd'); x1=cx+face*L/2; soft(g,cx-face*3,cy,z0+h/2,L-6,w-1.6,h,.05)
    for k in range(3): soft(mt('limest'),cx+face*.5,cy,z0-.15-k*.3,L+1.2+k*.9,w+1.0+k*.9,.3,.02)
    for i in range(n):
        y=cy-w/2+1.3+(w-2.6)*i/(n-1); r=min(.95,w/n*.26); o=lathe(g,[(r*1.25,0),(r*1.25,.25),(r*1.1,.4),(r,.6),(r,h*.35),(r*.84,h-1.5)],x1-face*1.2,y,z0,1,20); o.rotation_euler=(math.pi/2,0,0); soft(gd,x1-face*1.2,y,z0+h-.25,r*2.6,r*2.5,.42,.03)
        for q in(-1,1): soft(gd,x1-face*1.2,y+q*r*.8,z0+h-.95,r*1.6,r*.7,1.0,.2)
        [tube(gd,[(x1-face*1.2+math.cos(a)*r*1.0,y+math.sin(a)*r*1.0,z0+.7),(x1-face*1.2+math.cos(a)*r*.86,y+math.sin(a)*r*.86,z0+h-1.6)],.045,4) for a in np.arange(0,6.28,.524)]
        if i<n-1: yy=y+(w-2.6)/(n-1)/2; ww=(w-2.6)/(n-1)*.52; soft(mt('bronzeg'),x1-face*5.9,yy,z0+h*.42,.2,ww+.5,h*.80,.03); soft(mt('stained'),x1-face*5.78,yy,z0+h*.42,.1,ww,h*.74,.01); [box(mt('bronzeg'),x1-face*5.7,yy,z0+h*q_,.08,ww,.10) for q_ in(.2,.4,.6)]
    soft(g,cx,cy,z0+h+.55,L,w,1.1,.04); soft(gd,cx,cy,z0+h+1.75,L+.05,w+.05,1.3,.03)
    m=int(w/1.5)
    for i in range(m): y=cy-w/2+w*(i+.5)/m; soft(mt('mblue' if i%2 else 'mred'),x1+face*.04,y,z0+h+1.75,.08,w/m*.62,.95,.02)
    for s_ in(-1,1):
        for i in range(int(L/1.6)): soft(mt('mblue' if i%2 else 'mred'),cx-L/2+1.6*(i+.5),cy+s_*(w/2+.04),z0+h+1.75,1.0,.08,.95,.02)
    soft(g,cx,cy,z0+h+2.6,L+1.4,w+1.6,.4,.05); zt=z0+h+2.8; rise=w*.17; W=w/2+.8; Lx=L/2+.7
    for e in(-1,1): mesho([(cx+e*(Lx-.9),cy-W,zt),(cx+e*(Lx-.9),cy+W,zt),(cx+e*(Lx-.9),cy,zt+rise)],[[0,1,2]],mt('mblue' if e==face else 'mgold'),False)
    for s_ in(-1,1):
        mesho([(cx-Lx,cy+s_*W,zt+.1),(cx+Lx,cy+s_*W,zt+.1),(cx+Lx,cy,zt+rise+.1),(cx-Lx,cy,zt+rise+.1)],[[0,1,2,3]],mt('mroof'),False)
        for i in range(int(L/1.1)+2): bar(mt('mroof'),(cx-Lx+i*1.1,cy+s_*W,zt+.18),(cx-Lx+i*1.1,cy,zt+rise+.18),.16)
        for e in(-1,1): bar(gd,(cx+e*(Lx-.1),cy+s_*W,zt+.2),(cx+e*(Lx-.1),cy,zt+rise+.25),.7,.5)
        n2=14
        for i in range(n2): t=(i+.5)/n2; ball(mt('mred' if i%2 else 'bronzeg'),cx+face*Lx,cy+s_*W*(1-t),zt+rise*t+.75,.16,.30,.42,2)
    if w>20: # figures in the pediment
        for i in range(9): u_=(i-4)/4; hh=(1-abs(u_))*rise*.62+.5; ball(gd,cx+face*(Lx-.6),cy+u_*w*.36,zt+hh*.45,.3,.45,hh*.45,3); ball(gd,cx+face*(Lx-.55),cy+u_*w*.36,zt+hh*.98,.24,.24,.28,3)
    for e in((face,-1),(face,1),(face,0)): lathe(mt('bronzeg'),[(.7,0),(.45,.4),(.9,1.1),(.3,1.9),(.0,2.2)],cx+e[0]*(Lx-.5),cy+e[1]*W,zt+(rise if e[1]==0 else 0)+.2,1,8).rotation_euler=(math.pi/2,0,0)
def museum(): # x toward City Hall, metres from the building's middle; outline from open map data
    g,gd=mt('mgold'),mt('mgoldd'); z=6; soft(mt('limest'),7,0,3,104,103,6.0-.02,.1); soft(mt('limest'),7,68,3,108,36,5.98,.1); soft(mt('limest'),7,-68,3,108,36,5.98,.1); soft(mt('granite'),28,0,6.0,62,100,.05,.01)
    for s in(-1,1): # long wings, two storeys of tall framed windows
        soft(g,-30,s*52,z+8,32,66,16,.08); soft(g,8,s*67.5,z+7,52,31,14,.08)
        for y0,y1,x,nx in((20,50,-13.9,1),): [ (soft(gd,x+.1,s*(y0+(y1-y0)*(i+.5)/6),z+4.6+k*6.6,.5,2.9,4.9,.04),soft(mt('stained'),x+.36,s*(y0+(y1-y0)*(i+.5)/6),z+4.6+k*6.6,.1,2.1,4.1,.01)) for i in range(6) for k in(0,1)]
        for yy,q in((52,-1),(83,1)): [ (soft(gd,-14+48*(i+.5)/9,s*(yy+q*.1),z+4.4+k*6.0,2.7,.5,4.4,.04),soft(mt('stained'),-14+48*(i+.5)/9,s*(yy+q*.36),z+4.4+k*6.0,1.9,.1,3.7,.01)) for i in range(9) for k in(0,1)]
        soft(gd,-30,s*52,z+16.2,33,67,.7,.06); soft(gd,8,s*67.5,z+14.2,53,32.2,.7,.06); mesho([(-46.5,s*19,z+16.5),(-13.5,s*19,z+16.5),(-13.5,s*85.5,z+16.5),(-46.5,s*85.5,z+16.5),(-30,s*19,z+20.5),(-30,s*85.5,z+20.5)],[[0,4,5,3],[1,2,5,4],[3,5,2]],mt('mroof'),False)
        mesho([(-18,s*51.5,z+14.5),(34.5,s*51.5,z+14.5),(34.5,s*83.5,z+14.5),(-18,s*83.5,z+14.5),(-18,s*67.5,z+18.4),(34.5,s*67.5,z+18.4)],[[0,1,5,4],[3,4,5,2]],mt('mroof'),False)
        temple(47,s*67.5,34,30,6,13.5,1,z)
    temple(-24,0,38,46,8,17,1,z); temple(-60,0,37,28,8,17,-1,z)
    for y in(-22,22): lathe(mt('granite'),[(7.5,0),(7.5,.55),(6.9,.55),(6.9,.35),(.0,.35)],34,y,6.03,1,48).rotation_euler=(math.pi/2,0,0); lathe(mt('bronzeg'),[(.7,.3),(.4,1.2),(2.2,2.0),(2.3,2.1),(.3,1.9),(.25,2.8),(1.1,3.3),(.0,3.2)],34,y,6.03,1,28).rotation_euler=(math.pi/2,0,0)
    for x in(8,20,46): [ (tube(mt('bronzeg'),[(x,s*34,6),(x,s*34,10.2)],.09,10),ball(lampmat(),x,s*34,10.5,.32,.32,.4,3)) for s in(-1,1)]
def turret(): # polygonal corner bay for porch-front rowhouses: 2 floors of sashes, shingled drum, pointed slate cap; origin at wall, upper floor level
    t,sd,sl=mt('trim'),mt('siding2'),mt('slate2'); R_=1.25; P=[(-R_*1.05,0),(-R_*.82,-.62),(-R_*.36,-1.0),(R_*.36,-1.0),(R_*.82,-.62),(R_*1.05,0)]
    for a,b in zip(P,P[1:]):
        A,B=Vector((*a,0)),Vector((*b,0)); m_=(A+B)/2; d=(B-A); an=math.atan2(d.y,d.x); L=d.length; F=lambda mm,z,w,h,dp,dz=0: setattr(soft(mm,m_.x,m_.y,z,w,dp,h,.012),'rotation_euler',(0,0,an))
        F(sd,.45,L,.9,.12); F(t,.95,L+.06,.10,.22); F(mt('stained'),1.75,L-.22,1.45,.05); F(t,2.55,L+.06,.16,.22); [F(t,1.75,L-.2,.06,.10)]; [setattr(soft(t,(A if q else B).x,(A if q else B).y,1.75,.13,.14,1.6,.02),'rotation_euler',(0,0,an)) for q in(0,1)]; F(sd,2.85,L,.5,.12); F(t,3.16,L+.18,.16,.40); [F(t,3.04,.09,.14,.34) for _ in(0,)]
        for k in range(5): F(sd,.12+k*.17,L+.01,.02,.15)
    V=[(x*1.16,y*1.16-.02,3.24) for x,y in P]+[(0,-.30,5.0),(0,.0,5.0)]; n=len(P); mesho(V,[[i,i+1,n] for i in range(n-1)]+[[0,n,n+1],[n-1,n+1,n]],sl,False); lathe(t,[(.06,0),(.10,.12),(.03,.30),(.05,.36),(.0,.60)],0,-.28,4.95,1,12).rotation_euler=(math.pi/2,0,0)
    V=[(x,y,0) for x,y in P]+[(0,-.1,-.75)]; mesho(V,[[i+1,i,n] for i in range(n-1)],t,False)
C['siding2']=('8d9aa0',.8,0)
def stoopm(): # white marble-like stoop with iron rails, for the long brick rows
    s=mt('limest'); [soft(s,0,-.18-.30*k,(.62-.205*k)/2,1.42,.36+0*k,.62-.205*k,.02,seg=2) for k in range(3)]; g=mt('iron')
    for x in(-.66,.66):
        tube(g,smoothpath([(x,-.04,1.50),(x,-.28,1.50),(x,-.86,1.02),(x,-1.02,.98),(x,-1.08,.86),(x,-.98,.84)]),.016,8); [tube(g,[(x,-.05-i*.115,.62-.205*max(0,int((.05+i*.115-.36)/.30+1))),(x,-.05-i*.115,1.5-max(0,(i*.115-.23))*.80)],.008,6) for i in range(9)]
def alleywall(): # window air unit on a bracket with a drip stain plate
    m=mt('contw'); soft(m,0,-.24,0,.62,.50,.42,.02,seg=2); [soft(mt('iron'),0,-.493,-.15+i*.03,.54,.008,.012,.002) for i in range(11)]; [bar(mt('iron'),(x,0,-.40),(x,-.42,-.22),.025) for x in(-.24,.24)]
def grasstuft(): # one square metre of mown lawn and stray stalks, planted by the thousand
    G_=random.Random(6); C.update(gr1=('ffffff',.9,0))
    for i in range(420): a=G_.random()*6.28; leafblade('gr1',(G_.uniform(-.5,.5),G_.uniform(-.5,.5),0),a,G_.uniform(.05,.12)*(1.5 if G_.random()<.06 else 1),G_.uniform(.0035,.006),G_.uniform(.015,.07),2)
    flushblades()
def grasstuft_lo():
    G_=random.Random(6); C.update(gr1=('ffffff',.9,0))
    for i in range(120): leafblade('gr1',(G_.uniform(-.5,.5),G_.uniform(-.5,.5),0),G_.random()*6.28,G_.uniform(.07,.12),G_.uniform(.010,.016),G_.uniform(.02,.06),1)
    flushblades()
L=sys.argv[1:]
for n in L: reset(); MATS.clear(); globals()[n](); out(n,.05 if 'grass' in n else 3 if n[:4] in('ben','whit','bets','rive','hall','bell') else .8)
