import numpy as np; from PIL import Image
rng=np.random.default_rng(4); n=64
g=np.stack(np.meshgrid(*[np.arange(n)/n]*3,indexing='ij'),-1)
def worley(f):
    P=rng.random((f,f,f,3)); c=np.floor(g*f).astype(int); best=np.full((n,n,n),9.)
    for i in(-1,0,1):
        for j in(-1,0,1):
            for k in(-1,0,1):
                o=np.array([i,j,k]); cc=c+o; q=P[tuple((cc%f)[...,a] for a in range(3))]+cc; best=np.minimum(best,((q-g*f)**2).sum(-1))
    return 1-np.clip(np.sqrt(best),0,1)
def perlin(f):
    G=rng.normal(size=(f,f,f,3)); G/=np.linalg.norm(G,axis=-1,keepdims=True); p=g*f; c=np.floor(p).astype(int); t=p-c; s=t*t*t*(t*(t*6-15)+10); r=0
    for i in(0,1):
        for j in(0,1):
            for k in(0,1):
                o=np.array([i,j,k]); d=(G[tuple(((c+o)%f)[...,a] for a in range(3))]*(t-o)).sum(-1); r=r+d*np.prod(np.where(o,s,1-s),-1)
    return r
pf=sum(perlin(4*2**i)*.5**i for i in range(3)); pf=(pf-pf.min())/np.ptp(pf); w1,w2,w3=worley(4),worley(8),worley(16)
base=np.clip((pf-(-(1-w1)*.6))/(1+.6),0,1); base=(base-base.min())/np.ptp(base); det=w2*.6+w3*.4
np.stack([base*255,det*255],-1).astype(np.uint8).tofile('game3d/m/cloud64.bin')
# tileable ripples: directional wavelets with whole-number wave counts
N=512; y,x=np.mgrid[0:N,0:N]/N; h=0
for _ in range(90):
    k=rng.integers(2,34); a=rng.normal(.5,.9); kx,ky=round(k*np.cos(a)),round(k*np.sin(a)); m=max(1,np.hypot(kx,ky)); h=h+np.sin(2*np.pi*(kx*x+ky*y)+rng.random()*6.3)*m**-1.15
h/=np.abs(h).max(); dx=(np.roll(h,-1,1)-np.roll(h,1,1))*22; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*22; q=np.stack([-dx,-dy,np.ones_like(h)],-1); q/=np.linalg.norm(q,axis=-1,keepdims=True)
Image.fromarray(((q*.5+.5)*255).astype(np.uint8)).save('game3d/m/ripple_nor.png')
Image.open('/home/user/zuujis-cc0/ambientcg-materials-paving-stones/PavingStones006/1K-JPG/PavingStones006_1K-JPG_Displacement.jpg').convert('L').resize((512,512)).save('game3d/m/paving_disp.jpg',quality=88)
