# What is behind every window: a deep reveal, a real double-hung sash, glass, and a furnished room.
# Light is baked twice, by day through the opening and by night from the lamp, and kept in the UVs (day + 2*variant, night).
import bpy,math,os,sys,random
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','k'); W,H=1.16,1.74
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
MATS={}
def mat(n,c,e=0):
    if n in MATS: return MATS[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.8; m['c']=c; m['e']=e; MATS[n]=m; return m
L=[]
def mesh(m,V,F,smooth=False):
    g=bpy.data.meshes.new('m'); g.from_pydata(V,[],F); g.materials.append(m); o=bpy.data.objects.new('o',g); bpy.context.scene.collection.objects.link(o)
    if smooth:
        for p in g.polygons: p.use_smooth=True
    L.append(o); return o
def box(m,x,y,z,sx,sy,sz,bev=0,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,0,rz)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; bpy.ops.object.modifier_apply(modifier='b')
    L.append(o); return o
def cyl(m,x,y,z,r,h,r2=None,n=14):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z)); o=bpy.context.object; o.data.materials.append(m); L.append(o); return o
def grid(m,A,U,V,nu,nv,flip=False):
    P=[tuple(A[k]+U[k]*i/nu+V[k]*j/nv for k in range(3)) for j in range(nv+1) for i in range(nu+1)]; F=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    return mesh(m,P,[f[::-1] for f in F] if flip else F)
def shell(wall,floor,rug=None):
    X,Y0,Y1,Z0,Z1=1.3,.20,3.95,-1.42,1.42; w=mat('wall',wall); fl=mat('floor',floor); c=mat('ceil',(.72,.70,.66)); t=mat('casing',(.70,.67,.60))
    grid(w,(-X,Y1,Z0),(2*X,0,0),(0,0,Z1-Z0),9,9); grid(w,(-X,Y0,Z0),(0,Y1-Y0,0),(0,0,Z1-Z0),11,9); grid(w,(X,Y1,Z0),(0,Y0-Y1,0),(0,0,Z1-Z0),11,9)
    for i in range(13): # floorboards with gaps
        x=-X+.1+i*.2; box(mat('floor%d'%(i%3),tuple(v*(.82+.14*(i%3)) for v in floor)),x,(Y0+Y1)/2,Z0-.02,.192,Y1-Y0,.04)
    grid(c,(-X,Y0,Z1),(2*X,0,0),(0,Y1-Y0,0),9,11,True)
    grid(w,(X,Y0,Z0),(-2*X,0,0),(0,0,1.42-.87),6,2); 
    for a,b in((-X,-.58),(.58,X)): grid(w,(b,Y0,-.87),(a-b,0,0),(0,0,1.74),3,4)
    grid(w,(X,Y0,.87),(-2*X,0,0),(0,0,.55),6,2)
    for s in(-1,1): box(t,s*(X-.015),(Y0+Y1)/2,Z0+.08,.03,Y1-Y0,.16); box(t,s*(X-.03),(Y0+Y1)/2,Z1-.04,.06,Y1-Y0,.08)
    box(t,0,Y1-.015,Z0+.08,2*X,.03,.16); box(t,0,Y1-.03,Z1-.04,2*X,.06,.08); box(t,0,.235,-.90,1.42,.13,.035,.008)
    if rug: box(mat('rug',rug),0,1.9,Z0+.008,1.7,1.7,.016); box(mat('rug2',tuple(min(1,c*1.8+.04) for c in rug)),0,1.9,Z0+.012,1.4,1.4,.016)
def door(x):
    d=mat('door',(.48,.42,.34)); t=mat('casing',(.7,.67,.6)); box(t,x,3.93,-.42,.94,.05,2.05); box(d,x,3.90,-.44,.80,.04,1.96)
    for a in(-.19,.19):
        for z,h in((-.95,.6),(-.1,.85)): box(mat('door2',(.40,.35,.28)),x+a,3.875,z,.27,.02,h,.006)
    cyl(mat('brass',(.6,.42,.14)),x+.33,3.85,-.45,.03,.05)
