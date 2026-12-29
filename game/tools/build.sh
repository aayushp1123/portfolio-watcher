cd "$(dirname "$0")/.." || exit 1; rm -rf dist; mkdir -p dist; cp -r src/av src/b src/k src/m src/mb src/*.json dist/
node_modules/.bin/esbuild src/game.js --bundle --minify --tsconfig-raw='{}' --format=esm --target=es2021 --alias:three/addons=./node_modules/three/examples/jsm --outfile=dist/app.js --metafile=meta.json --log-level=warning || exit 1
python3 - <<'PY'
import re,os,glob,json
h=open('src/index.html').read(); h=re.sub(r'<script type="importmap">.*?</script>\n?','',h,flags=re.S); h=h.replace('src="game.js"','src="app.js"'); open('dist/index.html','w').write(h)
code=open('dist/app.js').read()+open('meta.json').read()*0
src=''.join(open(f).read() for f in glob.glob('src/*.js')); drop=[]
for f in glob.glob('dist/m/*')+glob.glob('dist/k/*'):
    n=os.path.basename(f); s=n.rsplit('.',1)[0]
    if s in src or re.sub(r'_(diff|nor_gl)$','',s) in src or s.replace('_lo','').replace('_mid','') in src or s.startswith('i_') and s[2:] in src or s.startswith('v_') or s.startswith('g_') or s.startswith('dog_') or s.startswith('ramp_') or s.startswith('rtm_') or s.startswith('winroom') or s.startswith('icon_') or s.startswith('twig') or s.startswith('bark_') or s.startswith('knit'): continue
    drop.append(n); os.remove(f)
print('unused assets dropped:',drop)
# small models travel together in a few bundles; the big places stay on their own and load only when near
os.makedirs('dist/pk'); idx={}; n=0; buf=b''
for f in sorted(glob.glob('dist/k/*.glb')):
    d=open(f,'rb').read()
    if len(d)>1200000: continue
    if len(buf)+len(d)>9000000: open(f'dist/pk/{n}.bin','wb').write(buf); n+=1; buf=b''
    idx[os.path.basename(f)[:-4]]=[n,len(buf),len(d)]; buf+=d; os.remove(f)
open(f'dist/pk/{n}.bin','wb').write(buf); json.dump(idx,open('dist/pk/index.json','w'),separators=(',',':'))
print('models bundled:',len(idx),'in',n+1,'files; total files',sum(len(x[2]) for x in os.walk('dist')))
m=json.load(open('meta.json')); three=sum(v['bytes'] for k,v in m['inputs'].items() if 'node_modules' in k); out=m['outputs']['dist/app.js']; used=sum(v['bytesInOutput'] for k,v in out['inputs'].items() if 'node_modules' in k)
print('library source',three//1000,'KB -> used',used//1000,'KB; whole app',out['bytes']//1000,'KB')
PY
