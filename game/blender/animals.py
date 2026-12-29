# dog: smooth body, fur-length mask, coat map, glossy eyes, wet nose and claws, all in one skinned mesh
import bpy,sys,os,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
M=os.path.join(os.getcwd(),'..','src','m')
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=sys.argv[1])
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
o=bpy.data.objects['Dog']; arm=bpy.data.objects['DogArmature']; bpy.context.view_layer.objects.active=o
w=o.modifiers.new('w','WELD'); w.merge_threshold=.00002; s=o.modifiers.new('s','SUBSURF'); s.levels=2
for i,n in enumerate(('w','s')): bpy.ops.object.modifier_move_to_index(modifier=n,index=i)
for n in('w','s'): bpy.ops.object.modifier_apply(modifier=n)
v=[x.co.copy() for x in o.data.vertices]; lo=[min(a[i] for a in v) for i in range(3)]; hi=[max(a[i] for a in v) for i in range(3)]; d=[hi[i]-lo[i] for i in range(3)]

EY,EZ=-.4327,.1738
CX=-.0072; bv=BVHTree.FromPolygons([a*1000 for a in v],[list(p.vertices) for p in o.data.polygons]); [print(y,'z',[round(f(-a.z for a in v if abs(a.y-y)<.0006),4) for f in(min,max)],'w',round(max(abs(a.x-CX) for a in v if abs(a.y-y)<.0006),4)) for y in(-.427,-.428,-.429,-.430,-.431,-.432,-.433,-.434,-.436,-.438)]; import bmesh
me=o.data; col=me.color_attributes.new('Color','FLOAT_COLOR','POINT')
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
for i,p in enumerate(v): # up is -z, forward is +y
    h=-p.z; head=sm(-.4385,-.4335,p.y); snout=sm(-.4335,-.4285,p.y); low=1-sm(.1425,.1500,h); ear=sm(.1745,.1760,h)*(1 if abs(p.x-CX)>.0018 else 0)
    nose=sm(-.4275,-.4268,p.y)*sm(.1702,.1712,h); belly=1-sm(.1530,.1575,h); fur=max(.12,1-.65*head-.55*low-.3*snout)*(1-nose); tail=1-sm(-.4835,-.4760,p.y)
    col.data[i].color=(fur*(1-.3*ear),nose,max(low,belly*.6,snout*.35),1)
grp=o.vertex_groups['Bone.003']; bm=bmesh.new(); bm.from_mesh(me); L=bm.verts.layers.deform.active; C=bm.verts.layers.float_color['Color']; mi=len(me.materials); 
def ball(c,r,cl,sq=(1,1,1)):
    g=bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=9,radius=1)['verts']
    for q in g: q.co=Vector((c[0]+q.co.x*r*sq[0],c[1]+q.co.y*r*sq[1],c[2]+q.co.z*r*sq[2])); q[L][grp.index]=1; q[C]=cl
for sd in(1,-1):
    hit=bv.ray_cast(Vector((CX+sd*.006,EY,-EZ))*1000,Vector((-sd,0,0)))[0]/1000; print('eye',hit); ball((hit.x-sd*.00022,hit.y,hit.z),.00062,(0,1,0,1))
tip=max(v,key=lambda a:a.y); print('tip',tip); ball((CX,tip.y-.0003,-.17165),.00085,(0,.8,0,1),(1.2,.7,.8))
for f in bm.faces: f.smooth=True
bm.to_mesh(me); bm.free()
bpy.ops.export_scene.gltf(filepath=os.path.join(M,'dog2.glb'),export_format='GLB',export_yup=True,export_animations=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True); print('ok',len(me.vertices))
