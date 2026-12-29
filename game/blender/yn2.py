# Stage 2: collar and zip, tee, knit cuffs, seams, bag, shoes, locs. Everything is real geometry; textures are baked from it afterwards.
import bpy,bmesh,math,sys,os,random,numpy as np
from mathutils import Vector,Matrix,kdtree
from mathutils.bvhtree import BVHTree
random.seed(int(os.environ.get('SEED','7'))); IN,OUT=sys.argv[1],sys.argv[2]; HEADS=sys.argv[3] if len(sys.argv)>3 else 'Male_Adult_12'; HAIR=os.environ.get('HAIR','locs'); BAG=os.environ.get('BAG','1')=='1'
bpy.ops.wm.open_mainfile(filepath=IN); sc=bpy.context.scene; O=sc.objects; TOP,LEG,INNER,BODY=O['TOP'],O['LEG'],O['INNER'],O['BODY']; arm=[o for o in O if o.type=='ARMATURE'][0]
def J(n): return arm.matrix_world@arm.pose.bones['Bip01 '+n].head
PARTS=['top','leg','trim','tee','bag','sole','upper','metal','hair','mark']   # order = palette slot
def mat(n):
    m=bpy.data.materials.get('P_'+n)
    if not m: m=bpy.data.materials.new('P_'+n)
    return m
def obj(name,verts,faces,part,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces); me.validate(); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); me.materials.append(mat(part))
    for p in me.polygons: p.use_smooth=smooth
    o['part']=part; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def tube(name,pts,rad,part,n=6,caps=True):
    V=[];F=[];pts=[Vector(p) for p in pts]; up=None
    for i,p in enumerate(pts):
        t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); 
        if up is None: up=t.orthogonal().normalized()
        up=(up-t*up.dot(t)).normalized(); s=t.cross(up); r=rad(i/(len(pts)-1)) if callable(rad) else rad
        for k in range(n): a=k/n*math.tau; V.append(p+(up*math.cos(a)+s*math.sin(a))*r)
    for i in range(len(pts)-1):
        for k in range(n): F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    if caps: F.append(tuple(range(n))[::-1]); F.append(tuple((len(pts)-1)*n+k for k in range(n)))
    return obj(name,V,F,part)
def ribbon(name,pts,nrm,w,th,part,widths=None):
    """a strap: rectangular section with softened edges following pts, lying flat against nrm"""
    V=[];F=[];prof=[(-.5,0),(-.46,.75),(-.40,1),(.40,1),(.46,.75),(.5,0)];n=len(prof)
    for i,p in enumerate(pts):
        t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); N=(nrm[i]-t*nrm[i].dot(t)).normalized(); s=t.cross(N); ww=widths(i/(len(pts)-1)) if widths else w
        for a,b in prof: V.append(p+s*a*ww+N*b*th)
    for i in range(len(pts)-1):
        for k in range(n-1): F.append((i*n+k,i*n+k+1,(i+1)*n+k+1,(i+1)*n+k))
        F.append((i*n+n-1,i*n,(i+1)*n,(i+1)*n+n-1))
    F.append(tuple(range(n))); F.append(tuple((len(pts)-1)*n+k for k in range(n))[::-1]); return obj(name,V,F,part)
def bvh(*os_):
    V=[];F=[]
    for o in os_:
        b=len(V); V+=[o.matrix_world@v.co for v in o.data.vertices]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(V,F)
