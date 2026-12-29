# ---- the wearer: real head from the base body named in HEADS, and hands
_old=set(sc.objects); bpy.ops.import_scene.gltf(filepath='../src/av/'+HEADS+'.glb'); bpy.context.view_layer.update(); _new=[o for o in sc.objects if o not in _old]
P2=max((o for o in _new if o.type=='MESH'),key=lambda o:len(o.data.vertices)); ev=P2.evaluated_get(bpy.context.evaluated_depsgraph_get()); wp=[ev.matrix_world@v.co for v in ev.data.vertices]
gn={g.index:g.name.replace('Bip01 ','').replace(' ','_') for g in P2.vertex_groups}; dm=[gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in P2.data.vertices]
HAND=lambda n:'Hand' in n or 'Finger' in n; FOOT=lambda n:'Foot' in n or 'Toe' in n
bm=bmesh.new(); bm.from_mesh(P2.data); bm.verts.ensure_lookup_table()
for v in bm.verts: v.co=wp[v.index]
hd=[i for i,m in enumerate(P2.data.materials) if 'head' in m.name]; other=[i for i,m in enumerate(P2.data.materials) if 'opacity' in m.name]
handv={v.index for v in P2.data.vertices if any(HAND(gn[g.group]) and g.weight>.12 for g in v.groups)}
bmesh.ops.delete(bm,geom=[f for f in bm.faces if not(f.material_index in hd or f.material_index in other and all(v.co.z>neck.z for v in f.verts) or all(v.index in handv for v in f.verts))],context='FACES')
bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); me=bpy.data.meshes.new('skin'); bm.to_mesh(me); bm.free()
SKIN=bpy.data.objects.new('SKIN',me); sc.collection.objects.link(SKIN); SKIN['part']='skin'
for m in P2.data.materials: me.materials.append(m)
for g in P2.vertex_groups: SKIN.vertex_groups.new(name=g.name)
hb=BVHTree.FromPolygons([v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons])
shoe=[wp[i] for i,n in enumerate(dm) if FOOT(n) and wp[i].x>0]; sx0,sx1=min(p.x for p in shoe),max(p.x for p in shoe); sy0,sy1=min(p.y for p in shoe),max(p.y for p in shoe); print('shoe',sx0,sx1,sy0,sy1,'skin',len(me.vertices))
for o in _new:
    if o is not P2 and o.type!='ARMATURE': bpy.data.objects.remove(o) if o.type=='MESH' else None
P2.hide_render=True
# ---- locs: each one its own twisted strand, rooted in a part grid on the scalp, falling under its own weight and pushed off the head and shoulders
hv=[v.co for v in me.vertices if v.co.z>headj.z+.02]; top_=max(p.z for p in hv); cx=0; cy=sum(p.y for p in hv)/len(hv); C=Vector((cx,cy,headj.z+.105)); R=Vector((.082,.100,top_-C.z))
solidb=bvh(TOP)
def locs(length=.205,n_up=7,thick=.0066,front=.58):
    roots=[]
    for i in range(n_up):
        phi=.10+i*1.42/(n_up-1); k=max(1,int(round(math.sin(phi)*21)))
        for j in range(k):
            a=(j+(i%2)*.5+random.uniform(-.13,.13))/k*math.tau; d=Vector((math.sin(phi)*math.sin(a),-math.sin(phi)*math.cos(a),math.cos(phi))); f=-d.y
            if d.z<.30 and f>.30: continue        # no roots on the face
            if d.z<.16 and abs(d.x)>.72 and f>-.15: continue  # ears stay clear
            h=hb.ray_cast(C+d*.3,-d)
            if h[0]: roots.append((h[0],h[1],d,f))
    for r,(p,nn,d,f) in enumerate(roots):
        L=length*random.uniform(.80,1.08)*(front if f>.40 and abs(d.x)<.5 else 1)*(1.0+.12*(1-d.z)); N=17; st=L/(N-1); pts=[p-d*.004]; fr=max(0,f)*max(0,1-abs(d.x)*1.2); sd=(1 if d.x>=0 else -1); v=(d*.75+Vector((d.x*.9+sd*fr*.75,d.y*.6,.02))).normalized(); q=p.copy(); sway=random.uniform(0,6.28)
        for i in range(1,N):
            v=(v+Vector((math.sin(sway+i*.55)*.055,math.cos(sway*1.7+i*.5)*.055,-.27-.03*i))+Vector((sd*fr*.05,0,0))).normalized(); q=q+v*st
            for tree,off in((hb,thick*1.25),(solidb,thick*1.1)):
                near_=tree.find_nearest(q)
                if near_[0] and near_[3]<off+.03:
                    dv=q-near_[0]
                    if dv.dot(near_[1])<off: q=near_[0]+near_[1]*off
            pts.append(q.copy())
        w=random.uniform(.88,1.14)*thick; ph=random.uniform(0,6)
        # palm-rolled lumps, blunt fuzzy tip
        o=tube('loc',pts,lambda t:w*(.80+.20*min(1,t*7))*(1+.10*math.sin(t*58+ph)+.05*math.sin(t*131+ph))*(1 if t<.93 else .82-(t-.93)*5),'hair',7)
    return len(roots)
