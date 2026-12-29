# Street trees with real leaves: each leaf is modelled (lobes, veins, curl), grown on twigs, and the twigs are photographed into a small atlas
# with colour, shape and surface direction. Trunks and limbs are grown by space colonization with bark wrapped round them.
import bpy,sys,os,math,random,numpy as np
from mathutils import Vector,Matrix
OUT=os.path.abspath('../src/k'); TEX=os.path.abspath('../src/m'); want=lambda n:n in sys.argv
def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True)
def leafmesh(kind,seed):
    r=random.Random(seed); T=[]
    lobes={'plane':[(0,1.0,.52),(.90,.92,.46),(-.90,.92,.46),(1.80,.66,.42),(-1.80,.66,.42)],'maple':[(0,1.0,.24),(.80,.86,.2),(-.80,.86,.2),(1.65,.55,.17),(-1.65,.55,.17)],'oval':[(0,1.0,.62)]}[kind]
    n=56; V=[(0,0,0)]
    for i in range(n):
        a=-math.pi+i/n*math.tau; R=.16 if kind!='oval' else .20
        for la,ll,w in lobes:
            d=math.atan2(math.sin(a-la),math.cos(a-la)); R=max(R,ll*max(0,1-(abs(d)/(w*1.75))**1.25)+.0)
            if kind!='oval': R=max(R,.66*ll*math.exp(-(d/.75)**2))
        if kind!='oval': R*=1+.055*math.sin(i*2.9+seed)
        x=math.sin(a)*R*(.52 if kind=='oval' else .56); y=math.cos(a)*R*.56+.0
        V.append((x,y,0))
    cup=r.uniform(.15,.55); fold=r.uniform(.05,.30); W=[]
    for x,y,z in V: 
        q=math.hypot(x,y); vein=0
        W.append((x,y,-cup*q*q*.6+fold*abs(x)+.03*math.sin(y*9+seed)+.0))
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]
    return W,F
def vein_mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); return m,nt,o
def twigs(kind,png,size=1024):
    """four twigs in a 2x2 sheet; two renders: colour with alpha, and which way each point faces"""
    fresh(); sc=bpy.context.scene; r=random.Random(5)
    base=[bpy.data.meshes.new(f'l{i}') for i in range(6)]
    for i,me in enumerate(base):
        V,F=leafmesh(kind,i+1); me.from_pydata(V,[],F); 
        for p in me.polygons: p.use_smooth=False
        a=me.attributes.new('v','FLOAT','POINT'); a.data.foreach_set('value',[0.0]+[1.0]*(len(V)-1))
    L=[]
    for q in range(4):
        cx,cy=(-.5 if q%2==0 else .5),(-.5 if q<2 else .5); stems=[]
        def stem(p,d,ln,dep):
            pts=[p]; k=9
            for i in range(k): d=(d+Vector((r.uniform(-.16,.16),r.uniform(-.10,.10),r.uniform(-.1,.1)))).normalized(); pts.append(pts[-1]+d*ln/k)
            stems.append(pts)
            for i in range(1,k+1):
                if dep and i in(2,4,6): stem(pts[i],(d+Vector(((-1)**i*1.1,.1,r.uniform(-.2,.2)))).normalized(),ln*.52,0)
                for s in(-1,1):
                    if r.random()<.90: L.append((pts[i],math.atan2(d.y,d.x)-math.pi/2+s*r.uniform(.5,1.35),r.uniform(.140,.195),r.uniform(-.7,.7),r.uniform(-.6,.6),r.random()))
            L.append((pts[-1],math.atan2(d.y,d.x)-math.pi/2,.19,.1,.1,r.random()))
        stem(Vector((cx,cy-.40,0)),Vector((0,1,0)),.68,1)
        for pts in stems:
            c=bpy.data.curves.new('s','CURVE'); c.dimensions='3D'; c.bevel_depth=.0045; sp=c.splines.new('POLY'); sp.points.add(len(pts)-1)
            for i,p in enumerate(pts): sp.points[i].co=(*p,1)
            o=bpy.data.objects.new('stem',c); sc.collection.objects.link(o); o['stem']=1
    for i,(p,a,s,tx,ty,t) in enumerate(L):
        o=bpy.data.objects.new('leaf',base[i%6]); sc.collection.objects.link(o); o.matrix_world=Matrix.Translation(p+Vector((0,0,.02+.12*t)))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(tx,4,'X')@Matrix.Rotation(ty,4,'Y')@Matrix.Scale(s*1.25,4)@Matrix.Translation((0,.12,0)); o.color=(t,t,t,1)
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=2; co=bpy.data.objects.new('c',cam); co.location=(0,0,5); sc.collection.objects.link(co); sc.camera=co
    sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=size; sc.view_settings.view_transform='Raw'; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
    for mode in('c','n'):
        m,nt,out=vein_mat(mode)
        if mode=='c':   # brightness only: the game picks the hue for each tree and season
            b=nt.nodes.new('ShaderNodeBsdfDiffuse'); oi=nt.nodes.new('ShaderNodeObjectInfo'); g=nt.nodes.new('ShaderNodeNewGeometry'); tc=nt.nodes.new('ShaderNodeTexCoord'); ns=nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=7; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='v'
            sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); mth=lambda op,a,b2: None
            def M(op,a,b2=None):
                q=nt.nodes.new('ShaderNodeMath'); q.operation=op
                for i,v in enumerate((a,b2)):
                    if v is None: continue
                    if isinstance(v,(int,float)): q.inputs[i].default_value=v
                    else: nt.links.new(v,q.inputs[i])
                return q.outputs[0]
            ax=M('ABSOLUTE',sx.outputs[0]); mid=M('SUBTRACT',1,M('MINIMUM',M('MULTIPLY',ax,38),1)); side=M('ABSOLUTE',M('SINE',M('MULTIPLY',M('SUBTRACT',sx.outputs[1],M('MULTIPLY',ax,.8)),26))); side=M('MULTIPLY',M('SUBTRACT',1,M('MINIMUM',M('MULTIPLY',side,5),1)),.45)
            v=M('ADD',M('ADD',M('MULTIPLY',oi.outputs['Random'],.30),.46),M('MULTIPLY',ns.outputs[0],.18)); v=M('ADD',v,M('MULTIPLY',M('MAXIMUM',mid,side),.16)); cc=nt.nodes.new('ShaderNodeCombineColor'); [nt.links.new(v,cc.inputs[i]) for i in range(3)]; nt.links.new(cc.outputs[0],b.inputs[0]); nt.links.new(b.outputs[0],out.inputs[0])
        else:
            g=nt.nodes.new('ShaderNodeNewGeometry'); vm=nt.nodes.new('ShaderNodeVectorMath'); vm.operation='MULTIPLY_ADD'; vm.inputs[1].default_value=(.5,.5,.5); vm.inputs[2].default_value=(.5,.5,.5); nt.links.new(g.outputs['Normal'],vm.inputs[0]); e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(vm.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],out.inputs[0])
        for me in base: me.materials.clear(); me.materials.append(m)
        for o in sc.objects:
            if o.type=='CURVE': o.data.materials.clear(); o.data.materials.append(m)
        sc.cycles.samples=24 if mode=='c' else 8; sc.render.filepath=f'/tmp/{png}_{mode}.png'; bpy.ops.render.render(write_still=True)
    print('TWIG',png,len(L))