neck,headj=J('Neck'),J('Head'); hipz=J('L Thigh').z; W=J('L Hand'); E=J('L Forearm')
TOP.data.materials.clear(); TOP.data.materials.append(mat('top')); TOP['part']='top'; LEG.data.materials.clear(); LEG.data.materials.append(mat('leg')); LEG['part']='leg'
# iron out places where the cloth folded through itself
def iron(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); t=BVHTree.FromPolygons([v.co for v in INNER.data.vertices],[tuple(p.vertices) for p in INNER.data.polygons]); bad=set()
    for v in bm.verts:
        h=t.find_nearest(v.co); d=v.co-h[0]
        if h[0] and (v.normal.dot(d.normalized() if d.length>.001 else h[1])<.15 or any(v.normal.dot(e.other_vert(v).normal)<.1 for e in v.link_edges)): bad.add(v)
    for _ in range(3): bad|={e.other_vert(v) for v in list(bad) for e in v.link_edges}
    bad=[v for v in bad if not v.is_boundary]
    for _ in range(26): bmesh.ops.smooth_vert(bm,verts=bad,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    allv=[v for v in bm.verts if not v.is_boundary]; bmesh.ops.smooth_vert(bm,verts=allv,factor=.35,use_axis_x=True,use_axis_y=True,use_axis_z=True); print('ironed',len(bad)); bm.to_mesh(o.data); bm.free()
iron(TOP); iron(LEG)
# ---- quarter zip opening, cut out of the front
z0=neck.z-.155; zt=neck.z+.03; gap=lambda z:max(0,(z-z0)/(zt-z0))**.8*.044
def cut(o,test):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if test(f.calc_center_median())],context='FACES'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free()
bm=bmesh.new(); bm.from_mesh(TOP.data); sel=[f for f in bm.faces if f.calc_center_median().y<neck.y-.02 and abs(f.calc_center_median().x)<.07 and f.calc_center_median().z>z0-.03]; bmesh.ops.subdivide_edges(bm,edges=list({e for f in sel for e in f.edges}),cuts=1,use_grid_fill=True); bm.to_mesh(TOP.data); bm.free()
cut(TOP,lambda c:c.y<neck.y-.01 and c.z>z0 and abs(c.x)<gap(c.z))
tb=bvh(TOP); ib=bvh(INNER)
def front(x,z,t=tb,off=.0):
    h=t.ray_cast(Vector((x,-1,z)),Vector((0,1,0))); return (h[0]+h[1]*off,h[1]) if h[0] else None
for s in(-1,1):
    P=[];N=[]
    for i in range(26):
        z=z0-.004+(zt-z0-.005)*i/25; h=None
        for dx in(.004,.008,.012,.018): 
            h=front(s*(gap(z)+dx),z); 
            if h and h[0].y<neck.y: break
        if h: P.append(h[0]+h[1]*.0012); N.append(h[1])
    if len(P)>4:
        ribbon('ziptape',P,N,.011,.0022,'trim'); 
        for i in range(len(P)-1):   # teeth
            for k in range(3): p=P[i].lerp(P[i+1],k/3); q=p+Vector((-s*.0055,0,0))+N[i]*.0016; V=[q+Vector((a*.0019,b*.0014,c*.0011)) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; obj('tooth',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],'metal',False)
h=front(.006,z0-.004); p=h[0]+h[1]*.005; tube('pull',[p,p+Vector((0,-.003,-.012)),p+Vector((0,-.002,-.034))],lambda t:.0035-.0012*abs(t-.5),'metal',8)
# ---- stand collar: follows the neck edge, open at the front, folded edge
bm=bmesh.new(); bm.from_mesh(TOP.data); rim=[v.co.copy() for v in bm.verts if v.is_boundary and v.co.z>neck.z-.05]; bm.free()
def rimat(a):
    d=Vector((math.sin(a),-math.cos(a))); return max(rim,key=lambda p:(Vector((p.x,p.y-neck.y-.01)).normalized().dot(d),0))
A0=.36; NA=56; NZ=7; V=[];F=[]
ring=[rimat(-math.pi*0+A0+(math.tau-2*A0)*i/(NA-1)) for i in range(NA)]
for _ in range(5): ring=[ring[i] if i in(0,NA-1) else (ring[i-1]+ring[i]*2+ring[i+1])/4 for i in range(NA)]
for i,p in enumerate(ring):
    a=A0+(math.tau-2*A0)*i/(NA-1); d=Vector((math.sin(a),-math.cos(a),0)); fr=max(0,math.cos(a)); 
    prof=[(0,-.012,.001),(0,0,.003),(.001,.016,.004),(.003,.034,.0045),(.007,.047,.004),(.011,.0485,.002),(.012,.045,0)]   # leans out, rolls over at the top
    for o_,h_,_t in prof: V.append(p+d*(o_*(1+1.6*fr)+.004)+Vector((0,0,h_*(1-.10*fr))))
for i in range(NA-1):
    for k in range(NZ-1): F.append((i*NZ+k,i*NZ+k+1,(i+1)*NZ+k+1,(i+1)*NZ+k))
