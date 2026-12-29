# More real floors: terrace stones, floorboards, ceramic tile, light far copies of every paving, and the museum steps stone by stone. usage: floors.py [tiles] [steps]
src=open('ground.py').read().split("brick(1,'pave_brick')")[0]; A_=__import__('sys').argv[1:]; exec(src)
import math
G=(.235,.205,.158)
def slabs(name='pave_slab'): # sawn sandstone terrace, 1.0 x .5 running bond
    rg=random.Random(21); V,F,Cc,cols=[],[],[],[]
    for j in range(4):
        cuts=[-1,0,1] if j%2==0 else [-1,-.5,.5,1]
        for a,b in zip(cuts,cuts[1:]):
            n=len(V); piece(V,F,Cc,(a+b)/2,-1+(j+.5)*.5,b-a-.014,.486,.030+rg.uniform(-.004,.005),.010,0,rg.uniform(.80,1.12),rg,.10); c=[k*rg.uniform(.94,1.06) for k in G]; cols+=[tuple(c)]*(len(V)-n)
    bake(name,V,F,Cc,cols,None,(.045,.039,.030))
def planks(name='pave_plank'): # oak boards with eased edges, gaps, and end joints
    rg=random.Random(8); V,F,Cc,cols=[],[],[],[]; n_=16; w=2/n_; pal=[(.33,.185,.090),(.28,.150,.070),(.38,.22,.115),(.30,.165,.082),(.24,.128,.060)]
    for j in range(n_):
        k=rg.uniform(-.8,.8); 
        for a,b in((-1,k),(k,1)):
            n=len(V); piece(V,F,Cc,(a+b)/2,-1+(j+.5)*w,b-a-(.003),w-.005,.016+rg.uniform(-.0012,.0012),.0035,0,rg.uniform(.86,1.10),rg); cols+=[pal[rg.randrange(5)]]*(len(V)-n)
    bake(name,V,F,Cc,cols,None,(.045,.028,.016))
def tiles(name='pave_tile'): # glazed squares in two tones with sunk grout
    rg=random.Random(5); V,F,Cc,cols=[],[],[],[]; n_=8; w=2/n_
    for i in range(n_):
        for j in range(n_):
            n=len(V); piece(V,F,Cc,-1+(i+.5)*w,-1+(j+.5)*w,w-.010,w-.010,.014+rg.uniform(-.0012,.0015),.005,0,rg.uniform(.93,1.05),rg); cols+=[(.36,.345,.31) if (i+j)%2 else (.12,.122,.125)]*(len(V)-n)
    bake(name,V,F,Cc,cols,None,(.20,.19,.175))
piece0=piece; bake0=bake
def far(): # the same layouts with each stone as a plain block: top and four sides
    global piece,bake
    def piece(V,F,Cc,cx,cy,w,d,h,bev,ang,tint,rg,chip=0,mid=0):
        tx,ty=rg.uniform(-1,1)*.012,rg.uniform(-1,1)*.012; 
        if chip: [rg.random() for _ in range(32 if not mid else 48)]
        n=len(V); w2,d2=w/2-bev*.4,d/2-bev*.4
        for z,sh in((0,.34),(h,1)):
            for x,y in((-w2,-d2),(w2,-d2),(w2,d2),(-w2,d2)): V.append((cx+x,cy+y,z+(x*tx+y*ty if z else 0))); Cc.append(sh*tint)
        F+= [[n+4,n+5,n+6,n+7]]+[[n+k,n+(k+1)%4,n+4+(k+1)%4,n+4+k] for k in range(4)]
    bake=lambda name,*a: bake0(name+'_lo',*a)
if not A_ or 'tiles' in A_:
    slabs(); planks(); tiles(); far(); brick(1,'pave_brick'); blocks(); slabs(); planks(); tiles()
    s=src[src.index('def flags'):src.index('def blocks')].replace('NN=26','NN=5'); exec(s); flags()
