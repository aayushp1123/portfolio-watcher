# paving as separate pieces: every brick, flag and block has rounded edges, its own height, tilt and shade. usage: ground.py
import os; os.environ['LIB']='1'
exec(open('street3.py').read().split("if __name__")[0]) if "if __name__" in open('street3.py').read() else exec(open('street3.py').read())
import random
S_=2.0
def piece(V,F,Cc,cx,cy,w,d,h,bev,ang,tint,rg,chip=0,mid=0):
    c,s=math.cos(ang),math.sin(ang); tx,ty=rg.uniform(-1,1)*.012,rg.uniform(-1,1)*.012; rings=[(0,-.004),(bev*.35,bev*-.45),(bev,0)] if not mid else [(0,-.004),(bev*.3,-bev*.5),(bev,-bev*.08),(min(w,d)*.27,bev*.22)]
    base=len(V); N=8
    for k,(ins,dz) in enumerate(rings):
        hw,hd=w/2-ins,d/2-ins; r=min(min(hw,hd)*(.22 if not mid else .45),.012 if min(w,d)>.21 else 1)
        pts=[(hw-r,-hd),(hw,-hd+r),(hw,hd-r),(hw-r,hd),(-hw+r,hd),(-hw,hd-r),(-hw,-hd+r),(-hw+r,-hd)]
        for j,(x,y) in enumerate(pts):
            if chip and k: q=chip*rg.random(); x*=1-q*.05; y*=1-q*.05
            z=(h+dz if k else .0)+x*tx+y*ty; V.append((cx+x*c-y*s,cy+x*s+y*c,max(z,0))); sh=(.34 if k==0 else .78 if k==1 else 1)*tint; Cc.append(sh)
    for k in range(len(rings)-1):
        for j in range(N): a=base+k*N+j; b=base+k*N+(j+1)%N; F.append([a,b,b+N,a+N])
    F.append([base+(len(rings)-1)*N+j for j in range(N)])
def bake(name,V,F,Cc,cols,mats,base):
    reset(); MATS.clear(); me=bpy.data.meshes.new(name); 
    n=len(V); V=V+[(-S_/2,-S_/2,.001),(S_/2,-S_/2,.001),(S_/2,S_/2,.001),(-S_/2,S_/2,.001)]; F=F+[[n,n+1,n+2,n+3]]; me.from_pydata(V,[],F); me.materials.append(mat('pave','ffffff',.86)); a=me.color_attributes.new('Color','FLOAT_COLOR','POINT')
    for i in range(n): a.data[i].color=(cols[i][0]*Cc[i],cols[i][1]*Cc[i],cols[i][2]*Cc[i],1)
    for i in range(4): a.data[n+i].color=(*base,1)
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); [setattr(p,'use_smooth',len(p.vertices)==4) for p in me.polygons]; me.color_attributes.active_color=a
    nm=me.materials[0].node_tree; at=nm.nodes.new('ShaderNodeVertexColor'); at.layer_name='Color'; nm.links.new(at.outputs[0],nm.nodes['Principled BSDF'].inputs['Base Color'])
    bpy.ops.export_scene.gltf(filepath=f'../src/k/{name}.glb',export_format='GLB',export_yup=True,export_vertex_color='ACTIVE',export_apply=True); print(name,len(F))
