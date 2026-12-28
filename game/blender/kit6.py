import os,sys
src=open('kit5.py').read(); exec(src.split("def champion():")[0])
seat=lambda c:mat('seat'+c,c,.7)
def bowl(rx,ry,rows,cols,lift=0,gap=None,step=.55,depth=.95,seg=72,h0=1.2):
    # ring of raked seating as stepped quads
    v=[];f={c:[] for c in cols}
    for r in range(rows):
        a0=rx+r*depth; b0=ry+r*depth; z=lift+h0+r*step
        for k in range(seg):
            t0,t1=k*math.tau/seg,(k+1)*math.tau/seg; m=(t0+t1)/2
            if gap and gap(m,r): continue
            sup=lambda t,a,b:(a*math.copysign(abs(math.cos(t))**.72,math.cos(t)),b*math.copysign(abs(math.sin(t))**.72,math.sin(t)))
            p,q,s,u=sup(t0,a0,b0),sup(t1,a0,b0),sup(t1,a0+depth,b0+depth),sup(t0,a0+depth,b0+depth); i=len(v); v+=[(*p,z-step),(*q,z-step),(*q,z),(*p,z),(*s,z),(*u,z)]; f[cols[(k//6+r//8)%len(cols)]]+=[(i,i+1,i+2,i+3),(i+3,i+2,i+4,i+5)]
    for c in cols:
        if f[c]: quads(seat(c),v,f[c])
def wall(rx,ry,z0,z1,m,seg=72,gap=None,n=.72):
    v=[];f=[]; sup=lambda t:(rx*math.copysign(abs(math.cos(t))**n,math.cos(t)),ry*math.copysign(abs(math.sin(t))**n,math.sin(t)))
    for k in range(seg):
        t0,t1=k*math.tau/seg,(k+1)*math.tau/seg
        if gap and gap((t0+t1)/2,0): continue
        p,q=sup(t0),sup(t1); i=len(v); v+=[(*p,z0),(*q,z0),(*q,z1),(*p,z1)]; f.append((i,i+1,i+2,i+3))
    quads(m,v,f)
def arcade(rx,ry,n,gap,br,st_,h=14):
    # brick piers, arched openings, a stone belt and gates all the way round
    for k in range(n):
        t=(k+.5)*math.tau/n
        if gap and gap(t,0): continue
        x,y=math.cos(t)*rx,math.sin(t)*ry; rz=t+math.pi/2; w=math.tau*rx/n; c,s=math.cos(t),math.sin(t); P=lambda o,q=0:(x+c*o-s*q,y+s*o+c*q)
        p=P(.6,w/2); box(br,p[0],p[1],h/2,1.3,1.5,h,rz=rz); p=P(.3); dk=mat('gdark','23282d',.6); box(dk,p[0],p[1],3.4,w*.62,.7,6.2,rz=rz); cyl(dk,p[0],p[1],6.5,w*.31,.7,18,rx=math.pi/2,rz=rz)
        for q in(-1,1): e=P(.5,q*w*.34); box(st_,e[0],e[1],3.3,.35,.9,6.6,rz=rz)
        p=P(.5); box(st_,p[0],p[1],h-3.6,w*.98,.7,.5,rz=rz); box(st_,p[0],p[1],h+.2,w*1.02,1.2,.7,rz=rz); [box(mat('glassy','31526b',.1,.8),*P(.35,q*w*.17),h-1.7,w*.26,.5,2.2,rz=rz) for q in(-1,1)]
        if k%4==0: p=P(1.2); box(mat('green2','244a3a',.6),p[0],p[1],7.6,w*.8,1.6,.3,rz=rz)
def lights(x,y,h,rz):
    s=mat('steel','aab0b6',.35,.9); bar(s,(x,y,0),(x,y,h),.7,8); box(s,x,y,h,12,.8,5,rz=rz)
    for i in range(8):
        for k in range(3): a=-5.2+i*1.5; box(mat('flood','fff6dc',.3,0,1),x+math.cos(rz)*a-math.sin(rz)*-.5,y+math.sin(rz)*a+math.cos(rz)*-.5,h-1.5+k*1.5,.9,.3,.9,rz=rz)
def gridiron():
    g=mat('turf','2f7a34',.95); wh=mat('white2','eef0ee',.8); c=mat('concrete','b0aca3',.9); gl=mat('glassy','31526b',.1,.8); st_=mat('steel','aab0b6',.35,.9)
    box(g,0,0,.05,118,58,.1)
    for i in range(21): box(wh,-45.7+i*4.572,0,.12,.14,48.8,.02)
    for s in(-1,1): box(mat('endz','14514a',.9),s*50.3,0,.12,9.1,48.8,.02); bar(mat('post','f2c400',.4),(s*55,0,0),(s*55,0,3),.12); bar(mat('post','f2c400',.4),(s*55,-2.8,3),(s*55,2.8,3),.1); [bar(mat('post','f2c400',.4),(s*55,y,3),(s*55,y,12),.08) for y in(-2.8,2.8)]
    corner=lambda t,r:abs(abs(math.cos(t))-.72)<.13
    bowl(64,36,22,['1f5a52','2a6a61'],0); wall(86,58,0,15,c); bowl(86,58,20,['1f5a52','cfd3d2'],14,corner,.75); wall(106,78,0,30,gl,gap=corner); wall(106.6,78.6,28,33,st_,gap=corner)
    for s in(-1,1):
        box(st_,0,s*86,40,150,2,2); [bar(st_,(x,s*78,28),(x,s*88,41),.6) for x in range(-70,71,20)]; box(mat('canopy','e8ebea',.5),0,s*78,42,150,26,.8,rx=s*.16)
        for k in range(12): box(mat('flood','fff6dc',.3,0,1),-66+k*12,s*66,40,3,.6,1)
        box(mat('screen2','2b8fd0',.3,0,1),s*100,0,31,1,42,12); box(c,s*101,0,31,1,45,15)
def ballpark():
    g=mat('turf','337d38',.95); d=mat('clay','a5653e',.95); wh=mat('white2','eef0ee',.8); br=mat('brickred','8b4030',.9); st_=mat('green2','244a3a',.6); c=mat('concrete','b0aca3',.9)
    cyl(g,0,10,.04,68,.08,64); cyl(d,0,-28,.09,29,.06,48); box(g,0,-26,.13,27,27,.05,rz=math.pi/4)
    for x,y in((0,-46),(19.4,-26.6),(0,-7.2),(-19.4,-26.6)): box(wh,x,y,.18,.6,.6,.08,rz=math.pi/4)
    cyl(d,0,-27.5,.22,2.8,.3,24); 
    for s in(-1,1): bar(wh,(0,-46,.16),(s*66,20,.16),.07); bar(mat('post','f2c400',.4),(s*62,17,0),(s*62,17,22),.18)
    out_=lambda t,r:math.sin(t)>.35; bowl(66,66,20,['2c4f8a','35599a'],0,out_); wall(86,86,0,14,br,gap=out_); bowl(85,85,18,['2c4f8a','35599a'],15,lambda t,r:math.sin(t)>.2,.8); wall(103,103,0,31,br,gap=lambda t,r:math.sin(t)>.2); arcade(103,103,54,lambda t,r:math.sin(t)>.2,br,mat('stone','cfc6b2',.8),20); [box(st_,math.cos(t)*103.4,math.sin(t)*103.4,25.5,11.4,.5,.35,rz=t+math.pi/2) for t in [math.pi+i*math.pi/27 for i in range(28)]]
    bowl(80,80,14,['2c4f8a'],2,lambda t,r:math.sin(t)<.55 or abs(math.cos(t))<.25,.55); wall(70,76,0,3.2,st_,gap=lambda t,r:math.sin(t)<.3)
    for k in range(14): a=math.pi*1.0+k*math.pi/13; x,y=math.cos(a)*102,math.sin(a)*102; bar(st_,(x,y,28),(x*.86,y*.86,40),.5); 
    for x,y,r in((-78,-62,-.7),(78,-62,.7),(-92,20,-1.5),(92,20,1.5),(-46,92,3.6),(46,92,2.7)): lights(x,y,52,r)
    box(c,0,96,16,46,2,20); box(mat('screen2','2b8fd0',.3,0,1),0,94.8,18,40,.6,14)
def arena():
    c=mat('concrete','bdb8ad',.85); gl=mat('glassy','2d4a62',.08,.85); r=mat('roofing','6d737a',.5,.4); a=mat('anodized','9aa4ad',.3,.9)
    wall(72,58,0,7,gl,n=.8); wall(74,60,7,9,c,n=.8); wall(70,56,9,19,gl,n=.8); wall(75,61,19,24,c,n=.8); [box(a,74.6*math.copysign(abs(math.cos(t))**.8,math.cos(t)),60.6*math.copysign(abs(math.sin(t))**.8,math.sin(t)),14,.3,.5,10,rz=t) for t in [i*math.tau/120 for i in range(120)]]
    for k in range(40): t=k*math.tau/40; x=74*math.copysign(abs(math.cos(t))**.8,math.cos(t)); y=60*math.copysign(abs(math.sin(t))**.8,math.sin(t)); bar(a,(x,y,0),(x,y,23),.35,6)
    for i in range(5): s=1-i*.19; bpy.ops.mesh.primitive_cylinder_add(radius=1,depth=1.5,vertices=48,location=(0,0,24.7+i*1.4)); o=bpy.context.object; o.scale=(74*s+2,60*s+2,1); o.data.materials.append(r)
    for i in range(24): t=i*math.tau/24; box(mat('screen2','ff7a1a',.3,0,1),75.6*math.copysign(abs(math.cos(t))**.8,math.cos(t)),61.6*math.copysign(abs(math.sin(t))**.8,math.sin(t)),21.5,3,.4,2,rz=t+math.pi/2)
    box(c,0,-64,4,30,12,8,bev=.2); box(gl,0,-70.1,4,26,.2,6)
W=sys.argv[1]
for n,f in(('gridiron',gridiron),('ballpark',ballpark),('arena',arena)):
    if W==n: reset(); MATS.clear(); f(); out(n,wall=False,ground=160,dist=9,samples=8)
if W=='render': reset(); MATS.clear(); gridiron(); render('renders/stadium.png',(-150,-190,95),(0,0,10),28)
