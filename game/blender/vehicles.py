# Smooth one-skin vehicles: a body surface S(x,v) is drawn from side curves, windows and wheel arches are cut out of it,
# and seams, lamps, frames and lettering are laid on the same surface so they follow its curves.
import bpy, bmesh, math, sys, os
import numpy as np
from mathutils import Vector
HERE=os.getcwd(); OUT=os.path.join(HERE,'..','src','k')
exec(open('kit.py').read().split('\nfor n,f,ao in [')[0].replace('os.path.abspath(__file__)',"'"+HERE+"/kit.py'"))
OUT=os.path.join(HERE,'..','src','k')
C=dict(paint=('c0c4c8',.3,.3),busbody=('eef0f1',.28,.1),glass=('0a1014',.04,.2),frame=('0b0c0e',.35,.1),trim=('15171a',.6,.1),chrome=('c9ced3',.12,1),rim=('aab0b6',.25,.95),tyre=('0c0c0d',.92,0),headlight=('f4f8ff',.1,.2),reflector=('d9dee3',.08,1),taillight=('9c0a10',.15,0),signal=('ff8a1a',.2,0),interior=('26282c',.85,0),seat=('24406e',.9,0),plate=('e8edf4',.5,0),busblue=('1d3f94',.3,.1),busred=('c4202c',.3,.1),white=('f4f5f6',.35,0),cream=('d9dadb',.6,0),pole=('e2b21c',.35,.2),glow=('fff3d8',.5,0),sirenr=('d01018',.1,0),sirenb=('1038e0',.1,0),black=('0a0a0b',.5,0),yellow=('f0b400',.35,0),polnavy=('16233f',.3,.2))
def mt(k): h,r,m=C[k]; return mat(k,h,r,m)
def grad(i,n): # the roof stripe runs from red to blue
    a,b=(0xc4,0x20,0x2c),(0x1d,0x3f,0x94); t=min(1,max(0,(i/n-.45)/.4)); return mat('stripe%d'%i,''.join('%02x'%int(p+(q-p)*t) for p,q in zip(a,b)),.3,.1)
def curve(keys):
    xs=np.array([k[0] for k in keys],float); ys=np.array([k[1] for k in keys],float); h=np.diff(xs); d=np.diff(ys)/h; m=np.zeros(len(xs)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(xs)-1): m[i]=0 if d[i-1]*d[i]<=0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    def f(x):
        x=min(max(x,xs[0]),xs[-1]); i=min(max(int(np.searchsorted(xs,x))-1,0),len(h)-1); t=(x-xs[i])/h[i]
        return ys[i]*(1+2*t)*(1-t)**2+m[i]*h[i]*t*(1-t)**2+ys[i+1]*t*t*(3-2*t)+m[i+1]*h[i]*t*t*(t-1)
    return f
class Body:
    def __init__(s,x0,x1,prof,warp=lambda x,y,z:x,bulge=(.05,.05),r=(0,.5,.45,.12,.14)): s.x0,s.x1,s.prof,s.warp,s.bulge,s.r=x0,x1,prof,warp,bulge,r
    def yz(s,x,v):
        P=[np.array(p,float) for p in s.prof(x)]; n=len(P)-1; v=min(max(v,0),n); k=int(round(v)); r=s.r[k] if 0<k<n else 0
        if r and abs(v-k)<r:
            a=P[k]+(P[k-1]-P[k])*r; b=P[k]+(P[k+1]-P[k])*r; t=(v-k+r)/(2*r); return a*(1-t)**2+P[k]*2*t*(1-t)+b*t*t
        i=min(int(v),n-1); q=P[i]+(P[i+1]-P[i])*(v-i)
        if i==n-1: q[1]+=(P[n][1]-P[i][1])*((v-i)*(1-(v-i)))*.95 # the top is a gentle dome, not a ridge
        return q
    def S(s,x,v,sd=1): y,z=s.yz(x,v); return np.array([s.warp(x,y,z),sd*y,z])
    def E(s,e,q,v): # the end faces; q runs from side to side
        x=s.x1 if e>0 else s.x0; y,z=s.yz(x,v); b=s.bulge[0 if e>0 else 1]*(1-q*q); return np.array([s.warp(x,y*q,z)+e*b,y*q,z])
    def off(s,f,a,b,d): # a point d metres out from the surface f
        p=f(a,b); 
        if not d: return p
        e=.004; n=np.cross(f(a+e,b)-f(a-e,b),f(a,b+e)-f(a,b-e)); l=np.linalg.norm(n) or 1; n/=l; c=np.array([(s.x0+s.x1)/2,0,p[2]-.2]);
        if np.dot(n,p-c)<0:n=-n
        return p+n*d