def bark():
    from PIL import Image,ImageFilter
    rng=np.random.default_rng(4); S=512
    def noise(fx,fy):
        a=np.tile(rng.random((fy,fx)),(3,3)); return np.asarray(Image.fromarray((a*255).astype('uint8')).resize((S*3,S*3),Image.BICUBIC)).astype('f')[S:2*S,S:2*S]/255
    p=noise(7,9)*.5+noise(16,20)*.3+noise(40,46)*.2; q=noise(9,6)*.6+noise(26,20)*.4; f=noise(128,64); lev=(p>.50).astype('f')+(q>.55).astype('f')
    from PIL import ImageFilter as IF; h=np.asarray(Image.fromarray((lev*100).astype('uint8')).filter(IF.GaussianBlur(1.6))).astype('f')/100
    pal=np.array([[150,142,112],[112,104,84],[84,76,64]],'f'); c=pal[np.clip(lev,0,2).astype(int)]*(.82+.36*f)[...,None]; c*=(1-.35*np.clip(np.abs(h-np.round(h))*3,0,1))[...,None]; Image.fromarray(np.clip(c,0,255).astype('uint8')).save(TEX+'/bark_diff.webp',quality=90)
    H=h*2.2+f*1.0+noise(60,14)*1.2; gx=np.roll(H,-1,1)-np.roll(H,1,1); gy=np.roll(H,-1,0)-np.roll(H,1,0); l=np.sqrt(gx**2+gy**2+.6); Image.fromarray((np.stack([-gx/l,gy/l,.775/l],2)*127.5+127.5).astype('uint8')).save(TEX+'/bark_nor_gl.webp',quality=92)
