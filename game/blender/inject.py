# write the baked shading into the original skinned files, trimmed of unused weapons
import json,struct,glob,os,numpy as np
from scipy.spatial import cKDTree
DROP={'machinegun','shotgun','pistol','glasses','equpiment','A'}; os.makedirs('av3',exist_ok=True)
K=set(open('names.txt').read().split())
for f in sorted(glob.glob('av2/ao_*.npz')):
    n=os.path.basename(f)[3:-4]; b=open(f'conv/out/{n}.glb','rb').read()
    if n not in K: continue
    jl=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+jl]); bn=bytearray(b[20+jl+8:]); z=np.load(f); k=[x for x in z if not x.startswith('pos_')][0]; ao=z[k]; pos=z['pos_'+k].reshape(-1,3); T=cKDTree(pos); worst=0
    for m in j['meshes']:
        keep=[]
        for p in m['primitives']:
            if j['materials'][p['material']]['name'].split('_')[1] in DROP: continue
            a=j['accessors'][p['attributes']['POSITION']]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',12); P=np.ndarray((a['count'],3),'<f4',bn,o,(st,4)); q=np.stack([P[:,0],-P[:,2],P[:,1]],1); d,i=T.query(q); worst=max(worst,d.max()); c=(255*(.42+.58*ao[i])).astype(np.uint8); C=np.dstack([c,c,c,np.full_like(c,255)])[0].tobytes()
            while len(bn)%4: bn.append(0)
            j['bufferViews'].append({'buffer':0,'byteOffset':len(bn),'byteLength':len(C),'target':34962}); bn+=C; j['accessors'].append({'bufferView':len(j['bufferViews'])-1,'componentType':5121,'normalized':True,'count':a['count'],'type':'VEC4'}); p['attributes']['COLOR_0']=len(j['accessors'])-1; keep.append(p)
        m['primitives']=keep
    for q in j['materials']: q.pop('normalTexture',None); q['pbrMetallicRoughness']={}; q.pop('extensions',None); q.pop('emissiveTexture',None); q.pop('occlusionTexture',None)
    for x in('images','textures','samplers'): j.pop(x,None)
    j.pop('animations',None) if n else 0
    while len(bn)%4: bn.append(0)
    j['buffers']=[{'byteLength':len(bn)}]; js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); open(f'av3/{n}.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(bn))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bn),0x004E4942)+bytes(bn)); print(n,'match',float(worst),round(float(ao.mean()),2))