def brick(seed,name):
    rg=random.Random(seed); V,F,Cc,cols=[],[],[],[]; bw,bd=.2,.1; pal=[(.30,.095,.06),(.36,.12,.075),(.24,.075,.055),(.40,.16,.10),(.20,.075,.06),(.33,.13,.10)]
    for j in range(20):
        for i in range(-1,11):
            x=-1+(i+.5)*bw+(j%2)*bw/2; y=-1+(j+.5)*bd
            if x-bw/2>=1-1e-6 or x+bw/2<=-1+1e-6: continue
            if x-bw/2<-1-1e-6 or x+bw/2>1+1e-6: # split so the tile repeats
                l=max(-1,x-bw/2); r=min(1,x+bw/2); x=(l+r)/2; w=r-l
            else: w=bw
            n=len(V); c=pal[rg.randrange(6)]; piece(V,F,Cc,x,y,w-.009,bd-.009,.018+rg.uniform(-.006,.007),.006,rg.uniform(-.012,.012),rg.uniform(.82,1.12),rg,.4 if rg.random()<.2 else .1); cols+=[c]*(len(V)-n)
    bake(name,V,F,Cc,cols,None,(.085,.075,.06))
def flags(): # poured concrete squares, one metre: rounded worn edges, open joints with dirt in them, settled corners, two cracked slabs
    import math as mm
    rg=random.Random(4); V,F,Cc,cols=[],[],[],[]; NN=26
    def nz(x,y): return mm.sin(x*7.1+y*3.3)*mm.sin(y*5.7-x*2.1)
    for i in range(2):
        for j in range(2):
            n=len(V); q=i*2+j; cx,cy=-.5+i,-.5+j; h=(.030,.024,.034,.027)[q]; tx,ty=((.004,-.003),(-.005,.002),(.002,.006),(-.003,-.005))[q]; t=(1,.86,1.10,.93)[q]; crack=q in(1,2); ph=rg.random()*6
            for b_ in range(NN+1):
                for a_ in range(NN+1):
                    # rows crowd toward the edge so the rounded lip is really there
                    f=lambda k:(lambda u:mm.copysign(abs(u)**.62,u))(k/NN*2-1)
                    x,y=f(a_)*.488,f(b_)*.488; e=.488-max(abs(x),abs(y)); lip=min(1,e/.022); chip=.010*max(0,nz(x*9+ph,y*9)-.55)*(e<.05); z=h*mm.sqrt(max(0,1-(1-lip)**2))+tx*x*2+ty*y*2+.0012*nz(x*3+ph,y*3)-chip; sh=.34+.66*min(1,(e/.035)**.7); sh*=1+.05*nz(x*2+ph,y*2)
                    if crack:
                        d=abs(y-.10*mm.sin(x*5+ph)-.05*mm.sin(x*17)-.35*x*(1 if q==1 else -1)); z-=.010*max(0,1-d/.014)+(.004 if y>0 else 0); sh*=1-.62*max(0,1-d/.022)
                    V.append((cx+x,cy+y,max(z,-.004))); Cc.append(sh*t)
            W_=NN+1; F+=[[n+b_*W_+a_,n+b_*W_+a_+1,n+(b_+1)*W_+a_+1,n+(b_+1)*W_+a_] for b_ in range(NN) for a_ in range(NN)]; cols+=[(.215,.205,.188)]*(len(V)-n)
    bake('pave_flag',V,F,Cc,cols,None,(.050,.044,.036))
def blocks(): # granite setts with domed worn tops
    rg=random.Random(9); V,F,Cc,cols=[],[],[],[]; pal=[(.23,.23,.235),(.29,.285,.275),(.19,.195,.205),(.32,.29,.25),(.25,.235,.23)]; rows=16; d=2/rows
    for j in range(rows):
        cuts=[-1]; 
        while cuts[-1]<.78: cuts.append(cuts[-1]+rg.uniform(.19,.29))
        cuts[-1]=1; 
        for a,b in zip(cuts,cuts[1:]):
            n=len(V); piece(V,F,Cc,(a+b)/2,-1+(j+.5)*d,b-a-.018,d-.018,.036+rg.uniform(-.009,.009),.020,rg.uniform(-.02,.02),rg.uniform(.82,1.15),rg,.8,1); cols+=[pal[rg.randrange(5)]]*(len(V)-n)
    bake('pave_sett',V,F,Cc,cols,None,(.075,.07,.06))
brick(1,'pave_brick'); flags(); blocks()