if HAIR=='locs': print('locs',locs())
elif HAIR=='short_locs': print('locs',locs(.095,8,.0056,.8))
elif HAIR=='long_locs': print('locs',locs(.34,7,.0066,.8))
# ---- backpack: soft shell with a front pocket, piping, a haul loop and two padded straps over the shoulders
if BAG:
    t=bvh(TOP); back=max(( (t.ray_cast(Vector((0,1,z)),Vector((0,-1,0)))[0] or Vector((0,.12,z))).y for z in(1.1,1.2,1.3,1.4))); zc=neck.z-.245; 
    def soft(name,c,sz,pw,part,seg=22):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg*2,v_segments=seg,radius=1)
        for v in bm.verts:
            q=v.co; f=lambda a:math.copysign(abs(a)**pw,a); w=Vector((f(q.x),f(q.y),f(q.z))); sag=.012*math.sin(w.x*3+w.z*5)*abs(w.y); v.co=Vector((c.x+w.x*sz.x*(1-.10*max(0,w.z)),c.y+w.y*sz.y*(1-.22*w.z)+sag,c.z+w.z*sz.z))
        me_=bpy.data.meshes.new(name); bm.to_mesh(me_); bm.free(); me_.materials.append(mat(part)); o=bpy.data.objects.new(name,me_); sc.collection.objects.link(o); o['part']=part
        for p in me_.polygons: p.use_smooth=True
        return o
    main=soft('bag',Vector((0,back+.072,zc)),Vector((.148,.078,.225)),.42,'bag'); pocket=soft('bagp',Vector((0,back+.138,zc-.07)),Vector((.118,.036,.125)),.46,'bag'); side=[soft('bags',Vector((s*.146,back+.07,zc-.12)),Vector((.018,.05,.085)),.5,'bag',12) for s in(1,-1)]
    b2=bvh(main,pocket)
    def rim_(sz,c,yy,part,r):
        P=[]
        for i in range(61): a=i/60*math.tau; f=lambda x:math.copysign(abs(x)**.42,x); P.append(Vector((c.x+f(math.cos(a))*sz.x,yy,c.z+f(math.sin(a))*sz.z)))
        Q=[]
        for p in P: h=b2.ray_cast(p+Vector((0,.3,0)),Vector((0,-1,0))); Q.append((h[0]+Vector((0,.001,0))) if h[0] else p)
        tube('piping',Q,r,part,6)
    rim_(Vector((.128,0,.200)),Vector((0,0,zc)),back+.1,'trim',.0028); rim_(Vector((.100,0,.105)),Vector((0,0,zc-.07)),back+.16,'trim',.0024)
    Z=[]; 
    for x in np.linspace(-.095,.095,24): h=b2.ray_cast(Vector((x,1,zc+.030)),Vector((0,-1,0))); Z.append(h[0]+Vector((0,.0015,0)))
    tube('bzip',Z,.0022,'metal',6); tube('bpull',[Z[3],Z[3]+Vector((0,.006,-.018)),Z[3]+Vector((0,.006,-.034))],.0026,'trim',6)
    tube('haul',[Vector((.035*math.cos(a),back+.055,zc+.215+.035*math.sin(a))) for a in np.linspace(0,math.pi,12)],.0055,'trim',8)
    for s in(1,-1):
        P=[];N=[]
        path=[(s*.070,'b',neck.z-.075),(s*.074,'b',neck.z-.040),(s*.078,'t',.055),(s*.080,'t',.025),(s*.082,'t',-.005),(s*.084,'t',-.035),(s*.088,'f',neck.z-.075),(s*.096,'f',neck.z-.115),(s*.104,'f',neck.z-.155),(s*.113,'f',neck.z-.195),(s*.124,'f',neck.z-.235),(s*.138,'f',neck.z-.27)]
        for x,k,v in path:
            h=t.ray_cast(Vector((x,1,v)),Vector((0,-1,0))) if k=='b' else t.ray_cast(Vector((x,neck.y+v,2)),Vector((0,0,-1))) if k=='t' else t.ray_cast(Vector((x,-1,v)),Vector((0,1,0)))
            if h[0]: P.append(h[0]);N.append(h[1])
        # smooth curve through the hits
        def dens(A,m=5):
            Q=[]
            for i in range(len(A)-1):
                a,b,c,d=A[max(0,i-1)],A[i],A[i+1],A[min(len(A)-1,i+2)]
                for j in range(m): u=j/m; Q.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
            return Q+[A[-1]]
        P,N=dens(P),[n.normalized() for n in dens(N)]
        for _ in range(3): P=[P[i] if i in(0,len(P)-1) else (P[i-1]+P[i]*2+P[i+1])/4 for i in range(len(P))]
        PP=[p+n*.0045 for p,n in zip(P,N)]
        ribbon('strap',PP,N,.052,.010,'bag',lambda u:.056-.020*max(0,u-.55)/.45); ribbon('webbing',[p+n*.0102 for p,n in zip(PP,N)][4:],N[4:],.018,.0018,'trim')
        # lower webbing runs from the strap end, under the arm, back to the bag
        a=PP[-1]; W_=[];M_=[]
        for i in range(14):
            u=i/13; th=u*2.35; d=Vector((s*math.sin(.75+th*.62),-math.cos(.75+th*.62),0)); z=a.z-.085*u; h=t.ray_cast(Vector((0,.02,z)),d,.24)
            if h[0]: h=(h[0],h[1] if h[1].dot(d)>0 else -h[1]); W_.append(h[0]+h[1]*.003); M_.append(h[1])
        W_=[a]+W_[1:]; M_=[N[-1]]+M_[1:]
        if len(W_)>5: ribbon('web2',W_,M_,.020,.0016,'trim'); q=W_[2]; ribbon('buckle',[W_[1],W_[2],W_[3]],[M_[1],M_[2],M_[3]],.028,.005,'metal')
