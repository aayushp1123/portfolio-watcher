# Reading Terminal Market, Convention Center, market stalls, and street things that can be knocked over. usage: big.py [name…]
import os,json,sys; ARGS=sys.argv[1:]
import sys; sys.argv=['x','none']
src=open('litter.py').read(); exec(src[:src.index("F=dict(l_can")]); sys.argv=['x']+ARGS
C.update(tubered=('ff3b2a',.4,0),tubeblue=('3aa8ff',.4,0),tubegold=('ffb845',.4,0),tilew=('e9e6dc',.25,0),tileg=('2f6b57',.3,0),ice=('dfeaf0',.25,0),salmon=('e8764f',.45,0),silver=('a9b4ba',.25,.6),meat=('a32a26',.45,0),fat=('ead9c9',.5,0),crust=('b9742f',.8,0),crustd=('8a4d1f',.8,0),cream=('f3e7cf',.6,0),choc=('3a1d10',.5,0),appler=('b3201d',.3,0),orangef=('e8841a',.45,0),lemon=('ecc92e',.4,0),leafy=('3f7a2c',.7,0),leafl=('86b04a',.7,0),grape=('4b2549',.3,0),beige=('cbb893',.8,0),stoolr=('9c1f1a',.4,0),wmenu=('14181a',.6,0),conw=('e6e3da',.55,0),conor=('ef5a16',.5,0),refl=('f4f4ee',.25,0),dumpb=('2d5f94',.5,.3),contr=('b5392a',.5,.3),yellowm=('e5a51c',.4,.2),brkd=('7a3a2c',.9,0),blanket=('4a4d52',.98,0),glassw=('9fb8c4',.05,.2),steelw=('d8dbdc',.4,.6),fdc=('b3251d',.35,.3),awng=('23543f',.7,0))
def glow(k,s=3):
    m=mt(k); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*b.inputs['Base Color'].default_value[:3],1); b.inputs['Emission Strength'].default_value=s; return m
def heap(cols,x,y,z,sx,sy,r,n,sd,up=.35,sq=1): # a sloping bank of round things
    g=random.Random(sd)
    for i in range(n): a=ball(mt(cols[g.randrange(len(cols))]),x+g.uniform(-sx/2,sx/2),y+(q:=g.uniform(-sy/2,sy/2)),z+(q/sy+.5)*up+g.uniform(0,.03),r,r,r*sq,2)
def frame_(h=2.75,W_=5.4,D_=8.2): # posts and the header that carries the sign, on all four sides
    for sx in(-1,1):
        for sy in(-1,1): soft(mt('iron'),sx*W_/2,sy*D_/2,h/2,.09,.09,h,.012)
    for sx in(-1,1): soft(mt('timber'),sx*W_/2,0,h+.27,.10,D_+.1,.56,.02); soft(mt('chrome'),sx*(W_/2+.06),0,h-.02,.03,D_,.04,.006); tube(glow('tubered'),[(sx*(W_/2+.075),-D_/2+.12,h+.50),(sx*(W_/2+.075),D_/2-.12,h+.50)],.014,8)
    for sy in(-1,1): soft(mt('timber'),0,sy*D_/2,h+.27,W_+.1,.10,.56,.02)
    for sx in(-1,1):
        for i in range(4): y=-D_/2+1+i*2.05; cyl(mt('black'),sx*1.9,y,h+.05,.006,.5,6); lathe(mt('iron'),[(.02,.14),(.05,.12),(.17,0),(.16,.0)],sx*1.9,y,h-.42,1,18).rotation_euler=(math.pi/2,0,0); ball(lampmat(),sx*1.9,y,h-.42,.045,.045,.045,2)
def case(x,y,rz,L,fill): # refrigerated counter: tiled foot, curved glass, stocked shelf; front faces -Y before turning
    objs=set(bpy.data.objects); soft(mt('tilew'),0,0,.36,L,.86,.72,.015); soft(mt('iron'),0,.0,.05,L+.02,.80,.10,.01); soft(mt('chrome'),0,.0,.75,L,.88,.05,.01); soft(mt('chrome'),0,.28,1.24,L,.34,.04,.01)
    V=[];n=9
    for i in range(n+1): a=i/n*1.35; V+=[(s*L/2,-.42+.42*(1-math.cos(a)),.78+.44*math.sin(a)) for s in(-1,1)]
    mesho(V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(n)],mt('glassw')); [soft(mt('chrome'),s*L/2,.02,.99,.02,.80,.46,.008) for s in(-1,1)]; soft(glow('refl',1.5),0,.12,1.205,L-.1,.05,.02,.004); [soft(mt('tilew'),0,-.435,.15+i*.15,L,.008,.004,.001) for i in range(4)]
    fill(L); bpy.context.view_layer.update(); M=Matrix.Translation((x,y,0))@Matrix.Rotation(rz,4,'Z')
    for q in set(bpy.data.objects)-objs: q.matrix_world=M@q.matrix_world
def tags(L,n): [soft(mt('paperw'),-L/2+(i+.5)*L/n,-.30,.86,.10,.006,.065,.002) for i in range(n)]
def f_fish(L):
    soft(mt('ice'),0,-.02,.80,L-.08,.70,.06,.02); g=random.Random(3); heap(['ice'],0,-.02,.815,L-.15,.6,.03,90,2,.02)
    for i in range(int(L/.17)): x=-L/2+.16+i*.17; c=('silver','salmon','silver','pdark')[i%4]; b=ball(mt(c),x,-.02,.86,.055,.21,.03,3); ball(mt('silver'),x,.20,.86,.05,.05,.008,2)
    tags(L,int(L/.7))
