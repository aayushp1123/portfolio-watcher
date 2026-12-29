# Weapon and gear icons: each is a render of the game's own Blender model, not a drawing.
import bpy,sys,math,os
from mathutils import Vector
OUT=sys.argv[-1]
for n in ['g_pistol','g_shotgun','g_rifle','g_sniper','g_lmg']:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'../src/k/{n}.glb'); sc=bpy.context.scene
    ob=[o for o in sc.objects if o.type=='MESH']; P=[o.matrix_world@Vector(c) for o in ob for c in o.bound_box]; lo=Vector(map(min,zip(*P))); hi=Vector(map(max,zip(*P))); c=(lo+hi)/2; d=hi-lo
    m=bpy.data.materials.new('w'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.85,.85,.85,1); b.inputs['Roughness'].default_value=.6
    for o in ob: o.data.materials.clear(); o.data.materials.append(m)
    ca=bpy.data.cameras.new('c'); ca.type='ORTHO'; ca.ortho_scale=max(d.x,d.y,d.z)*1.16; co=bpy.data.objects.new('c',ca); sc.collection.objects.link(co); side=Vector((0,-1,0)) if d.x>=d.y else Vector((1,0,0)); co.location=c+side*4; co.rotation_euler=(-side).to_track_quat('-Z','Y').to_euler(); sc.camera=co
    for r,e in(((.9,.2,.5),3.2),((.4,0,-1),1.1)): l=bpy.data.lights.new('s','SUN'); l.energy=e; o=bpy.data.objects.new('s',l); o.rotation_euler=r; sc.collection.objects.link(o)
    sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=192; sc.view_settings.view_transform='Standard'; sc.render.filepath=os.path.abspath(f'{OUT}/{n}.png'); bpy.ops.render.render(write_still=True)
