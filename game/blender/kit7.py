# Interior kit: furniture and fittings for every kind of shop and public room. Origin on the floor, front faces -Y.
import os,sys
src=open('kit5.py').read(); exec(src.split("def champion():")[0])
wd=lambda h='6a4a2e',n='wood':mat(n,h,.6); wh=lambda:mat('white','dedad0',.6); stl=lambda:mat('steel','aab0b6',.35,.9); blk=lambda:mat('dark','1d1f22',.45,.6); em=lambda n,c,e=1:mat(n,c,.4,0,e)
G=random.Random(4); HUE=['a83c32','2f6f8f','d9a441','4c8a4a','7a4a86','d8d2c0','cf6f3a','2b3f66','8d2f4b','5fa3a0']
goods=lambda:mat('goods'+(c:=G.choice(HUE)),c,.55)
def shelf(kind='box',w=1.8,h=1.9,d=.42,rows=5,two=False):
    f=stl() if kind!='book' else wd(); box(f,0,0,h/2,w,.03,h)
    for x in(-w/2,w/2): box(f,x,0,h/2,.04,d*(2 if two else 1),h)
    for side in((-1,1) if two else (-1,)):
        for r in range(rows):
            z=.12+r*(h-.15)/rows; box(f,0,side*d/2,z,w,d,.03); x=-w/2+.06
            while x<w/2-.1:
                if kind=='book': t=G.uniform(.025,.055); hh=G.uniform(.19,.27); box(goods(),x+t/2,side*d/2,z+.015+hh/2,t*.92,.18,hh,ry=0 if G.random()<.9 else .12); x+=t
                elif kind=='bottle': cyl(goods(),x+.045,side*d*.55,z+.13,.036,.2,8); cyl(blk(),x+.045,side*d*.55,z+.26,.014,.07,6); x+=.105
                elif kind=='shoe': c=goods(); box(c,x+.14,side*d*.55,z+.05,.1,.27,.07,bev=.02); box(wh(),x+.14,side*d*.55,z+.02,.11,.29,.03); box(c,x+.14,side*(d*.55)+.08,z+.1,.09,.1,.08,bev=.02); x+=.3
                else:
                    t=G.choice((.11,.15,.2)); hh=G.uniform(.13,.27)
                    if G.random()<.3: cyl(goods(),x+t/2,side*d*.55,z+.015+hh/2,t*.4,hh,10)
                    else: box(goods(),x+t/2,side*d*.55,z+.015+hh/2,t*.9,.22,hh)
                    x+=t+.015
def i_gondola(): shelf('box',1.9,1.55,.4,4,True)
def i_wallshelf(): shelf('box',1.9,2.1,.4,6)
def i_books(): shelf('book',1.6,2.2,.28,7)
def i_bottles(): shelf('bottle',1.8,2.0,.3,5); box(em('ledw','ffd9a0'),0,-.02,2.02,1.8,.03,.03)
def i_shoes(): shelf('shoe',1.8,2.0,.34,6)
def i_counter():
    box(wd(),0,0,.5,2.2,.6,1.0); box(mat('stone','c9c2b4',.4),0,0,1.03,2.32,.72,.06,bev=.015)
    for k in range(5): box(wd('553a24','wood2'),-.9+k*.45,-.31,.5,.38,.02,.8)
    box(blk(),.7,.05,1.2,.36,.3,.18,bev=.03); box(em('scr','7ec8ff'),.7,-.02,1.42,.32,.03,.22,rx=-.25); box(blk(),.7,0,1.42,.36,.03,.26,rx=-.25); box(blk(),.3,-.16,1.1,.09,.16,.05,rx=-.3)
def i_fridge():
    box(stl(),0,.05,1.05,1.3,.7,2.1); box(mat('fin','e9eef0',.6),0,-.05,1.05,1.18,.6,1.9)
    for r in range(5):
        z=.25+r*.36; box(stl(),0,-.1,z,1.16,.55,.02)
        for c in range(9): cyl(goods(),-.5+c*.125,-.28,z+.11,.032,.2,8)
    for x in(-.31,.31): box(mat('refr','e4f1f4',.03),x,-.32,1.05,.6,.02,1.86); box(stl(),x*.1,-.36,1.05,.03,.04,.7)
    for x in(-.62,0,.62): box(em('ledc','dff1ff'),x,-.3,1.05,.025,.02,1.8)
    box(em('head','2f7fd0'),0,-.32,2.0,1.3,.04,.2)
