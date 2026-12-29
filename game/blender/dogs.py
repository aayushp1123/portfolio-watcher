# Philadelphia's common dogs, each reshaped from one rigged body: skull, muzzle, ears, chest, legs, tail and coat are set per breed.
# Vertex colour = coat colour, alpha = fur length. usage: dogs.py source.glb breed
import bpy,sys,os,math,random
from mathutils import Vector,noise
from mathutils.bvhtree import BVHTree
import bmesh
SRC,name=sys.argv[1],sys.argv[2]; M=os.path.join(os.getcwd(),'..','src','m')
hexc=lambda h:tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
#        leg  body  snout  snw  head  ear  tail  fur   chest neck
B=dict(
 pitbull=(.92,1.22,.70,1.42,1.22,.55,.90,.10,1.18,1.25), labrador=(1.0,1.08,.95,1.12,1.06,.9,1.05,.22,1.05,1.1), golden=(1.0,1.10,1.0,1.08,1.04,.95,1.1,.85,1.05,1.15), shepherd=(1.05,1.0,1.18,.95,1.0,2.1,1.15,.55,1.05,1.12),
 frenchie=(.62,1.30,.30,1.75,1.42,1.7,.22,.08,1.22,1.4), poodle=(1.12,.92,1.15,.80,1.02,1.0,.7,.95,1.0,1.0), yorkie=(.62,1.0,.52,1.0,1.18,1.6,.55,1.25,.95,1.0), chihuahua=(.82,.92,.58,.85,1.34,2.5,.85,.10,.95,.85), shihtzu=(.52,1.18,.36,1.5,1.30,.8,.8,1.45,1.0,1.2))
leg,body,sn,snw,hd,er,tl,furk,chest,neck=B[name]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC)
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
o=bpy.data.objects['Dog']; bpy.context.view_layer.objects.active=o
w=o.modifiers.new('w','WELD'); w.merge_threshold=.00002; s=o.modifiers.new('s','SUBSURF'); s.levels=2
for i,n in enumerate(('w','s')): bpy.ops.object.modifier_move_to_index(modifier=n,index=i)
for n in('w','s'): bpy.ops.object.modifier_apply(modifier=n)
me=o.data; CX=-.0072; V=[x.co.copy() for x in me.vertices]; lo=min(-a.z for a in V)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
HB=.1500; HC=Vector((CX,-.4345,-.1700))
def warp(p):
    x,y,h=p.x,p.y,-p.z; H=sm(-.4405,-.4355,y)*sm(.1600,.1650,h); S=sm(-.4338,-.4318,y)
    if h<HB+.001 and y<-.436: h=HB-(HB-h)*leg if h<HB else h
    bodyk=(1-H)*sm(HB-.002,HB+.003,h)*sm(-.4850,-.4790,y); front=sm(-.4600,-.4480,y); x=CX+(x-CX)*(1+(body-1)*bodyk*(1-front*.0)+(chest-1)*bodyk*front); nk=sm(-.4470,-.4420,y)*(1-sm(-.4395,-.4365,y)); x=CX+(x-CX)*(1+(neck-1)*nk)
    if H>0:   # skull about its middle, then the muzzle along its own line, then the ears
        k=1+(hd-1)*H; x=CX+(x-CX)*k; y=HC.y+(y-HC.y)*k; h=-HC.z+(h+HC.z)*k
        ys=HC.y+(-.4335-HC.y)*k
        if y>ys: y=ys+(y-ys)*sn; x=CX+(x-CX)*(1+(snw-1)*S)
        top=-HC.z+(.1742+HC.z)*k
        if h>top and abs(p.x-CX)>.0014: h=top+(h-top)*er; x=CX+(x-CX)*(1+(.10 if er>1.4 else 0))
    yt=-.4765
    if y<yt: y=yt+(y-yt)*tl; h=HB+.012+(h-HB-.012)*(tl if tl<.6 else 1)
    return Vector((x,y,-h))
