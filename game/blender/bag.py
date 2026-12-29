# a full trash bag: slumped body, creases running up to a gathered neck, two tied ears. Light enough to pile up by the dozen.
import bpy,math,random
from mathutils import Vector,noise
bpy.ops.wm.read_factory_settings(use_empty=True);random.seed(4)
N,K=34,19;V=[];F=[]
def ring(r,z,i,a):
    p=Vector((math.cos(a),math.sin(a),z*2.2));up=max(0,(z-.24)/.26)
    fold=(math.sin(a*9+noise.noise(p*1.3)*5)*.10+math.sin(a*17+3*noise.noise(p*2))*.05)*up**1.3
    lump=noise.noise(p*1.35+Vector((3,1,7)))*.17*(1-up*.7)+noise.noise(p*3.3)*.05
    q=r*(1+fold+lump);return(q*math.cos(a)*1.05,q*math.sin(a)*.93,z+noise.noise(p*2+Vector((9,9,9)))*.03*(z>.03))
prof=[(.10,0),(.20,0),(.255,.012),(.29,.045),(.312,.09),(.322,.14),(.318,.19),(.302,.24),(.272,.29),(.232,.335),(.185,.375),(.135,.408),(.088,.435),(.055,.455),(.037,.472),(.034,.486),(.046,.500),(.064,.516),(.070,.527)]
for k,(r,z) in enumerate(prof):
    for i in range(N):
        a=i/N*math.tau
        if k>14:                                   # the ears: the neck opens into two flaps
            e=abs(math.cos(a))**1.6;V.append((r*math.cos(a)*(1+(k-14)*.34*e),r*math.sin(a)*(.8+.1*math.sin(a*7)),z+(k-14)*.016*e+.004*math.sin(a*11)))
        else:V.append(ring(r,z,i,a))
for k in range(len(prof)-1):
    for i in range(N):
        j=(i+1)%N;F.append((k*N+i,k*N+j,(k+1)*N+j,(k+1)*N+i))
F.append(tuple(reversed(range(N))));c=len(V);V.append((0,0,.468))
for i in range(N):F.append(((len(prof)-1)*N+i,(len(prof)-1)*N+(i+1)%N,c))
m=bpy.data.meshes.new('bag');m.from_pydata(V,[],F);m.update()
for p in m.polygons:p.use_smooth=len(p.vertices)<9
mt=bpy.data.materials.new('bag');mt.use_nodes=True;b=mt.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.013,.015,1);b.inputs['Roughness'].default_value=.30
m.materials.append(mt);o=bpy.data.objects.new('l_bag',m);bpy.context.collection.objects.link(o)
bpy.ops.export_scene.gltf(filepath='../src/k/l_bag.glb',export_yup=True,export_apply=True);print('tris',sum(len(p.vertices)-2 for p in m.polygons))
