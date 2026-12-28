import os,sys
src=open('kit4.py').read(); exec(src.split("def go(l,**k):")[0])
def sculpt(m,parts,vox,ratio):   # fuse rough shapes into one smooth body
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parts]; bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; bpy.ops.object.modifier_apply(modifier='r'); s=o.modifiers.new('s','SMOOTH'); s.iterations=5; bpy.ops.object.modifier_apply(modifier='s'); d=o.modifiers.new('d','DECIMATE'); d.ratio=ratio; bpy.ops.object.modifier_apply(modifier='d')
    for p in o.data.polygons: p.use_smooth=True
    return o
def champion():
    # An original figure: a woman boxer at the top of her climb, robe over one shoulder, one wrapped fist to the sky
    b=mat('chbronze','6b5233',.4,.8); S=1.35; P=lambda x,y,z:(x*S,-y*S,z*S+.9); L=[]
    def lim(a,c,r,q):
        a,c=Vector(P(*a)),Vector(P(*c)); o=cyl(b,*((a+c)/2),r*S,(c-a).length,14,r2=q*S); o.rotation_euler=(c-a).to_track_quat('Z','Y').to_euler(); L.extend([o,ball(b,*a,r*S,r*S,r*S),ball(b,*c,q*S,q*S,q*S)])
    el=lambda x,y,z,a,c,d:L.append(ball(b,*P(x,y,z),a*S,c*S,d*S,3))
    lim((-.1,.12,.07),(-.11,.17,.5),.05,.068); lim((-.11,.17,.5),(-.09,.02,.92),.07,.1); el(-.1,.19,.04,.052,.13,.045)     # stepping leg
    lim((.12,-.14,.07),(.12,-.06,.5),.05,.066); lim((.12,-.06,.5),(.09,0,.92),.07,.1); el(.12,-.08,.04,.052,.13,.045)
    el(0,0,.98,.165,.12,.13); el(0,.01,1.14,.135,.1,.15); el(0,.02,1.32,.165,.115,.14); el(0,0,1.44,.18,.09,.07)
    for k in range(14): a=k*math.tau/14; lim((math.cos(a)*.15,math.sin(a)*.115,.98),(math.cos(a)*.2,math.sin(a)*.17,.68),.035,.03)  # trunks
    lim((-.19,0,1.43),(-.27,.05,1.7),.055,.048); lim((-.27,.05,1.7),(-.2,.1,1.98),.047,.04); el(-.19,.11,2.05,.06,.062,.07)           # raised fist
    lim((.19,0,1.43),(.29,-.06,1.2),.055,.047); lim((.29,-.06,1.2),(.2,.1,1.06),.045,.038); el(.17,.12,1.04,.055,.055,.055)               # hand at the hip
    lim((0,0,1.47),(0,.02,1.58),.05,.05); el(0,.03,1.67,.075,.088,.1); el(0,.112,1.66,.014,.02,.02)
    lim((0,-.06,1.73),(.02,-.17,1.62),.035,.03); lim((.02,-.17,1.62),(.05,-.2,1.4),.032,.018)                                              # braid
    for k in range(9): t=k/8; lim((.21-.02*t,-.02-.1*t,1.47-.02*t),(.25+.03*math.sin(k),-.16-.05*t,.62+.05*(k%2)),.04,.03)              # robe
    sculpt(b,L,.022,.35); s=mat('stone','8f8b84',.8); box(s,0,0,.4,1.5,1.5,.8,bev=.04); box(s,0,0,.84,1.2,1.2,.1,bev=.03); box(mat('gilt','c9a24a',.35,.9),0,-.76,.45,.95,.03,.34)
