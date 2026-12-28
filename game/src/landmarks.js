// Philadelphia landmarks, distant skyline, clouds, stars and minimap.
import * as THREE from 'three';
import {model} from './kit.js';
export async function buildLandmarks({scene,MAP,std,mat,lit,roads,pool,plaza}){
 const ll=(lon,lat)=>[(lon-MAP.lon)*MAP.kx,(MAP.lat-lat)*MAP.ky];
 const walls=[],labels=[];
 const BOX=new THREE.BoxGeometry(1,1,1),CYL=new THREE.CylinderGeometry(1,1,1,16),BALL=new THREE.SphereGeometry(1,16,12);
 const add=(p,g,m,x,y,z,sx=1,sy=1,sz=1,ry=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.rotation.y=ry;o.castShadow=o.receiveShadow=true;p.add(o);return o};
 const group=(x,z,ry=0)=>{const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=ry;scene.add(g);return g};
 const glow=(c,e,k)=>{const m=std({color:c,emissive:e});m.userData.e=k;m.emissiveIntensity=0;lit.push(m);return m};
 const stone=std({color:'#cbb893'}),stone2=std({color:'#b7a37e'}),bronze=std({color:'#4d5a48',metalness:.7,roughness:.45}),water=pool,lamp=glow('#fff3d0','#ffc870',3);
 const wall=(a,b)=>walls.push([a,b]);
 function text(str,w,h,bg,fg){const c=document.createElement('canvas');c.width=512;c.height=128;const k=c.getContext('2d');k.fillStyle=bg;k.fillRect(0,0,512,128);k.fillStyle=fg;k.font='bold 62px Georgia';k.textAlign='center';k.textBaseline='middle';k.fillText(str,256,68,490);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:t,side:THREE.DoubleSide}))}
 /* ---- Art Museum steps: terrace then stairs falling toward City Hall ---- */
 const m=ll(-75.1810,39.9656),ch=ll(-75.1636,39.9526),ang=Math.atan2(ch[1]-m[1],ch[0]-m[0]),u=[Math.cos(ang),Math.sin(ang)],v=[-u[1],u[0]];
 const O=[m[0]+u[0]*75,m[1]+u[1]*75],at=(s,t)=>[O[0]+u[0]*s+v[0]*t,O[1]+u[1]*s+v[1]*t],H=6,RUN=18,W=17;
 const st=group(O[0],O[1],-ang);add(st,BOX,stone,-8,H/2,0,16,H,W*2);
 {const g=new THREE.PlaneGeometry(16,W*2).rotateX(-Math.PI/2),p=g.attributes.position,q=g.attributes.uv;for(let i=0;i<p.count;i++)q.setXY(i,p.getX(i)/4,p.getZ(i)/4);add(st,g,plaza,-8,H+.012,0)}
 for(let i=0;i<30;i++){const h=H*(1-(i+1)/30);if(h>0)add(st,BOX,i%10===9?stone2:stone,i*RUN/30+RUN/60,h/2,0,RUN/30,h,W*2)}
 for(const s of[-1,1]){add(st,BOX,stone2,-8,H+.4,s*(W+.5),16,.8,1);for(let i=0;i<6;i++)add(st,BOX,stone2,i*3+1.5,H*(1-i/6)/2+.2,s*(W+.5),3,H*(1-i/6)+.4,1);
  for(const x of[-12,-2]){add(st,CYL,bronze,x,H+2.4,s*(W-1.5),.12,4.8,.12);add(st,BALL,lamp,x,H+5,s*(W-1.5),.35,.45,.35)}}
 wall(at(-16,-W),at(-16,W));wall(at(-16,-W-1),at(RUN,-W-1));wall(at(-16,W+1),at(RUN,W+1));
 const height=(x,z)=>{const dx=x-O[0],dz=z-O[1],s=dx*u[0]+dz*u[1],t=dx*v[0]+dz*v[1];return s<-16||s>RUN||Math.abs(t)>W?0:s<0?H:H*(1-s/RUN)};
 /* museum front: columns, entablature and pediment */
 {const tan=std({color:'#d9b97e',roughness:.75}),roof=std({color:'#4f8f86',metalness:.3}),glass=std({color:'#22303a',roughness:.1,metalness:.7});
  for(const[off,w,top]of[[0,30,0],[-24,13,-2],[24,13,-2]]){const g=group(...at(-15,off),-ang);const n=w>20?8:4;
   add(g,BOX,tan,-4,H+(11+top)/2,0,3,11+top,w);for(let i=0;i<n;i++){const z=-w/2+1.3+i*(w-2.6)/(n-1);
    const col=model('column');col.position.set(0,H,z);col.scale.set(1,(10+top)/9,1);g.add(col);
    if(i<n-1){add(g,BOX,glass,-2.4,H+3.4,z+(w-2.6)/(n-1)/2,.2,5.4,1.7)}}
   add(g,BOX,tan,-1.6,H+10.6+top,0,6,1.2,w+.6);add(g,BOX,tan,-1.6,H+11.5+top,0,6.6,.4,w+1.4);
   const tri=new THREE.Shape([new THREE.Vector2(-w/2-.7,0),new THREE.Vector2(w/2+.7,0),new THREE.Vector2(0,w*.16)]);
   const p=add(g,new THREE.ExtrudeGeometry(tri,{depth:6,bevelEnabled:false}),tan,-4.6,H+11.7+top,0,1,1,1,Math.PI/2);
   const sl=Math.hypot(w/2+.7,w*.16),an=Math.atan2(w*.16,w/2+.7);for(const s of[-1,1]){const r=add(g,BOX,roof,-1.6,H+11.7+top+w*.08+.25,s*(w/4+.35),6.8,.3,sl+.3);r.rotation.x=s*an}}
  wall(at(-18.5,-31),at(-18.5,31))}
 labels.push(['Art Museum Steps',...O]);
 /* flags and a monument down the Parkway */
 const flags=[],WORLD=['it','ie','pl','pr','fr','de','gb','gr','ua','cn','vn','jm','ng','in','kr','mx','br','il','se','jp','ca','cu','do','ht','lr','ph','za','es','pt'];
 for(let i=0;i<34;i++)for(const s of[-1,1]){const[x,z]=at(RUN+30+i*26,s*15);const g=group(x,z,-ang);add(g,CYL,mat('#bbb'),0,4.5,0,.1,9,.1);flags.push([x,8.9,z,-.35,i===0?(s>0?'us':'PHL'):i===1?(s>0?'PA':'us'):WORLD[(i*2+(s>0))%WORLD.length],2.3])}
 {const[x,z]=at(RUN+120,0),g=group(x,z,-ang);add(g,CYL,water,0,.3,0,14,.6,14);add(g,CYL,stone,0,.9,0,8,1.8,8);add(g,BOX,stone,0,4,0,7,4.5,5);add(g,BOX,bronze,0,7.5,0,3.6,1.6,1.2);add(g,BOX,bronze,1.8,8.7,0,.8,1.8,.7);add(g,BOX,bronze,2.3,9.7,0,1.3,.6,.6);
  for(const a of[-1.2,1.2])for(const b of[-.4,.4])add(g,BOX,bronze,a,6.4,b,.3,1.6,.3);add(g,CYL,bronze,0,9,0,.4,1.8,.4);add(g,BALL,bronze,0,10.2,0,.42,.42,.42);
  for(let i=0;i<8;i++){const a=i*Math.PI/4;add(g,BALL,water,Math.cos(a)*11,1.3,Math.sin(a)*11,.25,1.2,.25)}wall([x-6,z-6],[x+6,z-6]);wall([x+6,z-6],[x+6,z+6]);wall([x+6,z+6],[x-6,z+6]);wall([x-6,z+6],[x-6,z-6])}
 /* ---- love-park plaza, with an original sculpture ---- */
 {const[x,z]=ll(-75.1654,39.9541),g=group(x,z,-ang+Math.PI/2);add(g,CYL,std({color:'#b9b1a4'}),0,.04,0,24,.08,24);add(g,CYL,stone,-9,.35,0,6,.7,6);add(g,CYL,water,-9,.75,0,5.4,.1,5.4);add(g,CYL,water,-9,3,0,.18,4.5,.18);
  add(g,BOX,stone2,6,.6,0,7,1.2,1.6);const gold=std({color:'#e3a81c',metalness:.7,roughness:.3}),red=std({color:'#a5231f',roughness:.4});
  const bar=(x,y,w,h,rz=0)=>{add(g,BOX,gold,x,y,0,w,h,.7).rotation.z=rz};
  // P
  bar(3.4,2.7,.5,3);bar(4.1,3.95,1.3,.5);bar(4.1,2.75,1.3,.5);bar(4.75,3.35,.5,1.7);
  // H
  bar(5.6,2.7,.5,3);bar(7,2.7,.5,3);bar(6.3,2.75,1.2,.5);
  // L
  bar(7.9,2.7,.5,3);bar(8.55,1.45,1.3,.5);
  const arch=new THREE.Mesh(new THREE.TorusGeometry(3.9,.22,12,48,Math.PI),red);arch.position.set(6.1,1.2,0);arch.scale.y=1.25;arch.castShadow=true;g.add(arch);labels.push(['Love Park',x,z])}
 /* ---- City Hall: the Blender model is placed by the game ---- */
 const hc=ll(-75.1636,39.9525),hall={x:hc[0]+5,z:hc[1]+12};labels.push(['City Hall',hall.x,hall.z]);
 /* ---- Boathouse Row ---- */
 {const a=ll(-75.1862,39.9690),b=ll(-75.1885,39.9712),outline=glow('#f4efe2','#fff0c0',4),cols=['#a84a35','#d8cfb8','#6d7f6a','#8c6a52','#4f6272'];
  const wet=(x,z)=>MAP.water.some(r=>{const p=r[0];let c=false;for(let i=0,j=p.length-2;i<p.length;j=i,i+=2)if((p[i+1]>z)!==(p[j+1]>z)&&x<(p[j]-p[i])*(z-p[i+1])/(p[j+1]-p[i+1])+p[i])c=!c;return c}),bl=Math.hypot(b[0]-a[0],b[1]-a[1]),nx=-(b[1]-a[1])/bl,nz=(b[0]-a[0])/bl;let off=0;for(let d=0;d<=90;d+=3){const free=o=>[0,.25,.5,.75,1].every(t=>[-7,7].every(e=>!wet(a[0]+(b[0]-a[0])*t+nx*(o+e),a[1]+(b[1]-a[1])*t+nz*(o+e))));if(free(d)){off=d;break}if(free(-d)){off=-d;break}}
  for(let i=0;i<9;i++){const x=a[0]+(b[0]-a[0])*i/8+nx*off,z=a[1]+(b[1]-a[1])*i/8+nz*off,g=group(x,z,-Math.atan2(b[1]-a[1],b[0]-a[0]));add(g,BOX,mat(cols[i%5]),0,3,0,13,6,9);
   const gs=new THREE.Shape([new THREE.Vector2(-5.1,0),new THREE.Vector2(5.1,0),new THREE.Vector2(0,3.6)]);add(g,new THREE.ExtrudeGeometry(gs,{depth:14,bevelEnabled:false}).translate(0,0,-7),mat('#3a3433'),0,6,0,1,1,1,Math.PI/2);
   for(const s of[-4.6,4.6]){add(g,BOX,outline,0,6,s,13.2,.14,.14);add(g,BOX,outline,0,.3,s,13.2,.14,.14);for(const e of[-6.5,0,6.5])add(g,BOX,outline,e,3,s,.14,6,.14)}}labels.push(['Boathouse Row',...a])}
 /* ---- Ben Franklin Bridge ---- */
 {const a=ll(-75.1420,39.9535),b=ll(-75.1270,39.9525),L=Math.hypot(b[0]-a[0],b[1]-a[1]),g=group(a[0],a[1],-Math.atan2(b[1]-a[1],b[0]-a[0])),blue=std({color:'#5f86a6',metalness:.4}),bulb=glow('#cfe8ff','#66aaff',4);
  add(g,BOX,blue,L/2,40,0,L,2.5,30);const T=[L*.25,L*.75];for(const t of T){for(const s of[-14,14])add(g,BOX,blue,t,58,s,7,116,5);add(g,BOX,blue,t,112,0,6,5,30);add(g,BOX,stone,t,6,0,16,12,40)}
  const cable=t=>t<T[0]?41+73*(t/T[0])**2:t>T[1]?41+73*((L-t)/(L-T[1]))**2:48+66*(((t-L/2)/(L/4))**2);
  for(const s of[-14,14])for(let i=0;i<80;i++){const t0=L*i/80,t1=L*(i+1)/80,y0=cable(t0),y1=cable(t1),c=add(g,BOX,blue,(t0+t1)/2,(y0+y1)/2,s,Math.hypot(t1-t0,y1-y0),.9,.9);c.rotation.z=Math.atan2(y1-y0,t1-t0);if(i%2){add(g,BOX,blue,t0,(y0+41)/2,s,.3,y0-41,.3);add(g,BALL,bulb,t0,y0+.8,s,.6,.6,.6)}}labels.push(['Ben Franklin Bridge',...a])}
 /* ---- campuses ---- */
 for(const[n,lon,lat,c]of[['Quaker City College',-75.1933,39.9522,'#3a2a5c'],['Schuylkill Tech',-75.1893,39.9560,'#0e4a4f'],['Philly U',-75.1553,39.9812,'#5a2740']]){const[x,z]=ll(lon,lat),g=group(x,z);
  for(const s of[-3,3])add(g,BOX,mat('#8e4a38'),s,2.5,0,1.2,5,1.2);const sg=text(n,7.4,1.3,c,'#fff');sg.position.set(0,5.3,0);g.add(sg);labels.push([n,x,z])}
 /* ---- far skyline, slightly inside the real footprints ---- */
 const tall=await(await fetch('skyline.json')).json(),glass=[],tint=['#5d7f9e','#7b95ab','#9a9186','#46607a','#8aa3b5'];
 const cv=document.createElement('canvas');cv.width=64;cv.height=64;{const k=cv.getContext('2d');k.fillStyle='#000';k.fillRect(0,0,64,64);for(let y=4;y<64;y+=12)for(let x=3;x<64;x+=10)if(Math.random()<.55){k.fillStyle=Math.random()<.8?'#ffd58a':'#bfe0ff';k.fillRect(x,y,6,6)}}
 const win=new THREE.CanvasTexture(cv);win.wrapS=win.wrapT=THREE.RepeatWrapping;win.repeat.set(1/24,1/24);
 const dc=document.createElement('canvas');dc.width=dc.height=64;{const k=dc.getContext('2d');for(let y=0;y<64;y+=12)for(let x=0;x<64;x+=8){k.fillStyle=`hsl(${204+Math.random()*14},${26+Math.random()*34}%,${50+Math.random()*44}%)`;k.fillRect(x,y,8,12)}k.fillStyle='#e8edf2';for(let y=0;y<64;y+=12)k.fillRect(0,y,64,2);k.fillStyle='#39434e';for(let x=0;x<64;x+=8)k.fillRect(x,0,1,64)}
 const face=new THREE.CanvasTexture(dc);face.colorSpace=THREE.SRGBColorSpace;face.wrapS=face.wrapT=THREE.RepeatWrapping;face.repeat.set(1/24,1/24);face.anisotropy=8;
 for(const t of tall){const h=t[0],pts=[];let cx=0,cz=0;for(let i=1;i<t.length;i+=2){pts.push([t[i],t[i+1]]);cx+=t[i];cz+=t[i+1]}cx/=pts.length;cz/=pts.length;
  const sh=new THREE.Shape(pts.map(p=>new THREE.Vector2((p[0]-cx)*.96,-(p[1]-cz)*.96))),ge=new THREE.ExtrudeGeometry(sh,{depth:h-1,bevelEnabled:false});ge.rotateX(-Math.PI/2);
  const i=glass.length%5;glass[i]||(glass[i]=std({color:tint[i],map:face,envMapIntensity:1.35,metalness:.72,roughness:.13,emissive:'#fff',emissiveMap:win,fog:false}),glass[i].userData.e=.9,glass[i].emissiveIntensity=0,lit.push(glass[i]));
  const o=new THREE.Mesh(ge,glass[i]);o.position.set(cx,0,cz);scene.add(o);glass.push(glass[i]);
  if(h>230){add(scene,CYL,glass[i],cx,h+18,cz,2,36,2);add(scene,BALL,lamp,cx,h+37,cz,1.5,1.5,1.5)}}
 /* glass crowns and spires on the tallest towers */
 {const crown=std({color:'#9fc0d8',metalness:.85,roughness:.12,fog:false}),line=std({color:'#dfe6ec',metalness:.6,fog:false});
  for(const t of tall){const h=t[0];if(h<120)continue;const xs=[],zs=[];for(let i=1;i<t.length;i+=2){xs.push(t[i]);zs.push(t[i+1])}const x=(Math.min(...xs)+Math.max(...xs))/2,z=(Math.min(...zs)+Math.max(...zs))/2,w=Math.min(Math.max(...xs)-Math.min(...xs),Math.max(...zs)-Math.min(...zs))*.8;
   for(let f=8;f<h;f+=8)for(const s of[-1,1]){add(scene,BOX,line,x,f,z+s*w*.36,w*.72,.25,.25);add(scene,BOX,line,x+s*w*.36,f,z,.25,.25,w*.72)}
   if(h<230){for(let i=0;i<4;i++)add(scene,BOX,i%2?line:crown,x,h+i*5,z,w*(.7-i*.15),5,w*(.7-i*.15),Math.PI/4);add(scene,CYL,line,x,h+28,z,.6,18,.6)}}}
 /* ---- clouds and stars ---- */
 const cc=document.createElement('canvas');cc.width=1024;cc.height=512;{const k=cc.getContext('2d');for(let n=0;n<70;n++){const x=Math.random()*1024,y=190+Math.random()*250,s=14+Math.random()*34;for(let i=0;i<22;i++){const px=x+(Math.random()-.5)*s*4,py=y+(Math.random()-.6)*s,r=s*(.3+Math.random()*.7),gr=k.createRadialGradient(px,py,0,px,py,r);gr.addColorStop(0,'rgba(255,255,255,.35)');gr.addColorStop(1,'rgba(255,255,255,0)');k.fillStyle=gr;k.fillRect(px-r,py-r,r*2,r*2)}}}
 const ct=new THREE.CanvasTexture(cc);ct.wrapS=THREE.RepeatWrapping;ct.colorSpace=THREE.SRGBColorSpace;
 const clouds=new THREE.Mesh(new THREE.SphereGeometry(2500,48,24,0,Math.PI*2,0,Math.PI/2),new THREE.MeshBasicMaterial({map:ct,transparent:true,depthWrite:false,side:THREE.BackSide,fog:false}));scene.add(clouds);
 const sp=[];for(let i=0;i<900;i++){const a=Math.random()*6.283,e=.08+Math.random()*1.45;sp.push(Math.cos(a)*Math.cos(e)*2400,Math.sin(e)*2400,Math.sin(a)*Math.cos(e)*2400)}
 const sg=new THREE.BufferGeometry();sg.setAttribute('position',new THREE.Float32BufferAttribute(sp,3));const stars=new THREE.Points(sg,new THREE.PointsMaterial({size:2,sizeAttenuation:false,transparent:true,depthWrite:false,fog:false}));scene.add(stars);
 /* ---- minimap ---- */
 const mini=document.createElement('canvas');mini.width=mini.height=300;mini.id='mini';mini.style.cssText='position:fixed;left:10px;bottom:10px;width:170px;height:170px;border-radius:12px;box-shadow:0 2px 14px #0008;background:#3c4046;pointer-events:none';document.body.appendChild(mini);
 if(matchMedia('(pointer:coarse)').matches)mini.style.cssText+=';bottom:156px;width:108px;height:108px';

 for(const[dx,dz]of[[-55,-70],[55,-66],[-58,72],[52,80]])flags.push([hall.x+dx,9,hall.z+dz,-.35,dx<0?'us':'PHL',3.2]);
 const at2=(lon,lat)=>{const[x,z]=ll(lon,lat);return{x,z}},plate=(str,w,h,bg,fg,x,y,z,ry)=>{const m=text(str,w,h,bg,fg);m.position.set(x,y,z);m.rotation.y=ry;return m};
 const V={foot:{...at2(-75.1675,39.9008),r:135,ry:-.06},ball:{...at2(-75.1665,39.9061),r:118,ry:-.14},arena:{...at2(-75.1720,39.9012),r:92,ry:-.14},gate:at2(-75.1566,39.9535)};
 const solid=[{x:hall.x,z:hall.z,r:45,keep:true,big:true},V.foot,V.ball,V.arena];
 for(const v of[V.foot,V.ball,V.arena]){const R1=v.r*(v===V.foot?.62:v===V.ball?.86:.7),n=20;for(let i=0;i<n;i++){const a=i/n*6.2832,b=(i+.72)/n*6.2832,sx=v===V.foot?1.28:v===V.arena?1.14:1,f=(t)=>{const x=Math.cos(t)*R1*sx,z=Math.sin(t)*R1*(v===V.foot?.94:v===V.arena?.92:1),c=Math.cos(v.ry),q=Math.sin(v.ry);return[v.x+x*c+z*q,v.z-x*q+z*c]};walls.push([f(a),f(b)])}}
 /* stadiums, the Chinatown gate and the champion on the museum steps */
 const venues=(model,scene)=>{const put=(n,v,name,bg,fg,w,y,out)=>{const g=model(n);g.position.set(v.x,0,v.z);g.rotation.y=v.ry;scene.add(g);for(const e of[-1,1]){const p=plate(name,w,w/6,bg,fg,0,y,e*out,e<0?Math.PI:0);g.add(p)}labels.push([name,v.x,v.z]);for(const o of g.children)o.frustumCulled=true;return g};
  put('gridiron',V.foot,'IRON HAWK FIELD','#14403a','#e8edec',44,24,79.4);put('ballpark',V.ball,'TWO STREET PARK','#23406f','#f4ead2',40,11,103.6);put('arena',V.arena,'PRETZEL CITY ARENA','#2a2d33','#ff9b45',36,21.5,61.9);
  const g=model('gate');g.position.set(V.gate.x,0,V.gate.z);g.rotation.y=-.17;g.scale.setScalar(1.12);scene.add(g);for(const e of[-1,1]){const c=document.createElement('canvas');c.width=1024;c.height=208;const k=c.getContext('2d');k.fillStyle='#123a63';k.fillRect(0,0,1024,208);k.strokeStyle='#e0b23c';k.lineWidth=12;k.strokeRect(10,10,1004,188);k.fillStyle='#f0c94c';k.font='bold 134px "Noto Serif CJK SC","Songti SC","PingFang SC","Microsoft YaHei",serif';k.textAlign='center';k.textBaseline='middle';k.fillText('費城華埠',512,110,900);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(5.5,1.12),new THREE.MeshStandardMaterial({map:t,roughness:.5}));m.position.set(0,8.2,e*.21);if(e<0)m.rotation.y=Math.PI;g.add(m)}
  const cg=Math.cos(-.17),sg=Math.sin(-.17);for(const x of[-7.6,-4.2,4.2,7.6]){const a=x*1.12;walls.push([[V.gate.x+a*cg-.5,V.gate.z-a*sg],[V.gate.x+a*cg+.5,V.gate.z-a*sg]])}labels.push(['Chinatown Gate',V.gate.x,V.gate.z]);
  const[sx,sz]=at(-3.2,8.5),c=model('champion');c.position.set(sx,H,sz);c.rotation.y=-ang+Math.PI/2;scene.add(c);const pl=plate('THE LAST STEP',1.25,.31,'#6b5220','#fff1c9',0,.46,1.05,0);c.add(pl);for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]].map((q,i,l)=>[q,l[(i+1)%4]]))walls.push([[sx+a[0],sz+a[1]],[sx+b[0],sz+b[1]]]);labels.push(['The Last Step',sx,sz])};
 const lp=ll(-75.1654,39.9541),gather=[[lp[0]+4,lp[1]+5,5,true],[lp[0]-2,lp[1]+8,6,true],[at(-6,5)[0],at(-6,5)[1],4,true],[at(6,-4)[0],at(6,-4)[1],5,true],[V.gate.x+3,V.gate.z+7,5,true]];
 return{solid,venues,gather,hall,flags,walls,height,labels,start:{x:at(-4,0)[0],z:at(-4,0)[1],a:ang},
  sky(x,z,t,day,photo){clouds.visible=!photo;clouds.position.set(x,-40,z);ct.offset.x=t*.0015;clouds.material.color.setScalar(.12+day*.9);clouds.material.opacity=.45+day*.5;stars.position.set(x,0,z);stars.material.opacity=1-Math.min(1,day*2.2)}}
}
