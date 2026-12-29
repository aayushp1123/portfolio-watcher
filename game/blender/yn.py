# A young Philadelphian, dressed piece by piece: every garment is its own mesh, draped by cloth simulation over the body,
# then skinned to the body's bones. Stage 1 drapes the cloth (saved to a .blend); stage 2 (yn2.py) adds hair, shoes, bag and bakes.
import bpy,bmesh,math,sys,os,numpy as np
from mathutils import Vector,Matrix,kdtree
from mathutils.bvhtree import BVHTree
AV='../src/av/'; BASE=sys.argv[1] if len(sys.argv)>1 else 'Male_Adult_12'; OUT=sys.argv[2] if len(sys.argv)>2 else '/tmp/yn/drape.blend'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=AV+BASE+'.glb'); bpy.context.view_layer.update()
body=max((o for o in sc.objects if o.type=='MESH'),key=lambda o:len(o.data.vertices)); arm=[o for o in sc.objects if o.type=='ARMATURE'][0]; body.name='BODY'
MW=body.matrix_world.copy(); gname={g.index:g.name.replace('Bip01 ','').replace('Bip01_','').replace(' ','_') for g in body.vertex_groups}

_ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get()); _A=np.array([MW@v.co for v in body.data.vertices]); _B=np.array([_ev.matrix_world@v.co for v in _ev.data.vertices])
_a,_b=_A.mean(0),_B.mean(0); _U,_s,_Vt=np.linalg.svd((_A-_a).T@(_B-_b)); _d=np.sign(np.linalg.det(_Vt.T@_U.T)); _R=_Vt.T@np.diag([1,1,_d])@_U.T; FIX=Matrix(_R.tolist()).to_4x4(); FIX.translation=Vector((_b-_R@_a).tolist())
print('pose fit error',float(np.abs((_R@_A.T).T+(_b-_R@_a)-_B).max())); MW=FIX@MW; sc['fix']=[x for r in FIX for x in r]
co=[MW@v.co for v in body.data.vertices]; dom=[gname[max(v.groups,key=lambda g:g.weight).group] if v.groups else 'Pelvis' for v in body.data.vertices]
def J(n):
    b=arm.pose.bones.get('Bip01 '+n) or arm.pose.bones.get('Bip01_'+n.replace(' ','_')); return arm.matrix_world@b.head
print('bones',{n:tuple(round(x,3) for x in J(n)) for n in['Pelvis','Spine2','Neck','Head','L UpperArm','L Forearm','L Hand','L Thigh','L Calf','L Foot','L Toe0']})
# ---- a clean closed body to work from: everything below the head, voxel-remeshed
def solid(keep,name,vox=.011,grow=0):
    bm=bmesh.new(); bm.from_mesh(body.data); bm.transform(MW); bm.verts.ensure_lookup_table(); mi={i for i,m in enumerate(body.data.materials) if 'body' in m.name}
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if not keep(f)],context='FACES'); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.012; m.offset=-1; m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox; m=o.modifiers.new('s2','SMOOTH'); m.factor=.5; m.iterations=8
    dg=bpy.context.evaluated_depsgraph_get(); me2=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me2; o.select_set(False); return o
allb=solid(lambda f:True,'INNER',.012)
# outer skin only: drop the hidden inside shells
def outer(o):
    bm=bmesh.new(); bm.from_mesh(o.data); seen=set(); best=None
    for v in bm.verts:
        if v in seen: continue
        st=[v]; seen.add(v); c=[]
        while st:
            a=st.pop(); c.append(a)
            for e in a.link_edges:
                b=e.other_vert(a)
                if b not in seen: seen.add(b); st.append(b)
        if best is None or len(c)>len(best): best=c
    bs=set(best); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in bs],context='VERTS'); bm.to_mesh(o.data); bm.free()
outer(allb); print('inner',len(allb.data.vertices))
kd=kdtree.KDTree(len(co)); [kd.insert(c,i) for i,c in enumerate(co)]; kd.balance()
near=lambda p:dom[kd.find(p)[1]]
TOP=('Spine','Spine1','Spine2','Clavicle','UpperArm','Forearm','Neck','Pelvis','Hand'); LEG=('Pelvis','Thigh','Calf','Spine','Foot')
isin=lambda n,l:any(n==k or n.endswith('_'+k) for k in l)
def garment(name,test,loose,sub=1):
    """copy the part of the body it covers, ease it outward, and give it enough points to fold"""
    bm=bmesh.new(); bm.from_mesh(allb.data); bm.verts.ensure_lookup_table(); bad=[v for v in bm.verts if not test(v.co,near(v.co))]; bmesh.ops.delete(bm,geom=bad,context='VERTS')
    # keep the biggest piece
    comp=[]; seen=set()
    for v in bm.verts:
        if v in seen: continue
        st=[v]; seen.add(v); c=[]
        while st:
            a=st.pop(); c.append(a)
            for e in a.link_edges:
                b=e.other_vert(a)
                if b not in seen: seen.add(b); st.append(b)
        comp.append(c)
    comp.sort(key=len,reverse=True); bmesh.ops.delete(bm,geom=[v for c in comp[1:] for v in c],context='VERTS')
    for _ in range(34): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update(); mv=[(v,v.normal*loose(v.co)) for v in bm.verts]
    for v,d in mv: v.co+=d
    # straight, clean edges
    for _ in range(12):
        nb={v:sum((e.other_vert(v).co for e in v.link_edges if e.is_boundary),Vector())/2 for v in bm.verts if v.is_boundary and sum(e.is_boundary for e in v.link_edges)==2}
        for v,p in nb.items(): v.co=v.co.lerp(p,.5)
    for f in bm.faces: f.smooth=True
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
W=J('L Hand'); E=J('L Forearm'); AX=(W-E).normalized(); L=(W-E).length; neck=J('Neck'); head=J('Head'); hipz=J('L Thigh').z; ank=J('L Foot').z; crotch=J('Pelvis').z
def arm_t(p): q=Vector((abs(p.x),p.y,p.z)); return (q-E).dot(AX)/L
sx=1 if W.x>0 else -1
def arm_t(p):
    q=Vector((abs(p.x)*sx,p.y,p.z)); return (q-E).dot(AX)/L
