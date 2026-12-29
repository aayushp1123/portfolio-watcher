# Turns the bake into the game's textures, plus two small tiles: jersey knit and twisted hair.
import numpy as np,sys
from PIL import Image,ImageFilter
n=sys.argv[1]; A='../src/av/'; z=np.load(f'/tmp/yn/{n}_bake.npz'); N,O=z['NORMAL'],z['AO'][...,0].astype('f')/255
empty=(z['NORMAL'].sum(2)==0); N[empty]=(128,128,255); O[empty]=1
nz=N[...,2].astype('f')/255; ao=np.clip(O,0,1)**.85
r=np.random.default_rng(3); blot=np.asarray(Image.fromarray((r.random((64,64))*255).astype('uint8')).resize(O.shape[::-1],Image.BICUBIC)).astype('f')/255
c=np.clip((.22+.78*ao)*(.93+.12*blot),0,1); Image.fromarray((c*255).astype('uint8')).convert('RGB').save(A+f'{n}_wear_color.webp',quality=88)
Image.fromarray(N).save(A+f'{n}_wear_normal.webp',quality=92)
if '--tiles' in sys.argv:
    def nrm(h,k): 
        gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=np.sqrt(gx*gx+gy*gy+1); return Image.fromarray((np.stack([-gx/l,gy/l,1/l],2)*127.5+127.5).astype('uint8'))
    y,x=np.mgrid[0:256,0:256]/256*np.pi*2; h=np.abs(np.sin(x*8+np.where(np.sin(y*16)>0,.9,-.9)*np.abs(np.sin(y*8))))*.7+.3*np.abs(np.sin(y*16)); h=h+.12*r.random((256,256)); nrm(h,3).save('../src/m/knit_nor_gl.webp',quality=92)
    y,x=np.mgrid[0:512,0:128]; v=y/512;u=x/128; tw=np.sin((u*3+v*9)*2*np.pi)*.5+.5; f=r.random((512,128)); f=np.asarray(Image.fromarray((f*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype('f')/255; lum=.55+.35*np.sin(v*2*np.pi*13+np.sin(u*2*np.pi)*.8)*.5+.25; h=tw*.5+lum*.5+f*.8
    c=np.clip(.30+.45*tw*lum+.55*(f-.5),.05,1); col=np.stack([c*62,c*47,c*38],2)*(1+.5*np.clip(v-.55,0,1))[...,None]; Image.fromarray(np.clip(col,0,255).astype('uint8')).save(A+'yn_hair_color.webp',quality=92); nrm(h,2.2).save(A+'yn_hair_normal.webp',quality=92)
