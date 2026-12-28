# Second kit: City Hall by shape grammar, trees by space colonization, Voronoi fracture, greebles, glass shelter.
import sys
src=open('kit.py').read(); exec(src.split("# ---- facade parts ----")[0].replace("os.path.abspath(__file__)","'"+__import__('os').getcwd()+"/kit.py'"))
import numpy as np
ONLY=sys.argv[1:] 
def export(name,uv=False,sel=None):
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT')
    for o in (sel or [o for o in bpy.context.scene.objects if o.type=='MESH']): o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,name+'.glb'),export_format='GLB',use_selection=True,export_apply=True,export_vertex_color='NONE',export_texcoords=uv,export_yup=True)
def quads(m,verts,faces,uvs=None):
    me=bpy.data.meshes.new('q'); me.from_pydata(verts,[],faces); me.materials.append(m)
    if uvs:
        l=me.uv_layers.new(name='UVMap')
        for i,u in enumerate(uvs): l.data[i].uv=u
    o=bpy.data.objects.new('q',me); bpy.context.collection.objects.link(o); return o
# ---------- space colonization ----------
def colonize(seed,crown,center,n,step,inf,kill,trunk):
    rng=np.random.default_rng(seed); P=[]
    while len(P)<n:
        p=rng.uniform(-1,1,3)
        if (p**2).sum()<1 and (p**2).sum()>.12: P.append(p*crown+center)
    att=np.array(P); nodes=[np.array([0,0,0.])]; par=[-1]
    while nodes[-1][2]<trunk:
        nodes.append(nodes[-1]+np.array([rng.normal(0,.03),rng.normal(0,.03),step])); par.append(len(nodes)-2)
    for it in range(90):
        N=np.array(nodes); d=np.linalg.norm(att[:,None]-N[None],axis=2); near=d.argmin(1); dm=d.min(1); grow={}
        for i,k in enumerate(near):
            if dm[i]<inf: grow.setdefault(k,[]).append((att[i]-N[k])/dm[i])
        if not grow: break
        for k,v in grow.items():
            g=np.sum(v,0)+rng.normal(0,.08,3)+np.array([0,0,.12]); g/=np.linalg.norm(g)+1e-9; q=N[k]+g*step
            if min(np.linalg.norm(N-q,axis=1))>step*.3: nodes.append(q); par.append(int(k))
        N=np.array(nodes); att=att[np.linalg.norm(att[:,None]-N[None],axis=2).min(1)>kill]
        if len(att)<4: break
    return np.array(nodes),par
def tree(name,seed,crown,center,trunk):
    reset(); MATS.clear(); N,par=colonize(seed,np.array(crown),np.array(center),260,.42,2.6,.75,trunk)
    n=len(N); kids=[[] for _ in range(n)]
    for i,p in enumerate(par):
        if p>=0: kids[p].append(i)
    r=np.zeros(n)
    for i in range(n-1,-1,-1): r[i]=.016 if not kids[i] else sum(r[k]**2.3 for k in kids[i])**(1/2.3)
    r*=.135/r[0]; r[0]*=1.45; r=np.maximum(r,.012)
    vs=[];fs=[]; ringid={}
    def ring_(i,d,seg):
        d=Vector(d).normalized(); a=d.orthogonal().normalized(); b=d.cross(a); s=len(vs)
        for k in range(seg):
            t=k*math.tau/seg; vs.append(tuple(Vector(N[i])+(a*math.cos(t)+b*math.sin(t))*float(r[i])))
        return s
    for i in range(1,n):
        p=par[i]; seg=7 if r[i]>.07 else 4 if r[i]>.025 else 3; d=N[i]-N[p]
        a=ring_(p,d,seg); b=ring_(i,d,seg); back=Vector(d).normalized()*float(min(r[p],r[i]*1.6)*.55)
        for k in range(seg): vs[a+k]=tuple(Vector(vs[a+k])-back)
        if r[p]>r[i]*1.6 and p>0:
            for k in range(seg): vs[a+k]=tuple(Vector(N[p])+(Vector(vs[a+k])-Vector(N[p]))*float(r[i]*1.25/r[p]))
        for k in range(seg): fs.append((a+k,a+(k+1)%seg,b+(k+1)%seg,b+k))
    o=quads(mat('bark','5a4a3a',.95),vs,fs); o.name='bark'
    rng=np.random.default_rng(seed+9); lv=[];lf=[];lu=[]; tips=[i for i in range(n) if r[i]<.035 and N[i][2]>trunk*.8]
    rng.shuffle(tips); cc=np.array(center)
    for i in (tips*4)[:270]:
        out=Vector(N[i]-cc).normalized(); q=(out*.7+Vector(rng.normal(0,.6,3))).normalized(); a=q.orthogonal().normalized(); b=q.cross(a); s=float(rng.uniform(.6,1.0)); c=Vector(N[i])+out*.15+Vector(rng.normal(0,.34,3)); k=len(lv)
        for x,y in((-1,-1),(1,-1),(1,1),(-1,1)): lv.append(tuple(c+(a*x+b*y)*s))
        lf.append((k,k+1,k+2,k+3)); lu+=[(0,0),(1,0),(1,1),(0,1)]
    o=quads(mat('leaves','6c8a3a',.8),lv,lf,lu); o.name='leaves'; print('LEAF',len(tips),len(lf),[ (q.name,q.select_get(),len(q.data.polygons)) for q in bpy.context.scene.objects]); export(name,True); print('KIT',name,'nodes',n,'quads',len(fs)+len(lf))
