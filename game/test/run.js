const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const dir=__dirname+'/../'+(process.env.DIR||'dist');
const srv=http.createServer((q,r)=>{const f=q.url==='/'?'/index.html':q.url.split('?')[0];try{const b=fs.readFileSync(dir+f);r.setHeader('content-type',f.endsWith('js')?'text/javascript':/json|gltf$/.test(f)?'application/json':f.endsWith('html')?'text/html':f.endsWith('png')?'image/png':f.endsWith('jpg')?'image/jpeg':f.endsWith('webp')?'image/webp':'application/octet-stream');r.end(b)}catch(e){r.statusCode=404;r.end()}}).listen(0,async()=>{
 const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await br.newPage({viewport:{width:+(process.env.VW||960),height:+(process.env.VH||540)}}),errs=[];
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({contentType:'text/javascript',body:fs.readFileSync(__dirname+'/../node_modules/three/'+r.request().url().split('@0.160.0/')[1])}));
 p.on('pageerror',e=>errs.push(e.message+' | '+(e.stack||'').split('\n').slice(1,3).join(' ')));p.on('console',m=>/error|warn/.test(m.type())&&errs.length<8&&!/ReadPixels/.test(m.text())&&errs.push(m.text().slice(0,900)));p.on('response',r=>r.status()>=400&&errs.push(r.status()+' '+r.url()));
 const w=t=>p.waitForTimeout(t),shot=async n=>{await p.screenshot({path:__dirname+'/'+n+'.png',timeout:120000});console.log('shot',n)},ev=(f,a)=>p.evaluate(f,a);
 const settle=async(n=6)=>{await ev(n=>new Promise(r=>{let i=0;const f=()=>++i>n?r():requestAnimationFrame(f);f()}),n)};
 const stats=()=>ev(()=>new Promise(r=>{const i=__bsh.renderer.info;i.autoReset=false;requestAnimationFrame(()=>{i.reset();const t=performance.now();requestAnimationFrame(()=>{r({ms:Math.round(performance.now()-t),calls:i.render.calls,tris:i.render.triangles,tex:i.memory.textures,geo:i.memory.geometries});i.autoReset=true})})}));
 await p.goto('http://localhost:'+srv.address().port);
 try{await p.waitForSelector('#play:not([disabled])',{timeout:+(process.env.LOAD||90000)})}catch(e){console.log(await p.textContent('#play'),errs);process.exit(1)}
 console.log('loaded');if(process.argv[3]!=='nostart')await ev(()=>{__bsh.fx.auto=false;document.getElementById('play').click()});
 try{await require(process.argv[2])({p,w,shot,ev,settle,stats})}catch(e){console.log('FAIL',e.message.slice(0,400))}
 console.log('errors',errs);await br.close();srv.close()});