def i_deli():
    box(stl(),0,0,.4,2.4,.8,.8); box(wh(),0,-.06,.82,2.3,.68,.04)
    for i in range(7):
        for q in range(2): box(goods(),-1+i*.33,-.2+q*.3,.88,.24,.2,.08,bev=.03)
    box(mat('refr','e4f1f4',.03),0,-.36,1.12,2.36,.02,.6,rx=-.25); box(mat('refr','e4f1f4',.03),0,-.1,1.38,2.36,.42,.02); box(em('ledw','ffd9a0'),0,-.24,1.34,2.3,.03,.03); [box(stl(),x,0,1.1,.03,.7,.56) for x in(-1.19,1.19)]
def chair(x,y,r,c=None):
    c=c or wd(); q=lambda dx,dy:(x+dx*math.cos(r)-dy*math.sin(r),y+dx*math.sin(r)+dy*math.cos(r))
    for dx in(-.18,.18):
        for dy in(-.18,.18): p=q(dx,dy); box(c,*p,.22,.035,.035,.44,rz=r)
        p=q(dx,.19); box(c,*p,.66,.035,.035,.46,rz=r)
    box(c,x,y,.45,.42,.42,.035,rz=r,bev=.01); p=q(0,.19); box(c,*p,.78,.38,.025,.2,rz=r)
def i_table():
    cyl(wd(),0,0,.74,.42,.035,24); cyl(blk(),0,0,.37,.035,.72,10); cyl(blk(),0,0,.02,.26,.03,20); chair(0,-.62,math.pi); chair(0,.62,0); cyl(wh(),.12,.08,.77,.09,.015,14); cyl(goods(),-.12,-.05,.81,.03,.1,8)
def i_booth():
    s=mat('cloth','7a2430',.6)
    for e in(-1,1): box(s,0,e*.72,.3,1.2,.5,.34,bev=.04); box(s,0,e*.95,.78,1.2,.14,.72,bev=.05); box(wd(),0,e*1.03,.62,1.24,.05,1.24)
    box(wh(),0,0,.74,1.15,.7,.045,bev=.01); cyl(stl(),0,0,.37,.05,.72); cyl(goods(),-.42,.1,.82,.025,.11,8); cyl(goods(),-.36,.1,.82,.025,.11,8); box(blk(),-.45,-.05,.82,.1,.08,.12)
def i_bar():
    box(wd('3d281a','wood3'),0,0,.54,3.4,.5,1.08); box(wd('6b4426','wood4'),0,-.08,1.1,3.55,.72,.07,bev=.02); bar(mat('brass','c9a24a',.25,.95),(-1.7,-.36,.16),(1.7,-.36,.16),.022)
    for k in range(4): x=-1.25+k*.83; cyl(mat('cloth','5a1f22',.6),x,-.72,.76,.17,.07,18); cyl(stl(),x,-.72,.38,.025,.72); cyl(stl(),x,-.72,.02,.18,.03,16)
    for k in range(3): x=.7+k*.16; cyl(mat('brass','c9a24a',.25,.95),x,.05,1.3,.022,.34); box(goods(),x,.02,1.5,.045,.045,.16)
    for k in range(5): cyl(mat('refr','eef7f8',.03),-1.3+k*.3,-.05,1.2,.032,.13,10)
def i_backbar():
    box(wd('3d281a','wood3'),0,0,1.25,3.4,.1,2.5); box(mat('mirror','b9c4cc',.05,.98),0,-.055,1.6,2.9,.01,1.2); box(wd('3d281a','wood3'),0,-.18,.5,3.4,.38,1.0)
    for r in range(3):
        box(wd('6b4426','wood4'),0,-.16,1.06+r*.4,3,.24,.03); box(em('ledw','ffb45e'),0,-.05,1.09+r*.4,2.9,.02,.02)
        for k in range(24): cyl(mat('bot'+str(k%5),('4b2a10','1f5a34','c9c2a8','6a1c1c','2f4a6a')[k%5],.12,.2),-1.38+k*.12,-.16,1.18+r*.4,.034,.2,8); cyl(blk(),-1.38+k*.12,-.16,1.31+r*.4,.013,.07,6)