col=obj('collar',V,F,'top'); m=col.modifiers.new('s','SOLIDIFY'); m.thickness=.0045; m.offset=0; m=col.modifiers.new('b','SUBSURF'); m.levels=1
# ---- white tee under it, crew neck with a ribbed band
bm=bmesh.new(); bm.from_mesh(INNER.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not(neck.z-.24<v.co.z<neck.z+.005-(neck.y-v.co.y)*.42+.012 and v.co.z>z0-.02 and abs(v.co.x)<(.062 if v.co.z<neck.z-.03 else .12) and v.co.y<neck.y+.05)],context='VERTS'); bm.normal_update()
for v in bm.verts: v.co+=v.normal*.007
for _ in range(5): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
me=bpy.data.meshes.new('tee'); bm.to_mesh(me); bm.free(); me.materials.append(mat('tee')); tee=bpy.data.objects.new('tee',me); sc.collection.objects.link(tee); tee['part']='tee'
for p in me.polygons: p.use_smooth=True
P=[]
for i in range(41):
    a=-1.35+2.7*i/40; d=Vector((math.sin(a),-math.cos(a),0)); z=neck.z+.004-.052*max(0,math.cos(a)); h=ib.ray_cast(Vector((0,neck.y,z))+d*.4,-d); 
    if h[0]: P.append(h[0]+d*.0075)
for _ in range(3): P=[P[i] if i in(0,len(P)-1) else (P[i-1]+P[i]*2+P[i+1])/4 for i in range(len(P))]
ribbon('teeband',P,[Vector((p.x,p.y-neck.y,.03)).normalized() for p in P],.020,.0032,'tee')
# ---- knit cuffs: ribs are real ridges
def cuff(name,c,ax,r0,r1,ln,part,ry=1,ribs=44):
    ax=ax.normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u); V=[];F=[];n=ribs*2; rows=[(0,.86),(.0,1),(.12,1.03),(.5,1.0),(.88,1.02),(1,.98),(1,.84)]
    for t,s in rows:
        for k in range(n): a=k/n*math.tau; r=(r0+(r1-r0)*t)*s*(1+(.018 if k%2 else -.018)); V.append(c+ax*ln*t+(u*math.cos(a)+v*math.sin(a))*r)
    for i in range(len(rows)-1):
        for k in range(n): F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    return obj(name,V,F,part)
def section(o,c,ax,w=.012):
    ax=ax.normalized(); P=[v.co for v in o.data.vertices if abs((v.co-c).dot(ax))<w and (v.co-c).length<.16]
    if len(P)<6: return c,.04
    m=sum(P,Vector())/len(P); return m,sum(((p-m)-ax*(p-m).dot(ax)).length for p in P)/len(P)
for s in(1,-1):
    w=Vector((W.x*s,W.y,W.z)); e=Vector((E.x*s,E.y,E.z)); ax=(w-e).normalized(); c,r=section(TOP,e+(w-e)*.90,ax); ci,ri=section(INNER,w,ax); cuff('cuff',c,ax,min(r*1.0,.056),max(min(ri+.005,.036),.031),.058,'trim')
    f=J('L Foot'); f=Vector((f.x*s,f.y,f.z)); c,r=section(LEG,Vector((f.x,f.y,f.z+.062)),Vector((0,0,-1)),.01); ci,ri=section(INNER,Vector((f.x,f.y,f.z+.01)),Vector((0,0,-1)),.012); cuff('ankle',Vector((c.x,c.y,f.z+.068)),Vector((ci.x-c.x,ci.y-c.y,-.055)),min(r*1.0,.070),.045,.060,'trim',ribs=50)
# waist hem band, following the real hem
hem=hipz-.045
def loopband(o,zc,ln,out,part,name,n=120):
    t=bvh(o); V=[];F=[];rows=[(ln*.5,-.004),(ln*.5,out),(ln*.25,out*1.15),(-ln*.25,out*1.1),(-ln*.5,out),(-ln*.5,-.006)]; R=[]
    for k in range(n):
        a=k/n*math.tau; d=Vector((math.sin(a),-math.cos(a),0)); h=t.ray_cast(Vector((0,.0,zc+ln*.4))+d*.5,-d); R.append((h[0]-Vector((0,0,h[0].z))).dot(d) if h[0] and abs(h[0].x)<.27 else .16)
    for _ in range(6): R=[(R[k-1]+R[k]*2+R[(k+1)%n])/4 for k in range(n)]
    for dz,oo in rows:
        for k in range(n): a=k/n*math.tau; d=Vector((math.sin(a),-math.cos(a),0)); V.append(d*(R[k]*.985+oo+(.0009 if k%2 else -.0009))+Vector((0,0,zc+dz)))
    for i in range(len(rows)-1):
        for k in range(n): F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    return obj(name,V,F,part)
