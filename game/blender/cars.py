exec(open('vehicles.py').read())
# x forward. keys: nose/tail, wheel x, wheel radius, heights along the car: s=shoulder, t=roof edge, c=centre line, y=half width of the roof edge
T=dict(
 sedan=dict(L=2.38,W=.92,wx=(1.42,-1.40),R=.335,z0=.20,s=[(-2.38,.80),(-1.9,.93),(-1.2,.955),(.7,.93),(1.3,.86),(2.0,.76),(2.38,.62)],t=[(-2.38,.84),(-1.85,.985),(-1.45,1.10),(-.75,1.37),(-.2,1.415),(.25,1.385),(1.02,.985),(1.4,.895),(2.0,.79),(2.38,.64)],c=[(-2.38,.86),(-1.85,1.02),(-1.45,1.14),(-.75,1.42),(-.2,1.46),(.25,1.435),(1.02,1.05),(1.4,.95),(2.0,.84),(2.38,.66)],y=[(-2.38,.74),(-1.6,.70),(-.7,.59),(.2,.60),(1.0,.72),(1.9,.72),(2.38,.70)],ws=(.98,.30),rw=(-1.52,-.78),side=(.74,-1.30),pil=(-.32,),style=0),
 hatch=dict(L=2.10,W=.89,wx=(1.30,-1.27),R=.325,z0=.21,s=[(-2.1,.82),(-1.8,.98),(-1.2,1.0),(.6,.95),(1.2,.88),(1.8,.77),(2.1,.64)],t=[(-2.1,.90),(-1.98,1.02),(-1.55,1.38),(-.6,1.46),(.2,1.42),(.98,1.02),(1.3,.92),(1.8,.80),(2.1,.66)],c=[(-2.1,.92),(-1.98,1.05),(-1.55,1.43),(-.6,1.51),(.2,1.47),(.98,1.08),(1.3,.98),(1.8,.85),(2.1,.68)],y=[(-2.1,.76),(-1.6,.62),(-.6,.60),(.2,.60),(.95,.70),(1.8,.70),(2.1,.68)],ws=(.94,.27),rw=(-1.96,-1.60),side=(.70,-1.55),pil=(-.34,-1.12),style=1),
 suv=dict(L=2.36,W=.965,wx=(1.43,-1.42),R=.375,z0=.27,s=[(-2.36,.92),(-2.0,1.09),(-1.2,1.10),(.7,1.08),(1.3,1.03),(2.0,.95),(2.36,.80)],t=[(-2.36,1.02),(-2.22,1.18),(-1.90,1.60),(-.8,1.70),(.2,1.66),(.98,1.18),(1.35,1.085),(2.0,.99),(2.36,.83)],c=[(-2.36,1.04),(-2.22,1.21),(-1.90,1.65),(-.8,1.76),(.2,1.72),(.98,1.24),(1.35,1.14),(2.0,1.04),(2.36,.86)],y=[(-2.36,.80),(-1.8,.68),(-.8,.68),(.2,.67),(.98,.77),(1.9,.78),(2.36,.76)],ws=(.95,.28),rw=(-2.21,-1.95),side=(.70,-1.88),pil=(-.30,-1.22),style=0,clad=1),
 pickup=dict(L=2.80,W=.99,wx=(1.82,-1.62),R=.40,z0=.36,s=[(-2.8,1.05),(-2.3,1.12),(-.6,1.13),(1.1,1.12),(1.8,1.09),(2.45,1.03),(2.8,.90)],t=[(-2.8,1.09),(-1.0,1.17),(-.86,1.24),(-.70,1.72),(-.1,1.80),(.55,1.77),(1.25,1.25),(1.6,1.16),(2.45,1.08),(2.8,.94)],c=[(-2.8,1.10),(-1.0,1.18),(-.86,1.26),(-.70,1.77),(-.1,1.86),(.55,1.83),(1.25,1.32),(1.6,1.23),(2.45,1.14),(2.8,.98)],y=[(-2.8,.90),(-1.0,.88),(-.65,.70),(.5,.70),(1.25,.80),(2.3,.82),(2.8,.80)],ws=(1.22,.63),rw=(-.85,-.73),side=(1.02,-.62),pil=(.18,),style=0,clad=1,bed=(-2.68,-.98)),
 van=dict(L=2.90,W=1.01,wx=(1.95,-1.70),R=.36,z0=.27,s=[(-2.9,1.10),(-2.6,1.22),(1.2,1.22),(1.9,1.14),(2.5,1.02),(2.9,.84)],t=[(-2.9,2.2),(-2.6,2.42),(0,2.50),(1.0,2.44),(1.35,2.22),(2.12,1.36),(2.5,1.12),(2.9,.88)],c=[(-2.9,2.3),(-2.6,2.50),(0,2.58),(1.0,2.52),(1.35,2.30),(2.12,1.43),(2.5,1.18),(2.9,.92)],y=[(-2.9,.90),(0,.90),(1.3,.80),(2.1,.80),(2.9,.76)],ws=(2.06,1.42),rw=None,side=(1.80,.72),pil=(),style=2),
 coupe=dict(L=2.36,W=.94,wx=(1.45,-1.38),R=.345,z0=.17,s=[(-2.36,.80),(-1.9,.92),(-1.3,.935),(.5,.88),(1.3,.86),(2.0,.79),(2.36,.66)],t=[(-2.36,.84),(-1.9,.965),(-1.3,1.12),(-.75,1.28),(-.3,1.31),(.05,1.285),(.80,.94),(1.3,.90),(2.0,.82),(2.36,.68)],c=[(-2.36,.85),(-1.9,.985),(-1.3,1.15),(-.75,1.32),(-.3,1.355),(.05,1.33),(.80,1.0),(1.3,.96),(2.0,.87),(2.36,.70)],y=[(-2.36,.78),(-1.5,.70),(-.7,.56),(.05,.57),(.8,.72),(1.9,.74),(2.36,.72)],ws=(.76,.10),rw=(-1.62,-.86),side=(.52,-1.02),pil=(),style=0),
)
def build(n,extra=None):
    k=T[n]; L,W,R=k['L'],k['W'],k['R']; s,t,c,y=[curve(sorted(k[q])) for q in('s','t','c','y')]; z0=k['z0']; boxy=n in('van','pickup')
    def prof(x):
        e=max(0,(abs(x)-(L-.42))/.42); f=1-(.17 if x>0 else .13)*e**2.3; zs=s(x); lo=z0+(.09 if x>0 else .12)*e**1.6; h=zs-lo; g=W*f
        return [(g*.93,lo),(g*.985,lo+h*.34),(g,lo+h*.66),(g*.955,zs),(min(y(x),g*.93)*1.0,max(t(x),zs+.012)),(0,max(c(x),t(x)+.02))]
    B=Body(-L,L,prof,bulge=(.07,.045),r=(0,.5,.32,.13,.14)); P=mt('paint'); Ra=R+.05; wh=[(k['wx'][0],R,Ra),(k['wx'][1],R,Ra)]
    fr=lambda sd:(lambda x,v:B.S(x,v,sd)); fe=lambda q,v:B.E(1,q,v); re=lambda q,v:B.E(-1,q,v)
    a1,a0=k['side']; tops=[]; G=[] # side panes: from the A pillar to the last pillar, split at the door pillars
    ed=[a1]+[p for p in k['pil']]+[a0]
    for i in range(len(ed)-1): G.append((ed[i+1]+(.045 if i<len(ed)-2 else 0),ed[i]-(.045 if i else 0)))
    v0,v1=3.17,3.84; cut=[(p,q,v0,v1) for p,q in G]; w0,w1=k['ws'][1],k['ws'][0]; cut.append((w0,w1,4.17,5.01))
    if k['rw']: cut.append((k['rw'][0],k['rw'][1],4.17,5.01))
    if k.get('bed'): cut.append((k['bed'][0],k['bed'][1],4.10,5.01))
    shell(B,P,.055,.085,wh,cut)
    g=mt('glass'); F=mt('frame')
    for sd in(1,-1):
        f=fr(sd)
        for p,q in G:
            patch(B,f,p,q,v0,v1,g,-.004,12,5)
            for a,b,c_,d in((p-.018,q+.018,v0-.05,v0+.012),(p-.018,q+.018,v1-.012,v1+.035),(p-.02,p+.012,v0,v1),(q-.012,q+.02,v0,v1)): patch(B,f,a,b,c_,d,F,.004,12 if q-p>.3 else 5,2)
        for i,p in enumerate(k['pil']): patch(B,f,p-.047,p+.047,v0-.03,v1+.03,F,.005,2,5)
        patch(B,f,a0-.05,a1+.10,3.075,3.115,mt('chrome'),.006,24,1)
        # doors, sill, tank flap, handles
        ds=[a1+.10]+list(k['pil'][:1])+([a0+.12] if len(k['pil']) or n in('pickup','coupe','van') else [])
        for i,x in enumerate(ds):
            wr=k['wx'][1]+Ra+.02; low=.28; xb=max(x,wr) if i==len(ds)-1 and n in('sedan','hatch','suv') else x
            seam(B,f,path((x,3.06),(x,2.2),(xb,1.5),(xb,low),n=9))
        seam(B,f,path((ds[-1] if ds[-1]>k['wx'][1]+Ra else k['wx'][1]+Ra+.02,.28),(ds[0],.28),n=24))
        for x in ds[1:]:
            if x>-1.6: c_=B.off(f,x+.17,2.52,.022); soft(P,*c_,.20,.022,.03,.010); soft(mt('black'),*B.off(f,x+.17,2.50,.004),.15,.006,.05,.003)
        patch(B,f,k['wx'][1]+Ra+.03,k['wx'][0]-Ra-.03,.02,.26,mt('trim') if k.get('clad') else P,.012,18,2,.01)
        if n!='van': seam(B,f,path((k['wx'][1]-.10,2.35),(k['wx'][1]+.10,2.35),(k['wx'][1]+.10,2.75),(k['wx'][1]-.10,2.75),(k['wx'][1]-.10,2.35),n=5),.003)
        if k.get('clad'):
            for wx in k['wx']:
                V=[];N=24
                for i in range(N+1):
                    a=math.pi*i/N; 
                    for r,o in((Ra-.004,.0),(Ra+.02,.016),(Ra+.06,.016),(Ra+.075,.002)):
                        px,pz=wx+math.cos(a)*r,max(R+math.sin(a)*r,z0+.04); lo,hi=0,3.0
                        for _ in range(16):
                            m=(lo+hi)/2; 
                            if B.yz(px,m)[1]<pz: lo=m
                            else: hi=m
                        V.append(B.off(f,px,lo,o))
                outward(mesho(V,[[i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1] for i in range(N) for j in range(3)],mt('trim')),9)
        # mirror
        m=B.S(a1+.02,3.05,sd); soft(P,m[0]+.04,sd*(abs(m[1])+.12),m[2]+.07,.15,.20,.14,.055,seg=4); soft(mt('chrome'),m[0]-.036,sd*(abs(m[1])+.12),m[2]+.07,.012,.16,.10,.02); soft(mt('trim'),m[0]+.03,sd*(abs(m[1])+.02),m[2]+.02,.07,.10,.03,.012); soft(mt('signal'),m[0]+.108,sd*(abs(m[1])+.15),m[2]+.05,.012,.09,.018,.006)
        # head lamps and tail lamps wrap round the corner
        hv=(2.10,2.80) if not boxy else (1.98,2.84)
        for f2,o in((f,rrect(L-.30,L-.004,hv[0],hv[1],.10,.2)),(fe,rrect(min(sd*.60,sd*.998),max(sd*.60,sd*.998),hv[0],hv[1],.08,.2))): blob(B,f2,o,mt('trim'),.002,.0); 
        blob(B,fe,rrect(min(sd*.63,sd*.99),max(sd*.63,sd*.99),hv[0]+.08,hv[1]-.08,.07,.18),mt('headlight'),.008,.018); blob(B,f,rrect(L-.27,L-.006,hv[0]+.10,hv[1]-.10,.10,.18),mt('headlight'),.006,.008)
        for q in(.72,.86): b=B.off(fe,sd*q,(hv[0]+hv[1])/2,.027); o=cyl(mt('reflector'),*b,.036,.02,14,ry=math.pi/2)
        patch(B,fe,min(sd*.64,sd*.98),max(sd*.64,sd*.98),hv[0]+.05,hv[0]+.13,mt('white'),.016,8,1)
        tv=(2.30,2.86) if n!='van' else (1.9,3.2); q0=.52 if n in('sedan','coupe') else .76
        blob(B,re,rrect(min(sd*q0,sd*.995),max(sd*q0,sd*.995),*tv,.05,.12),mt('taillight'),.006,.014)
        if n!='van': blob(B,f,rrect(-L+.004,-L+.24,tv[0],tv[1],.08,.12),mt('taillight'),.005,.008)
        patch(B,re,min(sd*(q0+.04),sd*(q0+.16)),max(sd*(q0+.04),sd*(q0+.16)),tv[0]+.1,tv[0]+.26,mt('white'),.023,3,1)
        blob(B,fe,rrect(min(sd*.70,sd*.90),max(sd*.70,sd*.90),.55,.95,.06,.12),mt('trim'),.006,.004); b=B.off(fe,sd*.80,.75,.012); cyl(mt('headlight'),*b,.035,.012,12,ry=math.pi/2)
        patch(B,re,min(sd*.62,sd*.9),max(sd*.62,sd*.9),.72,.86,mt('taillight'),.008,5,1)
    # screens
    patch(B,lambda x,v:B.S(x,v,1),w0,w1,4.17,5,g,-.004,14,8); patch(B,lambda x,v:B.S(x,v,-1),w0,w1,4.17,5,g,-.004,14,8)
    def border(a,b):
        for sd in(1,-1):
            f=fr(sd)
            for q in((a-.02,a+.03,4.12,5),(b-.03,b+.02,4.12,5),(a,b,4.12,4.21)): patch(B,f,*q,F,.004,10 if q[1]-q[0]>.2 else 2,8 if q[3]==5 else 1)
    border(w0,w1)
    if k['rw']:
        for sd in(1,-1): patch(B,fr(sd),*k['rw'],4.17,5,g,-.004,12,8)
        border(*k['rw'])
        for i in range(7):
            x=k['rw'][0]+(k['rw'][1]-k['rw'][0])*(i+1.2)/8.4
            for sd in(1,-1): patch(B,fr(sd),x,x+.004,4.26,5,mt('trim'),.0005,1,6)
    f=fr(1)
    for s_ in(1,-1): tube(mt('black'),[B.off(fr(s_ if s_>0 else -1),w1-.01,4.55 if s_>0 else 4.9,.02),B.off(fr(s_ if s_>0 else -1),w1-.10,4.72 if s_>0 else 4.72,.02),B.off(fr(1 if s_>0 else -1),w1-.14,4.985 if s_>0 else 4.25,.016)],.008,6)
    # bonnet and boot shut lines, grille, badge, plates, exhaust
    xb=w1+.05
    for sd in(1,-1): seam(B,fr(sd),path((xb,4.98),(xb,4.02),(L-.10,3.98),(L-.06,4.98),n=14))
    if k['rw'] and n in('sedan','coupe'):
        for sd in(1,-1): seam(B,fr(sd),path((k['rw'][0]-.06,4.98),(k['rw'][0]-.06,4.05),(-L+.03,4.0),n=10))
    gw=.52 if not boxy else .56; gv=(1.55,2.72) if not boxy else (1.35,2.80); blob(B,fe,dense(rrect(-gw,gw,*gv,.10,.3),6),mt('black'),.004,.0); ringp(B,fe,dense(rrect(-gw-.03,gw+.03,gv[0]-.08,gv[1]+.08,.12,.34),6),dense(rrect(-gw+.01,gw-.01,gv[0]+.05,gv[1]-.05,.10,.28),6),mt('chrome'),d1=.018)
    for i in range(7): v=gv[0]+.12+(gv[1]-gv[0]-.24)*i/6; patch(B,fe,-gw+.03,gw-.03,v-.022,v+.022,mt('chrome') if i%2==0 else mt('trim'),.016,12,1,.008)
    b=B.off(fe,0,(gv[0]+gv[1])/2+.1,.03); o=cyl(mt('chrome'),*b,.055,.014,20,ry=math.pi/2)
    blob(B,fe,dense(rrect(-.58,.58,.42,1.18,.08,.2),6),mt('black'),.004,.0)
    for v in(.62,.80,.98): patch(B,fe,-.55,.55,v-.02,v+.02,mt('trim'),.012,10,1)
    seam(B,fe,path((-.99,1.36),(-.60,1.36),n=6),.004); seam(B,fe,path((.60,1.36),(.99,1.36),n=6),.004); seam(B,re,path((-.99,1.62),(.99,1.62),n=20),.004)
    b=B.off(fe,0,1.0,.03); soft(mt('plate'),b[0]+.012,0,b[2]+.02,.012,.31,.155,.006); b=B.off(re,0,2.5 if n!='van' else 1.4,.02); soft(mt('plate'),b[0]-.01,0,b[2]-.03,.012,.31,.155,.006); soft(mt('chrome'),b[0]-.008,0,b[2]+.075,.02,.42,.025,.008)
    patch(B,re,-.80,.80,.12,.62,mt('trim'),.006,14,3)
    for sd in(1,-1) if n in('coupe','suv') else (-1,): o=cyl(mt('chrome'),-L+.02,sd*.52,z0+.13,.036,.16,16,ry=math.pi/2); cyl(mt('black'),-L-.062,sd*.52,z0+.13,.03,.005,14,ry=math.pi/2)
    # floor, seats, dash
    box(mt('black'),0,0,z0+.03,2*L-.7,W*1.7,.03); I=mt('interior'); zf=z0+.10; h=k['z0']-.2; box(I,-.15,0,zf,2.6 if n!='van' else 3.2,W*1.75,.02); zs=.50+h+(.12 if n in('suv','pickup') else .34 if n=='van' else 0)
    xf=(a1-.62) if n!='van' else 1.05; seatrow(xf,zs,(.38,-.38))
    if n in('sedan','hatch','suv','pickup'): soft(I,xf-.95,0,zs,.5,1.25,.16,.05); soft(I,xf-1.18,0,zs+.32,.13,1.25,.60,.05,ry=-.22)
    zb=s(w1-.1); soft(I,w1-.28,0,zb-.10,.52,W*1.62,.26,.08); o=ring(mt('black'),w1-.62,.38,zb-.03,.18,.015,rx=0); o.rotation_euler=(0,-1.12,0); soft(I,w1-.45,.38,zb-.08,.3,.05,.05,.02,ry=.4); soft(mt('black'),w1-.53,-.0,zb+.06,.02,.26,.16,.01,ry=-.2)
    if n!='van': soft(I,-.1,0,zs-.05,1.3,.2,.2,.04)
    soft(mt('black'),w0+.10,0,c(w0+.1)-.12,.03,.22,.065,.02)
    if k.get('bed'):
        a,b=k['bed']; z=.78; box(mt('trim'),(a+b)/2,0,z,b-a,W*1.72,.03)
        for sd in(1,-1): box(mt('trim'),(a+b)/2,sd*W*.875,z+.17,b-a,.02,.36); tube(mt('trim'),[B.off(fr(sd),x,4.05,.01) for x in np.linspace(a,b,8)],.022)
        for x in(a,b): box(mt('trim'),x,0,z+.17,.02,W*1.72,.36)
        for i in range(8): box(mt('black'),(a+b)/2,-.7+i*.2,z+.02,b-a-.05,.05,.015)
    if n=='suv':
        for sd in(1,-1): tube(mt('chrome'),smoothpath([(-1.65,sd*.60,1.70),(-1.5,sd*.60,1.79),(-.6,sd*.60,1.81),(.0,sd*.60,1.765),(.15,sd*.60,1.70)]),.016)
    if n in('sedan','hatch','suv'): soft(P,-.95 if n=='sedan' else -1.5,0,c(-.95 if n=='sedan' else -1.5)+.025,.16,.035,.06,.017)
    for wx in k['wx']:
        for sd in(1,-1): wheel(wx,sd*(W-.125),R,sd,.225 if n!='pickup' else .26,k['style'])
    if extra: extra(B,k,fr,fe,re,c)
