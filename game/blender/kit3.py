# City Hall's vocabulary as shared parts for every building.
import sys; A0=sys.argv[:]; sys.argv=['x','none']; exec(open('kit2.py').read()); 
st=lambda:mat('stonework','cfc6b2',.85); tr=lambda:mat('trim','ddd5c2',.8)
def nob():
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        R=o.matrix_world.to_3x3(); bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update()
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if (R@f.normal).y>.9],context='FACES'); bm.to_mesh(o.data); bm.free()
def archwindow():   # same bay as the plain window
    s,t,g=st(),tr(),mat('glass','1c2b3a',.06,.85)
    box(g,0,-.015,0,1.14,.01,1.74)
    for x in(-.68,.68): box(s,x,-.1,-.1,.2,.2,1.9); box(t,x,-.13,.78,.28,.26,.14)
    n=9
    for k in range(n):
        a=math.pi*(k+.5)/n; box(t if k!=n//2 else s,math.cos(a)*.68,-.11 if k!=n//2 else -.16,.86+math.sin(a)*.34,.27,.22,.24,ry=-a+math.pi/2)
    box(t,0,-.05,.0,.06,.08,1.74); box(t,0,-.05,.42,1.14,.08,.06); box(t,0,-.16,-.97,1.7,.34,.14); 
    for x in(-.6,.6): box(t,x,-.12,-1.12,.16,.22,.2)
    nob()
def pediwindow():
    s,t,g=st(),tr(),mat('glass','1c2b3a',.06,.85)
    box(g,0,-.015,0,1.14,.01,1.74)
    for x in(-.66,.66): box(s,x,-.09,0,.18,.18,1.82)
    box(t,0,-.05,0,.06,.08,1.74); box(t,0,-.05,.3,1.14,.08,.06); box(t,0,-.17,-.97,1.65,.34,.14); box(t,0,-.15,1.0,1.75,.3,.16)
    v=[(-.92,-.3,1.08),(.92,-.3,1.08),(0,-.3,1.42),(-.92,0,1.08),(.92,0,1.08),(0,0,1.42)]; quads(t,v,[(0,1,2),(0,2,5,3),(1,4,5,2),(0,3,4,1)])
    for x in(-.66,.66): box(t,x,-.13,.86,.2,.24,.14)
    nob()
def engaged():      # half column, one floor
    s,t=st(),tr(); cyl(s,0,-.05,1.55,.2,2.7,12); box(t,0,-.08,.12,.56,.36,.24); box(t,0,-.08,2.98,.6,.4,.24); cyl(t,0,-.05,2.78,.2,.18,12,r2=.29); cyl(t,0,-.05,.3,.27,.12,12); nob()
def cornicebig():   # one metre of bracketed cornice
    t,s=tr(),st(); box(t,0,-.36,.12,1,.72,.16); box(t,0,-.28,-.02,1,.56,.12); box(s,0,-.05,-.42,1,.1,.5)
    for x in(-.25,.25): box(t,x,-.22,-.22,.17,.42,.28); box(t,x,-.13,-.44,.14,.22,.2)
    nob()
def quoins():       # corner stones, one floor
    s=st()
    for k in range(5): w=.62 if k%2 else .4; box(s,0,0,.31+k*.62,w,w,.56,bev=.02)
def dormer():
    s,t,g,r=st(),tr(),mat('glass','1c2b3a',.06,.85),mat('slate','4c5560',.6,.2)
    box(s,0,.5,.75,1.5,1.4,1.5); box(g,0,-.215,.75,.8,.03,1.05); box(t,0,-.24,.75,.05,.05,1.05)
    for x in(-.5,.5): box(t,x,-.24,.75,.16,.1,1.3)
    v=[(-.95,-.42,1.45),(.95,-.42,1.45),(0,-.42,2.05),(-.95,1.3,1.45),(.95,1.3,1.45),(0,1.3,2.05)]; quads(t,v,[(0,1,2)]); quads(r,v,[(0,2,5,3),(1,4,5,2)]); box(t,0,-.3,1.46,1.9,.26,.1)
def rustic():       # one metre of rusticated ground floor plinth
    s=st(); 
    for k in range(2): box(s,-.255 if k%2 else 0,-.06,.2+k*.36,.98,.12,.33,bev=.025)
    box(tr(),0,-.1,.8,1,.2,.1); nob()
def portal():       # door surround
    s,t=st(),tr()
    for x in(-.86,.86): box(s,x,-.14,1.3,.3,.28,2.6); box(t,x,-.17,.15,.4,.36,.3); box(t,x,-.17,2.55,.4,.36,.18)
    box(t,0,-.2,2.78,2.3,.42,.26); v=[(-1.2,-.42,2.92),(1.2,-.42,2.92),(0,-.42,3.4),(-1.2,0,2.92),(1.2,0,2.92),(0,0,3.4)]; quads(t,v,[(0,1,2),(0,2,5,3),(1,4,5,2)]); nob()
def fin():          # one floor of tower mullion with spandrel
    a=mat('anodized','9aa4ad',.3,.9); box(a,0,-.11,1.55,.1,.22,3.1); nob()
def spandrel(): a=mat('anodized','9aa4ad',.3,.9); box(a,0,-.06,0,1,.12,.34); box(a,0,-.1,.2,1,.2,.05); nob()
def pole():         # flagpole, 9 m
    a=mat('steel','aab0b6',.35,.9); cyl(a,0,0,4.5,.07,9,10,r2=.04); ball(mat('gilt','d9b24a',.3,.9),0,0,9.05,.11,.11,.11); cyl(tr(),0,0,.15,.35,.3,12)
for n,f in(('archwindow',archwindow),('pediwindow',pediwindow),('engaged',engaged),('cornicebig',cornicebig),('quoins',quoins),('dormer',dormer),('rustic',rustic),('portal',portal),('fin',fin),('spandrel',spandrel),('pole',pole)): part(n,f)