def i_barber():
    l=mat('cloth','7d1f1f',.45); cyl(stl(),0,0,.04,.32,.07,24); cyl(stl(),0,0,.28,.06,.45,14); box(l,0,-.02,.55,.56,.55,.14,bev=.05); box(l,0,.27,.92,.52,.13,.66,rx=-.12,bev=.05); box(l,0,.34,1.34,.28,.1,.2,bev=.04)
    for e in(-1,1): box(stl(),e*.31,0,.74,.05,.42,.05,bev=.015); box(l,e*.31,-.02,.79,.08,.4,.05,bev=.02)
    box(stl(),0,-.5,.28,.38,.16,.04,rx=.4)
def i_station(): box(wd(),0,0,.85,1.2,.35,.05); box(blk(),0,.12,1.55,1.1,.05,1.25); box(mat('mirror','b9c4cc',.05,.98),0,.085,1.55,1.0,.01,1.15); [box(em('ledw','ffe9c8'),x,.08,1.55,.04,.03,1.15) for x in(-.54,.54)]; [cyl(goods(),-.4+k*.11,0,.96,.028,.17,8) for k in range(7)]
def i_oven(): box(mat('brickred','8b4a36',.9),0,0,1.0,1.8,1.2,2.0); box(blk(),0,-.6,1.15,.95,.05,.5); box(em('fire','ff7a22',2),0,-.61,1.02,.8,.03,.16); box(stl(),0,-.72,.86,1.3,.3,.04); box(stl(),0,0,2.4,.6,.6,.8)
def i_grill(): box(stl(),0,0,.45,1.8,.75,.9); box(blk(),0,-.05,.92,1.6,.6,.04); [box(goods(),-.6+k*.3,-.05,.96,.2,.13,.04,bev=.015) for k in range(5)]; box(stl(),0,.1,2.15,2.0,.9,.35); box(em('ledw','ffe2b0'),0,-.1,1.96,1.5,.3,.02); [cyl(blk(),-.7+k*.18,-.39,.76,.025,.04,8,rx=math.pi/2) for k in range(8)]
def i_espresso(): box(stl(),0,0,.24,.85,.5,.46,bev=.04); box(blk(),0,-.18,.13,.75,.2,.2); [cyl(blk(),x,-.26,.2,.03,.16,8,rx=math.pi/2) for x in(-.2,.2)]; [cyl(wh(),-.3+k*.1,.02,.52,.038,.08,10) for k in range(7)]
def i_pastry(): box(wd(),0,0,.42,1.8,.7,.84); [(box(wh(),0,-.02,.86+r*.26,1.7,.55,.02),[box(mat('bread'+str(k%3),('c98a45','a5642c','e0b878')[k%3],.7),-.74+k*.18,-.12+.18*(k%2),.9+r*.26,.13,.12,.06,bev=.025) for k in range(9)]) for r in range(2)]; box(mat('refr','e4f1f4',.03),0,-.34,1.12,1.76,.02,.56); box(mat('refr','e4f1f4',.03),0,0,1.41,1.76,.68,.02); box(em('ledw','ffd9a0'),0,-.28,1.38,1.7,.03,.03)
def i_rack():
    [bar(stl(),(x,0,0),(x,0,1.5),.018) for x in(-.7,.7)]; bar(stl(),(-.7,0,1.5),(.7,0,1.5),.018)
    for k in range(17): c=goods(); x=-.62+k*.077; box(c,x,0,1.1,.035,.42,.66,bev=.012); box(c,x,.24,1.3,.035,.12,.26,rx=.3); box(c,x,-.24,1.3,.035,.12,.26,rx=-.3)
