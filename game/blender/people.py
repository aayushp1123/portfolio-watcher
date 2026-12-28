# Blender pass for the people: bake contact shading per vertex, then a posed line-up render.
import bpy,sys,os,json,math,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
MODE=sys.argv[1]; NAMES=sys.argv[2:]
def load(n):
    old=set(bpy.context.scene.objects); bpy.ops.import_scene.gltf(filepath=f'conv/out/{n}.glb',merge_vertices=False); return [o for o in bpy.context.scene.objects if o not in old]
def dress(objs):
    done={}
    for o in objs:
        if o.type!='MESH': continue
        for sl in o.material_slots:
            m=sl.material; k=m.name.split('.')[0]; p,part=k.split('_')[:2]; m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputMaterial'); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(b.outputs[0],out.inputs[0])
            f=f'av2/{p}_{part}_color.webp'
            if not os.path.exists(f): continue
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(f),check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color'])
            if part=='opacity': nt.links.new(t.outputs[1],b.inputs['Alpha'])
            b.inputs['Roughness'].default_value=.48 if part=='head' else .8
            if part=='head': b.inputs['Subsurface Weight'].default_value=.18; b.inputs['Subsurface Radius'].default_value=(1,.3,.15); b.inputs['Subsurface Scale'].default_value=.012
            g=f'av2/{p}_{part}_normal.webp'
            if os.path.exists(g): q=nt.nodes.new('ShaderNodeTexImage'); q.image=bpy.data.images.load(os.path.abspath(g),check_existing=True); q.image.colorspace_settings.name='Non-Color'; nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(q.outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],b.inputs['Normal'])
if MODE=='bake':
    for n in NAMES:
        bpy.ops.wm.read_factory_settings(use_empty=True); objs=[o for o in load(n) if o.type=='MESH' and o.parent]; bpy.context.view_layer.update(); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=20; w=bpy.data.worlds.new('w'); sc.world=w; H=max((o.matrix_world@Vector(c)).z for o in objs for c in o.bound_box)-min((o.matrix_world@Vector(c)).z for o in objs for c in o.bound_box); w.light_settings.distance=H*.14; res={}; print('H',H)
        for o in objs:
            if not len(o.data.polygons): continue
            M=o.matrix_world; N=M.to_3x3().inverted().transposed(); V=[M@v.co for v in o.data.vertices]; T=BVHTree.FromPolygons(V,[tuple(p.vertices) for p in o.data.polygons]); D=H*.13; rng=np.random.default_rng(1); r1=rng.random(40); r2=rng.random(40)*math.tau; L=np.stack([np.sqrt(r1)*np.cos(r2),np.sqrt(r1)*np.sin(r2),np.sqrt(1-r1)],1); out=np.ones(len(V),'f')
            for i,v in enumerate(o.data.vertices):
                n_=(N@v.normal).normalized(); t=n_.orthogonal().normalized(); b_=n_.cross(t); p=V[i]+n_*.006; s_=0
                for x,y,z in L:
                    h=T.ray_cast(p,t*x+b_*y+n_*z,D); s_+=1 if h[0] is None else min(1,h[3]/D)
                out[i]=s_/len(L)
            res[o.name]=out
            pos=np.empty(len(o.data.vertices)*3,'f'); o.data.vertices.foreach_get('co',pos); res['pos_'+o.name]=pos
        np.savez(f'av2/ao_{n}.npz',**res); print('AO',n,{k:(len(v),round(float(v.mean()),2)) for k,v in res.items() if not k.startswith('pos_')})
else:
    bpy.ops.wm.read_factory_settings(use_empty=True); clips={}
    for g in'mf':
        o=load.__wrapped__(g) if 0 else None; old=set(bpy.context.scene.objects); acts=set(bpy.data.actions); bpy.ops.import_scene.gltf(filepath=f'game3d/av/{g}_idle_neutral_01.glb'); clips[g]=[a for a in bpy.data.actions if a not in acts][0]
        for q in [x for x in bpy.context.scene.objects if x not in old]: bpy.data.objects.remove(q)
    n=len(NAMES)
    for i,nm in enumerate(NAMES):
        ob=load(nm); dress(ob); arm=[o for o in ob if o.type=='ARMATURE'][0]; g='f' if 'Female' in nm else 'm'; ad=arm.animation_data or arm.animation_data_create(); ad.action=clips[g]
        try: ad.action_slot=clips[g].slots[0]
        except Exception as e: print('slot',e)
        root=[o for o in ob if o.parent is None][0]; ob2=[o for o in ob if o.type=='MESH']; bpy.context.view_layer.update(); zs=[(o.matrix_world@Vector(c)).z for o in ob2 for c in o.bound_box]; s=1.75/(max(zs)-min(zs)); root.scale=[v*s for v in root.scale]; root.location=((i%8-(min(n,8)-1)/2)*.78,(i//8)*1.1,0); 
    sc=bpy.context.scene; sc.frame_set(12); bpy.context.view_layer.update()
    c=bpy.data.cameras.new('c'); c.lens=50; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); co.location=(0,-8.4,1.5); co.rotation_euler=(Vector((0,0,.98))-co.location).to_track_quat('-Z','Y').to_euler(); sc.camera=co
    l=bpy.data.lights.new('s','SUN'); l.energy=3; l.angle=.03; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.8,.1,.6); sc.collection.objects.link(lo); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.abspath('game3d/m/sky.hdr')); w.node_tree.links.new(e.outputs[0],w.node_tree.nodes['Background'].inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=60); sc.render.engine='CYCLES'; sc.cycles.samples=40; sc.render.resolution_x=1400; sc.render.resolution_y=620; sc.view_settings.view_transform='AgX'; sc.render.filepath=os.path.abspath('renders/people.png'); sc.cycles.use_denoising=True; bpy.ops.render.render(write_still=True); print('RENDER')
