# Philadelphia building and street kit. Blender Z up; the street side of a part faces -Y.
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix
random.seed(3)
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'game3d','k')
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
MATS={}
def mat(name,hexc,rough=.7,metal=0.0,emit=0):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    lin=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
    rgb=[lin(int(hexc[i:i+2],16)/255) for i in (0,2,4)]
    b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*rgb,1); b.inputs['Emission Strength'].default_value=emit
    MATS[name]=m; return m
def obj(bm,m):
    me=bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); return o
def box(m,x,y,z,sx,sy,sz,rx=0,ry=0,rz=0,bev=0):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=2,affect='EDGES')
    o=obj(bm,m); o.location=(x,y,z); o.rotation_euler=(rx,ry,rz); return o
def cyl(m,x,y,z,r,h,seg=10,rx=0,ry=0,rz=0,r2=None):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h)
    o=obj(bm,m); o.location=(x,y,z); o.rotation_euler=(rx,ry,rz); return o
def bar(m,a,b,r,seg=6):
    a,b=Vector(a),Vector(b); d=b-a; o=cyl(m,*((a+b)/2),r,d.length,seg)
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def ring(m,x,y,z,R,r,rx=math.pi/2,seg=20):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=seg,minor_segments=6,location=(x,y,z),rotation=(rx,0,0))
    o=bpy.context.object; o.data.materials.append(m); return o
def ball(m,x,y,z,sx,sy,sz,sub=2):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    o=obj(bm,m); o.location=(x,y,z); return o
def finish(name,ao=False):
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    bpy.ops.object.join(); o=bpy.context.object
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if ao:   # soft contact shading baked into vertex colours
        bm=bmesh.new(); bm.from_mesh(o.data)
        for _ in range(2):
            long=[e for e in bm.edges if e.calc_length()>.6]
            if long: bmesh.ops.subdivide_edges(bm,edges=long,cuts=1,use_grid_fill=True)
        bm.to_mesh(o.data); bm.free()
        o.data.color_attributes.new('Col','FLOAT_COLOR','CORNER')
        sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.device='CPU'
        w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=1.2
        bpy.ops.object.bake(type='AO',target='VERTEX_COLORS')
        for d in o.data.color_attributes['Col'].data:
            v=.35+.65*d.color[0]; d.color=(v,v,v,1)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,name+'.glb'),export_format='GLB',use_selection=True,export_apply=True,
        export_vertex_color='ACTIVE' if ao else 'NONE',export_all_vertex_colors=False,export_texcoords=False,export_yup=True)
    print('KIT',name,len(o.data.polygons))
def part(name,fn,ao=False):
    reset(); MATS.clear(); fn(); finish(name,ao)
trim=lambda:mat('trim','e6dfd0',.6); dark=lambda:mat('dark','1d1f22',.45,.6); glass=lambda:mat('glass','1c2b3a',.06,.85)
stone=lambda:mat('stone','c9bfa9',.85); iron=lambda:mat('iron','141416',.4,.7); steel=lambda:mat('steel','aab0b6',.35,.9)
rubber=lambda:mat('rubber','0d0d0e',.9); wood=lambda:mat('wood','6a4a2e',.8)
# ---- facade parts ----
def window():   # matches the painted bay: 1.26 x 1.82, origin at its centre on the wall
    t,g=trim(),glass()
    box(g,0,-.015,0,1.18,.01,1.74)
    for x in(-.61,.61): box(t,x,-.07,0,.09,.14,1.82)
    box(t,0,-.07,.89,1.31,.14,.09); box(t,0,-.05,0,1.18,.08,.07); box(t,0,-.04,.43,.04,.05,.8)
    box(stone(),0,-.11,-.95,1.44,.22,.11); box(stone(),0,-.08,1.02,1.4,.16,.17)
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update()
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.y>.9],context='FACES'); bm.to_mesh(o.data); bm.free()
def cornice():  # one metre of roof edge
    t=trim(); box(t,0,-.2,.05,1,.4,.12); box(t,0,-.13,-.06,1,.26,.1); box(t,0,-.04,-.22,1,.08,.24)
    for x in(-.25,.25): box(t,x,-.11,-.2,.11,.2,.2)
def stoop():
    s,i=stone(),iron()
    for k in range(3): box(s,0,-.95+k*.29,.07+k*.075,1.5,.3,.14+k*.15,bev=.015)
    for x in(-.72,.72):
        for y,z in((-1.05,.14),(-.75,.3),(-.45,.45),(-.12,.45)): bar(i,(x,y,z),(x,y,z+.75),.018)
        bar(i,(x,-1.08,.89),(x,-.45,1.2),.025); bar(i,(x,-.45,1.2),(x,-.08,1.2),.025)