def frame(x,z,w,h,cols,wallx=None):
    f=mat('pframe',(.08,.05,.03)); 
    if wallx is None: box(f,x,3.925,z,w,.04,h,.006); [box(mat('pic%d%.2f'%(i,cols[i][0]),cols[i]),x,3.90,z-h/2+.05+(i+.5)*(h-.1)/len(cols),w-.1,.012,(h-.1)/len(cols)) for i in range(len(cols))]
    else: box(f,wallx*1.28,x,z,.04,w,h,.006); [box(mat('pic%d%.2f'%(i,cols[i][0]),cols[i]),wallx*1.258,x,z-h/2+.05+(i+.5)*(h-.1)/len(cols),.012,w-.1,(h-.1)/len(cols)) for i in range(len(cols))]
def lamp(x,y,z0=-1.42,h=1.5):
    m=mat('lampiron',(.05,.05,.05)); cyl(m,x,y,z0+.015,.13,.03); cyl(m,x,y,z0+h/2,.012,h); o=cyl(mat('shade',(1,.80,.50),1),x,y,z0+h,.19,.24,.11,20); return(x,y,z0+h-.02)
def pendant(y=1.9): cyl(mat('lampiron',(.05,.05,.05)),0,y,1.22,.008,.4); cyl(mat('shade',(1,.80,.50),1),0,y,.98,.20,.16,.06,20); return(0,y,.86)
def curtains(c,gap,sheer=False):
    # hung cloth: deep folds, gathered at the top
    m=mat('cloth%.2f'%c[0],c); cyl(mat('rod',(.12,.09,.06)),0,.30,.99,.014,1.62).rotation_euler=(0,math.pi/2,0)
    for s in(-1,1):
        N,M=44,8; P=[]; w=.80-gap
        for j in range(M+1):
            v=j/M; z=.97-v*2.05
            for i in range(N+1): u=i/N; a=u*w*(1+.05*v); P.append((s*(.80-a),.30+.036*(.55+.45*v)*math.sin(u*N*.62+s)+.01*math.sin(v*3+u*5),z))
        F=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(M) for i in range(N)]; mesh(m,P,F if s>0 else [f[::-1] for f in F],True)
def blinds(drop):
    m=mat('slat',(.76,.73,.66)); box(m,0,.27,.86,1.14,.05,.05); k=int(drop/.052)
    for i in range(k):
        o=box(m,0,.27,.82-i*.052,1.12,.044,.003); o.rotation_euler=(.55,0,0)
    box(m,0,.27,.82-k*.052,1.13,.045,.02)
def sofa(c):
    m=mat('sofa',c); m2=mat('sofa2',tuple(v*1.25 for v in c)); box(m,0,3.35,-1.15,1.9,.8,.34,.05); box(m,0,3.68,-.85,1.9,.24,.62,.08); [box(m,s*.93,3.35,-.98,.22,.82,.58,.08) for s in(-1,1)]; [box(m2,s*.42,3.28,-.92,.80,.66,.16,.05) for s in(-1,1)]; box(mat('pil',(.72,.45,.12)),-.6,3.45,-.70,.34,.14,.34,.06,.3)
def books(x,y,z,n,rg):
    for i in range(n): h=rg.uniform(.17,.25); w=rg.uniform(.02,.045); box(mat('bk%d'%(i%6),[(.35,.07,.05),(.07,.16,.28),(.12,.24,.12),(.55,.45,.25),(.25,.12,.28),(.5,.22,.06)][i%6]),x,y,z+h/2,.16,w,h); y+=w+.003
    return y