def gate():
    # an original paifang in the traditional form: four posts, three bays, tiled roofs
    red,grn,gold,blu=mat('gred2','a3261d',.45),mat('gtile','1f6f55',.35),mat('gilt','d8a83a',.35,.7),mat('gblue','1d4e7a',.5); st_=mat('stone','b9b3a6',.85)
    for x in(-7.6,-4.2,4.2,7.6): cyl(red,x,0,4.4,.34,7.6,20); box(st_,x,0,.4,1.1,1.5,.8,bev=.06); box(gold,x,0,7.9,.8,.8,.25)
    def roof(cx,z,w):
        for sgn in(-1,1):
            for k in range(6):
                y0=k*.27; box(grn,cx,sgn*(y0+.14),z+.95-.95*(k+.5)/6*(1-.35*k/6),w-.1*k,.3,.07,rx=sgn*-.42)
            n=int(w/.34)
            for i in range(n): bar(grn,(cx-w/2+.17+i*.34,sgn*.05,z+1.0),(cx-w/2+.17+i*.34,sgn*1.62,z+.32),.055,6)
        box(gold,cx,0,z+1.08,w+.2,.16,.24)
        for e in(-1,1):
            for q in range(4): box(gold,cx+e*(w/2+.1+q*.14),0,z+1.15+q*q*.07,.2,.16,.2)
            for sgn in(-1,1): bar(gold,(cx+e*w/2,sgn*1.5,z+.35),(cx+e*(w/2+.35),sgn*1.9,z+.72),.06)
        for i in range(int(w/.62)):
            x=cx-w/2+.31+i*.62
            for q in range(3): box((gold,blu,red)[q],x,0,z+.22-q*.16,.42-.08*q,1.7-.4*q,.14)
    box(red,0,0,6.9,8.4,.4,.5); box(blu,0,0,8.2,8.2,.3,1.5); box(gold,0,-.17,8.2,5.6,.05,1.15); box(gold,0,.17,8.2,5.6,.05,1.15); roof(0,9.1,9.6)
    for s in(-1,1): box(red,s*5.9,0,5.9,3.4,.4,.45); box(blu,s*5.9,0,6.75,3.2,.3,1.1); roof(s*6.0,7.5,4.6)
    for x in(-2.6,2.6): box(gold,x,0,6.4,.5,.34,.5,ry=.785)
def awning(): c=mat('awn','ffffff',.5); [box(c,0,-.12-k*.11,.36-k*.06,1.5,.125,.03,rx=.5) for k in range(5)]; [box(c,x,-.3,.24,.03,.55,.26) for x in(-.75,.75)]
def shutter(): c=mat('shut','ffffff',.6); [box(c,x,-.03,0,.42,.05,1.8) for x in(-.86,.86)]; [box(c,x,-.06,z,.34,.03,.05) for x in(-.86,.86) for z in(-.6,-.3,0,.3,.6)]; nob()
def lantern(): r=mat('lantern','d8201a',.5,0,1); g=mat('gilt','d8a83a',.35,.7); ball(r,0,0,0,.24,.24,.2,2); cyl(g,0,0,.2,.1,.06,10); cyl(g,0,0,-.2,.1,.06,10); cyl(g,0,0,-.36,.025,.28,6)
def banner(): c=mat('ban','ffffff',.8); box(c,.42,0,0,.72,.02,1.7); bar(mat('steel','aab0b6',.35,.9),(0,0,.86),(.82,0,.86),.02); bar(mat('steel','aab0b6',.35,.9),(0,0,-.86),(.82,0,-.86),.02)
for n,f,k in(('champion',champion,dict(wall=False,ground=3,dist=.8)),('gate',gate,dict(wall=False,ground=12,dist=1.6)),('awning',awning,dict()),('shutter',shutter,dict()),('lantern',lantern,dict(wall=False)),('banner',banner,dict(wall=False))):
    reset(); MATS.clear(); f(); out(n,**k)
reset(); MATS.clear(); champion(); render('renders/champion.png',(-3.4,-6.2,2.2),(0,0,1.9),42)
reset(); MATS.clear(); gate(); render('renders/gate.png',(-9,-19,3),(0,0,5.4),32)
