import sys
src=open('kit7.py').read(); exec(src[:src.index("P=[f for n,f in list(globals().items())")].replace("exec(src.split(\"def champion():\")[0])","exec(src.split(\"def champion():\")[0])"))
lab=lambda:mat('labels','ffffff',.5); cream=lambda:mat('white','e8e4da',.4)
def pack_box(x,y,z,w,d,h,cell):   # a carton whose four sides show one product from the label sheet
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts); L=bm.loops.layers.uv.new('UVMap'); cx,cy=cell%8,cell//8
    for f in bm.faces:
        n=f.normal
        for l in f.loops:
            p=l.vert.co; u=(p.x/w+.5) if abs(n.y)>.5 else (p.y/d+.5); v=p.z/h+.5
            if n.y>.5 or n.x<-.5: u=1-u
            if abs(n.z)>.5: u,v=.03,.03
            l[L].uv=((cx+.02+.96*u)/8,1-(cy+1-.02-.96*v)/8)
    o=obj(bm,lab()); o.location=(x,y,z+h/2); return o
def tin(x,y,z,r,h,cell):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=10,radius1=r,radius2=r,depth=h); L=bm.loops.layers.uv.new('UVMap'); cx,cy=cell%8,cell//8
    for f in bm.faces:
        for l in f.loops:
            a=(math.atan2(l.vert.co.y,l.vert.co.x)+math.pi/2)/math.tau*2; u=abs((a+.5)%2-1) if abs(f.normal.z)<.5 else .03; v=l.vert.co.z/h+.5 if abs(f.normal.z)<.5 else .03; l[L].uv=((cx+.02+.96*u)/8,1-(cy+1-.02-.96*v)/8)
    o=obj(bm,lab()); o.location=(x,y,z+h/2); return o
def stocked(w,rows,h,d,side,base=0):
    z0=.14
    for r in range(rows):
        z=z0+r*(h-.12)/rows; gap=(h-.12)/rows-.05; x=-w/2+.05
        while x<w/2-.12:
            c=G.randrange(base,base+32); n=G.randint(2,4); k=G.random()
            if k<.38: rr=G.uniform(.034,.045); hh=min(gap,G.uniform(.1,.15)); [tin(x+rr+i*rr*2.05,side*(d*.5-.06),z,rr,hh,32+c%16) for i in range(n) if x+rr*2.05*(i+1)<w/2-.03]; x+=rr*2.05*n+.02
            else: ww=G.uniform(.09,.17); hh=min(gap,G.uniform(.2,.31)); n=min(n,3); [pack_box(x+ww/2+i*(ww+.006),side*(d*.5-.07),z,ww,.12,hh,c%32) for i in range(n) if x+ww*(i+1)<w/2-.03]; x+=(ww+.006)*n+.02
def i_aisle():
    f=mat('fin','e9eae6',.5); box(f,0,0,.06,2.4,.86,.12); box(f,0,0,.9,2.4,.03,1.72)
    for s in(-1,1):
        for r in range(5): box(f,0,s*.24,.13+r*.33,2.4,.4,.025); box(em('tag'+str(r%2),('fff3b0','ffffff')[r%2],.25),0,s*.445,.115+r*.33,2.36,.006,.03)
        stocked(2.36,5,1.75,.86,s)
    [box(f,x,0,.88,.03,.86,1.76) for x in(-1.2,1.2)]
def i_foodwall():
    f=mat('fin','e9eae6',.5); box(f,0,.02,1.05,2.4,.03,2.1); [box(f,0,-.2,.13+r*.33,2.4,.42,.025) for r in range(6)]; stocked(2.36,6,2.1,.86,-1,16); [box(f,x,-.2,1.05,.03,.44,2.1) for x in(-1.2,1.2)]