def i_mannequin(): w=mat('white','e6e2da',.45); ball(w,0,0,1.68,.09,.1,.12); cyl(w,0,0,1.54,.045,.12); c=goods(); ball(c,0,0,1.25,.2,.13,.3); ball(goods(),0,0,.88,.17,.13,.18); [bar(w if e<0 else w,(e*.09,0,.82),(e*.1,0,.06),.06,10) for e in(-1,1)]; [bar(c,(e*.2,0,1.42),(e*.3,-.03,.95),.045,8) for e in(-1,1)]; cyl(blk(),0,0,.02,.26,.04,24)
def i_buckets():
    for r in range(3):
        box(wd(),0,-.35+r*.35,.12+r*.24,1.8,.34,.04)
        for k in range(6):
            x=-.72+k*.29; y=-.35+r*.35; z=.14+r*.24; cyl(mat('zinc','8d949a',.4,.8),x,y,z+.13,.09,.26,10,r2=.11); c=goods()
            for q in range(6): a=q*1.05; bar(mat('leaf','3f7d2a',.7),(x,y,z+.25),(x+.09*math.cos(a),y+.09*math.sin(a),z+.46),.007,4); ball(c,x+.09*math.cos(a),y+.09*math.sin(a),z+.49,.05,.05,.04,1)