def porch():    # 4.4 m wide front porch with roof
    t,w,r=trim(),wood(),mat('roofing','3a3533',.95)
    box(w,0,-.8,.25,4.4,1.6,.12); box(stone(),0,-.8,.1,4.3,1.5,.2)
    for x in(-2.1,0.7,2.1): box(t,x,-1.5,1.55,.14,.14,2.5,bev=.02); box(t,x,-1.5,2.75,.24,.24,.1)
    box(r,0,-.85,2.98,4.6,1.85,.1,rx=.14); box(t,0,-1.55,2.78,4.5,.12,.2)
    for k in range(18):
        x=-2.1+k*.155
        if x<.7: box(t,x,-1.55,.72,.045,.045,.8)
    box(t,-.7,-1.55,1.13,2.8,.09,.08)
def bay():      # second-floor bay window
    b,t,g=mat('siding','8a8f8a',.8),trim(),glass()
    box(b,0,-.3,0,1.7,.6,2.3,bev=.02); box(t,0,-.33,1.22,1.9,.75,.16); box(t,0,-.33,-1.22,1.85,.7,.14)
    box(g,0,-.615,.1,1.2,.03,1.45); box(t,0,-.63,.1,.07,.03,1.5); box(t,0,-.63,.85,1.35,.05,.09); box(t,0,-.63,-.66,1.4,.09,.1)
    for x in(-.62,.62): box(t,x,-.63,.1,.09,.05,1.55)
    for x in(-.86,.86): box(g,x,-.3,.1,.02,.3,1.3)
def fireescape():   # one floor of landing and ladder
    i=iron(); box(i,0,-.55,0,2.4,1.1,.04)
    for k in range(13): bar(i,(-1.2+k*.2,-1.1,0),(-1.2+k*.2,-1.1,1.0),.012,4)
    bar(i,(-1.2,-1.1,1),(1.2,-1.1,1),.03); bar(i,(-1.2,-1.1,1),(-1.2,0,1),.03); bar(i,(1.2,-1.1,1),(1.2,0,1),.03)
    for x in(-.3,.3): bar(i,(x-.7,-.7,0),(x+.6,-.7,-3.0),.025)
    for k in range(9):
        u=k/9; box(i,-.7+1.3*u,-.7,-3.0*u,.08,.62,.02)
def chimney():
    b=mat('brickred','7a3526',.95); box(b,0,0,.6,.7,.55,1.2); box(stone(),0,0,1.25,.82,.66,.12); cyl(dark(),-.14,0,1.45,.1,.3); cyl(dark(),.16,0,1.4,.08,.2)
def roofgear(): # condenser, vents, satellite dish
    s=steel(); box(s,0,0,.45,1.2,.9,.8,bev=.03); cyl(dark(),0,0,.87,.33,.04,14); box(dark(),0,-.46,.45,.9,.02,.5)
    cyl(s,1.2,.4,.35,.11,.7); cyl(s,1.2,.4,.74,.2,.08); cyl(s,-1.1,-.3,.3,.07,.6)
    bar(s,(-1.3,.5,0),(-1.3,.5,.7),.03); cyl(mat('dish','d9d9d6',.5),-1.3,.38,.78,.34,.04,16,rx=math.radians(70))
def watertank():
    w,i=wood(),iron()
    for x in(-.9,.9):
        for y in(-.9,.9): bar(i,(x,y,0),(x*.9,y*.9,2.2),.07)
    cyl(w,0,0,3.6,1.35,2.8,20); [ring(i,0,0,z,1.37,.035,0,24) for z in(2.5,3.2,4.0,4.7)]; cyl(dark(),0,0,5.4,1.45,.9,20,r2=.05)
def downpipe():
    s=mat('pipe','50565d',.4,.8); bar(s,(0,-.09,0),(0,-.09,6),.06,8)
    for z in(.4,2.4,4.4,5.8): box(dark(),0,-.05,z,.2,.1,.06)
    bar(s,(0,-.09,.2),(0,-.35,.05),.06)