def mesho(vs,fs,m,smooth=True,name='p'):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in vs],[],fs); me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0006); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if smooth: me.shade_smooth() if hasattr(me,'shade_smooth') else [setattr(p,'use_smooth',True) for p in me.polygons]
    return o
def outward(o,c): # open sheets: make every normal face away from the middle of the vehicle
    me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.normal_update(); fl=[f for f in bm.faces if f.normal.dot(f.calc_center_median()-Vector((min(max(f.calc_center_median().x,-c),c),0,.75)))<0]; bmesh.ops.reverse_faces(bm,faces=fl); bm.to_mesh(me); bm.free(); return o
def lines(a,b,step,extra):
    e=sorted(set([a,b]+[x for x in extra if a<x<b])); o=[]
    for p,q in zip(e,e[1:]): n=max(1,round((q-p)/step)); o+= [p+(q-p)*i/n for i in range(n)]
    return o+[b]
def shell(B,m,step,vs_step,wheels=(),cutS=(),cutE=(),ends=True,liner=True,vm=5):
    xs=lines(B.x0,B.x1,step,[x for c in cutS for x in c[:2]]+[B.x1-.03,B.x1-.08,B.x1-.16,B.x0+.03,B.x0+.08,B.x0+.16]); vv=lines(0,vm,vs_step,[v for c in cutS for v in c[2:4]]+[k+d for k in range(1,vm) for d in(-B.r[k],0,B.r[k])]+[k+d*.5 for k in range(3,vm) for d in(-B.r[k],B.r[k])])
    for sd in(1,-1):
        V=[];ok=[]
        for x in xs:
            for v in vv:
                p=B.S(x,v,sd); g=True
                for(wx,wz,R)in wheels:
                    d=math.hypot(p[0]-wx,p[2]-wz)
                    if v<3 and d<R:
                        if d<R-step*1.25: g=False
                        else: p[0]=wx+(p[0]-wx)/d*R; p[2]=wz+(p[2]-wz)/d*R
                V.append(p); ok.append(g)
        n=len(vv); F=[]
        for i in range(len(xs)-1):
            for j in range(n-1):
                a=[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1]; cx,cv=(xs[i]+xs[i+1])/2,(vv[j]+vv[j+1])/2
                if all(ok[k] for k in a) and not any(c[0]<cx<c[1] and c[2]<cv<c[3] and (len(c)<5 or c[4]==sd) for c in cutS): F.append(a if sd<0 else a[::-1])
        outward(mesho(V,F,m,name='shell'),B.x1-.7)
    if ends:
        for e in(1,-1):
            cu=[c for c in cutE if c[0]==e]; qs=lines(-1,1,.1,[q for c in cu for q in c[1:3]]); ve=lines(0,vm,vs_step,[v for c in cu for v in c[3:5]]+[k+d for k in range(1,vm) for d in(-B.r[k],0,B.r[k])]); V=[B.E(e,q,v) for q in qs for v in ve]; n=len(ve); F=[]
            for i in range(len(qs)-1):
                for j in range(n-1):
                    cq,cv=(qs[i]+qs[i+1])/2,(ve[j]+ve[j+1])/2
                    if not any(c[1]<cq<c[2] and c[3]<cv<c[4] for c in cu): F.append([i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1])
            outward(mesho(V,F,m,name='shell'),B.x1-.7)
    for(wx,wz,R)in wheels:
        for sd in(1,-1):
            ye=max(B.yz(wx,1.4)[0],B.yz(wx,2)[0]); prof=[(R+.022,ye-.012),(R+.018,ye+.012),(R+.002,ye+.014),(R-.012,ye-.004),(R-.01,ye-.32)]; V=[];N=30;a0,a1=-.12,math.pi+.12
            for i in range(N+1):
                a=a0+(a1-a0)*i/N
                for r,y in prof:
                    z=max(wz+math.sin(a)*r,.12); V.append((wx+math.cos(a)*r,sd*y,z))
            k=len(prof); F=[[i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1] for i in range(N) for j in range(k-1)]; mesho(V,F,mt('trim'),name='arch')
            cyl(mt('black'),wx,sd*(ye-.33),wz,R,.012,24,rx=math.pi/2)
