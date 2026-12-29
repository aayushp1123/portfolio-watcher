# street litter, dome tents, cardboard, pigeons: small real shapes. usage: litter.py [name…]
import os; os.environ['LIB']='1'
exec(open('street3.py').read().split("if __name__")[0]) if "if __name__" in open('street3.py').read() else exec(open('street3.py').read())
import random as _r
C.update(steel=('b9bec4',.3,.95),canr=('b01f1c',.28,.75),canb=('1c4f94',.28,.75),alu=('c5c9cc',.25,.95),paperw=('e6e2d8',.95,0),kraft=('b08a5a',.9,0),kraftd=('8d6c44',.95,0),blackbag=('121315',.28,0),clearpl=('dfe6e8',.12,0),needle=('d9dcdc',.25,0),orangep=('ea6a14',.4,0),domeb=('274a72',.7,0),domeg=('46553a',.7,0),domed=('1a2c44',.75,0),pgrey=('6f7681',.7,0),pdark=('3b414b',.65,0),pneck=('34584f',.35,.35),pfoot=('c2514a',.6,0),beak=('4b4a48',.5,0),wrapy=('d9a321',.4,.1))
def prism(m,pts,w,b=.003,y=0): # side outline, given a rounded thickness
    n=len(pts); o=mesho([(x,y+s*w/2,z) for s in(-1,1) for x,z in pts],[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[list(range(n))[::-1],list(range(n,2*n))],m); q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=3; q.limit_method='ANGLE'; q.angle_limit=.5; return o
def crumple(m,r,sq,seed,amt=.35,f=2.2,sub=4): # smooth folded lump, as crushed paper or a full bag
    import bmesh; from mathutils import noise as N; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); o_=Vector((seed*3.1,seed*1.7,seed))
    for v in bm.verts:
        d=v.co.normalized(); k=1+amt*(abs(N.noise(d*f+o_))*1.6-.45)+amt*.35*N.noise(d*f*3+o_); p=d*k*r; v.co=(p.x*sq[0],p.y*sq[1],max(-r*sq[2]*.55,p.z*sq[2])+r*sq[2]*.55)
    me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('c',me); bpy.context.collection.objects.link(o); me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]; return o
def l_can(m='canr'): # crushed drinks can on its side
    a=mt(m); P=[(.024,0),(.030,.004),(.032,.010),(.032,.045),(.026,.062),(.031,.080),(.032,.108),(.026,.118),(.027,.121)]; o=lathe(a,P,0,0,0,1,20); o.rotation_euler=(math.pi/2,0,0); q=lathe(mt('alu'),[(0,.1195),(.024,.1195),(.026,.121)],0,0,0,1,20); q.rotation_euler=(math.pi/2,0,0); bpy.context.view_layer.update()
    for x in(o,q): x.rotation_euler=(0,math.pi/2,0); x.scale=(.8,1,1); x.location=(0,0,.028)
def l_canb(): l_can('canb')
def l_cup():
    o=lathe(mt('paperw'),[(0,0),(.029,0),(.030,.004),(.040,.112),(.043,.115),(.041,.118),(.038,.112),(.028,.008),(0,.008)],0,0,0,1,24); o.rotation_euler=(0,math.pi/2-.15,0); o.location=(-.05,0,.040); t=lathe(mt('kraft'),[(.0335,.035),(.0375,.08)],0,0,0,1,24); t.rotation_euler=(0,math.pi/2-.15,0); t.location=(-.05,0,.0405)
def l_needle(): # capped medical syringe
    h=.012; [cyl(mt(m),x,0,h,r,L,14,ry=math.pi/2) for m,x,r,L in(('needle',0,.0058,.085),('orangep',.056,.0042,.030),('needle',-.055,.0024,.032),('needle',-.071,.0068,.002),('needle',-.043,.0095,.0018),('steel',.040,.0036,.006))]; [box(mt('black'),-.03+i*.008,0,h+.0058,.0006,.004,.0003) for i in range(8)]
def l_paper(): crumple(mt('paperw'),.055,(1,.9,.8),3,.5,2.8,4)
def l_wrap(): crumple(mt('wrapy'),.06,(1.3,.7,.35),8,.5,3,4)
def l_sack(): crumple(mt('kraft'),.10,(1.1,.8,.7),5,.4,2.4,4)
def l_bag(): # tied rubbish bag with ears
    o=crumple(mt('blackbag'),.30,(1,.92,.95),2,.30,2.4,5)
    for v in o.data.vertices:
        t=v.co.z/.46
        if t>.72: k=max(.10,1-(t-.72)*2.6); v.co.x*=k; v.co.y*=k; v.co.z+=(t-.72)*.20
    for s in(-1,1): e=crumple(mt('blackbag'),.075,(.9,.35,1.2),4+s,.4,3,3); e.location=(s*.055,0,.44); e.rotation_euler=(0,s*.7,0)