NV=[warp(p) for p in V]
drop=(HB-lo)*(1-leg)      # keep paws on the ground
for i,p in enumerate(NV): p.z+=drop; me.vertices[i].co=p
nz=lambda p,f,s=0:noise.noise(Vector((p.x*f+s,p.y*f,p.z*f)))
def coat(p):   # colour by breed, looked at on the unshaped body so markings follow anatomy
    y,h,x=p.y,-p.z,p.x-CX; head=sm(-.4385,-.4335,y); snout=sm(-.4335,-.4300,y); low=1-sm(.1425,.1480,h); belly=1-sm(.1520,.1575,h); back=sm(.1610,.1660,h); chestf=sm(-.4480,-.4440,y)*(1-sm(-.4395,-.4365,y))*(1-sm(.158,.164,h)); n=nz(p,420); mix=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*max(0,min(1,t)) for i in range(3)); C=hexc
    if name=='pitbull': c=mix(C('6f737b'),C('5a5e66'),n+.5); return mix(c,C('e9e5dd'),max(chestf*1.6,sm(.1405,.1390,h) if h<.1405 else 0,snout*(1 if abs(x)<.0011 else 0),low*.9*(1 if h<.1415 else 0)))
    if name=='labrador': return mix(mix(C('d9b878'),C('c49a55'),back*.8+n*.4),C('ecd9ac'),belly*.8)
    if name=='golden': return mix(mix(C('b8772f'),C('9a5c20'),back*.6+n*.7),C('dcaf6c'),max(belly*.9,sm(-.470,-.480,y)))
    if name=='shepherd': return mix(mix(C('a8743c'),C('c89a5c'),max(belly,low)*.8),C('17130f'),max(back*(1-head)*sm(-.4800,-.4700,y)*(1.25+n),snout*.95,sm(.1752,.1768,h)*.5,(1-sm(-.4840,-.4800,y))*.8))
    if name=='frenchie': return mix(mix(C('c9a173'),C('b58a5b'),n+.5),C('17120f'),max(snout*1.2,sm(.1750,.1765,h)*.5))
    if name=='poodle': return mix(C('efe9df'),C('d8cdbd'),n+.5)
    if name=='yorkie': return mix(C('b4793a'),C('3b4048'),max(0,back*1.4+.45*(1-head)-head*1.6-low*1.4)+n*.2)
    if name=='chihuahua': return mix(mix(C('b9834c'),C('a06c38'),n+.5),C('f0e4cf'),max(belly*.8,snout*.6,chestf))
    return mix(C('f1ece2'),C('8a5a34'),1 if nz(p,150,3)>.02-back*.3 and not snout>.4 else 0)
col=me.color_attributes.new('Color','FLOAT_COLOR','POINT')
for i,p in enumerate(V):
    y,h=p.y,-p.z; head=sm(-.4385,-.4335,y); snout=sm(-.4335,-.4285,y); low=1-sm(.1425,.1500,h); nose=sm(-.4275,-.4268,y)*sm(.1702,.1712,h); tail=1-sm(-.4835,-.4760,y)
    f=furk*max(.15,1-(.25 if furk>1.1 else .65)*head-(.2 if furk>1.1 else .5)*low-(.0 if furk>1.1 else .3)*snout+.3*tail)*(1-nose); c=coat(p); c=tuple(a+(b-a)*nose for a,b in zip(c,(.008,.007,.007))); col.data[i].color=(*c,min(1,f/1.5))
bv=BVHTree.FromPolygons([a*1000 for a in NV],[list(p.vertices) for p in me.polygons]); grp=o.vertex_groups['Bone.003']; bm=bmesh.new(); bm.from_mesh(me); L=bm.verts.layers.deform.active; Cc=bm.verts.layers.float_color['Color']
def ball(c,r,cl,sq=(1,1,1)):
    for q in bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=9,radius=1)['verts']: q.co=Vector((c[0]+q.co.x*r*sq[0],c[1]+q.co.y*r*sq[1],c[2]+q.co.z*r*sq[2])); q[L][grp.index]=1; q[Cc]=cl
E=warp(Vector((CX,-.4327,-.1738))); E.z+=drop; big={'chihuahua':1.45,'frenchie':1.35,'shihtzu':1.4,'yorkie':1.2}.get(name,1)
for sd in(1,-1):
    hit=bv.ray_cast(Vector((CX+sd*.009,E.y,E.z))*1000,Vector((-sd,0,0)))[0]
    if hit: hit=hit/1000; ball((hit.x-sd*.00030*big,hit.y,hit.z),.00060*big,(.012,.006,.003,0))
t=max((p for p in NV if abs(p.x-CX)<.0010),key=lambda a:a.y); ball((CX,t.y-.0002,t.z-.0004),.00085*(.9+.3*(snw-1)),(.008,.007,.007,0),(1.25,.7,.8))
for f in bm.faces: f.smooth=True
bm.to_mesh(me); bm.free()
for m in me.materials: m.name='coat'
[bpy.data.actions.remove(a) for a in list(bpy.data.actions) if name!='labrador' and len(sys.argv)<4]
bpy.ops.export_scene.gltf(filepath=os.path.join(sys.argv[3] if len(sys.argv)>3 else M,'dog_%s.glb'%name),export_format='GLB',export_yup=True,export_animations=name=='labrador' or len(sys.argv)>3,export_texcoords=False,export_vertex_color='ACTIVE',export_all_vertex_colors=True); print('DOG',name,len(me.vertices))