def rrect(a0,a1,b0,b1,ra,rb,n=5):
    o=[]
    for ca,cb,t in((a1-ra,b1-rb,0),(a0+ra,b1-rb,1),(a0+ra,b0+rb,2),(a1-ra,b0+rb,3)):
        for i in range(n+1): t_=(t+i/n)*math.pi/2; o.append((ca+math.cos(t_)*ra,cb+math.sin(t_)*rb))
    return o
def dense(p,m):
    o=[]
    for (a,b),(c,d) in zip(p,p[1:]+p[:1]):
        k=m if math.hypot(c-a,d-b)>.25 else 1; o+=[(a+(c-a)*i/k,b+(d-b)*i/k) for i in range(k)]
    return o
def ringp(B,f,o,i,m,d0=.004,d1=.012,di=.003): # a frame between two rounded outlines, with a small raised lip
    n=len(o); V=[B.off(f,a,b,-.004) for a,b in o]+[B.off(f,a,b,d1) for a,b in [(oa*.75+ia*.25,ob*.75+ib*.25) for(oa,ob),(ia,ib) in zip(o,i)]]+[B.off(f,a,b,d1) for a,b in [(oa*.2+ia*.8,ob*.2+ib*.8) for(oa,ob),(ia,ib) in zip(o,i)]]+[B.off(f,a,b,di-.01) for a,b in i]
    return mesho(V,[[k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j] for k in range(3) for j in range(n)],m)
def patch(B,f,a0,a1,b0,b1,m,d=.004,na=8,nb=4,thick=0):
    V=[B.off(f,a0+(a1-a0)*i/na,b0+(b1-b0)*j/nb,d) for i in range(na+1) for j in range(nb+1)]; k=nb+1; F=[[i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1] for i in range(na) for j in range(nb)]; o=outward(mesho(V,F,m),B.x1-.7)
    if thick: q=o.modifiers.new('s','SOLIDIFY'); q.thickness=thick; q.offset=-1
    return o
def blob(B,f,outline,m,d=.006,lift=.01): # a rounded lens: outline fan with a domed middle
    ca=sum(a for a,b in outline)/len(outline); cb=sum(b for a,b in outline)/len(outline); V=[];n=len(outline);R=((1,-.003),(.96,d),(.7,d+lift*.7),(.35,d+lift))
    for k,h in R: V+=[B.off(f,ca+(a-ca)*k,cb+(b-cb)*k,h) for a,b in outline]
    V.append(B.off(f,ca,cb,d+lift)); F=[[r*n+j,r*n+(j+1)%n,(r+1)*n+(j+1)%n,(r+1)*n+j] for r in range(len(R)-1) for j in range(n)]+[[(len(R)-1)*n+j,(len(R)-1)*n+(j+1)%n,len(V)-1] for j in range(n)]; return outward(mesho(V,F,m),B.x1-.7)