def room(v):
    rg=random.Random(v)
    if v==0:
        shell((.52,.44,.32),(.28,.155,.075),(.28,.06,.05)); sofa((.09,.15,.20)); p=lamp(1.05,3.4); frame(0,.35,.95,.62,[(.10,.20,.14),(.45,.40,.22),(.42,.55,.62)]); box(mat('tbl',(.2,.1,.05)),0,2.35,-1.02,.9,.5,.045,.01); [box(mat('tbl',(.2,.1,.05)),a*.4,2.35+b*.2,-1.22,.05,.05,.4) for a in(-1,1) for b in(-1,1)]; cyl(mat('mug',(.7,.7,.66)),.2,2.3,-.95,.045,.09); frame(1.7,.2,.5,.65,[(.55,.5,.4),(.25,.12,.08)],-1); curtains((.55,.46,.33),.34)
    elif v==1:
        shell((.30,.38,.40),(.34,.21,.12),(.10,.14,.24)); b=mat('bed',(.72,.70,.66)); box(mat('bedw',(.16,.09,.05)),.25,3.86,-.72,1.6,.07,1.2,.02); box(mat('bedw',(.16,.09,.05)),.25,2.95,-1.24,1.55,1.8,.18); box(b,.25,2.95,-1.03,1.5,1.85,.24,.06); box(mat('quilt',(.30,.09,.09)),.25,2.62,-.95,1.56,1.25,.16,.06); [box(b,.25+a*.36,3.62,-.84,.6,.38,.15,.07) for a in(-1,1)]; box(mat('ns',(.2,.11,.06)),-.86,3.68,-1.12,.42,.4,.6,.01); p=lamp(-.86,3.68,-.82,.42); frame(2.2,.25,.6,.8,[(.6,.3,.12),(.7,.55,.3),(.2,.3,.4)],1); blinds(.62)
    elif v==2:
        shell((.62,.58,.42),(.30,.29,.27)); c=mat('cab',(.62,.60,.54)); box(c,0,3.68,-.98,2.56,.55,.86); box(mat('ctop',(.13,.13,.13)),0,3.66,-.53,2.58,.62,.05,.008); [box(mat('cab2',(.70,.68,.62)),-1.05+i*.42,3.39,-.95,.385,.02,.74,.006) for i in range(6)]; [box(c,-1.05+i*.42,3.78,.62,.40,.32,.75,.008) for i in range(6) if i not in(2,3)]; box(mat('hood',(.4,.4,.41)),0,3.75,.38,.8,.4,.14); box(mat('stove',(.08,.08,.085)),0,3.37,-.95,.76,.04,.84,.01); box(mat('tbl',(.35,.2,.1)),0,1.95,-.70,1.1,.8,.045,.01); [box(mat('tbl',(.35,.2,.1)),a*.48,1.95+q*.33,-1.06,.05,.05,.7) for a in(-1,1) for q in(-1,1)]
        for a in(-1,1): box(mat('chr',(.15,.08,.04)),a*.85,1.95,-.98,.4,.4,.04,.01); box(mat('chr',(.15,.08,.04)),a*1.04,1.95,-.72,.04,.38,.55,.01); [box(mat('chr',(.15,.08,.04)),a*.85+u*.17,1.95+w*.17,-1.2,.035,.035,.42) for u in(-1,1) for w in(-1,1)]
        cyl(mat('bowl',(.5,.12,.05)),0,1.95,-.65,.10,.07,.16); p=pendant(1.95); curtains((.70,.66,.56),.42)
    else:
        shell((.40,.20,.14),(.22,.13,.07),(.08,.20,.14)); s=mat('shelf',(.14,.075,.04))
        for side in(-1,1): box(s,side*1.17,3.0,-.2,.22,1.6,.03); [box(s,side*1.17,3.0,-1.35+i*.40,.22,1.6,.03) for i in range(6)]; [box(s,side*1.17,3.0+q*.8,-.35,.22,.035,2.05) for q in(-1,1)]; [books(side*1.17,2.24,-1.33+i*.40,rg.randint(16,32),rg) for i in range(5)]
        door(0); box(mat('dsk',(.24,.12,.06)),.25,2.1,-.70,1.2,.6,.05,.01); [box(mat('dsk',(.24,.12,.06)),.25+a*.55,2.1,-1.06,.05,.55,.7) for a in(-1,1)]; box(mat('scr',(.02,.02,.025)),.3,2.18,-.40,.56,.03,.34,.006); box(mat('scr',(.02,.02,.025)),.3,2.2,-.62,.05,.05,.14); p=lamp(-.62,2.2,-1.42,1.45); blinds(1.02)
    # daylight through the opening, then the lamp
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=220; sc.cycles.device='CPU'; sc.cycles.max_bounces=5; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0
    for o in L:
        bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; me=o.data
    bpy.ops.object.light_add(type='AREA',location=(0,.02,0),rotation=(math.radians(-90),0,0)); A=bpy.context.object; A.data.shape='RECTANGLE'; A.data.size=W; A.data.size_y=H; A.data.energy=75
    A.rotation_euler=(math.radians(90),0,0); bpy.context.view_layer.update()
    from mathutils import Vector
    if (A.matrix_world.to_quaternion()@Vector((0,0,-1))).y<0: A.rotation_euler=(math.radians(-90),0,0)
    bpy.ops.object.light_add(type='POINT',location=(p[0],p[1],p[2])); P=bpy.context.object; P.data.energy=34; P.data.shadow_soft_size=.1; P2=P.copy(); P2.data=P.data.copy(); P2.location=(p[0]*.6,p[1]-.45,min(1.2,p[2]+.35)); P2.data.energy=26; sc.collection.objects.link(P2)
    # the shade itself must not swallow the lamp
    res=[]
    for k in('day','night'):
        A.hide_render=k!='day'; P.hide_render=P2.hide_render=k=='day'; a=me.color_attributes.new(k,'FLOAT_COLOR','CORNER'); me.color_attributes.active_color=a; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS'); res.append([sum(d.color[:3])/3 for d in a.data])
    D,N=res; d=sorted(D); n=sorted(N); kd,kn=d[int(len(d)*.93)] or 1,n[int(len(n)*.93)] or 1; print('light',v,kd,kn)
    uv=me.uv_layers.new(name='l') if not me.uv_layers else me.uv_layers[0]; me.uv_layers.active=uv; cl=me.color_attributes.new(name='Col',type='FLOAT_COLOR',domain='CORNER')
    cols=[m['c'] for m in me.materials]; em=[m['e'] for m in me.materials]
    for q in me.polygons:
        for l in q.loop_indices: e=em[q.material_index]; uv.data[l].uv=(min(1,D[l]/kd)*.999+2*v,1-(3. if e else min(1.6,N[l]/kn))); cl.data[l].color=(*cols[q.material_index],1)
    for k in('day','night'): me.color_attributes.remove(me.color_attributes[k])
    i=list(me.color_attributes.keys()).index('Col'); me.color_attributes.active_color_index=i; me.color_attributes.render_color_index=i; me.materials.clear(); m=bpy.data.materials.new('in_room'); me.materials.append(m); [setattr(q,'material_index',0) for q in me.polygons]
    for x in(A,P,P2): bpy.data.objects.remove(x)
    return o