def i_produce():
    box(wd('7a5534','wood5'),0,0,.36,2.2,1.1,.72); G.seed(5)
    for r in range(2):
        for k in range(4):
            x=-.82+k*.55; y=-.27+r*.54; z=.76+r*.1; box(wd('9a7448','wood2'),x,y,z,.52,.5,.06,rx=.22); c=(('c4342c','6fa33a','e8a02c','7a3a86'),('e2c23a','d9682c','4f8a3c','b8433a'))[r][k]; m=mat('fruit'+c,c,.4)
            [ball(m,x-.19+.095*(q%5),y-.16+.11*(q//5),z+.08+.022*(q//5)+(.05 if q>14 else 0),.05,.05,.048,1) for q in range(20)]
        
    box(em('sgn','8fd17a',.5),0,.62,1.5,1.6,.04,.34); [bar(stl(),(x,.62,.7),(x,.62,1.36),.02) for x in(-.7,.7)]
def i_selfcheck():
    box(cream(),0,0,.45,.75,.6,.9,bev=.02); box(stl(),0,-.05,.92,.66,.5,.04); box(blk(),0,.02,.945,.3,.26,.01); box(blk(),0,.24,1.35,.42,.09,.5,bev=.02); box(em('scr','8fd8ff',1.4),0,.19,1.42,.36,.01,.27); box(blk(),0,.19,1.17,.22,.03,.05); box(cream(),.62,0,.4,.48,.6,.8,bev=.02); box(stl(),.62,0,.82,.46,.56,.04); [box(mat('bagp','c9a06a',.9),.62,.02,.98,.26,.18,.3)]; bar(stl(),(-.3,.26,.9),(-.3,.26,2.2),.018); cyl(em('go','4be07a',2),-.3,.26,2.25,.06,.12,12); box(blk(),.22,-.1,1.0,.09,.16,.07,rx=-.4)
def i_checkout():
    box(cream(),0,0,.42,2.6,.8,.84,bev=.02); box(blk(),-.45,0,.86,1.5,.5,.03); box(stl(),.75,0,.87,.9,.62,.04); box(blk(),.35,.05,.9,.28,.26,.02); box(blk(),.6,.3,1.2,.36,.06,.28); box(em('scr','8fd8ff'),.6,.265,1.2,.32,.01,.24); [pack_box(-1.0+i*.2,-.05+.08*(i%2),.875,.12,.09,.2,i*5%32) for i in range(5)]; bar(stl(),(1.1,.35,.8),(1.1,.35,2.4),.02); cyl(em('go2','ffd24a',2),1.1,.35,2.45,.09,.2,14)
def i_aislesign(): box(mat('signg','1d6a4a',.5),0,0,0,1.7,.04,.42); box(em('sgw','ffffff',.7),-.62,-.024,0,.34,.01,.34); [box(em('sgw','ffffff',.7),.22,-.024,.11-k*.11,.95-.18*k,.01,.05) for k in range(3)]; [bar(stl(),(x,0,.2),(x,0,.62),.006) for x in(-.7,.7)]
def i_cart(): s=stl(); [bar(s,(x,y,.42),(x*1.08,y*1.1,.95),.01) for x in(-.26,-.09,.09,.26) for y in(-.4,.4)]; [bar(s,(e*.27,-.42+k*.14,.45),(e*.29,-.44+k*.148,.95),.006,4) for e in(-1,1) for k in range(7)]; [bar(s,(-.27,-.42+k*.14,.44),(.27,-.42+k*.14,.44),.006,4) for k in range(7)]; [bar(s,(-.28,y,z),(.28,y,z),.011) for y,z in((-.42,.44),(.42,.44),(-.45,.95),(.45,.95))]; bar(mat('red2','a8201c',.35,.3),(-.28,.5,1.02),(.28,.5,1.02),.02); [cyl(blk(),x,y,.07,.06,.04,12,ry=math.pi/2) for x in(-.22,.22) for y in(-.36,.36)]; [bar(s,(x,-.36,.12),(x,.4,.44),.012) for x in(-.22,.22)]
def i_freezer(): box(cream(),0,0,.42,2.2,.85,.84,bev=.03); box(blk(),0,0,.85,2.12,.77,.03); [pack_box(-.95+(i%8)*.25,-.22+.22*(i//8),.7,.2,.16,.1,(i*7)%32) for i in range(24)]; box(mat('refr','e4f1f4',.03),0,0,.9,2.1,.76,.015); box(em('ledc','dff1ff'),0,.4,.8,2.0,.02,.03)
def i_washer():
    for k in(-1,0,1):
        x=k*.72; box(cream(),x,0,.52,.68,.7,1.04,bev=.02); cyl(stl(),x,-.36,.5,.235,.05,28,rx=math.pi/2); cyl(blk(),x,-.375,.5,.185,.04,28,rx=math.pi/2); [box(goods(),x+.07*math.cos(q*1.3+k),-.36,.44+.06*math.sin(q*2.1),.09,.02,.07,ry=q) for q in range(4)]; cyl(mat('refr','e4f1f4',.03),x,-.398,.5,.18,.012,28,rx=math.pi/2); box(blk(),x,-.352,.93,.6,.01,.13); box(em('scr'+str(k+1),('7be0a0','ffb45e','8fd8ff')[k+1],1.4),x+.14,-.359,.93,.14,.006,.06); cyl(stl(),x-.18,-.365,.93,.035,.03,14,rx=math.pi/2)
def i_dryer():
    for k in(-1,0,1):
        x=k*.8; box(stl(),x,0,1.0,.78,.8,2.0,bev=.015)
        for z in(.52,1.45): cyl(blk(),x,-.405,z,.3,.04,30,rx=math.pi/2); cyl(em('warm','ffcf8a',.35),x,-.412,z,.25,.035,30,rx=math.pi/2); [box(goods(),x+.1*math.cos(q*1.7),-.42,z-.08+.08*math.sin(q*2.3),.13,.02,.1,ry=q*.8) for q in range(4)]; cyl(mat('refr','e4f1f4',.03),x,-.436,z,.25,.012,30,rx=math.pi/2); box(blk(),x+.2,-.402,z+.37,.26,.01,.1); box(em('scrr','ff6a4a',1.3),x+.2,-.408,z+.37,.12,.006,.05)
def i_foldtable(): box(cream(),0,0,.86,2.2,.85,.05,bev=.01); [box(stl(),x,0,.42,.05,.7,.84) for x in(-.95,.95)]; [box(goods(),-.7+(k%4)*.42,.05,.9+.05*(k//4),.32,.28,.05,bev=.015) for k in range(10)]; box(mat('basket','4f7fa0',.6),.85,-.02,1.0,.46,.36,.24,bev=.03)
def i_soap(): box(mat('blue2','1f4f86',.4),0,0,.9,.8,.5,1.8,bev=.02); box(mat('refr','e4f1f4',.03),0,-.256,1.15,.6,.01,.9); [pack_box(-.2+(k%3)*.2,-.17,.76+(k//3)*.28,.14,.1,.2,(k*3+1)%32) for k in range(9)]; box(stl(),0,-.26,.45,.5,.02,.16); box(em('scr','8fd8ff'),.28,-.26,.62,.1,.01,.12)
def i_lcart(): s=stl(); [bar(s,(x,y,.12),(x,y,.8),.014) for x in(-.35,.35) for y in(-.25,.25)]; box(mat('basket','b8bcc0',.6),0,0,.55,.72,.52,.42,bev=.03); [box(goods(),-.15+k*.14,.04*(-1)**k,.78,.24,.26,.08,rx=.2*k,bev=.03) for k in range(4)]; bar(s,(-.35,0,.8),(-.35,0,1.75),.014); bar(s,(.35,0,.8),(.35,0,1.75),.014); bar(s,(-.35,0,1.75),(.35,0,1.75),.014); [cyl(blk(),x,y,.06,.05,.03,10,ry=math.pi/2) for x in(-.35,.35) for y in(-.25,.25)]
def i_seats(): [box(mat('plastic','c9722f',.5),-.75+k*.5,0,.44,.44,.42,.05,bev=.02) for k in range(4)]; [box(mat('plastic','c9722f',.5),-.75+k*.5,.22,.7,.44,.05,.42,rx=-.15,bev=.02) for k in range(4)]; bar(stl(),(-1,0,.36),(1,0,.36),.025); [bar(stl(),(x,-.15,0),(x,.1,.36),.02) for x in(-.7,.7)]
# ---- homes ----
def i_bed2(): w=wd('5a3d28','wood4'); c=mat('cloth'+str(1),'5b7fa0',.85); box(w,0,0,.2,1.6,2.05,.2,bev=.02); box(cream(),0,0,.42,1.52,1.98,.26,bev=.06); box(c,0,-.28,.55,1.62,1.42,.12,bev=.05); box(mat('sheet','efeae0',.8),0,.38,.575,1.6,.24,.1,bev=.04); [box(mat('sheet','efeae0',.8),e*.38,.72,.64,.64,.4,.16,ry=0,rx=.15,bev=.07) for e in(-1,1)]; box(w,0,1.04,.62,1.7,.07,1.2,bev=.03); [(box(w,e*1.12,.8,.26,.46,.4,.52,bev=.01),box(blk(),e*1.12,.595,.34,.12,.01,.02),cyl(mat('brass','c9a24a',.25,.95),e*1.12,.8,.62,.02,.2),cyl(em('shade','ffdca8',1.3),e*1.12,.8,.82,.12,.2,16,r2=.08)) for e in(-1,1)]
def i_wardrobe(): w=wd('6e4c30','wood5'); box(w,0,0,1.05,1.3,.58,2.1,bev=.015); [box(wd('7d5838','wood2'),e*.325,-.3,1.08,.61,.02,1.9) for e in(-1,1)]; [bar(mat('brass','c9a24a',.25,.95),(e*.05,-.33,1.0),(e*.05,-.33,1.2),.01) for e in(-1,1)]
def i_tv(): w=wd('4a3424','wood3'); box(w,0,0,.26,1.7,.42,.44,bev=.01); [box(blk(),-.55+k*.55,-.215,.27,.5,.01,.3) for k in range(3)]; box(blk(),0,.05,.98,1.42,.05,.82,bev=.012); box(em('tvs','5fa0d8',1.2),0,.02,.98,1.36,.008,.76); box(em('tvs2','f0b060',1.2),-.2,.014,.85,.5,.008,.3); box(blk(),0,.05,.53,.4,.2,.04); box(blk(),.6,-.05,.51,.3,.2,.06)
def i_kitchen():
    c=mat('cab','d9d4c6',.5); t=mat('stone','8d8a86',.35); box(c,0,.0,.45,3.0,.6,.86); box(blk(),0,-.02,.05,2.96,.56,.1); box(t,0,-.02,.9,3.06,.66,.05,bev=.01); [box(mat('cab2','e6e2d6',.5),-1.3+k*.52,-.305,.5,.48,.015,.66) for k in range(6) if k not in(3,)]; [bar(stl(),(-1.3+k*.52-.12,-.33,.78),(-1.3+k*.52+.12,-.33,.78),.008) for k in range(6)]
    box(blk(),.26,-.31,.48,.56,.02,.66); box(em('oven','ff9a4a',.4),.26,-.322,.46,.4,.004,.26); box(blk(),.26,-.02,.93,.56,.5,.012); [cyl(em('ring','c0401c',.5) if k==1 else stl(),.13+.26*(k%2),-.14+.24*(k//2),.94,.09,.006,20) for k in range(4)]; [cyl(stl(),.06+k*.1,-.335,.84,.018,.03,10,rx=math.pi/2) for k in range(5)]
    box(stl(),-.9,-.02,.9,.62,.42,.055); box(blk(),-.9,-.02,.925,.52,.34,.01); bar(stl(),(-.9,.2,.92),(-.9,.2,1.18),.014); bar(stl(),(-.9,.2,1.18),(-.9,.02,1.14),.012)
    [box(c,x,.12,1.78,.98,.34,.66,bev=.005) for x in(-1.0,1.02)]; [box(mat('cab2','e6e2d6',.5),x+e*.245,-.055,1.78,.47,.012,.62) for x in(-1.0,1.02) for e in(-1,1)]; box(stl(),.26,.1,1.62,.6,.38,.12); box(mat('tileb','cfe0df',.3),0,.29,1.2,3.0,.01,.55); box(mat('mw','1d1f22',.3,.4),1.1,.08,1.06,.5,.34,.28,bev=.01); box(em('scrg','6fe0a0'),1.28,-.095,1.12,.08,.005,.05); [cyl(goods(),-.3+k*.09,.2,.98,.03,.13,10) for k in range(3)]; ring(blk(),.02,.02,1.0,.1,.01,0)
def i_homefridge(): box(mat('steel','b4b9be',.3,.85),0,0,.92,.86,.72,1.84,bev=.02); box(blk(),0,-.362,1.24,.84,.004,.012); [bar(stl(),(-.34,-.4,z),(-.34,-.4,z+h),.014) for z,h in((1.3,.42),(.62,.5))]; [box(goods(),.05+.13*k,-.366,1.5+.07*(k%2),.09,.004,.1,ry=.2*k-.2) for k in range(3)]
def i_dining(): t=wd('7a5636','wood5'); box(t,0,0,.74,1.5,.9,.045,bev=.012); [box(t,x,y,.36,.07,.07,.72) for x in(-.66,.66) for y in(-.36,.36)]; [chair(x,y,r,wd('7a5636','wood5')) for x,y,r in((-.36,-.68,math.pi),(.36,-.68,math.pi),(-.36,.68,0),(.36,.68,0))]; cyl(mat('bowl','c9d4d8',.3),0,0,.8,.17,.08,20,r2=.2); [ball(mat('fruitc4342c','c4342c',.4),.06*math.cos(k*2),.06*math.sin(k*2),.86,.045,.045,.045,1) for k in range(4)]
def i_bath(): w=mat('porc','f2f1ec',.15); box(w,-.95,.05,.28,.8,1.7,.56,bev=.08); box(mat('tubin','dfe9ea',.2),-.95,.05,.545,.62,1.5,.03,bev=.01); bar(stl(),(-.95,.86,.56),(-.95,.86,1.95),.012); bar(stl(),(-.95,.86,1.95),(-.95,.6,1.98),.012); cyl(stl(),-.95,.58,1.95,.07,.03,14); box(w,.05,.62,.2,.36,.5,.4,bev=.06); cyl(w,.05,.42,.42,.2,.05,20); box(w,.05,.82,.62,.42,.18,.42,bev=.03); box(wd('8a6a48','wood5'),.95,.66,.4,.7,.46,.8); box(w,.95,.64,.83,.74,.5,.06,bev=.02); bar(stl(),(.95,.84,.86),(.95,.84,1.02),.012); box(mat('mirror','b9c4cc',.05,.98),.95,.89,1.55,.66,.01,.8); box(em('ledw','ffe9c8'),.95,.86,2.02,.6,.05,.05)
def i_window(): f=cream(); box(em('sky','bcd9f2',1.1),0,.02,0,1.2,.01,1.5); [box(f,x,0,0,.09,.08,1.6) for x in(-.62,.62)]; [box(f,0,0,z,1.32,.08,.09) for z in(-.78,0,.78)]; box(f,0,-.05,-.84,1.45,.2,.05); c=mat('cloth2','b9a98c',.9); [box(c,e*.66+.05*k*e*-1,-.09-.02*(k%2),-.02,.06,.03,1.75) for e in(-1,1) for k in range(5)]; bar(mat('brass','c9a24a',.25,.95),(-.85,-.1,.9),(.85,-.1,.9),.014)
def i_coffeet(): box(wd('6a4a2e','wood5'),0,0,.4,1.1,.6,.04,bev=.01); [box(blk(),x,y,.2,.03,.03,.4) for x in(-.5,.5) for y in(-.25,.25)]; [box(goods(),-.2,.05,.43+k*.025,.22,.3,.022,rz=k*.2) for k in range(3)]; cyl(cream(),.28,-.05,.47,.04,.09,12)
def i_floorlamp(): cyl(blk(),0,0,.015,.15,.03,20); bar(blk(),(0,0,0),(0,0,1.55),.012); cyl(em('shade','ffdca8',1.4),0,0,1.62,.2,.28,20,r2=.13)
def i_reception(): w=wd('6a4a2e','wood4'); box(w,0,0,.55,2.8,.6,1.1); box(mat('stone','d8d2c4',.3),0,-.05,1.12,2.95,.75,.06,bev=.015); box(em('ledw','ffd9a0'),0,-.33,.12,2.7,.02,.03); box(blk(),.7,.05,1.35,.4,.04,.28); box(em('scr','8fd8ff'),.7,.072,1.35,.36,.004,.24); cyl(mat('brass','c9a24a',.25,.95),-.7,-.15,1.18,.05,.05,14); box(w,0,1.0,1.4,2.6,.08,1.4); [box(blk(),-1.1+(k%8)*.31,.95,1.0+(k//8)*.3,.26,.02,.24) for k in range(24)]; [box(mat('brass','c9a24a',.25,.95),-1.1+(k%8)*.31,.93,.98+(k//8)*.3,.04,.01,.08) for k in range(0,24,3)]
def i_lumber(): f=mat('yellow2','d9801b',.45,.2); [box(f,x,y,1.2,.07,.07,2.4) for x in(-1.1,1.1) for y in(-.35,.35)]; [box(f,0,y,z,2.2,.05,.09) for y in(-.35,.35) for z in(.3,1.1,1.9)]; [box(wd(('b98d5a','a57a48','c49a66')[k%3],'wood5'),-.9+(k%7)*.29,0,.4+.09*(k//7),.26,.95,.075) for k in range(14)]; [cyl(goods(),-.85+k*.34,-.1,1.31,.13,.3,14) for k in range(6)]; [pack_box(-.85+k*.34,-.1,1.96,.28,.3,.3,(k*4+3)%32) for k in range(6)]
P=[f for n,f in list(globals().items()) if n.startswith('i_') and n in('i_aisle','i_foodwall','i_produce','i_selfcheck','i_checkout','i_aislesign','i_cart','i_freezer','i_washer','i_dryer','i_foldtable','i_soap','i_lcart','i_seats','i_bed2','i_wardrobe','i_tv','i_kitchen','i_homefridge','i_dining','i_bath','i_window','i_coffeet','i_floorlamp','i_reception','i_lumber')]
def outuv(n,**k):   # as before, but keeps label coordinates
    o_=bpy.ops.export_scene.gltf
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    for o in objs:
        if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
    globals()['bake_ground']=1; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bake(o,False,k['ground'],.7,12); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,n+'.glb'),export_format='GLB',use_selection=True,export_apply=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_texcoords=True,export_yup=True); print('KIT',n,len(o.data.polygons))
k,m=int(sys.argv[1]),int(sys.argv[2])
if k<90:
    for i,f in enumerate(P):
        if i%m==k: G.seed(i+50); reset(); MATS.clear(); f(); outuv(f.__name__,ground=0 if f.__name__ in('i_aislesign','i_window') else 4)
else:
    reset(); MATS.clear()
    for i,f in enumerate(P):
        old=set(bpy.context.scene.objects); G.seed(i+50); f()
        for o in [o for o in bpy.context.scene.objects if o not in old]: o.location.x+=(i%7-3)*3.4; o.location.y+=(i//7)*3.6; o.location.z+=1.6 if f.__name__ in('i_aislesign','i_window') else 0
    if os.path.exists('labels.png'):
        l=MATS['labels']; t=l.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath('labels.png')); l.node_tree.links.new(t.outputs[0],l.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    render('renders/interiors2.png',(0,-15,9),(0,4.6,.4),30,samples=24)
print('N',len(P))
