# Stage 3: thin the big garments, unwrap, bake folds and contact shade from the full-detail clothes, skin, export.
import bpy,bmesh,math,sys,os,numpy as np
from mathutils import Vector,Matrix,kdtree
IN,NAME=sys.argv[1],sys.argv[2]; RES=int(os.environ.get('RES','2048')); LOD=float(os.environ.get('LOD','1')); AV=os.path.abspath('../src/av')
bpy.ops.wm.open_mainfile(filepath=IN); sc=bpy.context.scene; O=sc.objects; BODY=O['BODY']; arm=BODY.find_armature(); SKIN=O['SKIN']
SLOT=['top','leg','trim','tee','bag','sole','upper','metal','hair','mark']
dg=bpy.context.evaluated_depsgraph_get()
def real(o,ratio=1,sub=0):
    n=o.copy(); n.data=o.data.copy(); sc.collection.objects.link(n)
    if sub: m=n.modifiers.new('u','SUBSURF'); m.levels=sub
    if ratio<1: m=n.modifiers.new('d','DECIMATE'); m.ratio=ratio
    bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(n.evaluated_get(bpy.context.evaluated_depsgraph_get())); n.modifiers.clear(); n.data=me; me.transform(n.matrix_world); n.matrix_world=Matrix(); n.parent=None
    a=me.attributes.new('part','FLOAT','POINT'); a.data.foreach_set('value',[float(SLOT.index(o['part']))]*len(me.vertices)); b=me.attributes.new('kind','FLOAT','POINT'); b.data.foreach_set('value',[float(KIND.get(o.name.split('.')[0],0))]*len(me.vertices)); return n
KIND={'bag':1,'bagp':1,'bags':1,'haul':1,'piping':1,'bzip':1,'bpull':1,'strap':3,'webbing':3,'web2':3,'buckle':3}
for k in('outsole','mid1','mid2','upper','over1','toe','eyestay','heel','tongue','lace','bow','end','collarpad','sock'): KIND[k]=2
def join(l,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in l: o.select_set(True); o.hide_render=False
    bpy.context.view_layer.objects.active=l[0]; bpy.ops.object.join(); l[0].name=name; return l[0]
parts=[o for o in O if o.type=='MESH' and 'part' in o and o['part'] not in('skin',)]; wear=[o for o in parts if o['part']!='hair']; hair=[o for o in parts if o['part']=='hair']
THIN={'TOP':.30,'LEG':.30,'collar':.35,'bag':.5,'bagp':.5,'bags':.5,'upper':.45,'over1':.4,'toe':.4,'eyestay':.4,'heel':.4,'cuff':.5,'ankle':.45,'hem':.5}
low=join([real(o,THIN.get(o.name.split('.')[0],1)*LOD) for o in wear],'LOW'); high=join([real(o,1,1 if o.name in('TOP','LEG') else 0) for o in wear],'HIGH')
for x in(low,high): x.data.materials.clear()
print('low tris',sum(len(p.vertices)-2 for p in low.data.polygons),'high',len(high.data.polygons))
for p in low.data.polygons: p.use_smooth=True
bpy.ops.object.select_all(action='DESELECT'); low.select_set(True); bpy.context.view_layer.objects.active=low; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0016,area_weight=.3); bpy.ops.object.mode_set(mode='OBJECT')
# ---- bake
hm=bpy.data.materials.new('h'); hm.use_nodes=True; high.data.materials.append(hm); lm=bpy.data.materials.new(NAME.split('_')[0]+'_wear'); lm.use_nodes=True; low.data.materials.append(lm); nt=lm.node_tree; tn=nt.nodes.new('ShaderNodeTexImage'); nt.nodes.active=tn
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=.12
for o in O:
    if o not in(low,high): o.hide_render=True
B=sc.render.bake; B.use_selected_to_active=True; B.cage_extrusion=.0045; B.max_ray_distance=.011; B.margin=6; B.use_clear=True
bpy.ops.object.select_all(action='DESELECT'); high.select_set(True); low.select_set(True); bpy.context.view_layer.objects.active=low
res={}
for kind,s in(('NORMAL',1),('AO',20)):
    im=bpy.data.images.new(kind,RES,RES,float_buffer=False); im.colorspace_settings.name='Non-Color'; tn.image=im; sc.cycles.samples=s; bpy.ops.object.bake(type=kind); a=np.empty(RES*RES*4,'f'); im.pixels.foreach_get(a); res[kind]=a.reshape(RES,RES,4)[::-1,:,:3].copy()
