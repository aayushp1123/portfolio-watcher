// Cars, original storefronts, grass, animals, zoo and ambient-occlusion shading.
import * as THREE from 'three';
import {loadGLB} from './merge.js';
import {clone} from 'three/addons/utils/SkeletonUtils.js';
import {coat} from './fx.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const R=Math.random,V=()=>new THREE.Vector3();
const cars=[],animals={},paintCache=new Map();let far;
export async function loadWorld(){
 for(const n of['bluehour','broadside','longnote','quickstep','skipjack','windshift']){
  const s=(await loadGLB(`m/car_${n}.glb`)).scene;s.updateMatrixWorld(true);
  const by=new Map(),head=V();let hn=0;
  s.traverse(o=>{if(!o.isMesh)return;let g=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();for(const a of Object.keys(g.attributes))if(a!=='position'&&a!=='normal')g.deleteAttribute(a);g.applyMatrix4(o.matrixWorld);
   const m=o.material;if(!by.has(m.name))by.set(m.name,{m,l:[]});by.get(m.name).l.push(g);if(m.name==='headlight'){g.computeBoundingBox();head.add(g.boundingBox.getCenter(V()));hn++}});
  const parts=[...by.values()].map(({m,l})=>[mergeGeometries(l),m]);
  const box=new THREE.Box3();for(const[g]of parts){g.computeBoundingBox();box.union(g.boundingBox)}
  const c=box.getCenter(V()),d=box.getSize(V()),f=head.divideScalar(hn||1).sub(c),yaw=Math.atan2(f.z,f.x),k=4.6/Math.max(d.x,d.z);
  for(const[g]of parts){g.translate(-c.x,-box.min.y,-c.z);g.rotateY(yaw);g.scale(k,k,k)}
  const rest=[],paint=[];for(const[g,m]of parts){if(m.name==='paint')paint.push(g);else{const n=g.attributes.position.count,c=new Float32Array(n*3);for(let i=0;i<n;i++)m.color.toArray(c,i*3);g.setAttribute('color',new THREE.BufferAttribute(c,3));rest.push(g)}}
  cars.push({paint:mergeGeometries(paint),rest:mergeGeometries(rest)})}
 const box=(sx,sy,sz,x,y,col)=>{const g=new THREE.BoxGeometry(sx,sy,sz).toNonIndexed();g.translate(x,y,0);g.deleteAttribute('uv');const c=new THREE.Color(col),a=new Float32Array(g.attributes.position.count*3);for(let i=0;i<a.length;i+=3)c.toArray(a,i);g.setAttribute('color',new THREE.BufferAttribute(a,3));return g};
 far={paint:mergeGeometries([box(4.5,.55,1.9,0,.62,'#fff'),box(2,.12,1.7,-.3,1.36,'#fff')]),rest:mergeGeometries([box(2.1,.45,1.75,-.3,1.08,'#141a22'),box(.7,.65,1.95,1.4,.33,'#0d0d0e'),box(.7,.65,1.95,-1.4,.33,'#0d0d0e')])}
 for(const[n,h]of[['dog',.65],['cat',.32],['horse',1.9],['zebra',1.6],['fox',.55]]){
  const g=await loadGLB(`m/${n}.glb`),s=g.scene;s.updateMatrixWorld(true);
  const box=new THREE.Box3(),bones=[];s.traverse(o=>{if(o.isBone)bones.push(o)});for(const b of bones)box.expandByPoint(b.getWorldPosition(V()));
  const head=bones.find(b=>/head/i.test(b.name)),c=box.getCenter(V()),f=head?head.getWorldPosition(V()).sub(c):V().set(0,0,1);
  const find=r=>g.animations.find(a=>r.test(a.name));
  animals[n]={scene:s,k:h/(box.max.y-box.min.y),min:box.min.y,yaw:Math.atan2(f.z,f.x),idle:find(/idle|survey/i),walk:find(/walk$|walking$|walk\b/i)||find(/walk/i)}}
}
const trim=new THREE.MeshStandardMaterial({vertexColors:true,metalness:.55,roughness:.3});
export function carModel(color){
 if(!paintCache.has(color))paintCache.set(color,coat(color));
 const lod=new THREE.LOD(),paint=paintCache.get(color);
 for(const[src,d]of[[cars[R()*cars.length|0],0],[far,45]]){const g=new THREE.Group();for(const[geo,m]of[[src.paint,paint],[src.rest,trim]]){const o=new THREE.Mesh(geo,m);o.castShadow=d===0;o.receiveShadow=true;g.add(o)}lod.addLevel(g,d)}
 const g=new THREE.Group();g.add(lod);return g}
