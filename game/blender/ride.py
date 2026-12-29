# Dirt bike and four-seat off-road buggy, every part modelled. x forward, y left, z up. Own design, no makers' names.
exec(open('vehicles.py').read())
C.update(alloy=('8d9298',.38,.9),engine=('55595e',.5,.8),spring=('d8b21c',.35,.2),gold=('b8892c',.3,.9),seatb=('101113',.8,0),white=('f0f1f2',.35,0),steelk=('2a2c2f',.45,.6))
def loft(m,secs,seg=20,p=2.6,cap=True):
    """secs: (x, half width, bottom, top[, y centre]) joined by a smooth skin with squarish-round sections"""
    X=[s[0] for s in secs]; K=np.array([[*s,*([0] if len(s)<5 else [])][1:5] for s in secs],float); n=len(secs)*5; V=[];F=[]
    for i in range(n+1):
        t=i/n*(len(secs)-1); a=min(int(t),len(secs)-2); f=t-a; P=[K[max(a-1,0)],K[a],K[a+1],K[min(a+2,len(secs)-1)]]; k=.5*(2*P[1]+(P[2]-P[0])*f+(2*P[0]-5*P[1]+4*P[2]-P[3])*f*f+(3*P[1]-P[0]-3*P[2]+P[3])*f**3); x=X[a]+(X[a+1]-X[a])*f; w,b,tp,yc=k; w=max(w,.002)
        for j in range(seg):
            q=j/seg*math.tau; c,s=math.cos(q),math.sin(q); V.append((x,yc+w*math.copysign(abs(c)**(2/p),c),(b+tp)/2+(tp-b)/2*math.copysign(abs(s)**(2/p),s)))
    for i in range(n):
        for j in range(seg): F.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    if cap: F+=[tuple(range(seg)),tuple(range(n*seg+seg-1,n*seg-1,-1))]
    o=mesho(V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def plate(m,pts,y,t=.006,bow=0):
    """flat shaped panel seen from the side, given a thickness and a little bow"""
    n=len(pts); cx=sum(p[0] for p in pts)/n; cz=sum(p[1] for p in pts)/n; V=[]; s=1 if y>0 else -1
    for d in(0,s*t):
        for k,b in((1,0),(.66,.6),(.3,.95),(0,1)): V+=[(cx+(px-cx)*k,y+d+s*bow*b,cz+(pz-cz)*k) for px,pz in pts]
    F=[]
    for d in(0,4*n):
        for r in range(3): F+=[(d+r*n+j,d+r*n+(j+1)%n,d+(r+1)*n+(j+1)%n,d+(r+1)*n+j) for j in range(n)]
    F+=[(j,(j+1)%n,4*n+(j+1)%n,4*n+j) for j in range(n)]; o=mesho(V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def sm(p,n=4,closed=True):
    q=p+p[:3] if closed else p; r=[]
    if not closed: return [tuple(v) for v in smoothpath(p,n)]
    N=len(p)
    for i in range(N):
        a,b,c,d=[np.array(p[(i+k)%N],float) for k in(-1,0,1,2)]
        for j in range(n): t=j/n; r.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return r
def spring(m,a,b,R,r,turns,seg=10):
    A,B=np.array(a,float),np.array(b,float); d=B-A; L=np.linalg.norm(d); d/=L; u=np.cross(d,(0,1,0)); u/=np.linalg.norm(u); w=np.cross(d,u); n=int(turns*seg); tube(m,[A+d*L*i/n+(u*math.cos(i/seg*math.tau)+w*math.sin(i/seg*math.tau))*R for i in range(n+1)],r,6)
def knobs(x,y,r,w,rows,n,h):
    t=mt('tyre')
    for i in range(n):
        a=i/n*math.tau
        for j,(yy,dr,sy) in enumerate(rows):
            q=a+(.5 if j%2 else 0)*math.tau/n; rr=r-dr; o=soft(t,x+math.cos(q)*rr,y+yy,r+math.sin(q)*rr,r*math.tau/n*.50,sy,h,.004,ry=math.pi/2-q,seg=1)
def spokewheel(x,r,w,n=32):
    k=r-w*.55; prof=[]
    for i in range(13): a=-2.35+i/12*4.7; prof.append((k+math.cos(a)*w*.50,math.sin(a)*w*.52))
    lathe(mt('tyre'),prof,x,0,r,1,44); knobs(x,0,r,w,[(0,.004,w*.22),(w*.24,.012,w*.17),(-w*.24,.012,w*.17),(w*.44,.034,w*.12),(-w*.44,.034,w*.12)],26,.026)
    R=k-w*.33; lathe(mt('rim'),[(R+.012,-w*.38),(R+.004,-w*.40),(R-.010,-w*.2),(R-.013,0),(R-.010,w*.2),(R+.004,w*.40),(R+.012,w*.38)],x,0,r,1,44)
    lathe(mt('alloy'),[(.001,-.06),(.030,-.06),(.034,-.045),(.022,-.035),(.022,.035),(.034,.045),(.030,.06),(.001,.06)],x,0,r,1,16)
    for i in range(n):
        a=i/n*math.tau; s=1 if i%2 else -1; b=a+(.55 if i%4<2 else -.55); tube(mt('chrome'),[(x+math.cos(b)*.032,s*.040,r+math.sin(b)*.032),(x+math.cos(a)*(R-.008),s*.004,r+math.sin(a)*(R-.008))],.0018,4)
    lathe(mt('alloy'),[(.075,.060),(.118,.060),(.118,.064),(.075,.064),(.075,.060)],x,0,r,-1,36)
def bike():
    P=mt('paint'); bl=mt('black'); al=mt('alloy'); en=mt('engine'); wh=mt('white'); fx,rx=.74,-.70; Rf,Rr=.352,.338
    spokewheel(fx,Rf,.090); spokewheel(rx,Rr,.118)
    hx,hz=.335,.985  # steering head
    for s in(1,-1):
        tube(mt('gold'),[(fx-.02,s*.098,Rf+.02),(fx-.155,s*.098,Rf+.27)],.027,12); tube(mt('chrome'),[(fx-.150,s*.098,Rf+.26),(hx+.02,s*.098,hz+.02)],.021,12); soft(bl,fx-.075,s*.105,Rf+.13,.06,.055,.27,.02,ry=-.52); soft(al,fx,s*.095,Rf,.06,.045,.075,.015)
    for z,x in((hz-.09,hx+.075),(hz+.03,hx+.012)): soft(al,x,0,z,.07,.25,.03,.012,ry=-.45)
    # frame rails, cradle, subframe
    for s in(1,-1):
        tube(al,smoothpath([(hx,s*.02,hz-.03),(.12,s*.085,.83),(-.16,s*.115,.70),(-.26,s*.11,.50),(-.20,s*.10,.33)]),.024,10); tube(al,smoothpath([(hx+.02,s*.02,hz-.12),(.24,s*.06,.55),(.12,s*.095,.31),(-.20,s*.10,.31)]),.017,8)
        tube(mt('steelk'),smoothpath([(-.14,s*.07,.76),(-.45,s*.07,.86),(-.72,s*.06,.92)]),.011,8); tube(mt('steelk'),[(-.24,s*.09,.58),(-.62,s*.065,.90)],.010,8)
        tube(al,smoothpath([(-.20,s*.065,.42),(-.42,s*.095,.385),(rx,s*.098,Rr)]),.026,10); soft(al,rx,s*.10,Rr,.12,.025,.07,.012)
        soft(en,-.17,s*.19,.335,.09,.10,.018,.006); [soft(mt('steelk'),-.21+.02*i,s*.19,.348,.008,.10,.016,.002) for i in range(5)]
    # engine: cases, clutch cover, finned barrel, head, carb, header, silencer
    soft(en,-.03,0,.43,.36,.25,.24,.06); lathe(al,[(.11,.0),(.105,.02),(.09,.028),(.03,.03),(.001,.03)],-.10,.125,.43,1,28); lathe(al,[(.085,0),(.08,.022),(.05,.03),(.001,.03)],.05,-.125,.43,-1,24)
    for i in range(7): soft(en,.055+.007*i,0,.565+i*.021,.19-.004*i,.175,.012,.004,ry=.12)
    soft(en,.05,0,.63,.13,.13,.16,.02,ry=.12); soft(al,.10,0,.735,.17,.15,.06,.02,ry=.12); soft(bl,-.09,0,.62,.12,.08,.10,.03)
    tube(mt('chrome'),smoothpath([(.17,-.02,.66),(.27,-.05,.58),(.25,-.13,.42),(.05,-.165,.50),(-.20,-.150,.62),(-.40,-.135,.75)]),.021,12); loft(al,[(-.80,.034,.800,.885,-.13),(-.62,.042,.755,.855,-.13),(-.42,.040,.715,.800,-.13),(-.36,.024,.72,.77,-.13)],p=2.3); lathe(bl,[(.03,0),(.018,.0),(.018,.06)],0,0,0,1,4)
    # rear shock and chain
    spring(mt('spring'),(-.28,0,.42),(-.17,0,.74),.036,.0075,8); tube(al,[(-.29,0,.40),(-.165,0,.755)],.014)
    for a,b in(((-.18,.105,.475),(rx,.105,Rr+.085)),((-.18,.105,.395),(rx,.105,Rr-.085))): tube(mt('steelk'),[a,b],.0065,5)
    lathe(mt('steelk'),[(.082,-.003),(.088,-.003),(.088,.003),(.082,.003),(.02,.003)],rx,.105,Rr,1,40)
    # tank, seat, plastics
    loft(P,[(.30,.050,.86,.955),(.20,.105,.80,.985),(.06,.115,.79,.975),(-.08,.085,.80,.935)],p=2.4); lathe(bl,[(.026,0),(.026,.022),(.001,.026)],0,0,0,1,4)
    for o in list(bpy.context.scene.objects)[-1:]: bpy.data.objects.remove(o)
    cyl(bl,.17,0,.99,.028,.025,14); loft(mt('seatb'),[(.16,.055,.945,.985),(.02,.075,.90,.975),(-.25,.088,.87,.955),(-.55,.082,.885,.965),(-.72,.055,.915,.965)],p=3)
    loft(P,[(-.50,.085,.862,.890),(-.72,.082,.905,.928),(-.92,.072,.955,.972),(-1.05,.050,.985,.995)],p=3.2); soft(mt('taillight'),-.99,0,.955,.05,.07,.03,.01,ry=.15)
    loft(P,[(fx+.36,.030,.880,.889),(fx+.20,.062,.852,.872),(fx,.072,.808,.838),(fx-.17,.066,.785,.822),(fx-.32,.045,.77,.79)],p=3.2)
    for s in(1,-1):
        plate(P,sm([(.40,.80),(.36,.93),(.18,.965),(-.10,.90),(-.02,.80),(.16,.66),(.33,.60)]),s*.108,.006,.050); plate(wh,sm([(.31,.76),(.22,.88),(.02,.885),(.14,.76),(.25,.68)]),s*.150,.004,.010)
        plate(P,sm([(-.16,.80),(-.30,.90),(-.68,.925),(-.60,.80),(-.42,.66),(-.24,.66)]),s*.098,.006,.020); plate(wh,sm([(-.30,.79),(-.38,.87),(-.60,.885),(-.52,.79),(-.42,.72)]),s*.118,.004,.004)
        text('215',mt('black'),-.455,s*.1265,.805,.10,math.pi/2,0 if s<0 else math.pi)
    # number board, lamp, bars, grips, levers, cables
    loft(P,[(hx+.13,.075,.93,1.10),(hx+.165,.088,.94,1.09),(hx+.185,.060,.965,1.06)],p=3); soft(mt('headlight'),hx+.185,0,1.02,.03,.09,.075,.02)
    tube(bl,smoothpath([(hx-.10,.40,1.155),(hx-.055,.26,1.165),(hx+.005,.11,1.075),(hx+.005,-.11,1.075),(hx-.055,-.26,1.165),(hx-.10,-.40,1.155)]),.0125,10); soft(P,hx-.012,0,1.135,.055,.20,.055,.024); tube(bl,[(hx-.02,.20,1.135),(hx-.02,-.20,1.135)],.008)
    for s in(1,-1):
        tube(mt('seatb'),[(hx-.100,s*.405,1.155),(hx-.066,s*.29,1.165)],.0175,10); tube(al,smoothpath([(hx-.035,s*.27,1.155),(hx-.005,s*.31,1.15),(hx-.035,s*.41,1.14)]),.005,6); soft(P,hx+.000,s*.335,1.165,.045,.20,.10,.02); tube(bl,smoothpath([(hx-.03,s*.24,1.16),(hx+.10,s*.12,1.08),(hx+.02,s*.05,.85)]),.004,5)
        soft(mt('steelk'),.00,s*.155,.36,.14,.012,.016,.004,ry=.15)
    export('v_mx',[('',1),('_mid',.34),('_lo',.05)],ao=.35)
def bigwheel(x,y,r,s,w=.30):
    h=w/2; R=.205; lathe(mt('tyre'),[(R,-h*.75),(R+.03,-h*.98),(r*.80,-h*1.04),(r-.030,-h*.86),(r-.022,-h*.4),(r-.018,0),(r-.022,h*.4),(r-.030,h*.86),(r*.80,h*1.04),(R+.03,h*.98),(R,h*.75)],x,y,r,s,40); knobs(x,y,r,w,[(0,.012,w*.20),(w*.22,.014,w*.17),(-w*.22,.014,w*.17),(w*.43,.032,w*.15),(-w*.43,.032,w*.15)],22,.040)
    q=mt('steelk'); lathe(q,[(R+.004,h*.80),(R+.016,h*.88),(R-.004,h*.90),(R-.016,h*.72),(R-.03,h*.15),(R-.03,-h*.7)],x,y,r,s,36); lathe(mt('trim'),[(R-.03,-.03),(.03,-.03)],x,y,r,s,18)
    for i in range(24): a=i/24*math.tau; cyl(mt('chrome'),x+math.cos(a)*(R-.002),y+s*h*.90,r+math.sin(a)*(R-.002),.0055,.012,6,rx=math.pi/2)
    for i in range(7):
        a=i/7*math.tau
        for d in(-.16,.16):
            A,B_=[np.array((x+math.cos(a+e)*k,y+s*g,r+math.sin(a+e)*k)) for e,k,g in((d*.35,.045,h*.60),(d,R-.014,h*.72))]; u=B_-A; o=soft(mt('alloy'),*((A+B_)/2),np.linalg.norm(u),.026,.022,.007,seg=1); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(u).to_track_quat('X','Z')
    lathe(mt('alloy'),[(.062,h*.5),(.060,h*.66),(.03,h*.72),(.001,h*.72)],x,y,r,s,18)
def buggy():
    P=mt('paint'); bl=mt('black'); al=mt('alloy'); st=mt('steelk'); wh=mt('white'); tr=mt('trim'); F,Rr,R=1.52,-1.42,.385; Y=.79
    for s in(1,-1):
        for x in(F,Rr):
            bigwheel(x,s*Y,R,s); i=s*.26
            for dz,zz in((-.07,.30),(.07,.47)): tube(st,[(x-.17,i,zz),(x,s*(Y-.17),R+dz),(x+.17,i,zz)],.019,10)
            soft(al,x,s*(Y-.17),R,.09,.05,.24,.02); tube(st,[(x,i,.40),(x,s*(Y-.12),R)],.02,10)
            a,b=(x-.02,s*(Y-.26),.40),(x-.20 if x>0 else x+.20,s*.40,.98); tube(al,[a,b],.026,12); spring(P,(a[0]*.93+b[0]*.07,a[1]*.93+b[1]*.07,a[2]*.93+b[2]*.07),(a[0]*.30+b[0]*.70,a[1]*.30+b[1]*.70,a[2]*.30+b[2]*.70),.054,.0105,8); tube(st,[(a[0]*.55+b[0]*.45,a[1]*.55+b[1]*.45+s*0,a[2]*.55+b[2]*.45),b],.034,12)
        # flares, side pods, doors
        loft(P,[(F+.42,.13,.60,.66,s*.68),(F+.18,.17,.80,.85,s*.70),(F-.16,.17,.83,.88,s*.70),(F-.46,.12,.70,.78,s*.66)],p=3.4); loft(P,[(Rr+.45,.12,.76,.84,s*.66),(Rr+.10,.16,.86,.91,s*.69),(Rr-.24,.15,.80,.85,s*.68),(Rr-.40,.11,.70,.74,s*.65)],p=3.4)
        loft(tr,[(.98,.05,.27,.36,s*.62),(0,.06,.26,.36,s*.66),(-.92,.05,.27,.36,s*.62)],p=3)
        for x0,x1 in((.93,.06),(.02,-.90)):
            q=[(x0,.40),(x0+.02,.66),(x0-.10,.86),((x0+x1)/2,.80),(x1+.06,.90),(x1,.70),(x1+.02,.40),((x0+x1)/2,.37)]; plate(P,sm(q),s*.665,.02,.045)
            for k in range(3): c=(x0+x1)/2+.20-k*.03; plate(wh,sm([(c+.10,.47+k*.105),(c-.02,.535+k*.105),(c-.42+k*.05,.60+k*.105),(c-.30,.50+k*.105)],5),s*.706,.004,.006)
            soft(bl,x1+.12,s*.715,.79,.10,.02,.03,.008)
        # cage
        cage=[(1.10,s*.60,.84),(.52,s*.56,1.58),(.10,s*.565,1.70),(-.55,s*.565,1.70),(-1.02,s*.55,1.58),(-1.42,s*.50,.98)]; tube(st,smoothpath(cage,8),.026,12); tube(st,[(.02,s*.655,.36),(.02,s*.64,.80),(-.02,s*.565,1.70)],.024,12); tube(st,[(-.92,s*.62,.42),(-.95,s*.555,1.60)],.024,12); tube(st,[(-.95,s*.555,1.58),(-.02,s*.60,1.02)],.016,10)
        m=(.70,s*.79,1.22); soft(tr,*m,.07,.19,.13,.035); soft(mt('chrome'),m[0]-.036,m[1],m[2],.008,.16,.10,.02); tube(tr,[(.72,s*.60,1.30),(.71,s*.72,1.23)],.012)
        soft(mt('headlight'),F+.36,s*.40,.80,.08,.20,.055,.02,rz=-s*.35); soft(mt('headlight'),F+.40,s*.36,.725,.06,.13,.035,.012,rz=-s*.35); soft(mt('taillight'),Rr-.36,s*.50,.88,.03,.16,.05,.012)
    for x,z,y in((.52,1.58,.56),(.10,1.70,.565),(-.55,1.70,.565),(-1.02,1.58,.55),(1.10,.84,.60),(-1.42,.98,.50)): tube(st,[(x,-y,z),(x,y,z)],.022,10)
    loft(P,[(.46,.50,1.60,1.63),(.10,.52,1.70,1.735),(-.55,.52,1.70,1.735),(-.98,.49,1.60,1.635)],p=5)
    # nose, grille, hood vents, bumper, skid plate, tub, dash, seats
    loft(P,[(1.02,.56,.60,.96),(1.35,.50,.62,.98),(1.68,.42,.62,.90),(1.86,.34,.62,.80),(1.93,.28,.64,.74)],p=3.6); loft(tr,[(1.62,.34,.40,.66),(1.88,.30,.42,.66),(1.96,.26,.46,.64)],p=4)
    for i in range(5): soft(bl,1.965,0,.475+.035*i,.02,.46,.012,.004)
    for s in(1,-1): soft(bl,1.34,s*.22,.975,.26,.10,.018,.006,ry=.06); [soft(st,1.26+.05*i,s*.22,.984,.012,.09,.010,.003,ry=.5) for i in range(4)]
    plate(wh,sm([(1.05,.985),(1.05,.985),(1.62,.915),(1.62,.915)]),.0,.001,.0) if 0 else None
    tube(st,smoothpath([(1.75,-.30,.36),(2.03,-.30,.42),(2.08,-.28,.66),(2.08,.28,.66),(2.03,.30,.42),(1.75,.30,.36)]),.022,12); tube(st,[(2.05,-.29,.50),(2.05,.29,.50)],.018); soft(al,1.90,0,.36,.45,.60,.02,.008,ry=-.25)
    soft(tr,.15,0,.30,2.45,1.16,.05,.02); loft(tr,[(1.06,.56,.70,1.02),(.90,.56,.76,1.02),(.82,.54,.82,.98)],p=4); soft(bl,.835,.02,.94,.03,.26,.10,.015); soft(tr,-1.15,0,.66,.55,1.02,.40,.06)
    for x in(.22,-.66):
        for y in(-.29,.29):
            o=[soft(mt('seatb'),x,y,.55,.50,.44,.14,.05,ry=-.10),soft(mt('seatb'),x-.27,y,.88,.12,.44,.62,.05,ry=-.22),soft(P,x-.215,y,.92,.05,.22,.40,.02,ry=-.22),soft(mt('seatb'),x-.35,y,1.27,.10,.26,.18,.045,ry=-.22)]
            for d in(-1,1): soft(mt('seatb'),x-.21,y+d*.19,.85,.12,.06,.44,.025,ry=-.22); soft(mt('seatb'),x+.02,y+d*.20,.60,.42,.06,.09,.025,ry=-.10); tube(mt('spring'),smoothpath([(x-.26,y+d*.09,1.16),(x-.18,y+d*.085,.95),(x-.10,y+d*.04,.68)]),.012,5)
    # steering wheel on the left
    c=np.array((.60,.29,.98)); ax=np.array((-.80,0,.60)); u=np.array((0,1,0)); v=np.cross(ax,u); tube(bl,[c+(u*math.cos(i/28*math.tau)+v*math.sin(i/28*math.tau))*.165 for i in range(29)],.015,10); tube(st,[c,(.88,.29,.84)],.018); [tube(st,[c,c+(u*math.cos(a)+v*math.sin(a))*.16],.010) for a in(.3,math.pi-.3,-math.pi/2)]; soft(bl,*c,.05,.08,.08,.02)
    tube(st,[(-1.05,.0,1.60),(-1.12,.0,1.72)],.01); soft(tr,.56,0,1.615,.06,.86,.075,.025); [soft(mt('headlight'),.592,-.36+.12*i,1.615,.012,.10,.055,.01) for i in range(7)]
    tube(st,[(-1.30,-.52,.95),(-1.62,-.52,2.35)],.010); 
    # flag on the whip mast: a waving sheet, made-up bell badge
    V=[];n=14
    for i in range(n+1):
        for j in range(7): x=-1.625-.075*(j/6)*0-i*.052; V.append((x,-.52+math.sin(i*.75)*.045*(i/n+.2),2.33-j*.075-.02*math.sin(i*.5)*i/n))
    Fc=[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(n) for j in range(6)]; mesho(V,Fc,P); mesho([(a,b+.004,c_) for a,b,c_ in V],[f[::-1] for f in Fc],P)
    export('v_buggy',[('',.9),('_mid',.28),('_lo',.05)],ao=.5)
for a in sys.argv[1:]:
    reset(); MATS.clear(); {'mx':bike,'buggy':buggy}[a]()