def seam(B,f,pts,w=.0045,m=None,d=.0016): # shut line
    m=m or mt('black'); V=[];F=[]
    for i,(a,b) in enumerate(pts):
        p=B.off(f,a,b,d); q=B.off(f,*pts[min(i+1,len(pts)-1)],d)-B.off(f,*pts[max(i-1,0)],d); n=B.off(f,a,b,d+.05)-p; s=np.cross(q,n); s/=np.linalg.norm(s) or 1; V+=[p+s*w,p-s*w]
        if i: F.append([2*i-2,2*i-1,2*i+1,2*i])
    return outward(mesho(V,F,m),B.x1-.7)
def path(*k,n=10): return [(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for a,b in zip(k,k[1:]) for i in range(n)]+[k[-1]]
def lathe(m,prof,x,y,z,sd,seg=28):
    V=[];n=len(prof)
    for i in range(seg):
        a=i/seg*2*math.pi
        for r,t in prof: V.append((x+math.cos(a)*r,y+sd*t,z+math.sin(a)*r))
    return mesho(V,[[i*n+j,((i+1)%seg)*n+j,((i+1)%seg)*n+j+1,i*n+j+1] for i in range(seg) for j in range(n-1)],m)
def soft(m,x,y,z,sx,sy,sz,b=.03,rx=0,ry=0,rz=0,seg=3):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(b,min(sx,sy,sz)*.49),segments=seg,affect='EDGES',profile=.5)
    o=obj(bm,m); o.location=(x,y,z); o.rotation_euler=(rx,ry,rz)
    for p in o.data.polygons:p.use_smooth=True
    return o
def tube(m,pts,r,seg=8):
    V=[];P=[np.array(p,float) for p in pts]
    for i,p in enumerate(P):
        t=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; t/=np.linalg.norm(t); u=np.cross(t,(0,0,1) if abs(t[2])<.9 else (1,0,0)); u/=np.linalg.norm(u); w=np.cross(t,u); V+=[p+(u*math.cos(k/seg*6.2832)+w*math.sin(k/seg*6.2832))*r for k in range(seg)]
    return mesho(V,[[i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j] for i in range(len(P)-1) for j in range(seg)],m)
def smoothpath(p,n=5):
    o=[]; q=[p[0]]+list(p)+[p[-1]]
    for i in range(1,len(q)-2):
        a,b,c,d=[np.array(k,float) for k in q[i-1:i+3]]; o+=[.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in [j/n for j in range(n)]]
    return o+[np.array(p[-1],float)]
def wheel(x,y,r,sd,w=.22,style=0,seg=32):
    t=mt('tyre'); h=w/2; R=r*.66
    lathe(t,[(R,-h*.8),(R+.02,-h),(r*.9,-h*1.05),(r*.975,-h*.9),(r,-h*.72),(r,-h*.42),(r-.012,-h*.40),(r-.012,-h*.30),(r,-h*.28),(r,-.012),(r-.012,-.008),(r-.012,.008),(r,.012),(r,h*.28),(r-.012,h*.30),(r-.012,h*.40),(r,h*.42),(r,h*.72),(r*.975,h*.9),(r*.9,h*1.05),(R+.02,h),(R,h*.8)],x,y,r,sd,seg)
    q=mt('rim'); lathe(q,[(R,h*.86),(R+.012,h*.96),(R-.006,h*.98),(R-.02,h*.8),(R-.03,h*.1),(R-.03,-h*.7)],x,y,r,sd,seg); lathe(mt('steelx') if 0 else mt('trim'),[(R*.8,-.02),(R*.8,.0),(.05,.0)],x,y,r,sd,18)
    hub=h*.62
    if style==2: # truck and bus wheel: dished steel with round holes
        lathe(q,[(R-.02,h*.55),(R*.86,h*.25),(R*.62,h*.35),(R*.5,h*.8),(R*.36,h*.95),(.001,h*.98)],x,y,r,sd,seg)
        for i in range(10): a=i/10*6.2832; cyl(mt('black'),x+math.cos(a)*R*.74,y+sd*h*.33,r+math.sin(a)*R*.74,.032,.02,10,rx=math.pi/2)
    else:
        n=(5,10)[style%2]
        for i in range(n):
            a=i/n*6.2832
            for da in((-.13,.13) if n==5 else (0,)):
                A,Bp=[np.array((x+math.cos(a+d)*k,y+sd*g,r+math.sin(a+d)*k)) for d,k,g in((da*.3,.045,hub),(da,R-.012,h*.78))]; u=Bp-A; L=np.linalg.norm(u); o=soft(q,*((A+Bp)/2),L,.03,.045 if n==5 else .036,.008,seg=1); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(u).to_track_quat('X','Z')
        lathe(q,[(.075,hub-.02),(.07,hub+.012),(.03,hub+.02),(.001,hub+.02)],x,y,r,sd,16)
    for i in range(5 if style<2 else 10): a=(i+.5)/(5 if style<2 else 10)*6.2832; k=.052 if style<2 else R*.42; cyl(mt('chrome'),x+math.cos(a)*k,y+sd*(hub+.014 if style<2 else h*.93),r+math.sin(a)*k,.009 if style<2 else .016,.02,6,rx=math.pi/2)