HEM=hipz-.045
def t_top(p,n):
    if p.z<neck.z-.2 and abs(p.x)<.235 and not isin(n,('Hand',)) and 'Finger' not in n: return p.z>HEM
    if n=='Head' or not isin(n,TOP): return False
    if abs(p.x)>abs(E.x)*.8 and arm_t(p)>.93: return False
    if isin(n,('Hand','Finger')): return arm_t(p)<.93
    return p.z>HEM and p.z<neck.z+.035+ (p.y-neck.y)*.45
WAIST=hipz+.085
def t_leg(p,n): return p.z<WAIST and p.z>ank+.045 and abs(p.x)<.42 and not isin(n,('Hand','Forearm','UpperArm')) and not 'Finger' in n
st=lambda a,b,x:max(0,min(1,(x-a)/(b-a)))
def l_top(p):
    t=arm_t(p) if abs(p.x)>.22 else -9
    if t>-2: return .010+.012*st(-1.2,.1,t)-.012*st(.55,.95,t)
    return .009+.016*st(neck.z-.05,hipz+.1,p.z)-.006*st(HEM+.08,HEM,p.z)
def l_leg(p): z=p.z; k=J('L Calf').z; return .010+.012*st(WAIST,hipz-.15,z)-.013*st(k-.02,ank+.05,z)
top=garment('TOP',t_top,l_top); leg=garment('LEG',t_leg,l_leg); print('cut',len(top.data.vertices),len(leg.data.vertices))
# ---- the collider is a slightly slimmer body so the cloth has room to hang
def slim(o,d):
    bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); mv=[(v,v.normal*d) for v in bm.verts]
    for v,e in mv: v.co-=e
    bm.to_mesh(o.data); bm.free()
slim(allb,.010); c=allb.modifiers.new('c','COLLISION'); allb.collision.thickness_outer=.004; allb.collision.cloth_friction=14; allb.collision.damping=.5
def drape(o,pin,grow,frames,stiff,bend):
    g=o.vertex_groups.new(name='pin'); bm=bmesh.new(); bm.from_mesh(o.data); P={v.index:pin(v.co,v.is_boundary) for v in bm.verts}; bm.free()
    for i,w in P.items():
        if w>0: g.add([i],w,'REPLACE')
    m=o.modifiers.new('cloth','CLOTH'); s=m.settings; s.quality=7; s.mass=.22; s.tension_stiffness=s.compression_stiffness=stiff; s.shear_stiffness=stiff*.35; s.bending_stiffness=bend; s.tension_damping=s.compression_damping=8; s.vertex_group_mass='pin'; s.shrink_min=grow; s.air_damping=2
    cs=m.collision_settings; cs.distance_min=.004; cs.collision_quality=3; cs.use_self_collision=True; cs.self_distance_min=.004; cs.self_friction=6
    m.point_cache.frame_start=1; m.point_cache.frame_end=frames
def finish(o):
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    for p in me.polygons: p.use_smooth=True
def p_top(p,b):
    t=arm_t(p) if abs(p.x)>.22 else -9
    a=st(.80,.93,t); n=st(neck.z-.045,neck.z+.0,p.z) if abs(p.x)<.12 else 0; h=.85*st(HEM+.035,HEM+.005,p.z) if abs(p.x)<.3 else 0; return max(a,n,h,1 if b else 0)
def p_leg(p,b): return max(st(WAIST-.05,WAIST-.01,p.z),st(ank+.075,ank+.055,p.z),1 if b else 0)
FR=int(os.environ.get('FR','46'))
drape(leg,p_leg,-.07,FR,14,1.1); drape(top,p_top,-.075,FR,12,.8)
sc.frame_start=1; sc.frame_end=FR
import time; t0=time.time()
for f in range(1,FR+1): sc.frame_set(f)
print('sim',round(time.time()-t0,1),'s')
finish(leg); finish(top)
allb.modifiers.clear(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT)); print('saved')