/* hundreds of parked cars in a couple of draw calls */
export function parkingLot(list){const out=new THREE.Group(),m=new THREE.Matrix4(),q=new THREE.Quaternion(),up=new THREE.Vector3(0,1,0),one=new THREE.Vector3(1,1,1),c=new THREE.Color(),cells=new Map();for(const l of list){const k=Math.floor(l[0]/90)+','+Math.floor(l[1]/90);(cells.get(k)||cells.set(k,[]).get(k)).push(l)}const paint=new THREE.MeshPhysicalMaterial({metalness:.5,roughness:.3,clearcoat:1});
 for(const part of cells.values())for(const[g,mat,tint]of[[far.paint,paint,1],[far.rest,trim,0]]){const im=new THREE.InstancedMesh(g,mat,part.length);part.forEach(([x,z,a],i)=>{im.setMatrixAt(i,m.compose(V().set(x,.0,z),q.setFromAxisAngle(up,-a),one));if(tint)im.setColorAt(i,c.set(['#8c1d1d','#1d3a6b','#d7d9dc','#26282c','#4d5258','#b9bcc0','#e8e8e6','#6e6f74'][Math.random()*8|0]))});im.computeBoundingSphere();im.receiveShadow=true;out.add(im)}return out}
export function animal(name){const a=animals[name],root=new THREE.Group(),turn=new THREE.Group(),m=clone(a.scene);m.scale.multiplyScalar(a.k);m.position.y=-a.min*a.k;turn.add(m);turn.rotation.y=a.yaw;root.add(turn);
 m.traverse(o=>{if(o.isMesh){o.castShadow=true;o.frustumCulled=false}});
 const mixer=new THREE.AnimationMixer(m);let cur;
 return{root,x:0,z:0,a:R()*6.3,t:0,speed:0,tick(dt){const want=this.speed>.05&&a.walk?a.walk:a.idle||a.walk;if(want!==cur){if(cur)mixer.stopAllAction();mixer.clipAction(want).play();cur=want;mixer.setTime(R()*3)}mixer.update(dt);root.position.set(this.x,this.y||0,this.z);root.rotation.y=-this.a}}}
function wander(c,dt,bounds){c.t-=dt;if(c.t<0){c.t=2+R()*6;c.speed=R()<.5?0:.5+R()*.5;c.a+=R()*3-1.5}
 const x=c.x+Math.cos(c.a)*c.speed*dt,z=c.z+Math.sin(c.a)*c.speed*dt;if(bounds&&(Math.abs(x-bounds[0])>bounds[2]||Math.abs(z-bounds[1])>bounds[2]))c.a+=Math.PI;else{c.x=x;c.z=z}c.tick(dt)}