def f_meat(L):
    g=random.Random(5)
    for r in range(3):
        for i in range(int(L/.20)): x=-L/2+.15+i*.2; y=-.24+r*.22; soft(mt('refl'),x,y,.79,.18,.20,.015,.004); b=ball(mt(('meat','salmon','fat')[(i//4+r)%3]),x,y,.82,.075,.085,.028,2); ball(mt('fat'),x+.05,y,.823,.022,.07,.022,2)
    tags(L,int(L/.7))
def f_bake(L):
    for r in range(3):
        for i in range(int(L/.15)):
            x=-L/2+.12+i*.15; y=-.24+r*.2; k=(i//5+r)%4
            if k==0: tube(mt('crust'),[(x+.05*math.cos(t),y+.05*math.sin(t)*1.1,.82) for t in np.linspace(0,6.28,16)],.022,8)
            elif k==1: soft(mt('cream'),x,y,.82,.10,.10,.06,.02,seg=2); ball(mt('appler'),x,y,.862,.013,.013,.013,2)
            elif k==2: tube(mt('crustd'),[(x+.045*math.sin(2*t),y+.055*math.sin(t),.81) for t in np.linspace(0,6.28,22)],.014,7)
            else: b=lathe(mt('choc'),[(.001,0),(.045,0),(.055,.045),(.03,.075),(.001,.085)],x,y,.785,1,14); b.rotation_euler=(math.pi/2,0,0)
    tags(L,int(L/.7))
def menu(x,y,z,ry,items,head): # chalkboard with prices, standing out from the wall
    objs=set(bpy.data.objects); soft(mt('timber'),0,.02,0,2.3,.05,1.0,.02); soft(mt('wmenu'),0,-.012,0,2.16,.02,.86,.004); text(head,mt('tubegold'),0,-.026,.28,.15,math.pi/2,0); [text(t,mt('refl'),-.52+(i%2)*1.04,-.026,.08-(i//2)*.17,.085,math.pi/2,0) for i,t in enumerate(items)]
    bpy.context.view_layer.update(); M=Matrix.Translation((x,y,z))@Matrix.Rotation(ry,4,'Z')
    for q in set(bpy.data.objects)-objs: q.matrix_world=M@q.matrix_world
def spine(): # working core with shelves, sink, scales and tills
    soft(mt('steelw'),0,0,.45,.9,6.2,.9,.015); soft(mt('chrome'),0,0,.92,1.0,6.3,.05,.01); soft(mt('steelw'),0,0,1.75,.06,6.2,1.6,.01)
    for s in(-1,1):
        for z in(1.35,1.75): soft(mt('timber'),s*.18,0,z,.30,6.0,.03,.006); [cyl(mt(('beige','appler','leafy','silver','lemon','refl')[(i*5+int(z*10))%6]),s*.18,-2.8+i*.2,z+.10,.055,.17,12) for i in range(29)]
        soft(mt('black'),s*.32,1.4,1.02,.22,.30,.16,.03); o=soft(mt('black'),s*.40,1.4,1.20,.03,.30,.22,.01); soft(glow('tubeblue',1),s*.418,1.4,1.20,.005,.26,.18,.002); soft(mt('chrome'),s*.30,-1.2,.99,.26,.30,.08,.02); lathe(mt('chrome'),[(.001,0),(.14,.0),(.15,.02),(.13,.01)],s*.30,-1.2,1.05,1,20).rotation_euler=(math.pi/2,0,0)
def around(fill,L=3.55): # cases on both long sides, a gap at the middle to walk in
    for sx in(-1,1):
        for sy in(-1,1): case(sx*2.15,sy*2.12,sx*math.pi/2,L,fill)
def boards(items,head):
    for s in(-1,1): [menu(s*.95,y,2.32,s*math.pi/2,items,head) for y in(-1.9,1.9)]
def rtm_fish(): frame_(); spine(); around(f_fish); boards(['Salmon 14','Flounder 12','Shrimp 13','Crab 9','Clams 8','Oysters 2'],'FRESH FISH')
def rtm_meat():
    frame_(); spine(); around(f_meat); boards(['Scrapple 5','Bacon 8','Chops 9','Sausage 7','Roast Pork 11','Turkey 6'],'BUTCHER')
    for s in(-1,1): tube(mt('chrome'),[(s*1.2,-3.6,2.5),(s*1.2,3.6,2.5)],.018,8); [(tube(mt('kraft'),[(s*1.2,-3.3+i*.42,2.5),(s*1.2,-3.3+i*.42,2.34)],.006,5),tube(mt('meat'),[(s*1.2,-3.3+i*.42,2.34),(s*1.2+.02,-3.3+i*.42,2.15),(s*1.2,-3.3+i*.42,1.93)],.035,10)) for i in range(16)]
def rtm_bake(): frame_(); spine(); around(f_bake); boards(['Donuts 2','Soft Pretzel 3','Cannoli 4','Sticky Bun 5','Pie Slice 6','Coffee 3'],'BAKED HERE')
def rtm_produce():
    frame_(); K=[(['appler'],.040),(['orangef'],.042),(['lemon'],.034),(['leafl'],.040),(['leafy','leafl'],.060),(['grape'],.022),(['appler','meat'],.036),(['beige','crust'],.040)]
    for s in(-1,1):
        for i in range(8):
            y=-3.4+i*.97
            for t in range(2): z=.55+t*.42; x=s*(2.25-t*.62); o=soft(mt('timber'),x,y,z,.62,.92,.05,.01); [soft(mt('timber'),x+a*.31,y,z+.08,.02,.92,.16,.005) for a in(-1,1)]; [soft(mt('timber'),x,y+a*.46,z+.08,.62,.02,.16,.005) for a in(-1,1)]; c,r=K[(i+t*3+(s>0)*2)%8]; heap(c,x,y,z+.07,.54,.82,r,46 if r>.03 else 90,i*7+t+s,.05,.95)
            soft(mt('black'),s*2.58,y,.72,.012,.30,.17,.004); text(('1.99','2.49','.99','3.50','1.25','4.00','2.00','1.50')[i],mt('refl'),s*2.59,y,.72,.10,math.pi/2,s*math.pi/2)
        soft(mt('iron'),s*1.95,0,.26,1.2,7.8,.52,.02)
    spine()
def rtm_grill(): # lunch counter with stools, flat-top, pie case
    frame_(); spine()
    for s in(-1,1):
        soft(mt('tileg'),s*2.0,0,.50,.50,7.4,1.0,.02); soft(mt('conw'),s*2.08,0,1.03,.72,7.6,.06,.025,seg=2); [soft(mt('tilew'),s*2.256,-3.5+i*.25,.5,.008,.235,.92,.002) for i in range(29)]
        for i in range(9):
            y=-3.4+i*.85; cyl(mt('chrome'),s*2.72,y,.02,.19,.04,20); cyl(mt('chrome'),s*2.72,y,.36,.035,.68,12); lathe(mt('stoolr'),[(.001,0),(.17,0),(.185,.02),(.18,.07),(.12,.09),(.001,.095)],s*2.72,y,.70,1,24).rotation_euler=(math.pi/2,0,0); ring(mt('chrome'),s*2.72,y,.715,.186,.012)
            if i%2: lathe(mt('refl'),[(.001,0),(.08,0),(.13,.02),(.125,.025),(.001,.012)],s*2.1,y,1.06,1,24).rotation_euler=(math.pi/2,0,0); soft(mt('crust'),s*2.1,y,1.11,.09,.17,.06,.028,seg=3); soft(mt('meat'),s*2.1,y,1.115,.094,.15,.02,.008)
            else: cyl(mt('appler'),s*1.98,y,1.14,.028,.15,10); cyl(mt('lemon'),s*1.98,y+.08,1.14,.028,.15,10); soft(mt('chrome'),s*1.98,y-.12,1.11,.08,.10,.10,.01)
        soft(mt('black'),s*.42,-2.3,.97,.55,1.3,.05,.01); heap(['meat','crustd'],s*.42,-2.3,1.0,.4,1.0,.028,60,4,.02,.6); soft(mt('chrome'),s*.05,-2.3,2.35,1.0,1.6,.5,.03)
    boards(['Roast Pork 11','Cheesesteak 12','Egg Scrapple 7','Pancakes 8','Snapper Soup 6','Black Coffee 2'],'LUNCH COUNTER')
def rtm_flower():
    frame_(); spine(); g=random.Random(8)
    for s in(-1,1):
        for i in range(16):
            x=s*(2.3 if i%2 else 1.75); y=-3.5+i*.47; z=.0 if i%2 else .34; 
            if z: soft(mt('timber'),x,y,z/2,.5,.46,z,.01)
            lathe(mt('silver'),[(.10,0),(.14,.32),(.15,.33),(.13,.31)],x,y,z,1,18).rotation_euler=(math.pi/2,0,0); c=('bloomr','bloomy','refl','tubered','grape','orangef')[(i*5+(s>0))%6]
            for k in range(15): a=g.random()*6.28; r=g.random()*.17; X,Y,Z=x+math.cos(a)*r,y+math.sin(a)*r,z+.52+g.random()*.18; tube(mt('stem'),[(x+math.cos(a)*r*.3,y+math.sin(a)*r*.3,z+.2),(X,Y,Z)],.004,4); ball(mt(c),X,Y,Z,.036,.036,.030,2)
    boards(['Roses 15','Tulips 10','Mums 8','Ferns 12','Honey 9','Candles 6'],'FLOWERS')
def rtm_sweet():
    frame_(); spine(); around(f_bake)
    for s in(-1,1): [(lathe(mt('glassw'),[(.10,0),(.12,.02),(.12,.20),(.08,.25),(.08,.27)],s*2.05,-3.6+i*.36,1.27,1,16).__setattr__('rotation_euler',(math.pi/2,0,0)),heap([('tubered','lemon','leafl','grape','orangef','choc')[i%6]],s*2.05,-3.6+i*.36,1.31,.14,.14,.022,26,i,.10)) for i in range(21) if abs(-3.6+i*.36)>.35]
    boards(['Fudge 6','Taffy 4','Bark 7','Gummies 3','Caramels 5','Ice Cream 5'],'SWEETS')
B_=json.load(open('../src/bigplaces.json')); OX,OZ=B_['origin']
def settle(objs): # bake finished pieces into one mesh per material so big buildings stay quick to work on
    bpy.context.view_layer.update(); by={}
    for o in objs:
        if o.type in('MESH','FONT','CURVE') and (o.data.materials): by.setdefault(o.data.materials[0].name,[]).append(o)
    for l in by.values():
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active=l[0]; bpy.ops.object.convert(target='MESH')
        if len(l)>1: bpy.ops.object.join()
BAY=11.5
def sb(m,x,y,z,sx,sy,sz,*a,**k): # crisp-edged piece; the rounding is kept for things you stand next to
    return box(m,x,y,z,sx,sy,sz)
def wall_run(a,b,z0,z1,style,seed=0): # one stretch of outside wall between two ground points (a to b runs with the outside on its right)
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
    if L<.6: return
    ang=math.atan2(dy,dx); objs=set(bpy.data.objects); n=max(1,round(L/(BAY if style=='up' else BAY*.8))); w=L/n; H=z1-z0
    sb(mt('brickt'),L/2,.35,z0+H/2,L,.5,H,.01)
    if style=='street': # brick piers, stone-silled tall windows, granite foot
        sb(mt('granited'),L/2,.03,z0+.32,L,.30,.64,.03)
        for i in range(n+1): sb(mt('brickt'),min(max(i*w,.45),L-.45),-.08,z0+H/2,.9,.42,H,.025); sb(mt('limest'),min(max(i*w,.45),L-.45),-.10,z0+H-.25,1.0,.48,.22,.02)
        if w>3:
            for i in range(n):
                x=(i+.5)*w; ww=w-2.5
                if (i*7+seed)%5==0: # service door and the red-and-brass fire connection
                    sb(mt('iron'),x-.6,.08,z0+1.1,1.9,.08,2.2,.02); [sb(mt('gsteel'),x-.6+s*.46,.03,z0+1.1,.88,.04,2.1,.015) for s in(-1,1)]; sb(mt('fdc'),x+1.1,.06,z0+1.15,.5,.05,.34,.02); [cyl(mt('brassd'),x+1.1+s*.12,-.02,z0+1.15,.055,.12,16,rx=math.pi/2) for s in(-1,1)]; [cyl(mt('fdc'),x+1.1+s*.12,-.09,z0+1.15,.06,.03,16,rx=math.pi/2) for s in(-1,1)]; sb(mt('refl'),x+1.1,.08,z0+1.9,.5,.015,.36,.004); [text(t,mt('fdc'),x+1.1,.070,z0+1.98-j*.09,.065,math.pi/2,0) for j,t in enumerate(('FIRE','DEPARTMENT','CONNECTION'))]; continue
                sb(mt('glass'),x,.12,z0+H*.55,ww,.04,H*.56,.01); sb(mt('limest'),x,-.0,z0+H*.26,ww+.4,.36,.18,.02); sb(mt('limest'),x,.03,z0+H*.85,ww+.4,.28,.26,.02); [sb(mt('iron'),x+k*ww/4,.07,z0+H*.55,.06,.09,H*.56,.01) for k in(-2,-1,0,1,2)]; [sb(mt('iron'),x,.07,z0+H*.55+k*H*.14,ww,.07,.05,.01) for k in(-1,0,1)]
    else: # upper storeys: balconies, square windows in pairs, stone bands, stepped cap
        for z,h in((z0+.35,.7),(z0+H*.47,.35),(z1-.45,.55)): sb(mt('limest'),L/2,-.02,z,L+.1,.34,h,.04)
        sb(mt('limest'),L/2,-.10,z1+.10,L+.3,.62,.30,.06)
        for i in range(n+1): sb(mt('brickt'),min(max(i*w,.55),L-.55),-.06,z0+H/2,1.1,.34,H-.5,.02)
        if w>3:
            for i in range(n):
                x=(i+.5)*w
                for r,zz in enumerate((z0+H*.27,z0+H*.72)):
                    hh=H*.26; [sb(mt('glass'),x+s*w*.17,.12,zz,w*.27,.04,hh,.01) for s in(-1,1)]; [sb(mt('conw'),x+s*w*.17+k*w*.135,.06,zz,.07,.10,hh,.012) for s in(-1,1) for k in(-1,0,1)]; [sb(mt('conw'),x+s*w*.17,.06,zz+k*hh/2,w*.27,.10,.08,.012) for s in(-1,1) for k in(-1,0,1)]
                    if r==0 and i%3==1: sb(mt('limest'),x,-.62,zz-hh/2-.12,w*.72,1.1,.18,.03); [sb(mt('iron'),x-w*.34+k*w*.68/16,-1.12,zz-hh/2+.45,.03,.03,.95,.006) for k in range(17)]; sb(mt('iron'),x,-1.12,zz-hh/2+.95,w*.70,.06,.05,.012)
    M=Matrix.Translation((a[0],a[1],0))@Matrix.Rotation(ang,4,'Z'); bpy.context.view_layer.update()
    for q in set(bpy.data.objects)-objs: q.matrix_world=M@q.matrix_world
    settle(set(bpy.data.objects)-objs)
def loop(poly,ox=OX,oz=OZ):
    P=[(x-ox,-(z-oz)) for x,z in poly]; A=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); return P if A>0 else P[::-1]
def slab(poly,z,m,up=True): n=len(poly); mesho([(x,y,z) for x,y in poly],[list(range(n)) if up else list(range(n))[::-1]],mt(m),False)
def convention():
    U=B_['hall_up']; Z0,Z1=6.3,24
    for k,p in enumerate(U):
        q=loop(p); [wall_run(q[i],q[(i+1)%len(q)],Z0,Z1,'up',i) for i in range(len(q))]; slab(q,Z0,'conw',False); slab(q,Z1,'roofc')
        xs=[a for a,b in q]; ys=[b for a,b in q]
    a=-.166; ux,uy=math.cos(a),math.sin(a)
    for k,p in enumerate(B_['hall_low']):
        q=loop(p); [wall_run(q[i],q[(i+1)%len(q)],0,Z0,'street',i+k) for i in range(len(q))]
    # rows of round lights and beams in the ceilings of the street tunnels
    for x0,z0,x1,z1 in((10338,20256,10306,20441),(10203,20236,10172,20409)):
        L=math.hypot(x1-x0,z1-z0); d=((x1-x0)/L,(z1-z0)/L)
        for i in range(int(L/5)):
            for o in(-6,6): x=x0+d[0]*(i*5+2)-d[1]*o-OX; y=-(z0+d[1]*(i*5+2)+d[0]*o-OZ); cyl(glow('lampw',4),x,y,Z0-.03,.17,.05,12)
            x=x0+d[0]*i*5-OX; y=-(z0+d[1]*i*5-OZ); soft(mt('conw'),x,y,Z0-.13,17.2,.4,.26,.02,rz=-.166)
    # five long barrel vaults over the halls, plant, and the glass front on Broad Street
    for j in range(5):
        cx,cy=(10120+j*66-OX),-(20318+j*10-OZ); V=[];n=14
        for i in range(n+1): t=i/n*math.pi; [V.append((cx+(-math.sin(a)*s*52)+ux*math.cos(t)*27,cy+math.cos(a)*s*52+uy*math.cos(t)*27,Z1+math.sin(t)*7)) for s in(-1,1)]
        mesho(V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(n)],mt('steelw')); [mesho([V[2*i+s] for i in range(n+1)],[list(range(n+1))[::1 if s else -1]],mt('limest'),False) for s in(0,1)]
    A,B=(10016-OX-.6,-(20338-OZ)),(10030-OX-.6,-(20257-OZ)); L=math.hypot(B[0]-A[0],B[1]-A[1]); r=math.atan2(B[1]-A[1],B[0]-A[0]); objs=set(bpy.data.objects); H=33
    soft(mt('cglass'),L/2,-.0+.6,H/2+1,L*.7,1.0,H-2,.02); n=18
    for i in range(n+1): soft(mt('steelw'),L*.15+L*.7*i/n,.02,H/2,.12,.45,H,.02)
    for k in range(9): soft(mt('steelw'),L/2,.05,2+k*3.8,L*.7,.25,.10,.02)
    soft(mt('steelw'),L/2,-1.2,H+.2,L*.76,6,.35,.05); soft(mt('steelw'),L/2,-1.9,4.6,L*.5,4.2,.25,.05); [cyl(mt('chrome'),L/2+s*L*.2,-3.4,2.3,.13,4.6,20) for s in(-1,-.33,.33,1)]; text('CONVENTION CENTER',mt('refl'),L/2,-4.06,4.62,.0 or .9,math.pi/2,0,.08)
    soft(mt('steelw'),L*.09,-.9,16,1.6,1.6,30,.05); [text(c,glow('tubered',2),L*.09,-1.73,28-i*2.1,1.7,math.pi/2,0,.08) for i,c in enumerate('PHILADELPHIA')]
    M=Matrix.Translation((A[0],A[1],0))@Matrix.Rotation(r,4,'Z'); bpy.context.view_layer.update()
    for q in set(bpy.data.objects)-objs: q.matrix_world=M@q.matrix_world
MK=B_['market']
def market(): # origin: north-west corner of the hall; x east along Arch, -y south along 12th
    W,D,H=MK['W'],MK['D'],MK['H']; dr=MK['doors']
    def side(a,b,name): # wall with open doorways
        L=math.hypot(b[0]-a[0],b[1]-a[1]); at=lambda t:(a[0]+(b[0]-a[0])*t/L,a[1]+(b[1]-a[1])*t/L); g=sorted(([L-d[1] if name in('w','n') else d[1] for d in dr if d[0]==name])); cur=0
        for c in g: wall_run(at(cur),at(c-1.9),0,H+1.1,'street',int(c)); cur=c+1.9
        wall_run(at(cur),b,0,H+1.1,'street',3); r=math.atan2(b[1]-a[1],b[0]-a[0])
        for c in g:
            objs=set(bpy.data.objects); [soft(mt('limest'),s*1.85,.2,1.75,.35,.8,3.5,.03) for s in(-1,1)]; soft(mt('limest'),0,.2,3.65,4.1,.85,.34,.04); soft(mt('brickt'),0,.35,(3.8+H+1.1)/2,3.8,.5,H+1.1-3.8,.01); soft(mt('awng'),0,-.9,3.5,4.4,1.8,.09,.03); soft(mt('iron'),0,-1.84,3.86,4.3,.10,.62,.02); text('READING TERMINAL MARKET',glow('tubered',4),0,-1.90,3.88,.24,math.pi/2,0,.02)
            for s in(-1,1): soft(mt('doorg'),s*1.62,1.0,1.55,.06,1.25,3.0,.02); soft(mt('glass'),s*1.62,1.0,1.75,.075,.95,2.1,.01); tube(mt('brassd'),[(s*1.56,.55,1.0),(s*1.53,.55,1.02),(s*1.53,.55,1.35),(s*1.56,.55,1.37)],.014,8)
            p=at(c); M=Matrix.Translation((p[0],p[1],0))@Matrix.Rotation(r,4,'Z'); bpy.context.view_layer.update()
            for q in set(bpy.data.objects)-objs: q.matrix_world=M@q.matrix_world
    side((0,0),(0,-D),'w'); side((0,-D),(W,-D),'s'); side((W,-D),(W,0),'e'); side((W,0),(0,0),'n')
    slab([(.3,-D+.3),(W-.3,-D+.3),(W-.3,-.3),(.3,-.3)],.055,'conw'); n=30 
    for i in range(1,27): soft(mt('granited'),i*3,-D/2,.056,.02,D-1,.004,.001)
    for i in range(1,30): soft(mt('granited'),W/2,-i*3,.056,W-1,.02,.004,.001)
    slab([(.3,-D+.3),(W-.3,-D+.3),(W-.3,-.3),(.3,-.3)],H,'cream',False)
    for i in range(9): x=4.0+i*8.95; [(cyl(mt('tileg'),x,-y,H/2,.17,H,18),lathe(mt('tileg'),[(.17,0),(.20,.1),(.36,.34),(.36,.42)],x,-y,H-.44,1,18).__setattr__('rotation_euler',(math.pi/2,0,0)),soft(mt('granited'),x,-y,.15,.5,.5,.3,.03)) for y in(3.6,25,47,69,87.2)]; soft(mt('iron'),x,-D/2,H-.16,.22,D-1,.32,.02)
    for i in range(9): y=5+i*10; [tube(mt(m),[(1,-y-o,H-z),(W-1,-y-o,H-z)],r_,10) for m,o,z,r_ in(('silver',0,.62,.26),('fdc',1,.45,.05),('gsteel',1.4,.45,.035),('gsteel',1.55,.45,.035))]
    for i in range(8):
        for j in range(15): x=8.5+i*8.95-4.45; soft(glow('lampw',2.2),x,-3-j*6.05,H-.55,.22,2.4,.07,.02); soft(mt('iron'),x,-3-j*6.05,H-.49,.30,2.5,.05,.01)
    for i,(t,x,y,r,c) in enumerate((('FARM EGGS',20,-24.5,0,'tubegold'),('SEAFOOD',56,-24.5,0,'tubeblue'),('BAKERY',20,-67.5,0,'tubered'),('PRODUCE',56,-67.5,0,'tubegold'),('MEATS',W-12,-45.7,math.pi/2,'tubered'),('CENTER COURT',W/2,-29,0,'tubegold'),('COFFEE',12,-45.7,math.pi/2,'tubeblue'))): # hanging tube-glass signs
        for q in(0,math.pi): text(t,glow(c,5),x+math.sin(r+q)*.06,y-math.cos(r+q)*.06,3.72,.52,math.pi/2,r+q,.02)
        soft(mt('black'),x,y,3.72,2.9 if len(t)<9 else 5.2,.07,.85,.04,rz=r); [tube(mt('iron'),[(x+s*math.cos(r),y+s*math.sin(r),4.1),(x+s*math.cos(r),y+s*math.sin(r),H)],.01,5) for s in(-1,1)]
    # centre court: tables, chairs, and Hamilton the bronze hog that collects coins
    g=random.Random(2)
    for i in range(5):
        for j in range(8):
            x=32.8+i*3.3; y=-(31.5+j*4.5)
            if i==2 and j in(3,4): continue
            cyl(mt('iron'),x,y,.09,.26,.06,20); cyl(mt('iron'),x,y,.42,.035,.66,10); lathe(mt('conw'),[(.001,0),(.40,0),(.42,.015),(.41,.035),(.001,.036)],x,y,.75,1,28).rotation_euler=(math.pi/2,0,0)
            for k in range(3): a=k*2.09+g.random(); X,Y=x+math.cos(a)*.72,y+math.sin(a)*.72; soft(mt('timber'),X,Y,.47,.38,.38,.035,.015,rz=a); [tube(mt('iron'),[(X+.16*sx*math.cos(a)-.16*sy*math.sin(a),Y+.16*sx*math.sin(a)+.16*sy*math.cos(a),.055),(X+.15*sx*math.cos(a)-.15*sy*math.sin(a),Y+.15*sx*math.sin(a)+.15*sy*math.cos(a),.46 if sx<0 else .92)],.012,6) for sx in(-1,1) for sy in(-1,1)]; soft(mt('timber'),X+.17*math.cos(a),Y+.17*math.sin(a),.82,.03,.36,.16,.01,rz=a)
            if (i+j)%2: soft(mt('refl'),x+.1,y,.79,.24,.18,.012,.003); soft(mt('crust'),x+.1,y,.82,.18,.07,.05,.022); cyl(mt('paperw'),x-.16,y+.1,.85,.035,.12,14)
    hx,hy=39.4,-47.2; soft(mt('granited'),hx,hy,.32,2.1,1.1,.55,.04); z=.6; b=ball(mt('bronze2'),hx,hy,z+.62,.72,.36,.37,4); ball(mt('bronze2'),hx+.62,hy,z+.70,.30,.25,.26,4); cyl(mt('bronze2'),hx+.92,hy,z+.64,.12,.16,20,ry=math.pi/2); [ball(mt('iron'),hx+1.0,hy+s*.045,z+.65,.012,.02,.026,2) for s in(-1,1)]; [setattr(ball(mt('bronze2'),hx+.60,hy+s*.18,z+.93,.03,.11,.13,3),'rotation_euler',(s*.6,.5,0)) for s in(-1,1)]; [tube(mt('bronze2'),[(hx+x,hy+s*.18,z+.45),(hx+x+.02,hy+s*.19,z+.2),(hx+x,hy+s*.19,z)],.085,10) for x in(-.42,.42) for s in(-1,1)]; tube(mt('bronze2'),[(hx-.70+.03*math.cos(t*2),hy+.05*math.sin(t*2),z+.75+t*.02) for t in np.linspace(0,5,24)],.018,6); text('HAMILTON THE HOG',mt('brassd'),hx,hy-.562,.32,.13,math.pi/2,0)
def shed(): # great arched train roof over the market, with the street bridge below it
    P=B_['shed_up'][0]; O=MK['O']; u=MK['u']; v=MK['v']; L=lambda p:((p[0]-O[0])*u[0]+(p[1]-O[1])*u[1],-((p[0]-O[0])*v[0]+(p[1]-O[1])*v[1])); q=[L(p) for p in P]; A=sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q))); q=q if A>0 else q[::-1]; Z0,Z1=6.3,13.5
    [wall_run(q[i],q[(i+1)%len(q)],Z0,Z1,'up',i) for i in range(len(q))]; slab(q,Z0,'conw',False); y1,y0=-1,-112; W=81; n=26
    for m,rr,s in(('steelw',1,0),):
        V=[]
        for i in range(n+1): t=i/n*math.pi; [V.append((W/2+math.cos(t)*W/2,y,Z1+math.sin(t)*19)) for y in(y0,y1)]
        mesho(V,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(n)],mt('steelw'))
    for k in range(13): y=y0+(y1-y0)*k/12; tube(mt('iron'),[(W/2+math.cos(t)*(W/2+.1),y,Z1+math.sin(t)*19.15) for t in np.linspace(0,math.pi,30)],.16,6)
    soft(mt('cglass'),W/2,(y0+y1)/2,Z1+19.5,9,105,1.4,.1)
    for y,s in((y1,1),(y0,-1)): mesho([(W/2+math.cos(t)*W/2,y,Z1+math.sin(t)*19) for t in np.linspace(0,math.pi,n+1)],[list(range(n+1))[::s]],mt('cglass'),False); [soft(mt('conw'),x,y+s*.1,Z1+9.4*math.sin(math.acos(max(-1,min(1,(x-W/2)/(W/2))))),.18,.25,18.8*math.sin(math.acos(max(-1,min(1,(x-W/2)/(W/2))))),.02) for x in np.linspace(4,W-4,20)]; [soft(mt('conw'),W/2,y+s*.1,Z1+z,W*math.cos(math.asin(z/19)),.25,.18,.02) for z in(4,8,12,16)]
    # headhouse toward Market Street
    F=[p for p in B_['shed_low']]; F=max(F,key=lambda p:sum(z for x,z in p)/len(p)); h=[L(p) for p in F]; A=sum(h[i][0]*h[(i+1)%len(h)][1]-h[(i+1)%len(h)][0]*h[i][1] for i in range(len(h))); h=h if A>0 else h[::-1]; [wall_run(h[i],h[(i+1)%len(h)],0,6.3,'street',i) for i in range(len(h))]; [wall_run(h[i],h[(i+1)%len(h)],z,z+9,'up',i) for z in(13.5,22.5,31.5) for i in range(len(h))]; slab(h,40.5,'roofc')
# --- things that can be knocked over ---
def L_(m,p,x=0,y=0,z=0,n=28): o=lathe(mt(m),p,x,y,z,1,n); o.rotation_euler=(math.pi/2,0,0); return o
def b_cone(): soft(mt('iron'),0,0,.02,.36,.36,.04,.012); L_('conor',[(.13,.04),(.12,.06),(.035,.70),(.022,.70),(.02,.68)]); L_('refl',[(.0905,.24),(.0745,.36)]); L_('refl',[(.0665,.42),(.0535,.52)])
def b_barrel(): L_('conor',[(.001,0),(.29,0),(.30,.03),(.285,.05),(.27,.30),(.255,.31),(.25,.60),(.235,.61),(.225,.94),(.20,.98),(.001,.99)],n=36); [L_('refl',[(a,z),(b,z+.13)]) for a,b,z in((.279,.272,.10),(.2565,.253,.38),(.239,.233,.68))]; tube(mt('iron'),[(-.09,0,.98),(-.08,0,1.05),(.08,0,1.05),(.09,0,.98)],.014,8)
def b_saw(): # striped barricade on A-legs
    [soft(mt('refl'),0,-.03,z,1.8,.035,.22,.008) for z in(.88,.52)]
    for z in(.88,.52):
        for i in range(6): x=-.78+i*.30; mesho([(x-.05,-.0495,z-.105),(x+.08,-.0495,z-.105),(x+.17,-.0495,z+.105),(x+.04,-.0495,z+.105)],[[0,1,2,3]],mt('conor'),False)
    [tube(mt('gsteel'),[(s*.78,t*.30,0),(s*.78,t*.02,1.05)],.02,8) for s in(-1,1) for t in(-1,1)]; [(cyl(mt('iron'),s*.78,0,1.08,.05,.06,14),ball(mt('conor'),s*.78,0,1.17,.075,.04,.075,3)) for s in(-1,1)]
def b_can(): # ribbed steel rubbish can and its lid
    L_('silver',[(.001,.02),(.23,.02),(.235,.0),(.24,.03),(.262,.66),(.272,.67),(.268,.685),(.25,.67),(.222,.04),(.001,.04)],n=40)
    for i in range(20): a=i/20*6.283; tube(mt('silver'),[(math.cos(a)*(.238+z*.034),math.sin(a)*(.238+z*.034),z) for z in(.08,.6)],.008,5)
    [tube(mt('gsteel'),[(s*.262,-.07,.50),(s*.31,-.06,.47),(s*.31,.06,.47),(s*.262,.07,.50)],.009,6) for s in(-1,1)]; crumple(mt('blackbag'),.23,(1,1,.6),7,.3,2.4,4).location=(0,0,.48)
def b_lid(): L_('silver',[(.285,0),(.287,.03),(.27,.04),(.20,.075),(.06,.10),(.001,.10)],n=40); tube(mt('gsteel'),[(-.06,0,.10),(-.05,0,.145),(.05,0,.145),(.06,0,.10)],.009,6)
def b_chair(): # folding steel chair
    [tube(mt('gsteel'),[(s*.21,-.22,.0),(s*.21,.16,.55),(s*.20,.22,.86),(s*.12,.23,.90),(0,.235,.905)],.011,7) for s in(-1,1)]; [tube(mt('gsteel'),[(s*.19,.24,0),(s*.19,-.16,.44)],.011,7) for s in(-1,1)]; soft(mt('silver'),0,-.0,.45,.39,.39,.025,.02,seg=3); soft(mt('silver'),0,.215,.76,.39,.02,.19,.012,seg=2); [tube(mt('gsteel'),[(-.2,y,z),(.2,y,z)],.009,6) for y,z in((-.13,.13),(.18,.08))]
def b_news(): # newspaper box
    soft(mt('dumpb'),0,0,.72,.48,.42,.72,.025,seg=2); soft(mt('iron'),0,0,.05,.42,.36,.04,.01); [soft(mt('iron'),s*.17,t*.14,.21,.04,.04,.34,.008) for s in(-1,1) for t in(-1,1)]; soft(mt('iron'),0,-.215,.79,.40,.02,.40,.01); soft(mt('paperw'),0,-.223,.79,.33,.006,.32,.003); text('THE BROAD',mt('black'),0,-.228,.90,.055,math.pi/2,0); [soft(mt('black'),0,-.2275,.85-i*.024,.28,.002,.008,.0005) for i in range(9)]; tube(mt('chrome'),[(-.09,-.22,.56),(-.09,-.255,.56),(.09,-.255,.56),(.09,-.22,.56)],.010,7); soft(mt('gsteel'),.12,-.10,1.12,.16,.16,.12,.015)
def b_crate():
    for z in(.05,.15,.25): [soft(mt('timber'),0,s*.19,z,.50,.012,.07,.003) for s in(-1,1)]; [soft(mt('timber'),s*.245,0,z,.012,.38,.07,.003) for s in(-1,1)]
    [soft(mt('timber'),0,-.14+i*.095,.012,.49,.075,.012,.002) for i in range(4)]; [soft(mt('timber'),a*.23,b*.17,.15,.025,.025,.29,.003) for a in(-1,1) for b in(-1,1)]; heap(['appler','orangef'],0,0,.20,.42,.30,.036,34,3,.02)
def b_sign(): # sandwich board
    for s in(-1,1): o=soft(mt('timber'),0,s*.17,.48,.60,.03,.98,.01); o.rotation_euler=(s*.18,0,0); q=soft(mt('wmenu'),0,s*.188,.50,.50,.012,.80,.004); q.rotation_euler=(s*.18,0,0)
    for i,t in enumerate(('HOAGIES','HOT COFFEE','OPEN')): o=text(t,mt('refl'),0,-.255+i*.032+.045,.72-i*.18,.10,math.pi/2-.18,0)
def b_bumper(): soft(mt('trim'),0,0,.12,.22,1.72,.20,.05,seg=3); soft(mt('iron'),.10,0,.08,.03,1.1,.07,.01); [soft(mt('refl'),.10,s*.66,.14,.02,.22,.06,.01) for s in(-1,1)]
def b_hubcap(): o=L_('chrome',[(.001,.035),(.05,.035),(.06,.02),(.17,.028),(.19,.01),(.185,0)],n=36); [soft(mt('gsteel'),math.cos(a)*.11,math.sin(a)*.11,.027,.09,.022,.012,.004,rz=a) for a in np.arange(0,6.28,.628)]
def b_mirror(): soft(mt('trim'),0,0,.07,.12,.22,.14,.04,seg=3); soft(mt('chrome'),-.058,0,.07,.006,.18,.10,.01)
def b_grate(): # sidewalk steam grate in its steel frame
    [soft(mt('iron'),0,s*.60,.012,2.0,.05,.03,.005) for s in(-1,1)]; [soft(mt('iron'),s*.99,0,.012,.05,1.22,.03,.005) for s in(-1,1)]; [soft(mt('grate'),-.95+i*.0475,0,.008,.012,1.18,.022,.002) for i in range(41)]; [soft(mt('grate'),0,-.4+i*.2,.004,1.95,.012,.014,.002) for i in range(5)]; soft(mt('black'),0,0,-.004,1.98,1.2,.002,.0005)
def b_blanket(): # heavy grey blanket over someone lying on their side
    from mathutils import noise as N; V=[];nx,ny=64,34
    for i in range(nx+1):
        for j in range(ny+1):
            x=-1+2*i/nx; y=-.62+1.24*j/ny; b=max(0,1-(y/.42)**2)**.5; t=(x+1)/2; body=(.30*math.exp(-((t-.72)/.16)**2)+.27*math.exp(-((t-.45)/.15)**2)+.18*math.exp(-((t-.2)/.18)**2)); f=.05*N.noise(Vector((x*3,y*5,1)))+.022*math.sin(x*11+y*17+3*N.noise(Vector((x*2,y*2,4)))); e=min(1,min(t,1-t)*9,(.62-abs(y))*7); V.append((x*(1+.04*N.noise(Vector((y*4,0,2)))),y*(1+.10*N.noise(Vector((x*4,3,0)))),max(.012,.012+(b*body+f*(.35+b))*max(0,e))))
    mesho(V,[[i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1] for i in range(nx) for j in range(ny)],mt('blanket')); soft(mt('kraft'),0,0,.006,2.3,1.15,.010,.003)
    ball(mt('refl'),1.02,.02,.07,.17,.24,.075,4); [soft(mt('refl'),-.98,y,.05,.27,.10,.09,.035,seg=3) for y in(-.12,.10)]
def b_dumpster(): # long open skip full of rubble
    n=26; [mesho(sum([[(-2.6+5.2*i/n,s*(1.05+(.05 if (i//2)%2 else 0)),z) for z in(.12,1.35)] for i in range(n+1)],[]),[[2*i,2*i+2,2*i+3,2*i+1] for i in range(n)],mt('dumpb'),False) for s in(-1,1)]; [soft(mt('dumpb'),s*2.62,0,.72,.08,2.1,1.25,.015) for s in(-1,1)]; soft(mt('iron'),0,0,.12,5.2,2.05,.10,.01); [soft(mt('dumpb'),0,s*1.10,1.37,5.35,.12,.10,.02) for s in(-1,1)]; g=random.Random(3)
    for i in range(70): soft(mt(('concrete','brkd','timber','granited')[g.randrange(4)]),g.uniform(-2.4,2.4),g.uniform(-.85,.85),g.uniform(.75,1.35),g.uniform(.15,.9),g.uniform(.1,.3),g.uniform(.06,.22),.012,rx=g.uniform(-.5,.5),ry=g.uniform(-.5,.5),rz=g.uniform(0,3))
def b_container():
    n=44; c=mt('contr'); L,W_,H=6.06,2.44,2.59
    [mesho(sum([[(-L/2+L*i/n,s*(W_/2-(.035 if (i//2)%2 else 0)),z) for z in(.14,H-.1)] for i in range(n+1)],[]),[[2*i,2*i+2,2*i+3,2*i+1] for i in range(n)],c,False) for s in(-1,1)]; [soft(c,sx*(L/2-.07),sy*(W_/2-.06),H/2,.15,.14,H,.02) for sx in(-1,1) for sy in(-1,1)]; [soft(c,0,sy*(W_/2-.05),z,L,.12,.14,.02) for sy in(-1,1) for z in(.07,H-.07)]; soft(c,0,0,H-.05,L-.1,W_-.1,.06,.02); soft(c,-L/2+.05,0,H/2,.05,W_-.2,H-.2,.01)
    [soft(c,L/2-.03,s*.58,H/2,.05,1.10,H-.26,.012) for s in(-1,1)]; [tube(mt('silver'),[(L/2+.03,y,.18),(L/2+.03,y,H-.18)],.018,8) for y in(-.85,-.32,.32,.85)]; [soft(mt('silver'),L/2+.05,y,1.1,.02,.30,.03,.005) for y in(-.7,.45)]
def b_digger(): # tracked excavator, bucket on the ground
    y_=mt('yellowm'); k=mt('iron')
    for s in(-1,1):
        P=[(-1.75,.42),(-1.55,.12),(-1.2,.02),(1.2,.02),(1.55,.12),(1.75,.42),(1.55,.76),(1.2,.86),(-1.2,.86),(-1.55,.76)]; prism(k,P,.50,.03,s*1.05); [cyl(mt('gsteel'),x,s*1.31,.44 if abs(x)>1 else .22,.30 if abs(x)>1 else .14,.06,20,rx=math.pi/2) for x in(-1.35,-.7,0,.7,1.35)]
        for i in range(24): x=-1.2+i*.1043; [soft(k,x,s*1.05,z,.05,.54,.05,.008) for z in(0.012,.875)]
    cyl(k,0,0,.98,.6,.24,28); soft(y_,-.55,0,1.45,2.6,2.3,.72,.08,seg=3); soft(y_,-1.35,0,1.98,1.1,2.25,.55,.10,seg=3); soft(k,-1.95,0,1.55,.25,2.3,.8,.12,seg=3); [soft(k,-1.35,1.13,1.8+i*.08,.8,.012,.03,.004) for i in range(6)]
    soft(k,.35,.68,1.92,1.25,.95,.10,.02); soft(mt('glass'),.35,.68,2.42,1.2,.90,1.0,.04); soft(y_,.35,.68,2.97,1.35,1.02,.10,.04); [soft(y_,.35+a*.62,.68+b*.46,2.42,.07,.07,1.05,.015) for a in(-1,1) for b in(-1,1)]; soft(k,.2,.68,2.15,.45,.45,.5,.06)
    prism(y_,[(.55,1.75),(.95,1.65),(2.55,3.75),(4.35,4.35),(4.40,4.65),(4.15,4.70),(2.25,4.10)],.38,.03,-.35); prism(y_,[(4.0,4.85),(4.35,4.95),(4.75,4.3),(5.25,1.75),(5.02,1.65),(4.35,3.9)],.30,.03,-.35); [cyl(k,x,-.35,z,.10,.50,16,rx=math.pi/2) for x,z in((.75,1.75),(4.28,4.5),(5.12,1.75))]
    [tube(mt(m),[a,b],r,10) for m,a,b,r in(('iron',(1.0,-.62,1.7),(1.7,-.62,2.55),.075),('chrome',(1.7,-.62,2.55),(2.35,-.62,3.6),.045),('iron',(2.6,-.35,4.25),(3.4,-.35,4.72),.075),('chrome',(3.4,-.35,4.72),(4.1,-.35,4.88),.045),('chrome',(4.55,-.35,3.9),(5.0,-.35,2.3),.04))]
    for s in(-1,1): prism(mt('gsteel'),[(5.12,1.80),(5.45,1.55),(5.35,.85),(4.95,.45),(4.45,.42),(4.30,.62),(4.75,.95),(4.95,1.4)],.03,.006,-.35+s*.52)
    q=[(5.35,1.6),(5.42,1.2),(5.30,.80),(4.95,.45),(4.42,.40)]; mesho([(x,-.35+s*.52,z) for x,z in q for s in(-1,1)],[[2*i,2*i+1,2*i+3,2*i+2] for i in range(4)],mt('gsteel')); [soft(mt('silver'),4.30,-.35+i*.23-.46,.38,.26,.08,.05,.012) for i in range(5)]; text('BROAD ST SITE',k,-.9,-1.16,1.45,.24,math.pi/2,0)
KEEP={'convention':1.2,'market':.6,'shed':1.5}
if 'bronze2' not in C: C['bronze2']=('5a4326',.4,.8)
C.setdefault('roofc',('77756e',.9,0)); C.setdefault('brickt',('8a4a38',.9,0)); C.setdefault('doorg',('1f3f33',.45,0)); C.setdefault('limest',('cfc5ae',.85,0)); C.setdefault('timber',('8a6238',.7,0))
ALL=[n for n in globals() if n.startswith(('rtm_','b_'))]+list(KEEP)
for n in ARGS or ALL: reset(); MATS.clear(); globals()[n](); export(n,[('',.5),('_lo',.07)] if n[:4]=='rtm_' else [('',1)],ao=KEEP.get(n,.6))
