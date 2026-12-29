# paving as separate pieces: every brick, flag and block has rounded edges, its own height, tilt and shade. usage: ground.py
import os; os.environ['LIB']='1'
exec(open('street3.py').read().split("if __name__")[0]) if "if __name__" in open('street3.py').read() else exec(open('street3.py').read())
import random
S_=2.0
def piece(V,F,Cc,cx,cy,w,d,h,bev,ang,tint,rg,chip=0,mid=0):
    c,s=math.cos(ang),math.sin(ang); tx,ty=rg.uniform(-1,1)*.012,rg.uniform(-1,1)*.012; rings=[(0,-.004),(bev*.35,bev*-.45),(bev,0)] if not mid else [(0,-.004),(bev*.3,-bev*.5),(bev,-bev*.08),(min(w,d)*.27,bev*.22)]
    base=len(V); N=8
    for k,(ins,dz) in enumerate(rings):
        hw,hd=w/2-ins,d/2-ins; r=min(hw,hd)*(.22 if not mid else .45)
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
def flags(): # poured concrete squares, one metre, tooled edges, a crack and a settled corner
    rg=random.Random(4); V,F,Cc,cols=[],[],[],[]
    for i in range(2):
        for j in range(2):
            n=len(V); cx,cy=-.5+i,-.5+j; h=.017+(i*2+j)*.0024-.003; t=(1,.93,1.05,.97)[i*2+j]; rings=[(0,0,.40),(.002,h-.006,.62),(.010,h-.001,.80),(.020,h,.95),(.055,h-.0012,.88),(.062,h+.0002,1)]; K=20
            for r,(ins,z,sh) in enumerate(rings):
                hw=.4955-ins
                for k in range(4*K):
                    s_,q=k//K,(k%K)/K*2-1; x,y=[(q,-1),(1,q),(-q,1),(-1,-q)][s_]; w_=.003*math.sin(k*1.7+i)*(r>0); V.append((cx+x*(hw+w_),cy+y*(hw+w_),max(z,0))); Cc.append(sh*t)
            M=4*K; [F.append([n+r*M+k,n+r*M+(k+1)%M,n+(r+1)*M+(k+1)%M,n+(r+1)*M+k]) for r in range(5) for k in range(M)]; F.append([n+5*M+k for k in range(M)]); cols+=[(.44,.42,.385)]*(len(V)-n)
    bake('pave_flag',V,F,Cc,cols,None,(.10,.095,.085))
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