def column():   # fluted stone column with base and capital, 9 m
    s=mat('limestone','d8bd85',.8)
    bm=bmesh.new(); n=40; rows=14
    vs=[[bm.verts.new(((r:=(.66-.1*(j/rows)**1.6)*(1 if k%2==0 else .91))*math.cos(k*math.tau/n),r*math.sin(k*math.tau/n),.7+j*7.5/rows)) for k in range(n)] for j in range(rows+1)]
    for j in range(rows):
        for k in range(n): bm.faces.new((vs[j][k],vs[j][(k+1)%n],vs[j+1][(k+1)%n],vs[j+1][k]))
    obj(bm,s); box(s,0,0,.16,1.75,1.75,.32,bev=.03); cyl(s,0,0,.42,.8,.2,32); cyl(s,0,0,.6,.72,.2,32)
    cyl(s,0,0,8.32,.58,.24,32,r2=.72); ball(s,0,0,8.6,.82,.82,.32,3); box(s,0,0,8.9,1.75,1.75,.22,bev=.03)
    for k in range(16):
        a=k*math.tau/16; ball(s,.7*math.cos(a),.7*math.sin(a),8.55,.14,.14,.26)
# ---- vehicles (nose faces +X) ----
def wheel(x,y,z,R,w):
    cyl(rubber(),x,y,z,R,w,20,rx=math.pi/2); cyl(steel(),x,y+(-1 if y<0 else 1)*(w/2+.01),z,R*.56,.03,16,rx=math.pi/2); cyl(dark(),x,y+(-1 if y<0 else 1)*(w/2+.03),z,R*.2,.03,8,rx=math.pi/2)
def bus():      # silver-white with a red over blue band
    body=mat('busbody','d7dbdf',.3,.6); red=mat('busred','c8102e',.4,.2); blue=mat('busblue','00539b',.4,.2); g=glass()
    box(body,0,0,1.75,11.2,2.55,2.7,bev=.22)
    for s in(-1,1):
        y=s*1.285
        box(blue,0,y,1.06,10.8,.02,.34); box(red,0,y,1.33,10.8,.022,.2); box(g,-.3,y,2.25,9.6,.02,.95)
        for k in range(8): box(body,-5.1+k*1.3,y+s*.012,2.25,.09,.02,.98)
        for dx in(3.95,-.7): box(dark(),dx,y+s*.012,1.55,1.15,.02,2.3); box(g,dx-.28,y+s*.025,1.7,.45,.01,1.8); box(g,dx+.28,y+s*.025,1.7,.45,.01,1.8)
        bar(iron(),(5.3,y,2.6),(5.85,y+s*.3,2.5),.03); box(dark(),5.88,y+s*.3,2.35,.09,.22,.4,bev=.02)
        for x in(-3.6,3.0): wheel(x,s*1.15,.5,.52,.34); ring(dark(),x,y,.5,.64,.07)
    box(g,5.61,0,2.15,.03,2.3,1.35); box(dark(),5.62,0,3.0,.03,1.9,.34); box(blue,5.61,0,1.06,.03,2.35,.34); box(red,5.61,0,1.33,.03,2.35,.2)
    box(dark(),5.64,0,.55,.14,2.5,.3,bev=.04); box(dark(),-5.64,0,.55,.14,2.5,.3,bev=.04); box(g,-5.61,0,2.3,.03,2.0,.8)
    for y in(-.95,.95): box(mat('lampw','fff5cf',.3,0,1.5),5.62,y,.88,.04,.3,.18); box(mat('lampr','d0141c',.4,0,.8),-5.62,y,1.0,.04,.22,.34)
    box(body,-1,0,3.22,5.5,1.9,.26,bev=.08); box(body,3,0,3.16,1.6,1.6,.14,bev=.05)
def truck():    # delivery box truck
    box(mat('cargo','e9e9e4',.55),-1.1,0,2.05,4.6,2.45,2.4,bev=.05); box(mat('cab','1f4e8c',.3,.4),2.3,0,1.55,1.9,2.25,1.9,bev=.25)
    g=glass(); box(g,3.26,0,1.95,.03,1.95,.75)
    for s in(-1,1):
        box(g,2.45,s*1.13,1.95,1.1,.02,.7); box(dark(),3.0,s*1.35,1.9,.1,.16,.45)
        for x in(2.35,-2.2): wheel(x,s*1.05,.48,.48,.34)
    box(dark(),0,0,.7,6.2,1.3,.24); box(dark(),3.3,0,.75,.18,2.25,.32,bev=.04)
    for k in range(9): box(steel(),-3.42,0,1.0+k*.25,.03,2.3,.03)
    for y in(-.8,.8): box(mat('lampw','fff5cf',.3,0,1.5),3.28,y,1.1,.03,.3,.16); box(mat('lampr','d0141c',.4,0,.8),-3.43,y,.85,.03,.2,.2)