src=open('kit2.py').read(); a=src.index('def colonize'); b=src.index('def tree('); exec(src[a:b])
def grow(name,seed,crown,center,trunk,base_r,cards,cs):
    fresh(); N,par=colonize(seed,np.array(crown),np.array(center),420,.34,2.6,.62,trunk); n=len(N); kids=[[] for _ in range(n)]
    for i,p in enumerate(par):
        if p>=0: kids[p].append(i)
    r=np.zeros(n)
    for i in range(n-1,-1,-1): r[i]=.012 if not kids[i] else sum(r[k]**2.35 for k in kids[i])**(1/2.35)
    r*=base_r/r[0]; r=np.maximum(r,.010)
    V=[];F=[];UV=[]; D=np.zeros(n)
    for i in range(1,n): D[i]=D[par[i]]+np.linalg.norm(N[i]-N[par[i]])
    # follow each limb from its fork to its tip as one smooth tube
    def limb(i0,start):
        ch=[start,i0]; k=i0
        while kids[k]:
            nx=max(kids[k],key=lambda q:r[q]); 
            for q in kids[k]:
                if q!=nx: todo.append((q,k))
            ch.append(nx); k=nx
        return ch
    todo=[(kids[0][0],0)]
    while todo:
        q,s=todo.pop(); ch=limb(q,s); seg=12 if r[ch[1]]>.09 else 7 if r[ch[1]]>.035 else 4; up=None; b0=len(V); R0=r[ch[1]]
        for j,i in enumerate(ch):
            t=Vector(N[ch[min(j+1,len(ch)-1)]]-N[ch[max(j-1,0)]]).normalized()
            if up is None: up=t.orthogonal().normalized()
            up=(up-t*up.dot(t)).normalized(); sd=t.cross(up); rr=min(r[i],R0*1.15) if j==0 and i else r[i]
            if i==0 or (name and N[i][2]<.5 and s==0): rr*=1+.75*max(0,1-N[i][2]/.45)**2
            for k in range(seg+1):
                an=k/seg*math.tau; fl=1+(.10*math.sin(an*5+seed) if N[i][2]<.6 else .03*math.sin(an*3)); V.append(tuple(Vector(N[i])+(up*math.cos(an)+sd*math.sin(an))*float(rr*fl))); UV.append((k/seg*max(1,round(R0*8)),D[i]*.55))
        for j in range(len(ch)-1):
            for k in range(seg): x=b0+j*(seg+1)+k; F.append((x,x+1,x+seg+2,x+seg+1))
    def mk(nm,V,F,UV,col=None):
        me=bpy.data.meshes.new(nm); me.from_pydata(V,[],F); l=me.uv_layers.new(name='UVMap'); idx=[0]*len(me.loops); me.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',[c for i in idx for c in UV[i]]); m=bpy.data.materials.new(nm); me.materials.append(m); o=bpy.data.objects.new(nm,me); bpy.context.collection.objects.link(o)
        for p in me.polygons: p.use_smooth=True
        if col: ca=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',[c for v in col for c in(v,v,v,1)]); me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0
        return o
    mk('bark',V,F,UV)
    rng=np.random.default_rng(seed+9); lim=np.percentile(r,62); tips=[i for i in range(n) if r[i]<=lim and N[i][2]>trunk*.85]; C=np.array(center); cr=np.array(crown); LV=[];LF=[];LU=[];LC=[]
    order=[]
    while len(order)<cards: rng.shuffle(tips); order+=tips
    for i in order[:cards]:
        out=Vector((N[i]-C)/cr); rad=out.length; o1=out.normalized() if rad>.01 else Vector((0,0,1)); gd=(Vector(N[i]-N[par[i]]).normalized()*.6+o1*.7+Vector(rng.normal(0,.45,3))+Vector((0,0,.10))).normalized()   # twig points outward
        face=(o1*.8+Vector((0,0,.55))+Vector(rng.normal(0,.5,3))); face=(face-gd*face.dot(gd)).normalized(); sd=gd.cross(face); s=float(rng.uniform(.80,1.18))*cs; p=Vector(N[i])-gd*s*.35+Vector(rng.normal(0,.10,3)); q=int(rng.integers(4)); u0,v0=(q%2)*.5,(q//2)*.5; k=len(LV); bend=rng.uniform(.05,.22)
        dep=min(1,max(0,(Vector(N[i]-C)/1.0+gd*s*.4).length/ float(np.mean(cr)))); hi=(N[i][2]-C[2])/cr[2]; ao=max(.30,min(1,.26+.80*dep**2.2))*(.80+.22*max(-1,min(1,hi)))
        for y in(0,.5,1):
            for x in(-.5,.5): LV.append(tuple(p+sd*x*s+gd*y*s-face*bend*s*(y*y+ (0.0)))); LU.append((u0+.004+(x+.5)*.492,v0+.004+y*.492)); LC.append(ao*(.86+.14*y))
        LF+=[(k,k+1,k+3,k+2),(k+2,k+3,k+5,k+4)]
    mk('leaves',LV,LF,LU,LC); bpy.ops.object.select_all(action='SELECT'); f=f'/tmp/{name}.glb'; bpy.ops.export_scene.gltf(filepath=f,use_selection=True,export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False); print('TREE',name,len(F),len(LF),os.path.getsize(f))
if want('twigs'): twigs('plane','twigA'); twigs('oval','twigB')
if want('bark'): bark()
if want('grow'):
    grow('treeA',11,(3.3,3.3,2.9),(0,0,6.3),2.7,.19,620,1.05); grow('treeB',23,(2.5,2.5,3.5),(0,0,6.9),2.8,.16,520,1.0); grow('treeC',37,(4.1,3.8,2.7),(0,0,6.6),2.6,.23,720,1.12)
