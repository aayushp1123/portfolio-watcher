import glob,os,json,struct,re
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
os.makedirs('av2',exist_ok=True); R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars'
hero={'m002'}
def tex(f):
    n=os.path.basename(f)[:-4]; p,part,kind=n.split('_',2); im=Image.open(f)
    s=(2048 if p in hero else 1024) if kind=='color' else (1024 if part=='head' or p in hero else 512)
    if part=='opacity' or im.mode=='RGBA' and part not in('body','head'): im.convert('RGBA').resize((512,512),Image.LANCZOS).save(f'av2/{n}.webp',quality=84,method=6)
    else: im.convert('RGB').resize((s,s),Image.LANCZOS).save(f'av2/{n}.webp',quality=84 if kind=='color' else 88,method=6)
K=set(open('names.txt').read().split()); fs=[f for f in glob.glob(R+'/*/*/Textures/*.tga') if f.split('/')[-3] in K and not os.path.exists('av2/'+os.path.basename(f)[:-4]+'.webp')]
with ThreadPoolExecutor(4) as ex: list(ex.map(tex,fs))
for f in sorted(glob.glob('conv/out/*_[0-9][0-9].glb')):
    b=open(f,'rb').read()
    if b[:4]!=b'glTF': continue
    j=json.loads(b[20:20+struct.unpack('<I',b[12:16])[0]])
    if 'materials' in j and 'skins' in j: os.path.basename(f)[:-4] in K and print(os.path.basename(f),len(b)//1000,[m['name'] for m in j['materials']],len(j['nodes']),sum(j['accessors'][p['indices']]['count']//3 for m in j['meshes'] for p in m['primitives']),len(j.get('images',[])))
print(sum(os.path.getsize(f) for f in glob.glob('av2/*'))/1e6,'MB')