def bicycle():
    f=mat('bikepaint','b3261e',.3,.6); r,s=rubber(),steel()
    for x in(-.55,.55):
        ring(r,x,0,.34,.32,.022); ring(s,x,0,.34,.3,.007)
        for k in range(8):
            a=k*math.pi/8; bar(s,(x-.3*math.cos(a),0,.34-.3*math.sin(a)),(x+.3*math.cos(a),0,.34+.3*math.sin(a)),.003,4)
    for a,b in(((-.55,0,.34),(-.12,0,.32)),((-.12,0,.32),(-.28,0,.82)),((-.55,0,.34),(-.26,0,.76)),((-.12,0,.32),(.38,0,.76)),((-.27,0,.76),(.36,0,.84)),((.36,0,.9),(.42,0,.7)),((.42,0,.7),(.55,0,.34))): bar(f,a,b,.018)
    bar(s,(-.28,0,.82),(-.3,0,.9),.012); box(dark(),-.3,0,.92,.24,.09,.04,bev=.015); bar(s,(.36,0,.9),(.38,0,1.0),.012); bar(iron(),(.38,-.25,1.0),(.38,.25,1.0),.014)
    ring(s,-.12,0,.32,.09,.012); bar(s,(-.12,-.1,.32),(-.02,-.14,.2),.01); bar(s,(-.12,.1,.32),(-.22,.14,.44),.01)
def scooter():
    f=mat('scoot','17a34a',.35,.5)
    box(f,0,0,.17,.75,.17,.06,bev=.02); bar(f,(.38,0,.18),(.52,0,1.1),.028); bar(dark(),(.52,-.24,1.1),(.52,.24,1.1),.022); box(dark(),.5,0,1.14,.09,.08,.05)
    for x in(-.47,.5): wheel(x,0,.11,.11,.06)
    bar(f,(.5,0,.11),(.39,0,.2),.025); box(f,-.45,0,.24,.22,.08,.03)
# ---- small things ----
def beer():
    for x,y,a in((0,0,0),(.13,.06,0),(-.05,.15,1)):
        g=mat('bottle','5a3a10',.1,.3)
        if a: cyl(g,x,y,.035,.033,.2,10,ry=math.pi/2); cyl(g,x+.14,y,.035,.013,.08,8,ry=math.pi/2)
        else: cyl(g,x,y,.1,.033,.2,10); cyl(g,x,y,.235,.013,.07,8); cyl(mat('label','e8d9a0',.7),x,y,.1,.035,.08,10)
    cyl(mat('can','b9bec6',.3,.9),-.16,-.05,.033,.033,.12,10,rx=math.pi/2)
def weed():     # potted cannabis plant
    l=mat('leaf','3f7d2a',.7); cyl(mat('pot','9b5a3a',.9),0,0,.15,.14,.3,12,r2=.19); bar(mat('stem','4c6b2f',.8),(0,0,.28),(0,0,1.15),.015)
    for k in range(16):
        z=.4+k*.048; a=k*2.4; L=.3*(1-k/22)
        for j,da in enumerate((-.9,-.45,0,.45,.9)):
            ll=L*(1-abs(da)*.45); d=a+da*.8
            box(l,math.cos(d)*ll*.55,math.sin(d)*ll*.55,z+ll*.12,ll,ll*.14,.006,0,-.25,d)
def computer(): # cafe table with a laptop and cup
    t,i=wood(),iron(); cyl(t,0,0,.74,.42,.04,20); bar(i,(0,0,0),(0,0,.74),.035); cyl(i,0,0,.02,.25,.04,16)
    box(steel(),0,0,.772,.34,.24,.016,bev=.004); box(steel(),0,.135,.885,.34,.012,.22,rx=-.22); box(mat('screen','7ec8ff',.2,0,.9),0,.127,.885,.31,.004,.19,rx=-.22)
    cyl(mat('cup','f4efe6',.6),.27,-.1,.81,.04,.1,10)
for n,f,ao in [('window',window,False),('cornice',cornice,False),('stoop',stoop,False),('porch',porch,False),('bay',bay,False),('fireescape',fireescape,False),('chimney',chimney,False),('roofgear',roofgear,False),
    ('watertank',watertank,False),('downpipe',downpipe,False),('column',column,True),('bus',bus,True),('truck',truck,True),('bicycle',bicycle,False),('scooter',scooter,False),('beer',beer,False),('weed',weed,False),('computer',computer,False)]:
    part(n,f,ao)
