# racing stripes for the coupe: two broad bands and two pinstripes, cut out of the real body panels and laid a hair above the paint
import bpy,bmesh,sys
from mathutils import Vector
for sfx in('','_mid','_lo'):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'../src/k/v_coupe{sfx}.glb')
    mt=bpy.data.materials.new('stripe_black');mt.use_nodes=True;mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.006,.007,.009,1)
    src=[o for o in bpy.data.objects if o.type=='MESH' and any(m and m.name=='paint' for m in o.data.materials)];made=0
    for o in src:
        for a,b in((.085,.335),(.365,.385),(-.335,-.085),(-.385,-.365)):
            bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
            k=[i for i,m in enumerate(o.data.materials) if m and m.name=='paint'];bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index not in k],context='FACES')
            for y,s in((a,-1),(b,1)):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,y,0),plane_no=(0,s,0),clear_outer=True)
            bm.normal_update();bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z<(.22 if abs(f.calc_center_median().x)<1.9 else -.2) or f.calc_center_median().z<.42],context='FACES')
            if not bm.faces:bm.free();continue
            for v in bm.verts:
                n=Vector((0,0,0))
                for f in v.link_faces:n+=f.normal
                v.co+=(n.normalized() if n.length else Vector((0,0,1)))*(.0035 if sfx=='' else .006)
            me=bpy.data.meshes.new('s');bm.to_mesh(me);made+=len(bm.faces);bm.free();me.materials.clear();me.materials.append(mt)
            for p in me.polygons:p.material_index=0;p.use_smooth=True
            while me.color_attributes:me.color_attributes.remove(me.color_attributes[0])
            bpy.context.collection.objects.link(bpy.data.objects.new('stripe',me))
    print(sfx,'stripe faces',made);bpy.ops.export_scene.gltf(filepath=f'../src/k/v_coupegt{sfx}.glb',export_yup=True,export_apply=True)