function canvasMat(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return new THREE.MeshStandardMaterial({map:t,roughness:.6})}
/* ---- original storefronts ---- */
const SHOPS=[['DOUBLE WIT STEAKS','#7a1f16','#ffd45a'],['TWIST & SALT PRETZELS','#5a3a18','#fff0cf'],['WOODER ICE WINDOW','#0f6f7a','#ffffff'],['CORNER JAWN MARKET','#1d5a2c','#f7f3d8'],['HOAGIE HOLLOW','#25346b','#ffd9d0'],['SCHUYLKILL COFFEE CO.','#2c2320','#e8c9a0'],['RITTEN ROW BOOKS','#4a2350','#f0e4ff'],['BELL CRACK BARBERS','#111318','#ff8d6b']];
let signs,goods,glass;
export function storefront(ch,rand,P0,P1,out){
 signs||=SHOPS.map(([n,bg,fg])=>canvasMat(1024,128,(k,w,h)=>{k.fillStyle=bg;k.fillRect(0,0,w,h);k.strokeStyle=fg;k.lineWidth=6;k.strokeRect(10,10,w-20,h-20);k.fillStyle=fg;k.font='bold 66px Georgia';k.textAlign='center';k.textBaseline='middle';k.fillText(n,w/2,h/2+3,w-60)}));
 goods||=[0,1,2].map(()=>{const m=canvasMat(512,256,(k,w,h)=>{const gr=k.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#fff1cf');gr.addColorStop(1,'#8a6a45');k.fillStyle=gr;k.fillRect(0,0,w,h);for(let y=70;y<h;y+=62){k.fillStyle='#4a3422';k.fillRect(0,y,w,7);for(let x=8;x<w;x+=18+R()*22){const hh=14+R()*34;k.fillStyle=`hsl(${R()*360},55%,${35+R()*30}%)`;k.fillRect(x,y-hh,12+R()*12,hh)}}k.strokeStyle='#1c1c1e';k.lineWidth=12;k.strokeRect(0,0,w,h);k.fillStyle='#1c1c1e';k.fillRect(w/2-4,0,8,h);k.fillStyle='#ffffff22';k.beginPath();k.moveTo(40,0);k.lineTo(150,0);k.lineTo(40,h);k.lineTo(0,h);k.fill()});m.emissive.set('#fff');m.emissiveMap=m.map;m.emissiveIntensity=.25;return m});
 const dx=P1[0]-P0[0],dz=P1[1]-P0[1],L=Math.hypot(dx,dz);if(L<4)return;
 const i=rand()*SHOPS.length|0,w=Math.min(L-.4,7),ry=Math.atan2(out[0],out[1]),mx=(P0[0]+P1[0])/2,mz=(P0[1]+P1[1])/2;
 const add=(geo,m,o,y,side=0)=>{const q=new THREE.Mesh(geo,m);q.position.set(mx+out[0]*o+dx/L*side,y,mz+out[1]*o+dz/L*side);q.rotation.y=ry;q.receiveShadow=true;ch.group.add(q);return q};
 add(new THREE.PlaneGeometry(w,w/8),signs[i],.12,3.2);
 const awn=add(new THREE.BoxGeometry(w,.06,1.1),new THREE.MeshStandardMaterial({color:SHOPS[i][1],roughness:.8}),.55,2.66);awn.rotation.order='YXZ';awn.rotation.x=.28;awn.castShadow=true;
 const ww=(w-1.8)/2;if(ww>.9)for(const s of[-1,1])add(new THREE.PlaneGeometry(ww,1.8),goods[(i+s+3)%3],.09,1.45,s*(.9+ww/2))}
/* ---- grass: blades wrap around the player on the graphics card; a small scrolling mask says where grass grows ---- */
export function makeGrass(scene,isGrass){
 const N=matchMedia('(pointer:coarse)').matches?5000:14000,BOX=40,C=96,S=.5,blade=new THREE.PlaneGeometry(.035,.26,1,2).translate(0,.13,0),p=blade.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i);p.setX(i,p.getX(i)*(1-y/.28));p.setZ(i,y*y*1.1)}blade.computeVertexNormals();
 const g=new THREE.InstancedBufferGeometry();g.index=blade.index;g.attributes.position=blade.attributes.position;g.attributes.normal=blade.attributes.normal;g.attributes.uv=blade.attributes.uv;const a=new Float32Array(N*4);for(let i=0;i<a.length;i++)a[i]=R();g.setAttribute('aG',new THREE.InstancedBufferAttribute(a,4));g.instanceCount=N;
 const data=new Uint8Array(C*C),mask=new THREE.DataTexture(data,C,C,THREE.RedFormat);mask.wrapS=mask.wrapT=THREE.RepeatWrapping;mask.minFilter=mask.magFilter=THREE.NearestFilter;mask.needsUpdate=true;const u={uT:{value:0},uP:{value:new THREE.Vector2()},tMask:{value:mask}},mat=new THREE.MeshStandardMaterial({color:'#fff',side:THREE.DoubleSide,roughness:.9});
 mat.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=`attribute vec4 aG;uniform float uT;uniform vec2 uP;uniform sampler2D tMask;varying vec3 vG;\n`+s.vertexShader.replace('#include <begin_vertex>',`vec2 gp=mod(aG.xy*${BOX}.-uP,${BOX}.)-${BOX/2}.+uP;float an=aG.z*6.2832,on=step(.5,texture2D(tMask,gp/${(C*S).toFixed(1)}).r)*(1.-smoothstep(${BOX/2-4}.,${BOX/2}.,distance(gp,uP)));vec3 transformed=position;transformed.y*=(.6+aG.w*.8)*on;transformed.xz*=on;transformed.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*transformed.xz;transformed.x+=sin(uT*1.7+gp.x*.7+gp.y*.5)*position.y*position.y*1.2*on;transformed.xz+=gp;vG=mix(vec3(.10,.20,.035),vec3(.25,.32,.08),aG.w);`);s.fragmentShader='varying vec3 vG;\n'+s.fragmentShader.replace('#include <color_fragment>','diffuseColor.rgb=vG;')};mat.customProgramCacheKey=()=>'grass2';
 const im=new THREE.Mesh(g,mat);im.frustumCulled=false;im.receiveShadow=true;scene.add(im);let cx=1e9,cz=1e9;const h=C/2,mod=v=>((v%C)+C)%C,set=(x,z)=>{data[mod(z)*C+mod(x)]=isGrass((x+.5)*S,(z+.5)*S)?255:0},queue=[];
 const tick=(x,z,t)=>{u.uT.value=t;u.uP.value.set(x,z);const nx=Math.floor(x/S),nz=Math.floor(z/S);if(Math.abs(nx-cx)>=h||Math.abs(nz-cz)>=h){cx=nx;cz=nz;queue.length=0;data.fill(0);for(let k=0;k<C;k++)queue.push([0,cz-h+(k%2?h+(k>>1):h-1-(k>>1)),cx-h])}
  else{while(cx!==nx){const d=Math.sign(nx-cx);cx+=d;queue.push([1,d>0?cx+h-1:cx-h,cz-h])}while(cz!==nz){const d=Math.sign(nz-cz);cz+=d;queue.push([0,d>0?cz+h-1:cz-h,cx-h])}}
  if(!queue.length)return;const q=performance.now();while(queue.length&&performance.now()-q<1.2){const[k,l,s0]=queue.shift();for(let i=0;i<C;i++)k?set(l,s0+i):set(s0+i,l)}mask.needsUpdate=true};tick.mesh=im;return tick}
/* ---- pets on the street and a small zoo ---- */
export function makeFauna(scene,spot,zooAt){
 const pets=[],zoo=[],[zx,zz]=zooAt,g=new THREE.Group();scene.add(g);
 const wood=new THREE.MeshStandardMaterial({color:'#6b4a2c',roughness:.9}),BOX=new THREE.BoxGeometry(1,1,1),walls=[];
 const box=(x,y,z,sx,sy,sz,m)=>{const o=new THREE.Mesh(BOX,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.castShadow=o.receiveShadow=true;g.add(o)};
 const sign=(txt,x,z,w)=>{const s=new THREE.Mesh(new THREE.PlaneGeometry(w,w/6),canvasMat(768,128,(k,W,H)=>{k.fillStyle='#1f4d2b';k.fillRect(0,0,W,H);k.fillStyle='#fff3c4';k.font='bold 70px Georgia';k.textAlign='center';k.textBaseline='middle';k.fillText(txt,W/2,H/2,W-30)}));s.material.side=THREE.DoubleSide;s.rotation.y=Math.PI;s.position.set(x,3,z);g.add(s)};
 [['zebra','ZEBRAS',-24,0],['horse','HORSES',0,0],['fox','RED FOXES',24,0],['zebra','ZEBRAS',-24,26],['dog','PETTING YARD',0,26],['cat','BARN CATS',24,26]].forEach(([n,label,ox,oz])=>{
  const x=zx+ox,z=zz+oz,h=9;
  for(const[ax,az,bx,bz]of[[-h,-h,h,-h],[h,-h,h,h],[h,h,-h,h],[-h,h,-h,-h]]){walls.push([[x+ax,z+az],[x+bx,z+bz]]);const horiz=az===bz;for(const y of[.45,.95])box(x+(ax+bx)/2,y,z+(az+bz)/2,horiz?h*2:.1,.12,horiz?.1:h*2,wood);for(let i=0;i<=6;i++)box(x+ax+(bx-ax)*i/6,.6,z+az+(bz-az)*i/6,.16,1.2,.16,wood)}
  sign(label,x,z-h-.1,5);
  for(let i=0;i<3;i++){const c=animal(n);c.x=x+R()*10-5;c.z=z+R()*10-5;c.home=[x,z,7.5];g.add(c.root);zoo.push(c)}});
 sign('SCHUYLKILL ZOO',zx,zz-16,11);
 return{walls,update(dt,px,pz){
  g.visible=Math.hypot(px-zx,pz-zz)<220;if(g.visible)for(const c of zoo)wander(c,dt,c.home);
  for(let i=pets.length-1;i>=0;i--){const c=pets[i];if(Math.hypot(c.x-px,c.z-pz)>60){scene.remove(c.root);pets.splice(i,1)}else wander(c,dt)}
  if(pets.length<4&&R()<.02){const q=spot(8,40);if(q){const c=animal(R()<.6?'dog':'cat');c.x=q.x;c.z=q.z;scene.add(c.root);pets.push(c)}}}}}
