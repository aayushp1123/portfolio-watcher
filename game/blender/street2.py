exec(open('vehicles.py').read())
import random
C.update(gsteel=('8d949b',.45,.7),iron=('17191b',.45,.6),lampw=('fff0cf',.3,0),sigbody=('1a1b1c',.5,.2),concrete=('b3aea3',.9,0),hyd=('b3261e',.4,.2),usps=('1f4a7d',.4,.3),soil=('2c2119',1,0),stem=('3f6b2a',.8,0),bloomr=('c23a55',.7,0),bloomy=('e8bf3a',.7,0),lens=('23262a',.2,0))
def lampmat():
    m=mat('lampw','fff0cf',.3); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.84,.6,1); b.inputs['Emission Strength'].default_value=1; return m
def base(m,h=.55): lathe(m,[(.24,0),(.24,.05),(.17,.09),(.15,h*.8),(.12,h),(.10,h+.04)],0,0,0,1,20).rotation_euler=(math.pi/2,0,0)
def cobra(): # street light: arm reaches over the road along -Y
    m=mt('gsteel'); base(m); tube(m,[(0,0,.5),(0,0,4),(0,0,7.6)],.075,12); tube(m,smoothpath([(0,0,7.3),(0,-.25,8.0),(0,-1.1,8.35),(0,-2.0,8.42)]),.045,10); soft(m,0,-2.3,8.42,.26,.78,.12,.05,seg=4); soft(lampmat(),0,-2.38,8.352,.19,.46,.02,.008); cyl(mt('trim'),0,-2.05,8.50,.035,.06,10)
    soft(mt('iron'),0,-.075,.75,.10,.02,.22,.01); [ring(mt('iron'),0,0,z,.08,.008,rx=0) for z in(7.3,3.2)]
def signal(): # mast-arm traffic light: arm along -Y over the road, heads face -X (toward approaching drivers)
    m=mt('gsteel'); base(m,.6); tube(m,[(0,0,.5),(0,0,6.0)],.095,14); tube(m,smoothpath([(0,0,5.7),(0,-.6,5.95),(0,-3,6.05),(0,-5.4,6.1)]),.06,10); lathe(m,[(.10,0),(.09,.06),(.001,.10)],0,0,6.0,1,14).rotation_euler=(math.pi/2,0,0)
    def head(y,z):
        soft(mt('sigbody'),0,y,z,.22,.34,1.06,.05); soft(mt('iron'),.125,y,z,.015,.52,1.26,.006)
        for i in range(3):
            c=z+.34-i*.34; o=lathe(mt('lens'),[(.118,0),(.09,-.012),(.001,-.02)],0,0,0,1,18); o.rotation_euler=(0,0,-math.pi/2); o.location=(-.112,y,c)
            V=[];n=12 # visor
            for k in range(n+1):
                a=math.radians(-20+220*k/n)
                for x,r in((-.10,.135),(-.32,.128)): V.append((x+(.05*(1-math.sin(a)) if x<-.2 else 0),y+math.cos(a)*r,c+math.sin(a)*r))
            q=mesho(V,[[k*2,k*2+1,k*2+3,k*2+2] for k in range(n)],mt('sigbody')); s=q.modifiers.new('s','SOLIDIFY'); s.thickness=.008
    head(-5.0,5.45); head(-2.9,5.42); soft(mt('sigbody'),-.02,.0,2.7,.2,.38,.42,.04); box(mt('iron'),0,0,2.7,.05,.1,.2); soft(mt('yellow'),-.1,0,1.1,.05,.09,.13,.02)
    for y in(-5.0,-2.9): tube(m,[(0,y,5.95),(0,y,6.12)],.03)