def steps(): # x runs down the flight, 0 is the top edge; 30 risers of 20 cm; W 17 each side
    global S_
    rg=random.Random(3); V,F,Cc,cols=[],[],[],[]; H,RUN,W,N=6.0,18.0,17.0,30; tr=RUN/N; rs=H/N
    def stone(x0,x1,y0,y1,z0,z1,b,tint,landing=0):
        n=len(V); wear=.012*rg.random(); c=[k*rg.uniform(.94,1.07)*tint for k in G]; dz=rg.uniform(-.004,.004)
        rings=[(0,z0,.42),(0,z1-b,.80),(b*.35,z1-b*.3,1.0),(b,z1,1.08),(min(x1-x0,.5)*.38,z1-wear*(y1-y0>.8),.98)]
        for ins,z,sh in rings:
            for x,y in((x0+ins,y0+ins),(x1-ins,y0+ins),(x1-ins,(y0+y1)/2),(x1-ins,y1-ins),(x0+ins,y1-ins),(x0+ins,(y0+y1)/2)):
                q=rg.random()<.10 and z>z1-b*1.1 and x>x1-ins-.01; V.append((x-(.012*rg.random() if q else 0),y,z+dz-(.010*rg.random() if q else 0))); Cc.append(sh); cols.append(c)
        for k in range(len(rings)-1): F.extend([[n+k*6+j,n+k*6+(j+1)%6,n+k*6+6+(j+1)%6,n+k*6+6+j] for j in range(6)])
        F.append([n+(len(rings)-1)*6+j for j in range(6)])
    for i in range(N):
        z1=H-(i+1)*rs; x0=i*tr
        if z1<.01: continue
        y=-W; first=True
        while y<W-1e-6:
            L=rg.uniform(1.25,2.1) if not(first and i%2) else .8; first=False; e=y+L
            if W-e<.7: e=W
            stone(x0-.05,x0+tr+.03,y+.003,e-.003,z1-rs-.02,z1,.018,rg.uniform(.86,1.08)*(.9 if i%10==9 else 1)); y=e
    x=-16.0; r=0
    while x<-1e-6:
        d=.8; y=-W-(.6 if r%2 else 0)
        while y<W-1e-6:
            e=min(W,y+1.2); a=max(-W,y); 
            if e-a>.05: stone(x+.005,min(0,x+d)-.005+(.03 if x+d>-.01 else 0),a+.005,e-.005,H-.12,H+rg.uniform(-.002,.004),.010,rg.uniform(.80,1.12))
            y+=1.2
        x+=d; r+=1
    # side walls: stepped cheek blocks with overhanging caps
    for s in(1,-1):
        y0,y1=(W,W+1) if s>0 else (-W-1,-W)
        for k in range(6):
            zt=H*(1-k/6)+.40; 
            for m in range(2): stone(k*3+m*1.5+.004,k*3+m*1.5+1.496,y0+.04,y1-.04,0,zt,.02,rg.uniform(.80,.96)); stone(k*3+m*1.5+.003,k*3+m*1.5+1.497,y0-.03,y1+.03,zt,zt+.16,.03,rg.uniform(.95,1.1))
        for k in range(8): stone(-16+k*2+.004,-16+k*2+1.996,y0+.04,y1-.04,0,H+.62,.02,rg.uniform(.80,.96)); stone(-16+k*2+.003,-16+k*2+1.997,y0-.03,y1+.03,H+.62,H+.80,.03,rg.uniform(.95,1.1))
    # hidden mass under the stones so nothing shows through the joints
    n=len(V)
    for x_,z_ in((-16,0),(-16,H-.03),(0,H-.03),(RUN-.65,.12),(RUN-.65,0)):
        for y_ in(-W-.9,W+.9): V.append((x_,y_,z_-(.0)));Cc.append(.25);cols.append(G)
    F.append([n+1,n+3,n+5,n+4,n+2,n]) if 0 else None; F.extend([[n+2,n+3,n+5,n+4],[n+4,n+5,n+7,n+6],[n,n+1,n+3,n+2]])
    for i in range(n+4,n+8): pass
    V[n+4]=(0,-W-.9,H-.26);V[n+5]=(0,W+.9,H-.26)
    S_=.01; bake('musteps',V,F,Cc,cols,None,(.045,.039,.03))
if not A_ or 'steps' in A_: steps()