def police(B,k,fr,fe,re,c): # black and white patrol car with a made-up city shield
    x=-.05; z=c(x)+.055; 
    soft(mt('trim'),x,0,z-.025,.16,1.0,.04,.015)
    for i in range(8): soft(mt('sirenr' if i<4 else 'sirenb'),x,-.49+i*.14,z+.035,.26,.128,.085,.025)
    soft(mt('trim'),x,0,z+.035,.22,.10,.08,.02)
    for sd in(1,-1):
        f=fr(sd); a,b=k['side']
        patch(B,f,k['wx'][1]+.42,k['wx'][0]-.42,.30,2.98,mt('white'),.0025,22,14)
        patch(B,f,k['wx'][1]+.42,k['wx'][0]-.42,1.72,1.90,mt('busblue'),.004,18,1); patch(B,f,k['wx'][1]+.42,k['wx'][0]-.42,1.94,2.02,mt('yellow'),.004,18,1)
        p=B.off(f,.0,2.42,.010); text('POLICE',mt('polnavy'),p[0],p[1],p[2],.21,math.pi/2,0 if sd<0 else math.pi); p=B.off(f,.55*1,1.35,.012); text('PHLY',mt('polnavy'),p[0],p[1],p[2],.11,math.pi/2,0 if sd<0 else math.pi)
        seam(B,f,path((k['pil'][0],2.98),(k['pil'][0],.3)))
        c_=B.S(a+.05,3.3,sd); soft(mt('chrome'),c_[0],c_[1]+sd*.05,c_[2],.12,.10,.10,.045)
    for y in(-.34,.34): tube(mt('trim'),smoothpath([(k['L']+.12,y,.38),(k['L']+.17,y,.6),(k['L']+.13,y,.82)]),.022)
    for z_ in(.45,.66,.80): tube(mt('trim'),[(k['L']+.15,-.55,z_),(k['L']+.15,.55,z_)],.018)
    tube(mt('black'),[(-1.55,.2,c(-1.55)),(-1.62,.2,c(-1.55)+.5)],.004)
def taxi(B,k,fr,fe,re,c):
    z=c(-.2); soft(mt('trim'),-.2,0,z+.01,.2,.6,.03,.01); soft(mt('glow'),-.2,0,z+.10,.13,.55,.15,.03)
    for s_ in(1,-1): text('CAB',mt('black'),-.2+s_*.068,0,z+.10,.13,math.pi/2,s_*math.pi/2)
    for sd in(1,-1):
        f=fr(sd); n=22
        for i in range(n): 
            for j in range(2):
                if (i+j)%2==0: x=k['wx'][1]+.44+i*.09; patch(B,f,x,x+.09,1.72+j*.14,1.86+j*.14,mt('black'),.003,1,1)
        p=B.off(f,.0,2.42,.008); text('BELL CITY CAB',mt('black'),p[0],p[1],p[2],.13,math.pi/2,0 if sd<0 else math.pi)
A=sys.argv[1:] or ['sedan']
for a in A:
    reset(); MATS.clear(); b={'police':'sedan','policesuv':'suv','taxi':'sedan'}.get(a,a); build(b,{'police':police,'policesuv':police,'taxi':taxi}.get(a)); export('v_'+a,[('',.5),('_mid',.13),('_lo',.018)],ao=.6)