def signpost(): m=mt('gsteel'); soft(m,0,0,1.55,.045,.028,3.1,.006); [cyl(mt('black'),0,-.016,.2+i*.12,.006,.004,6,rx=math.pi/2) for i in range(24)]
def namepost(): m=mt('gsteel'); tube(m,[(0,0,0),(0,0,3.55)],.035,12); lathe(m,[(.05,0),(.05,.03),(.02,.06),(.001,.07)],0,0,3.55,1,12).rotation_euler=(math.pi/2,0,0); base(m,.1)
def hydrant():
    m=mt('hyd'); y=mt('white'); L=lambda p,mm=m:setattr(lathe(mm,p,0,0,0,1,22),'rotation_euler',(math.pi/2,0,0)); L([(.17,0),(.17,.04),(.125,.05),(.12,.42),(.15,.43),(.15,.47),(.125,.48)]); L([(.125,.48),(.13,.52),(.11,.62),(.06,.69),(.001,.70)],y); cyl(y,0,0,.72,.03,.07,5)
    for s in(1,-1): cyl(m,0,s*.13,.36,.055,.12,14,rx=math.pi/2); cyl(y,0,s*.20,.36,.065,.05,8,rx=math.pi/2); cyl(y,0,s*.235,.36,.02,.03,5,rx=math.pi/2)
    cyl(m,.14,0,.32,.075,.12,16,ry=math.pi/2); cyl(y,.21,0,.32,.085,.05,8,ry=math.pi/2); [cyl(mt('iron'),math.cos(a)*.145,math.sin(a)*.145,.052,.012,.03,6) for a in np.arange(0,6.28,.785)]
def planter():
    m=mt('concrete'); L=lambda p,mm=m:setattr(lathe(mm,p,0,0,0,1,30),'rotation_euler',(math.pi/2,0,0)); L([(.30,0),(.34,.02),(.34,.08),(.30,.10),(.44,.55),(.50,.58),(.52,.63),(.50,.68),(.44,.68),(.42,.60)]); L([(.43,.61),(.2,.64),(.001,.65)],mt('soil')); random.seed(4)
    for i in range(70):
        a=random.random()*6.28; r=math.sqrt(random.random())*.38; x,y=math.cos(a)*r,math.sin(a)*r; h=.18+random.random()*.26*(1-r); lx,ly=x*1.5+random.random()*.1,y*1.5+random.random()*.1
        V=[];w=.028
        for k in range(5): t=k/4; c=Vector((x+(lx-x)*t*t,y+(ly-y)*t*t,.62+h*t-(.10*t**3))); s=Vector((-math.sin(a),math.cos(a),0))*w*math.sin(math.pi*min(1,t*.9+.12)); V+=[c+s,c-s]
        mesho(V,[[2*k,2*k+1,2*k+3,2*k+2] for k in range(4)],mt('stem'))
        if i%3==0:
            for p in range(5): b=p/5*6.28; ball(mt('bloomr' if i%2 else 'bloomy'),lx*.8+math.cos(b)*.028,ly*.8+math.sin(b)*.028,.64+h*.95,.026,.026,.014,1)
def mailbox():
    m=mt('usps'); prof=[(-.25,.25),(-.25,.95)]+[(-.25*math.cos(a),.95+.27*math.sin(a)) for a in np.linspace(0,math.pi,14)][1:]+[(.25,.25)]; V=[(x,y,z) for y in(-.26,.26) for x,z in prof]; n=len(prof); o=mesho(V,[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[list(range(n)),list(range(n,2*n))[::-1]],m); q=o.modifiers.new('b','BEVEL'); q.width=.015; q.segments=2
    [soft(m,x,y,.12,.05,.05,.26,.012) for x in(-.2,.2) for y in(-.2,.2)]; soft(mt('iron'),0,-.27,1.02,.36,.03,.05,.01); text('MAIL',mt('white'),0,-.264,.72,.13,math.pi/2,0)
def out(n,ao=.5,k=1): export(n,[('',k)],ao=ao)
for n,f,k in(('cobra',cobra,.8),('signal',signal,.8),('signpost',signpost,1),('namepost',namepost,1),('hydrant',hydrant,.7),('planter2',planter,.8),('mailbox',mailbox,1)):
    reset(); MATS.clear(); f(); out(n,.6,k)