# ---- running shoes, layer over layer: outsole lugs, two-colour midsole, mesh upper, suede overlays, tongue, laces, heel clip
def shoe_(s):
    L=sy1-sy0+.012; X=(sx0+sx1)/2; Y0=sy1+.004; f=J('L Foot'); tw=.10
    def at(u,x,z):   # u 0 heel .. 1 toe
        y=Y0-u*L; xx=x+tw*(u-.35)*.12+.010*math.sin(u*math.pi)*(-1); return Vector((s*(X+xx),y,z))
    wid=lambda u:(.034+.013*math.sin(min(1,u*1.25)*math.pi*.5)*1.0-.0)*(1 if u<.72 else math.sqrt(max(.02,1-((u-.72)/.29)**2)))*(1 if u>.08 else .80+u*2.5)
    def loft(name,rows,part,us):
        n=len(rows(us[0])); V=[];F=[]
        for u in us: V+= [at(u,x,z) for x,z in rows(u)]
        for i in range(len(us)-1):
            for k in range(n-1): F.append((i*n+k,i*n+k+1,(i+1)*n+k+1,(i+1)*n+k))
        F.append(tuple(range(n))); F.append(tuple((len(us)-1)*n+k for k in range(n))); return obj(name,V,F,part)
    US=[i/34 for i in range(35)]; spring=lambda u:.018*max(0,(u-.70)/.30)**2+.006*max(0,(.10-u)/.10)
    def sole(h0,h1,out,part,name):
        def rows(u):
            w=wid(u)+out; b=spring(u); hh=lambda k:h0(u)+(h1(u)-h0(u))*k+b; return [(-w*.92,hh(0)),(-w*1.0,hh(.15)),(-w*1.05,hh(.5)),(-w*1.0,hh(.88)),(-w*.94,hh(1)),(w*.94,hh(1)),(w*1.0,hh(.88)),(w*1.05,hh(.5)),(w*1.0,hh(.15)),(w*.92,hh(0)),(-w*.92,hh(0))]
        loft(name,rows,part,US)
    sole(lambda u:0,lambda u:.007,.0015,'trim','outsole'); sole(lambda u:.0065,lambda u:.021-.006*u,.0045,'sole','mid1'); sole(lambda u:.0205-.006*u,lambda u:.037-.014*u,.0032,'metal','mid2')
    # upper: cross-sections from heel to toe, opening at the ankle
    hgt=lambda u:.098-.012*math.sin(min(1,u/.30)*math.pi)*1.0 if u<.30 else .098-(u-.30)*.095 if u<.62 else .0676-(u-.62)*.065-.012*max(0,(u-.86)/.14)
    def up(out,z0_,z1,part,name,us,side=None,cut_=None):
        def sec(u):
            w=wid(u)+out-.001; b=.030-.012*u+spring(u); H=hgt(u)+out; r=[]
            for k in range(15):
                a=math.pi*k/14; x=-math.cos(a); z=math.sin(a)**.62; r.append((x*w*(1-.40*z*z*(1 if u<.62 else .6)),b+(H-b)*z))
            return r
        S=[sec(u) for u in us]; n=15; ks=[k for k in range(n) if z0_<=min(k,14-k)/7<=z1 and (side is None or side(k))]
        V=[];F=[];ix={}
        for i,u in enumerate(us):
            for k in range(n): ix[(i,k)]=len(V); V.append(at(u,*S[i][k]))
        for i in range(len(us)-1):
            for k in range(n-1):
                m=min(k,13-k)/6.5; um=(us[i]+us[i+1])/2
                if m<z0_ or m>z1: continue
                if cut_ and cut_(um,m,k): continue
                F.append((ix[(i,k)],ix[(i,k+1)],ix[(i+1,k+1)],ix[(i+1,k)]))
        o=obj(name,V,F,part); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.0026; q.offset=0; q=o.modifiers.new('b','SUBSURF'); q.levels=1; return o
    fine=[i/44 for i in range(45)]
    up(0,0,1,'upper','upper',fine,cut_=lambda u,m,k:u<.40 and m>.70 or .40<=u<.60 and m>.86)
    up(.0028,0,.36,'tee','over1',[u for u in fine if u<.42],cut_=lambda u,m,k:m>.62-u*.9); up(.0028,0,.42,'tee','toe',[u for u in fine if u>.74],cut_=lambda u,m,k:m>(u-.70)*1.9); up(.0036,.36,.86,'metal','eyestay',[u for u in fine if .34<u<.68],cut_=lambda u,m,k:m<.52+.5*(u-.34)); up(.0030,0,.8,'trim','heel',[u for u in fine if u<.17],cut_=lambda u,m,k:u>.05+.10*(1-m))
    # tongue and laces
    T_=[];TN=[]
    for i in range(12): u=.64-i*.028; T_.append(at(u,0,hgt(u)+.001+.0024*max(0,i-6))); TN.append(Vector((0,-.35,1)).normalized())
    ribbon('tongue',T_,TN,.036,.006,'upper')
    for i in range(7):
        u=.62-i*.032; z=hgt(u)+.0085; w=.020+.0012*i; tube('lace',[at(u+.004,-w,z-.0075),at(u,-w*.55,z-.0005),at(u-.003,0,z+.0008),at(u-.002,w*.55,z-.0005),at(u+.004,w,z-.0075)],.0021,'tee',6)
    z=hgt(.42)+.010
    for q in(1,-1): tube('bow',[at(.42,0,z)+Vector((0,0,.001)),at(.455,q*.016,z+.004),at(.49,q*.030,z-.008),at(.45,q*.033,z-.012),at(.42,q*.004,z)],.0020,'tee',6); tube('end',[at(.42,0,z),at(.47,q*.010,z-.002),at(.52,q*.020,z-.014),at(.54,q*.024,z-.021)],.0019,'tee',6)
    collar_=[at(.02+.36*(1-math.cos(a))/2,.030*math.sin(a),.097+.004*math.cos(a)) for a in np.linspace(0,math.tau,33)]; tube('collarpad',collar_,.0062,'trim',8,False)
    # sock
    c=Vector((s*f.x,f.y+.004,0)); V=[];F=[]
    for i,(z,r) in enumerate(((.070,.040),(.095,.040),(.12,.038),(.15,.038))):
        for k in range(20): a=k/20*math.tau; V.append(c+Vector((math.cos(a)*r*.86,math.sin(a)*r*1.05,z)))
    for i in range(3):
        for k in range(20): F.append((i*20+k,i*20+(k+1)%20,(i+1)*20+(k+1)%20,(i+1)*20+k))
    obj('sock',V,F,'tee')
for s in(1,-1): shoe_(s)