def text(s,m,x,y,z,size,rx,rz,depth=.002):
    cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.resolution_u=2; cu.offset=.004*size/.3
    for f in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(f): cu.font=bpy.data.fonts.load(f); break
    o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(rx,0,rz); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o); q=bpy.data.objects.new('tx',me); q.matrix_world=o.matrix_world.copy(); bpy.context.collection.objects.link(q); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m); return q
def seatrow(x,z,ys,m='interior',s=1):
    for y in ys: soft(mt(m),x,y,z,.5*s,.5*s,.14,.05); soft(mt(m),x-.24*s,y,z+.34*s,.13,.48*s,.62*s,.05,ry=-.2); soft(mt(m),x-.32*s,y,z+.72*s,.09,.26*s,.17,.04,ry=-.2)
def export(name,ratios,ao=.9,light=True):
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH']; bpy.context.view_layer.update()
    for o in objs:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
        for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
    except Exception as e: print('smooth',e)
    # contact shading; glass must not darken what sits behind it
    sc=bpy.context.scene; g=bpy.data.meshes.new('g'); g.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]); go=bpy.data.objects.new('g',g); sc.collection.objects.link(go)
    o.data.color_attributes.new('Col','FLOAT_COLOR','CORNER'); sc.render.engine='CYCLES'; sc.cycles.samples=14; sc.cycles.device='CPU'; w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=ao
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='AO',target='VERTEX_COLORS')
    gi=[i for i,m in enumerate(o.data.materials) if m.name in('glass','headlight','taillight','signal','glow','sirenr','sirenb','busred','busblue','white','polnavy') or m.name.startswith('stripe')]
    c=o.data.color_attributes['Col'].data; pi=[i for i,m in enumerate(o.data.materials) if m.name in('paint','busbody','frame','plate','yellow')]
    for p in o.data.polygons:
        for l in p.loop_indices: v=1 if p.material_index in gi else min(1,.62+.38*max(0,(o.data.vertices[o.data.loops[l].vertex_index].co.z-.12)/.5)) if p.material_index in pi else .25+.75*min(1,c[l].color[0]*1.15); c[l].color=(v,v,v,1)
    bpy.data.objects.remove(go)
    for tag,k in ratios:
        q=o.copy(); q.data=o.data.copy(); sc.collection.objects.link(q); bpy.ops.object.select_all(action='DESELECT'); q.select_set(True); bpy.context.view_layer.objects.active=q
        if k<1: d=q.modifiers.new('d','DECIMATE'); d.ratio=k; bpy.ops.object.modifier_apply(modifier='d')
        bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,name+tag+'.glb'),export_format='GLB',use_selection=True,export_apply=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_texcoords=False,export_yup=True); print('KIT',name+tag,sum(len(p.vertices)-2 for p in q.data.polygons)); bpy.data.objects.remove(q)
