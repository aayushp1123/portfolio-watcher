# Bakes contact shading (Cycles ambient occlusion) into every building part and makes light versions for distance.
import os,sys
K=open('kit.py').read().split("\nfor n,f,ao in [")[0].replace("os.path.abspath(__file__)","'"+os.getcwd()+"/kit.py'"); exec(K)
s2=open('kit2.py').read(); exec("import numpy as np\nONLY=['none']\n"+s2[s2.index("def export("):s2.index("def want(n)")])
s3=open('kit3.py').read(); exec(s3[s3.index("st=lambda"):s3.index("for n,f in(('archwindow'")])
def bake(o,wall,ground,dist,samples=20):
    sc=bpy.context.scene; bm=[]
    if wall: me=bpy.data.meshes.new('w'); me.from_pydata([(-9,.004,-9),(9,.004,-9),(9,.004,12),(-9,.004,12)],[],[(0,1,2,3)]); w=bpy.data.objects.new('w',me); sc.collection.objects.link(w); bm.append(w)
    if ground: me=bpy.data.meshes.new('g'); R=ground; me.from_pydata([(-R,-R,-.002),(R,-R,-.002),(R,R,-.002),(-R,R,-.002)],[],[(0,1,2,3)]); w=bpy.data.objects.new('g',me); sc.collection.objects.link(w); bm.append(w)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    if not o.data.color_attributes: o.data.color_attributes.new('Col','FLOAT_COLOR','CORNER')
    sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.device='CPU'; w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=dist
    bpy.ops.object.bake(type='AO',target='VERTEX_COLORS')
    for d in o.data.color_attributes[0].data: v=.32+.68*min(1,d.color[0]*1.12); d.color=(v,v,v,1)
    for x in bm: bpy.data.objects.remove(x)
def out(name,wall=True,ground=0,dist=.8,samples=20):
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH']; bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    bake(o,wall,ground,dist,samples); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,name+'.glb'),export_format='GLB',use_selection=True,export_apply=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_texcoords=False,export_yup=True); print('KIT',name,len(o.data.polygons))
# ---- light versions: same outline, a fraction of the faces ----
def glassq(): box(mat('glass','1c2b3a',.06,.85),0,-.015,0,1.14,.01,1.74)
def window_lo(): t=trim(); glassq(); [box(t,x,-.06,0,.1,.12,1.82) for x in(-.61,.61)]; box(stone(),0,-.1,-.95,1.44,.2,.12); box(stone(),0,-.07,1.0,1.4,.14,.2); box(t,0,-.04,0,1.14,.05,.07); nob()
def archwindow_lo():
    s,t=st(),tr(); glassq(); [box(s,x,-.1,-.05,.2,.2,1.84) for x in(-.68,.68)]
    for k in range(5): a=math.pi*(k+.5)/5; box(t,math.cos(a)*.66,-.11,.86+math.sin(a)*.32,.47,.2,.24,ry=-a+math.pi/2)
    box(t,0,-.16,-.97,1.7,.34,.14); box(t,0,-.04,0,.06,.05,1.74); nob()
def pediwindow_lo():
    s,t=st(),tr(); glassq(); [box(s,x,-.09,0,.18,.18,1.82) for x in(-.66,.66)]; box(t,0,-.17,-.97,1.65,.34,.14); box(t,0,-.04,0,.06,.05,1.74)
    v=[(-.92,-.3,.93),(.92,-.3,.93),(0,-.3,1.42),(-.92,0,.93),(.92,0,.93),(0,0,1.42)]; quads(t,v,[(0,1,2),(0,2,5,3),(1,4,5,2),(0,3,4,1)]); nob()
def engaged_lo(): s,t=st(),tr(); cyl(s,0,-.05,1.55,.2,2.9,6); box(t,0,-.08,2.95,.58,.38,.3); box(t,0,-.08,.12,.56,.36,.24); nob()
def cornicebig_lo(): t=tr(); box(t,0,-.36,.05,1,.72,.3); box(st(),0,-.05,-.42,1,.1,.5); [box(t,x,-.2,-.27,.17,.36,.38) for x in(-.25,.25)]; nob()
def rustic_lo(): box(st(),0,-.06,.38,1,.12,.76); box(tr(),0,-.1,.8,1,.2,.1); nob()
def dormer_lo():
    s,t,r=st(),tr(),mat('slate','4c5560',.6,.2); box(s,0,.5,.75,1.5,1.4,1.5); box(mat('glass','1c2b3a',.06,.85),0,-.215,.75,.8,.03,1.05)
    v=[(-.95,-.42,1.45),(.95,-.42,1.45),(0,-.42,2.05),(-.95,1.3,1.45),(.95,1.3,1.45),(0,1.3,2.05)]; quads(t,v,[(0,1,2)]); quads(r,v,[(0,2,5,3),(1,4,5,2)])
def rustic2():
    s=st(); [box(s,-.255 if k%2 else 0,-.06,.2+k*.36,.98 if not k%2 else .98,.12,.325) for k in range(2)]; box(tr(),0,-.1,.8,1,.2,.1); nob()
def quoins2():
    s=st(); [box(s,0,0,.31+k*.62,*((.62,.62) if k%2 else (.4,.4)),.56) for k in range(5)]
def stoop_lo(): s=stone(); [box(s,0,-.95+k*.29,.07+k*.075,1.5,.3,.14+k*.15) for k in range(3)]; nob()
def go(l,**k):
    for n,f in l: reset(); MATS.clear(); f(); out(n,**k)
W=sys.argv[1]
if W=='a': go([('window',window),('window_lo',window_lo),('archwindow',archwindow),('archwindow_lo',archwindow_lo),('pediwindow',pediwindow),('pediwindow_lo',pediwindow_lo),('engaged',engaged),('engaged_lo',engaged_lo),('cornicebig',cornicebig),('cornicebig_lo',cornicebig_lo),('rustic',rustic2),('rustic_lo',rustic_lo),('portal',portal),('belt',belt),('pilaster',pilaster),('fin',fin),('spandrel',spandrel),('bay',bay),('downpipe',downpipe)])
if W=='b': go([('stoop',stoop),('stoop_lo',stoop_lo),('porch',porch),('fireescape',fireescape)],ground=6); go([('dormer',dormer),('dormer_lo',dormer_lo),('quoins',quoins2)],wall=False); go([('chimney',chimney),('roofgear',roofgear),('watertank',watertank),('greebleA',lambda:gre(1)),('greebleB',lambda:gre(8)),('shelter',shelter),('bicycle',bicycle),('scooter',scooter),('beer',beer),('weed',weed),('computer',computer),('pole',pole)],wall=False,ground=8,dist=1.2) if 0 else None
if W=='c': go([('chimney',chimney),('roofgear',roofgear),('watertank',watertank),('shelter',shelter),('bicycle',bicycle),('scooter',scooter),('beer',beer),('weed',weed),('computer',computer),('pole',pole)],wall=False,ground=8,dist=1.2)
if W=='d':
    reset(); MATS.clear(); cityhall_build(False); out('cityhall',wall=False,ground=140,dist=5,samples=10)
    for o in list(bpy.context.scene.objects): pass
if W=='e':
    for nm,sd in(('greebleA',1),('greebleB',8)):
        real=export; globals()['export']=lambda n,uv=False,sel=None:out(n,wall=False,ground=0,dist=1.2); greeble(nm,sd); globals()['export']=real
