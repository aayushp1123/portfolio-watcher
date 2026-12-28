# Trim sheet: eight surfaces, each packed as normal x, normal y, brightness
import numpy as np; from PIL import Image
Z='/home/user/zuujis-cc0/'; n=256; rng=np.random.default_rng(1)
def scan(r,name):
    d=np.asarray(Image.open(f'{Z}polyhaven-textures-{r}/{name}/1k/{name}_diff_1k.jpg').convert('L').resize((n,n),1)).astype(float); m=np.asarray(Image.open(f'{Z}polyhaven-textures-{r}/{name}/1k/{name}_nor_gl_1k.jpg').convert('RGB').resize((n,n),1))
    return np.dstack([m[...,0],m[...,1],np.clip(128*(d/d.mean()),0,255)])
def fromh(h,a,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,1,0)-np.roll(h,-1,0))*k; l=np.sqrt(dx*dx+dy*dy+1); return np.dstack([128-127*dx/l,128-127*dy/l,np.clip(a*128,0,255)])
y,x=np.mgrid[0:n,0:n]
plain=np.full((n,n,3),128.)
row=y//32; off=(row%2)*32; cx=((x+off)%64)/64; cy=(y%32)/32; tone=rng.uniform(.8,1.2,(8,5))[row,((x+off)//64)%4]; h=(1-cy)*.0+cy*.5; h=np.where((cx<.04)|(cy<.05),0,h+.3); slate=fromh(h,tone*np.where((cx<.04)|(cy<.05),.45,1),2.2)
br=rng.normal(0,1,(n,1))*.05+rng.normal(0,.02,(n,n)); br=(br+np.roll(br,1,0))/2; metal=fromh(br*.5,1+br*.9,1)
def rough(base,amp,k,sd):
    g=np.random.default_rng(sd); h=np.zeros((n,n))
    F=np.fft.fft2(g.normal(size=(n,n))); fy=np.fft.fftfreq(n)[:,None]*n; fx=np.fft.fftfreq(n)[None]*n; f=np.hypot(fx,fy)+1; h=np.real(np.fft.ifft2(F/f**1.25)); h/=h.std(); pits=np.clip(-h-1.9,0,1); t=1+amp*(h*.5)-pits*.22
    r=fromh(h,t,k); r[...,2]=np.clip(r[...,2]*base[...,2]/128,0,255); r[...,:2]=np.clip(r[...,:2]+(base[...,:2]-128)*2,0,255); return r
L=[plain,rough(scan('concrete','concrete_wall_008'),.07,.17,3),rough(scan('concrete','beige_wall_001'),.07,.16,4),slate,metal,scan('wood','brown_planks_09'),rough(scan('concrete','concrete_floor_worn_001'),.09,.2,5),scan('wood','bark_brown_02')]
Image.fromarray(np.vstack(L).astype(np.uint8)).save('game3d/m/trim.png',optimize=True)