# ---------- Voronoi fracture ----------
def voronoi(name,m2,dims,z0,n,seed,power=1):
    reset(); MATS.clear(); rng=np.random.default_rng(seed); D=np.array(dims); S=rng.uniform(-.5,.5,(n,3))*D
    if power!=1: S[:,[0,2]]=np.sign(S[:,[0,2]])*np.abs(S[:,[0,2]]/D[[0,2]]*2)**power*D[[0,2]]/2   # finer pieces near the impact
    for i in range(n):
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=dims,verts=bm.verts)
        for j in range(n):
            if i==j: continue
            a,b=Vector(S[i]),Vector(S[j]); g=bm.verts[:]+bm.edges[:]+bm.faces[:]
            if not g: break
            r=bmesh.ops.bisect_plane(bm,geom=g,plane_co=(a+b)/2,plane_no=(b-a).normalized(),clear_outer=True)
            e=[x for x in r['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]
            if e:
                try: bmesh.ops.contextual_create(bm,geom=e)
                except Exception: pass
        if len(bm.verts)>3: o=obj(bm,m2()); o.location.z=z0; o.name=f's{i}'
        else: bm.free()
    for o in bpy.context.scene.objects: o.select_set(True)
    bpy.context.view_layer.objects.active=bpy.context.scene.objects[0]; bpy.ops.object.transform_apply(); export(name)
    print('KIT',name,len(bpy.context.scene.objects),'pieces')
# ---------- greebles ----------
def greeble(name,seed):
    reset(); MATS.clear(); g=random.Random(seed); s,d,p=mat('gsteel','8b9298',.4,.8),mat('gdark','2a2d31',.6,.5),mat('gpaint','b9b7ae',.7)
    box(p,0,0,1.1,7,7,2.2,bev=.05)
    def fill(x,y,w,h,dep):   # recursive split, then clutter
        if dep and max(w,h)>.9:
            t=g.uniform(.35,.65)
            if w>h: fill(x,y,w*t,h,dep-1); fill(x+w*t,y,w*(1-t),h,dep-1)
            else: fill(x,y,w,h*t,dep-1); fill(x,y+h*t,w,h*(1-t),dep-1)
            return
        cx,cy=x+w/2,y+h/2; k=g.random(); z=g.uniform(.15,1.3)
        if k<.45: box(g.choice((s,d,p)),cx,cy,2.2+z/2,w*.8,h*.8,z,bev=.02)
        elif k<.65: cyl(s,cx,cy,2.2+z/2,min(w,h)*.38,z,12); cyl(d,cx,cy,2.2+z,min(w,h)*.3,.06,12)
        elif k<.8:
            for i in range(4): box(d,cx,cy-h*.3+i*h*.2,2.3+i*.02,w*.85,.05,.3)
        elif k<.92: bar(s,(x+.1,cy,2.35),(x+w-.1,cy,2.35),.07); bar(s,(cx,y+.1,2.55),(cx,y+h-.1,2.55),.05)
        else: bar(s,(cx,cy,2.2),(cx,cy,5.5+z),.04); box(mat('gred','d0201c',.4,0,1),cx,cy,5.6+z,.12,.12,.12)
    fill(-3.4,-3.4,6.8,6.8,5)
    for a in range(4):
        for i in range(9):
            t=-3.1+i*.77; z=g.uniform(.3,1.7); sx=.6,.12
            (box(g.choice((s,d)),t,-3.56,z,.55,.12,.4) if a==0 else box(g.choice((s,d)),t,3.56,z,.55,.12,.4) if a==1 else box(g.choice((s,d)),-3.56,t,z,.12,.55,.4) if a==2 else box(g.choice((s,d)),3.56,t,z,.12,.55,.4))
    export(name); print('KIT',name)
# ---------- small new parts ----------
def shelter():
    f=mat('anodized','6f767d',.3,.9); r=mat('refr','cfe3e6',.05)
    for x in(-1.9,1.9):
        for y in(-.65,.65): box(f,x,y,1.25,.08,.08,2.5,bev=.01)
    box(f,0,0,2.55,4.2,1.6,.1,bev=.03); box(r,0,.65,1.3,3.7,.03,2.1); box(r,-1.9,0,1.3,.03,1.2,2.1)
    box(mat('wood','6a4a2e',.8),0,.35,.48,2.6,.4,.06,bev=.015); [box(f,x,.35,.23,.06,.34,.46) for x in(-1.1,1.1)]
    box(mat('admain','1c4f7c',.4,0,1.2),1.9,0,1.35,.12,1.15,1.9,bev=.02)
def belt(): t=mat('trim','e6dfd0',.6); box(t,0,-.07,0,1,.14,.2); box(t,0,-.11,.11,1,.22,.06)
def pilaster(): t=mat('trim','e6dfd0',.6); box(t,0,-.07,1.55,.36,.14,3.1); box(t,0,-.1,.12,.46,.2,.24); box(t,0,-.1,2.94,.46,.2,.22)
def planter(): voronoi('planter_frac',lambda:mat('concrete','a9a59b',.95),(1.0,1.0,.75),.375,26,4)
# ---------- City Hall by split grammar ----------
FAST=False
def win(M,o,u,n,x,z,w,h,arch):
    c=lambda t,out:(o[0]+u[0]*(x+t)+n[0]*out,o[1]+u[1]*(x+t)+n[1]*out); rz=math.atan2(u[1],u[0])
    def b(m,t,out,zz,sx,sy,sz): p=c(t,out); box(m,p[0],p[1],zz,sx,sy,sz,rz=rz)
    b(M['g'],0,.03,z+h/2,w,.06,h); b(M['s2'],0,.2,z-.12,w+.7,.4,.24); b(M['s'],-w/2-.15,.14,z+h/2,.3,.28,h); b(M['s'],w/2+.15,.14,z+h/2,.3,.28,h); b(M['s2'],0,.2,z+h+.15,w+.8,.4,.3); b(M['s'],0,.08,z+h*.55,.08,.1,h)
    if arch: p=c(0,.12); cyl(M['s2'],p[0],p[1],z+h+.25,w*.62,.36,14,rx=math.pi/2,rz=rz)
def facade(M,o,u,n,L,floors,rng):
    rz=math.atan2(u[1],u[0]); mid=lambda out:(o[0]+u[0]*L/2+n[0]*out,o[1]+u[1]*L/2+n[1]*out)
    nb=max(1,round(L/5)); bw=L/nb; z=0
    for f,(kind,h) in enumerate(floors):          # Facade -> Base Shaft* Attic
        p=mid(.25); box(M['s2'],p[0],p[1],z+h-.2,L+.4,.7,.4,rz=rz)
        for i in range(nb):                        # Floor -> (Pilaster Bay)+
            x=(i+.5)*bw
            if kind=='base': win(M,o,u,n,x,z+1.2,1.7,2.6,True)
            elif kind=='main': win(M,o,u,n,x,z+1.3,1.9,4.2,rng.random()<.5)
            else: win(M,o,u,n,x,z+.8,1.6,2.0,False)
        for i in range(nb+1):
            px=(o[0]+u[0]*i*bw+n[0]*.22,o[1]+u[1]*i*bw+n[1]*.22)
            if kind=='main': cyl(M['s'],px[0],px[1],z+h/2,.42,h-.5,10); box(M['s2'],px[0],px[1],z+h-.6,1.1,1.1,.4,rz=rz)
            else: box(M['s2'],px[0],px[1],z+h/2,.9,.6,h-.3,rz=rz)
        z+=h
    for i in range(int(L/1.6)):
        t=(i+.5)*1.6; box(M['s2'],o[0]+u[0]*t+n[0]*.55,o[1]+u[1]*t+n[1]*.55,z+.1,.4,.8,.6,rz=rz)
    p=mid(.4); box(M['s2'],p[0],p[1],z+.55,L+1.2,1.6,.4,rz=rz)
def mansard(M,x,y,z,w,d,h,inset):
    v=[(x+a*w/2,y+b*d/2,z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x+a*(w/2-inset),y+b*(d/2-inset),z+h) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    quads(M['r'],v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)])
    box(M['i'],x,y,z+h+.1,w-2*inset+.3,d-2*inset+.3,.25)
def cityhall_build(block=False):
    M={'s':mat('chstone','cfc6b2',.85),'s2':mat('chtrim','ddd5c2',.8),'g':mat('chglass','1c2b3a',.08,.8),'r':mat('chroof','4c5560',.6,.2),'i':mat('chiron','2b3338',.5,.6),'b':mat('chbronze','5d7a68',.5,.6),'c':mat('chclock','fff0c2',.4,0,1)}
    if block: M={k:M['s'] for k in M}
    rng=random.Random(5); X,Y,W=60,62,24; fl=[('base',7),('main',9),('main',8),('attic',5)]; H=sum(f[1] for f in fl)
    wings=[(0,-Y+W/2,2*X,W),(0,Y-W/2,2*X,W),(-X+W/2,0,W,2*Y-2*W),(X-W/2,0,W,2*Y-2*W)]
    for x,y,w,d in wings: box(M['s'],x,y,H/2,w,d,H); mansard(M,x,y,H+.7,w,d,6,3)
    pav=[(sx*(X-9),sy*(Y-9),22,22) for sx in(-1,1) for sy in(-1,1)]+[(0,-Y+9,24,24),(-X+9,0,24,24),(X-9,0,24,24)]
    for x,y,w,d in pav: box(M['s'],x,y,(H+4)/2,w,d,H+4); mansard(M,x,y,H+4.6,w,d,10,4)
    if not block:
        for a,b,n in(((-X,-Y),(X,-Y),(0,-1)),((X,-Y),(X,Y),(1,0)),((X,Y),(-X,Y),(0,1)),((-X,Y),(-X,-Y),(-1,0))):
            L=math.dist(a,b); u=((b[0]-a[0])/L,(b[1]-a[1])/L); cuts=[(20.5,L/2-12.5),(L/2+12.5,L-20.5)]
            for c0,c1 in cuts: facade(M,(a[0]+u[0]*c0,a[1]+u[1]*c0),u,n,c1-c0,fl,rng)
        for x,y,w,d in pav:
            for n in((0,-1),(1,0),(0,1),(-1,0)):
                if n[0]*x+n[1]*y<w: continue
                u=(-n[1],n[0]); o=(x+n[0]*w/2-u[0]*w/2,y+n[1]*w/2-u[1]*w/2); facade(M,o,u,n,w,fl+[('attic',4)],rng)
            for a in(-1,1):
                for b in(-1,1): cyl(M['i'],x+a*6,y+b*6,H+16.5,.25,4,6,r2=.03)
        for n,x,y in(((0,-1),0,-Y-3.1),((-1,0),-X-3.1,0),((1,0),X+3.1,0)):   # entrance arches
            rz=math.atan2(n[1],n[0])+math.pi/2; box(mat('chdark','12161b',.6),x-n[0]*.02,y-n[1]*.02,4,6,.3,8,rz=rz); cyl(mat('chdark','12161b',.6),x,y,8,3,.3,24,rx=math.pi/2,rz=rz)
    # tower on the north side
    ty=Y-12; z=H; box(M['s'],0,ty,55,27,27,110)
    if not block:
        for n in((0,-1),(1,0),(0,1),(-1,0)):
            u=(-n[1],n[0]); o=(n[0]*13.5-u[0]*13.5,ty+n[1]*13.5-u[1]*13.5)
            for k in range(6):
                zz=H+8+k*11.5
                for x in(6.75,13.5,20.25): win(M,o,u,n,x,zz,2.2,7.5,k%2==1)
                p=(n[0]*13.6,ty+n[1]*13.6); box(M['s2'],p[0],p[1],zz+10,28,1.2,.8,rz=math.atan2(u[1],u[0]))
            for x in(.6,26.4): box(M['s2'],o[0]+u[0]*x+n[0]*.3,o[1]+u[1]*x+n[1]*.3,70,1.6,1.6,80,rz=math.atan2(u[1],u[0]))
    box(M['s2'],0,ty,111.5,30,30,3,bev=0 if block else .5); 
    def octo(m,r,z0,h,r2=None,seg=8): cyl(m,0,ty,z0+h/2,r,h,seg,rz=math.pi/8,r2=r2)
    octo(M['i'],13,113,14,11.5)
    for k in range(4):
        a=k*math.pi/2; x,y=math.cos(a),math.sin(a); cyl(M['b'],x*11.8,ty+y*11.8,120,4.9,1.2,32,rx=math.pi/2,rz=a+math.pi/2); cyl(M['c'],x*12.45,ty+y*12.45,120,4.1,.25,32,rx=math.pi/2,rz=a+math.pi/2)
        if not block:
            for q in range(12):
                t=q*math.pi/6; box(M['i'],x*12.62-y*math.cos(t)*3.5,ty+y*12.62+x*math.cos(t)*3.5,120+math.sin(t)*3.5,.3,.08,.7,rz=a+math.pi/2)
            box(M['i'],x*12.66,ty+y*12.66,121.3,.35,.08,2.9,rz=a+math.pi/2); box(M['i'],x*12.66-y*.9,ty+y*12.66+x*.9,120,2,.08,.4,rz=a+math.pi/2)
    octo(M['b'],11,127,1.6); octo(M['i'],9,128.6,9,7.5); octo(M['b'],8.4,137.6,1,8.4); octo(M['i'],7.4,138.6,11,2.6,16); octo(M['b'],3,149.6,1.4,2.4)
    if not block:
        for k in range(8):
            a=k*math.pi/4+math.pi/8; cyl(M['b'],math.cos(a)*9.6,ty+math.sin(a)*9.6,132.5,.45,8,8); ball(M['b'],math.cos(a)*9.6,ty+math.sin(a)*9.6,137,.7,.7,.9)
    if block: cyl(M['b'],0,ty,155.6,1.6,9.6,8,r2=1.0)
    else: penn(M['b'],0,ty,151)
def penn(m,X,Y,Z):
    # William Penn, after the 1894 original: broad hat, long coat, charter in the left hand, right hand held out
    old=set(bpy.context.scene.objects); S=6.0
    P=lambda x,y,z:(X+x*S,Y-y*S,Z+z*S)      # y forward, z up, unit = about one body height
    def lim(a,b,r,r2):
        a,b=Vector(P(*a)),Vector(P(*b)); o=cyl(m,*((a+b)/2),r*S,(b-a).length,14,r2=r2*S); o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); ball(m,*a,r*S,r*S,r*S); ball(m,*b,r2*S,r2*S,r2*S)
    def el(x,y,z,a,b,c): ball(m,*P(x,y,z),a*S,b*S,c*S,3)
    for s,f in((-1,.05),(1,-.02)): lim((s*.095,f,.05),(s*.09,f*.5,.48),.055,.075); lim((s*.09,f*.5,.48),(s*.075,0,.9),.075,.1); el(s*.105,f+.07,.035,.055,.14,.045)
    el(0,0,1.0,.17,.13,.16); el(0,.01,1.25,.18,.13,.2); el(0,0,1.42,.21,.115,.1)
    for k in range(18):       # coat skirts, open at the front, with folds
        a=math.radians(38+k*284/17)+math.pi/2; r=.215+.018*(k%2); lim((math.cos(a)*.15,math.sin(a)*.12,1.12),(math.cos(a)*r*1.08,math.sin(a)*r,.42),.035,.045)
    for k in range(6): el(.0,.128,1.36-k*.06,.012,.014,.012)
    lim((-.2,0,1.42),(-.3,.05,1.16),.07,.06); lim((-.3,.05,1.16),(-.22,.24,1.03),.062,.05); el(-.21,.28,1.02,.035,.06,.03)
    lim((.2,0,1.42),(.32,.02,1.15),.07,.06); lim((.32,.02,1.15),(.34,.2,.98),.062,.05); el(.345,.24,.96,.05,.05,.04)
    lim((-.26,.27,.93),(-.2,.31,1.2),.026,.026)                       # rolled charter
    for s in(-1,1): el(s*.045,.115,1.4,.03,.02,.07)                    # neck cloth
    lim((0,0,1.45),(0,.01,1.58),.062,.06); el(0,.025,1.66,.078,.09,.105); el(0,.115,1.655,.016,.02,.022); el(0,.09,1.585,.04,.03,.025)
    for k in range(11):                                                # long curls
        a=math.radians(200+k*14); lim((math.cos(a)*.075,math.sin(a)*.07,1.7),(math.cos(a)*.115,math.sin(a)*.095,1.47),.03,.036)
    for s in(-1,1): lim((s*.075,.01,1.7),(s*.11,.03,1.48),.032,.036)
    new=[o for o in bpy.context.scene.objects if o not in old]; bpy.ops.object.select_all(action='DESELECT')
    for o in new: o.select_set(True)
    bpy.context.view_layer.objects.active=new[0]; bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.085; bpy.ops.object.modifier_apply(modifier='r')
    sm=o.modifiers.new('s','SMOOTH'); sm.iterations=4; bpy.ops.object.modifier_apply(modifier='s')
    d=o.modifiers.new('d','DECIMATE'); d.ratio=min(1,9000/max(1,len(o.data.polygons)*2)); bpy.ops.object.modifier_apply(modifier='d')
    hx=P(0,.02,1.735); h=cyl(m,*hx,.2*S,.02*S,36); h.rotation_euler=(.06,0,0); cyl(m,hx[0],hx[1],hx[2]+.06*S,.098*S,.12*S,24,r2=.085*S); cyl(m,hx[0],hx[1],hx[2]+.02*S,.102*S,.022*S,24)
    cyl(m,X,Y,Z-.1,2.1,.6,24)