loopband(TOP,hem+.004,.05,.004,'trim','hem')
# seams: raised welts sitting on the cloth
def seam(pts,o,part,r=.0013):
    t=bvh(o); Q=[]
    for p,d in pts:
        h=t.ray_cast(p,d)
        if h[0]: Q.append(h[0]+h[1]*.0004)
    if len(Q)>4: tube('seam',Q,r,part,5)
seam([(Vector((x,-1,neck.z-.145)),Vector((0,1,0))) for x in np.linspace(-.185,.185,60)],TOP,'top')
seam([(Vector((x,1,neck.z-.12)),Vector((0,-1,0))) for x in np.linspace(-.19,.19,60)],TOP,'top')
for s in(1,-1):
    a=J('L UpperArm'); a=Vector((a.x*s,a.y,a.z)); ax=(Vector((E.x*s,E.y,E.z))-a).normalized(); u=Vector((0,1,0)); v=ax.cross(u)
    seam([(a+ax*.02+(u*math.cos(t)+v*math.sin(t))*.3,-(u*math.cos(t)+v*math.sin(t))) for t in np.linspace(-1.9,1.9,60) ] if s>0 else [(a+ax*.02+(u*math.cos(t)-v*math.sin(t))*.3,-(u*math.cos(t)-v*math.sin(t))) for t in np.linspace(-1.9,1.9,60)],TOP,'top')
    seam([(Vector((s*.5,-.01,z)),Vector((-s,0,0))) for z in np.linspace(hipz-.02,.2,70)],LEG,'leg')
    # zipped pocket on the thigh
    pk=[(Vector((s*(.135+.012*i/12),-1,hipz-.02-.15*i/12)),Vector((0,1,0))) for i in range(13)]; t=bvh(LEG); Q=[t.ray_cast(p,d) for p,d in pk]; Q=[(h[0],h[1]) for h in Q if h[0]]
    if len(Q)>4: ribbon('pocket',[p+n*.0006 for p,n in Q],[n for p,n in Q],.010,.0016,'trim'); tube('pzip',[p+n*.0026 for p,n in Q],.0016,'metal',5)
# drawstrings
for s in(1,-1): h=front(s*.016,hem-.012,bvh(LEG)); 
# ---- made-up mark: 215 with three speed bars, on the chest and the thigh
def mark(cx,cz,size,o):
    c=bpy.data.curves.new('m','FONT'); c.body='215'; c.size=size; c.shear=.28; c.space_character=.9; c.offset=.0006; to=bpy.data.objects.new('m',c); sc.collection.objects.link(to); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(to.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(to)
    bm=bmesh.new(); bm.from_mesh(me); 
    for i in range(3):
        y=size*(.12+.2*i); x1=-size*.10+.28*y; x0=x1-size*(.62-.13*i); vs=[bm.verts.new((x,yy,0)) for x,yy in((x0,y),(x1,y),(x1+.03*size,y+size*.09),(x0+.03*size,y+size*.09))]; bm.faces.new(vs)
    bmesh.ops.triangulate(bm,faces=bm.faces); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>size*.25],cuts=2); t=bvh(o); top=[]
    for v in bm.verts: h=t.ray_cast(Vector((cx+v.co.x,-1,cz+v.co.y)),Vector((0,1,0))); v.co=(h[0]+Vector((0,-.0016,0))) if h[0] else Vector((cx+v.co.x,-.12,cz+v.co.y))
    m2=bpy.data.meshes.new('mark'); bm.to_mesh(m2); bm.free(); m2.materials.append(mat('mark')); q=bpy.data.objects.new('mark',m2); sc.collection.objects.link(q); q['part']='mark'
mark(.030,neck.z-.178,.030,TOP); mark(.115,hipz-.20,.036,LEG)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'yn_gear.py')).read())
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('stage2 saved',len(sc.objects))