def sash():
    t=mat('in_frame',(.74,.71,.64)); r=mat('in_reveal',(.34,.30,.26)); g=mat('in_glass',(.1,.12,.13)); w,h=W/2,H/2
    for s in(-1,1): grid(r,(s*w,0,-h),(0,.20,0),(0,0,H),4,8,s>0)
    grid(r,(-w,0,h),(W,0,0),(0,.20,0),6,4,True); grid(r,(-w,0,-h),(W,0,0),(0,.20,0),6,4)
    for s in(-1,1): box(t,s*(w-.02),.145,0,.04,.09,H,.004)
    box(t,0,.145,h-.02,W,.09,.04,.004); box(t,0,.145,-h+.025,W,.12,.05,.006)
    for y,z0,z1 in((.125,.0,h-.04),(.165,-h+.05,.03)):
        zc,hh=(z0+z1)/2,z1-z0
        for s in(-1,1): box(t,s*(w-.065),y,zc,.05,.036,hh,.006)
        box(t,0,y,z1-.024,W-.08,.036,.048,.006); box(t,0,y,z0+.03,W-.08,.036,.06 if z0<0 else .044,.006); box(t,0,y,zc,.022,.030,hh,.004); box(t,0,y,zc+.01,W-.1,.030,.022,.004); grid(g,(-w+.06,y+.004,z0),(W-.12,0,0),(0,0,hh),1,1)
    b=mat('in_frame2',(.55,.38,.12)); box(b,0,.150,.047,.07,.035,.018,.004)
def export(name,objs): 
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,name+'.glb'),export_format='GLB',use_selection=True,export_apply=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_texcoords=True,export_yup=True); print('KIT',name,sum(len(p.vertices)-2 for o in objs for p in o.data.polygons))
a=sys.argv[1]; reset()
if a=='sash':
    sash(); by={}
    for o in L: by.setdefault(o.data.materials[0].name,[]).append(o)
    out=[]
    for k,l in by.items(): bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active=l[0]; bpy.ops.object.join(); out.append(bpy.context.object)
    export('winsash',out)
else: export('winroom'+a,[room(int(a))])