np.savez_compressed(f'/tmp/yn/{NAME}_bake.npz',**{k:(v*255).astype('uint8') for k,v in res.items()})
bpy.data.objects.remove(high)
# ---- hair: one strip of texture shared by every strand
if hair:
    H=[]
    for o in hair:
        n=real(o); me=n.data; uv=me.uv_layers.new(name='UVMap'); nn=7
        for p in me.polygons:
            for li in p.loop_indices: vi=me.loops[li].vertex_index; k=vi%nn; i=vi//nn; uv.data[li].uv=(k/nn if not(k==0 and max(me.loops[q].vertex_index%nn for q in p.loop_indices)==nn-1) else 1.0,i/16)
        H.append(n)
    HAIR=join(H,'HAIR'); m=bpy.data.materials.new('yn_hair'); HAIR.data.materials.clear(); HAIR.data.materials.append(m)
    if LOD<1: q=HAIR.modifiers.new('d','DECIMATE'); q.ratio=max(.3,LOD); me=bpy.data.meshes.new_from_object(HAIR.evaluated_get(bpy.context.evaluated_depsgraph_get())); HAIR.modifiers.clear(); HAIR.data=me
    print('hair tris',sum(len(p.vertices)-2 for p in HAIR.data.polygons))
# ---- skin weights from the body underneath
FIX=Matrix([list(sc['fix'])[i*4:i*4+4] for i in range(4)]); RAW=BODY.matrix_world.copy(); P=FIX@RAW
gn={g.index:g.name for g in BODY.vertex_groups}; bv=[P@v.co for v in BODY.data.vertices]; kd=kdtree.KDTree(len(bv)); [kd.insert(c,i) for i,c in enumerate(bv)]; kd.balance(); BW=[{gn[g.group]:g.weight for g in v.groups} for v in BODY.data.vertices]
S2='Bip01 '; toe=arm.matrix_world@arm.pose.bones['Bip01 L Toe0'].head
def weigh(o,f):
    me=o.data; n=len(me.vertices); W=[]
    kind=[x.value for x in me.attributes['kind'].data] if 'kind' in me.attributes else [0]*n
    for v in me.vertices: W.append(f(v.co,kind[v.index]))
    if o is low:   # soften so sleeves and knees bend in a curve
        nb=[[] for _ in range(n)]
        for e in me.edges: a,b=e.vertices; nb[a].append(b); nb[b].append(a)
        for _ in range(3):
            W2=[]
            for i in range(n):
                if kind[i] in(1,2) or not nb[i]: W2.append(W[i]); continue
                d={k:x*.5 for k,x in W[i].items()}
                for j in nb[i]:
                    for k,x in W[j].items(): d[k]=d.get(k,0)+x*.5/len(nb[i])
                W2.append(d)
            W=W2
    G={}
    for i,d in enumerate(W):
        t=sorted(d.items(),key=lambda q:-q[1])[:4]; s=sum(x for _,x in t) or 1
        for k,x in t: (G.get(k) or G.setdefault(k,o.vertex_groups.new(name=k))).add([i],x/s,'REPLACE')
def near(co,only=None):
    d={}
    for c,i,r in kd.find_n(co,6):
        w=1/(r+.004)
        for k,x in BW[i].items():
            if only and not only(k): continue
            d[k]=d.get(k,0)+x*w
    return d or {S2+'Spine2':1}
def fw(co,k):
    if k==1: return {S2+'Spine2':.75,S2+'Spine1':.25}
    if k==2:
        s='L' if co.x>0 else 'R'; t=max(0,min(1,(toe.y+.03-co.y)/.05)); return {f'{S2}{s} Foot':1-t,f'{S2}{s} Toe0':t} if t>0 else {f'{S2}{s} Foot':1}
    if k==3: return near(co,lambda n:'Spine' in n or 'Clavicle' in n or 'Neck' in n)
    return near(co,lambda n:not any(q in n for q in('Finger','Head','Eye','Mouth','Jaw','Cheek','Toe')) )
weigh(low,fw)
if hair: weigh(HAIR,lambda c,k:{S2+'Head':1})
# ---- back into the bones' own space and out
keep=[low,SKIN]+([HAIR] if hair else [])
for o in keep:
    o.data.transform(P.inverted()@o.matrix_world); o.parent=BODY.parent; o.matrix_parent_inverse=BODY.matrix_parent_inverse; o.matrix_basis=BODY.matrix_basis
    if BODY.parent_type=='BONE': o.parent_type='BONE'; o.parent_bone=BODY.parent_bone
    for m in list(o.modifiers): o.modifiers.remove(m)
    m=o.modifiers.new('a','ARMATURE'); m.object=arm
for a in list(low.data.attributes):
    if a.name=='kind': low.data.attributes.remove(a)
low.data.attributes['part'].name='_part'
if hair:
    for n in('part','kind'):
        if n in HAIR.data.attributes: HAIR.data.attributes.remove(HAIR.data.attributes[n])
bpy.ops.object.select_all(action='DESELECT'); keepset=set(keep)|{arm}
q=arm
while q: q.hide_set(False); q.select_set(True); q=q.parent
for o in keep: o.hide_set(False); o.select_set(True)
for m in SKIN.data.materials: m.name=m.name.split('.')[0]
bpy.ops.export_scene.gltf(filepath=f'/tmp/yn/{NAME}.glb',use_selection=True,export_animations=False,export_skins=True,export_attributes=True,export_materials='EXPORT',export_image_format='NONE',export_yup=True,export_apply=False,export_tangents=False)
print('exported',os.path.getsize(f'/tmp/yn/{NAME}.glb'))