def i_desk(): box(wd('8a6a48','wood5'),0,0,.73,1.5,.75,.04,bev=.01); [box(stl(),x,0,.36,.04,.7,.72) for x in(-.7,.7)]; box(blk(),0,.12,1.03,.55,.03,.33); box(em('scr','8fc7ea'),0,.1,1.03,.51,.01,.29); cyl(blk(),0,.14,.82,.03,.14); box(blk(),0,-.14,.76,.42,.14,.02); chair(0,-.62,math.pi,blk()); [box(goods(),.5,.1,.77+k*.03,.22,.3,.028,rz=k*.1) for k in range(4)]
def i_pew(): w=wd('6e4526','wood4'); box(w,0,0,.44,2.6,.42,.05,bev=.01); box(w,0,.22,.72,2.6,.05,.6,rx=-.1); [box(w,x,.04,.46,.06,.52,.92,bev=.015) for x in(-1.3,1.3)]; box(w,0,.33,.55,2.5,.12,.03)
def i_altar(): s=mat('stone','cfc6b2',.6); box(s,0,.3,.15,3.4,2.0,.3); box(s,0,.2,.75,1.8,.7,.9,bev=.03); box(wh(),0,.2,1.21,1.9,.8,.03); [ (cyl(mat('brass','c9a24a',.25,.95),x,.2,1.32,.03,.2),cyl(wh(),x,.2,1.5,.02,.2,8),ball(em('flame','ffcf70',3),x,.2,1.64,.018,.018,.035,1)) for x in(-.7,.7)]; box(mat('brass','c9a24a',.25,.95),0,1.1,2.2,.09,.05,1.5); box(mat('brass','c9a24a',.25,.95),0,1.1,2.45,.85,.05,.09)
def i_schooldesk(): box(wd('b98d5a','wood5'),0,0,.7,.62,.45,.03,bev=.008); [box(stl(),x,y,.35,.025,.025,.7) for x in(-.27,.27) for y in(-.18,.18)]; chair(0,-.45,math.pi,mat('plastic','2f5f8f',.5)); box(goods(),.08,.02,.73,.2,.26,.025,rz=.2)
def i_board(): box(wd(),0,0,1.55,3.2,.05,1.35); box(mat('slateb','24463a',.8),0,-.03,1.55,3.05,.02,1.2); G.seed(9); [box(wh(),-1.2+k*.17,-.045,1.9-.32*(k//14)+G.uniform(-.02,.02),.1 if 0 else G.uniform(.05,.13),.004,.05) for k in range(14)]; box(wd(),0,-.07,.92,3.0,.1,.03)
def i_bed(): box(stl(),0,0,.5,.92,2.0,.06); box(wh(),0,0,.62,.88,1.95,.16,bev=.05); box(mat('cloth','6fa3b8',.8),0,-.35,.68,.9,1.15,.1,bev=.04); box(wh(),0,.75,.74,.6,.36,.12,bev=.05); [cyl(blk(),x,y,.06,.05,.05,10,ry=math.pi/2) for x in(-.4,.4) for y in(-.85,.85)]; [bar(stl(),(x,y,.08),(x,y,.5),.02) for x in(-.4,.4) for y in(-.85,.85)]; bar(stl(),(.7,.8,0),(.7,.8,1.8),.015); box(mat('refr','eef7f8',.05),.7,.72,1.62,.12,.04,.2); box(blk(),-.75,.8,1.25,.4,.12,.3); box(em('scrg','5fe08a'),-.75,.735,1.25,.35,.01,.24)
def i_tread(): box(blk(),0,0,.12,.7,1.7,.14,bev=.03); box(mat('belt2','2b2b2d',.9),0,-.05,.2,.5,1.5,.02); [bar(stl(),(x,.65,.15),(x,.78,1.25),.03) for x in(-.33,.33)]; [bar(stl(),(x,.74,1.05),(x,.2,1.0),.022) for x in(-.33,.33)]; box(blk(),0,.76,1.3,.7,.1,.32,rx=.3); box(em('scr','5fb8ff'),0,.7,1.31,.42,.02,.2,rx=.3)
def i_weights(): [box(stl(),x,0,.55,.05,.45,1.1) for x in(-.85,.85)]; [(box(stl(),0,-.08*r+.08,.3+r*.36,1.7,.22,.03),[ (cyl(blk(),-.7+k*.24,-.08*r+.08-.09,.38+r*.36,.06,.05,10,ry=math.pi/2),cyl(blk(),-.58+k*.24,-.08*r+.08-.09,.38+r*.36,.06,.05,10,ry=math.pi/2),bar(stl(),(-.7+k*.24,-.08*r-.01,.38+r*.36),(-.58+k*.24,-.08*r-.01,.38+r*.36),.015)) for k in range(6)]) for r in range(3)]
def i_bag(): bar(stl(),(0,0,2.2),(0,0,2.9),.012); cyl(mat('cloth','7d1f1f',.5),0,0,1.55,.18,1.3,20); [cyl(blk(),0,0,z,.185,.05,20) for z in(.95,1.55,2.15)]
def i_atm(): box(mat('blue2','1f4f86',.4),0,0,.85,.7,.6,1.7,bev=.03); box(em('scr','8fd0ff'),0,-.31,1.25,.4,.02,.3); box(stl(),0,-.33,.95,.36,.1,.03,rx=-.2); box(blk(),0,-.31,.78,.3,.02,.04)
def i_teller(): box(wd('5b3d26','wood4'),0,0,.55,3.0,.6,1.1); box(mat('stone','cfc6b2',.35),0,-.02,1.12,3.1,.72,.05); box(mat('refr','e4f1f4',.03),0,-.05,1.65,3.0,.02,1.0); [box(mat('brass','c9a24a',.25,.95),x,-.05,1.65,.04,.05,1.05) for x in(-1.5,-.5,.5,1.5)]
def i_lift(): [ (box(mat('yellow2','d9a21b',.4,.3),x,0,1.5,.25,.3,3.0),box(mat('yellow2','d9a21b',.4,.3),x*.62,.0,1.55,1.0,.12,.1)) for x in(-1.6,1.6)]; box(mat('yellow2','d9a21b',.4,.3),0,0,3.0,3.4,.2,.15)
def i_tools(): box(mat('red2','a8201c',.35,.3),0,0,.5,1.1,.5,.95,bev=.02); [box(stl(),0,-.26,.16+k*.17,1.0,.02,.13) for k in range(5)]; box(wd(),0,.23,1.6,1.8,.03,1.0); [bar(stl(),(-.7+k*.16,.2,1.3),(-.7+k*.16,.2,1.3+.2+.04*(k%4)),.012+.006*(k%3)) for k in range(10)]
def i_pendant(): bar(blk(),(0,0,.25),(0,0,.95),.008); cyl(blk(),0,0,.18,.2,.17,20,r2=.05); ball(em('bulb','ffd9a0',4),0,0,.1,.06,.06,.06,2)
def i_panel(): box(wh(),0,0,.03,1.2,.62,.05); box(em('panel','f2f6ff',2.5),0,0,0,1.12,.54,.01)
def i_menu(): box(blk(),0,0,0,2.4,.05,.8); [(box(em('menu'+str(k),('ffcf8a','ff9d66','ffe2b0')[k],.8),-.78+k*.78,-.03,.1,.7,.01,.44),[box(wh(),-.98+k*.78,-.03,-.2-q*.05,.28+.1*((q*k)%3),.01,.02) for q in range(3)]) for k in range(3)]
def i_art(): box(mat('gilt','c9a24a',.35,.7),0,0,0,1.3,.05,1.0); box(wh(),0,-.03,0,1.16,.01,.86); G.seed(G.random()); [box(goods(),G.uniform(-.4,.4),-.036-k*.001,G.uniform(-.28,.28),G.uniform(.12,.5),.002,G.uniform(.08,.4),ry=G.uniform(-.6,.6)) for k in range(9)]
def i_plinth(): box(wh(),0,0,.5,.5,.5,1.0,bev=.01); b=mat('chbronze','6b5233',.4,.8); [ring(b,0,0,1.25+k*.05,.16-.02*k,.03,rx=.6*k,seg=24) for k in range(4)]
def i_sofa(): c=mat('cloth','44546a',.85); box(c,0,0,.3,1.9,.85,.26,bev=.06); box(c,0,.36,.62,1.9,.2,.6,bev=.07); [box(c,e*.92,0,.45,.18,.85,.44,bev=.06) for e in(-1,1)]; [box(c,e*.42,-.06,.48,.8,.62,.16,bev=.06) for e in(-1,1)]
def i_plant(): cyl(mat('concrete','a9a59b',.9),0,0,.22,.2,.44,16,r2=.24); G.seed(3); [box(mat('leaf','3f7d2a',.7),math.cos(k*2.4)*.16,math.sin(k*2.4)*.16,.62+k*.05,.34,.09,.012,ry=-.9+.05*k,rz=k*2.4) for k in range(17)]
def i_tank(): # aquarium stand; water and fish are added live
    box(blk(),0,0,.4,1.5,.55,.8); [box(blk(),x,y,1.12,.03,.03,.66) for x in(-.73,.73) for y in(-.25,.25)]; box(blk(),0,0,1.47,1.5,.55,.06); box(em('ledc','bfe8ff',2),0,0,1.43,1.4,.4,.015); box(mat('sand','c9b487',.95),0,0,.84,1.42,.48,.06); [ball(mat('stone','8f8b84',.8),-.5+k*.27,.05*(-1)**k,.88,.09,.08,.07,1) for k in range(5)]; [bar(mat('leaf','3f7d2a',.7),(-.55+k*.2,.12,.86),(-.52+k*.2+.03*math.sin(k),.12,1.12+.05*(k%3)),.012,4) for k in range(7)]
def i_cooler(): box(stl(),0,0,.45,1.9,.8,.9); box(mat('white','e8ecee',.5),0,0,.88,1.7,.62,.04); [box(goods(),-.7+k*.2,-.15+.3*(k%2),.95,.17,.24,.1,bev=.02) for k in range(8)]
def i_phonetable(): box(wh(),0,0,.86,1.8,.7,.05,bev=.01); [box(wd(),x,0,.42,.08,.6,.84) for x in(-.75,.75)]; [(box(blk(),-.7+k*.28,-.12+.24*(k%2),.95,.075,.012,.15,rx=-.35),box(em('scr'+str(k%3),('7ec8ff','ffb27e','a9f0b0')[k%3]),-.7+k*.28,-.127+.24*(k%2),.95,.066,.004,.138,rx=-.35)) for k in range(6)]
def i_column(): [cyl(mat('stone','cfc6b2',.7),0,0,z,r,h,24) for z,r,h in((1.6,.2,2.6),(.12,.3,.24),(3.0,.28,.2))]
P=[f for n,f in list(globals().items()) if n.startswith('i_')]; k,m=int(sys.argv[1]),int(sys.argv[2])
if k<90:
    for i,f in enumerate(P):
        if i%m==k: G.seed(i); reset(); MATS.clear(); f(); out(f.__name__,wall=False,ground=0 if f.__name__ in('i_pendant','i_panel','i_menu','i_art') else 4,dist=.7,samples=14)
else:
    reset(); MATS.clear(); x=0
    for i,f in enumerate(P):
        old=set(bpy.context.scene.objects); G.seed(i); f(); n=[o for o in bpy.context.scene.objects if o not in old]
        for o in n: o.location.x+=(i%9-4)*2.6; o.location.y+=(i//9)*3.2; o.location.z+=2.2 if f.__name__ in('i_pendant','i_panel') else 1.5 if f.__name__ in('i_menu','i_art') else 0
    render('renders/interiors.png',(0,-13,8.5),(0,5,.6),30,samples=24)
print('N',len(P))