def render(path,cam,look,lens=28,sun=(math.radians(50),0,math.radians(35)),clay=False,samples=48):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=2000; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); co.location=cam; co.rotation_euler=(Vector(look)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); sc.camera=co
    l=bpy.data.lights.new('s','SUN'); l.energy=3.2; l.angle=.01; l.color=(1,.93,.82); lo=bpy.data.objects.new('s',l); lo.rotation_euler=sun; sc.collection.objects.link(lo)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
    if clay: bg.inputs[0].default_value=(.75,.8,.88,1); bg.inputs[1].default_value=.7
    else: e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.join(os.getcwd(),'game3d/m/sky.hdr')); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.8
    box(mat('gnd','8d8a84' if not clay else 'cfc6b2',.95),0,0,-.05,900,900,.1)
    sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.render.resolution_x=1280; sc.render.resolution_y=800; sc.view_settings.view_transform='AgX'; sc.render.filepath=path
    try: bpy.ops.render.render(write_still=True)
    except Exception as ex: sc.cycles.use_denoising=False; print('no denoise',ex); bpy.ops.render.render(write_still=True)
    print('RENDER',path)
def want(n): return not ONLY or n in ONLY
if want('trees'):
    tree('treeA',11,(2.9,2.9,2.5),(0,0,5.6),2.6); tree('treeB',23,(2.3,2.3,3.2),(0,0,6.4),2.8); tree('treeC',37,(3.6,3.3,2.2),(0,0,5.4),2.4)