def l_box(): # flattened and half-open cardboard
    k=mt('kraft'); soft(k,0,0,.012,.9,.6,.012,.002); [setattr(soft(k,s*.52,0,.035,.26,.58,.008,.002),'rotation_euler',(0,-s*.25,0)) for s in(-1,1)]; o=soft(mt('kraftd'),.1,.12,.17,.42,.34,.30,.004); o.rotation_euler=(0,.02,.4); [setattr(soft(k,.1+a,.12+b,.335,.40,.16,.006,.002),'rotation_euler',(c,.0,.4)) for a,b,c in((.09,-.22,.5),(-.09,.24,-.6))]; box(mt('kraft'),.1,.12,.3215,.40,.05,.002)
def l_tent(): # small dome tent with crossed poles, zip door, guy lines and a bedroll
    n=28; V=[]; F=[]; H=1.15; X_,Y_=1.15,.95; rows=12
    for j in range(rows+1):
        t=j/rows*math.pi/2
        for i in range(n):
            a=2*math.pi*i/n; k=(abs(math.cos(a))**4+abs(math.sin(a))**4)**-.25*.86+.14*0; V.append((X_*math.cos(a)*k*math.cos(t),Y_*math.sin(a)*k*math.cos(t),H*math.sin(t)*(1-.05*abs(math.sin(2*a))*math.cos(t))))
    for j in range(rows):
        for i in range(n): a,b=j*n+i,j*n+(i+1)%n; F.append([a,b,b+n,a+n])
    mesho(V,F,mt('domeb')); 
    for s in(-1,1): q=[(X_*.90*math.cos(t)*1.0,s*Y_*.90*math.cos(t),H*1.012*math.sin(t)) for t in np.linspace(0,math.pi,24)]; tube(mt('black'),[(x*1.01,y if x>0 else y,z) for x,y,z in [(p[0],p[1]*(1 if p[0]>0 else 1),p[2]) for p in q]],.012,8)
    q=[(X_*(1.005-.42*(z/.92)**2.2),y,z) for y,z in [(-.36+.0*k,.03+.80*k/8) for k in range(9)]+[(-.36+.72*k/8,.83+.09*math.sin(math.pi*k/8)) for k in range(1,8)]+[(.36,.83-.80*k/8) for k in range(9)]]; tube(mt('domed'),q,.014,6)
    [tube(mt('paperw'),[(x*.7,y*.7,.72),(x*1.45,y*1.45,.01)],.004,5) for x in(-1.1,1.1) for y in(-.9,.9)]; o=lathe(mt('domeg'),[(0,0),(.10,.0),(.12,.03),(.12,.62),(.10,.65),(0,.65)],0,0,0,1,18); o.rotation_euler=(math.pi/2,0,0); o.location=(1.45,.35,.12)
    soft(mt('kraft'),0,0,.012,2.9,2.4,.02,.004)
def pigeon():
    b=ball(mt('pgrey'),0,0,.135,.145,.075,.072,4); b.rotation_euler=(0,.25,0); ball(mt('pneck'),.105,0,.185,.050,.046,.065,4); ball(mt('pdark'),.135,0,.245,.038,.032,.033,4); prism(mt('beak'),[(.165,.250),(.197,.236),(.165,.234)],.012,.002); [ball(mt('orangep'),.150,s*.027,.250,.0065,.004,.0065,3) for s in(-1,1)]; ball(mt('paperw'),.166,0,.250,.009,.010,.006,3)
    prism(mt('pdark'),[(-.12,.120),(-.25,.082),(-.26,.094),(-.12,.150)],.075,.004); [(tube(mt('pfoot'),[(0,s*.028,.085),(.005,s*.03,.01)],.0055,6),[tube(mt('pfoot'),[(.005,s*.03,.008),(.005+.042*math.cos(a),s*.03+.042*math.sin(a),.004)],.004,5) for a in(-.5,0,.5,3.14)]) for s in(-1,1)]
def pigeonwing(): # folds along the body; root at the shoulder
    [ (lambda o:setattr(o,'rotation_euler',(0,.22,0)))(ball(mt(m),x,.012,z,L,.012,h,3)) for m,x,z,L,h in(('pgrey',-.03,.0,.105,.050),('pdark',-.10,-.012,.115,.028),('pdark',-.045,-.022,.030,.030))]
F=dict(l_can=l_can,l_canb=l_canb,l_cup=l_cup,l_needle=l_needle,l_paper=l_paper,l_wrap=l_wrap,l_sack=l_sack,l_bag=l_bag,l_box=l_box,l_tent=l_tent,pigeon=pigeon,pigeonwing=pigeonwing)
for n in sys.argv[1:] or F: reset(); MATS.clear(); F[n](); export(n,[('',1)],ao=.5)