if want('frac'): voronoi('glass_frac',lambda:mat('glass','9fc4d4',.05,.2),(1.18,.012,1.74),0,34,2,1.7); planter()
if want('greeble'): greeble('greebleA',1); greeble('greebleB',8)
if want('parts'): 
    for n,f in(('shelter',shelter),('belt',belt),('pilaster',pilaster)): part(n,f)
if 'penn' in ONLY:
    reset(); MATS.clear(); penn(mat('chbronze','5d7a68',.45,.7),0,0,0); render('renders/penn.png',(-9,-22,9),(0,0,5.6),50)
if want('hall') and 'penn' not in ONLY:
    reset(); MATS.clear(); cityhall_build(True); render('renders/cityhall_blockout.png',(-95,-165,14),(8,0,62),24,clay=True)
    reset(); MATS.clear(); cityhall_build(False); print('KIT cityhall',sum(len(o.data.polygons) for o in bpy.context.scene.objects if o.type=='MESH')); export('cityhall_raw'); render('renders/cityhall_final.png',(-95,-165,14),(8,0,62),24)
if 'hallx' in ONLY:
    for n,b in(('cityhall',False),('cityhall_low',True)):
        reset(); MATS.clear(); cityhall_build(b)
        if b:
            for o in bpy.context.scene.objects: o.name='x'
        finish(n)
