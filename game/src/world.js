// Cars, original storefronts, grass, animals, zoo and ambient-occlusion shading.
import * as THREE from 'three';
import {loadGLB} from './merge.js';
import {clone} from 'three/addons/utils/SkeletonUtils.js';
const R=Math.random,V=()=>new THREE.Vector3();
const animals={};
/* nine breeds share one set of movements; [height at the shoulder, how often you meet one] */
export const BREEDS={pitbull:[.50,5],labrador:[.58,3],golden:[.58,2],shepherd:[.62,2],frenchie:[.30,3],poodle:[.42,2],yorkie:[.21,2],chihuahua:[.19,2],shihtzu:[.25,2]};
const breed=()=>{const l=Object.entries(BREEDS);let t=R()*l.reduce((a,b)=>a+b[1][1],0);for(const[n,b]of l)if((t-=b[1])<0)return n;return'pitbull'};
/* a coat: thin shells of hair over the body, denser near the skin, longer where the breed is */
const furred=(m,k,n)=>{m.vertexColors=true;m.onBeforeCompile=s=>{s.vertexShader='attribute float fLen;varying vec3 vFo;varying float vLen;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
 vFo=position*1000.;vLen=fLen;transformed+=normal*fLen*${(.0042*k/n).toFixed(6)};transformed.z+=fLen*${(.0030*k*k/n/n).toFixed(6)};`);s.fragmentShader='varying vec3 vFo;varying float vLen;float fh(vec3 p){return fract(sin(dot(p,vec3(12.98,78.23,37.72)))*43758.5);}\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 ${k?`{vec3 c=floor(vFo*vec3(3.4,3.4,3.4));float hh=fh(c);if(vLen<.02||hh<${(k/n*.82+.12).toFixed(3)})discard;diffuseColor.rgb*=${(.62+.5*k/n).toFixed(3)}*(.86+.28*hh);}`:'diffuseColor.rgb*=.62;'}`)};m.customProgramCacheKey=()=>'fur'+k+'_'+n;return m};

export async function loadWorld(){
 for(const[n,h]of[...Object.entries(BREEDS).map(([n,b])=>['dog_'+n,b[0]*1.3]),['cat',.32],['horse',1.9],['zebra',1.6],['fox',.55]]){
  const g=await loadGLB(`m/${n}.glb`),s=g.scene;s.updateMatrixWorld(true);
  const box=new THREE.Box3(),bones=[];s.traverse(o=>{if(o.isBone)bones.push(o)});for(const b of bones)box.expandByPoint(b.getWorldPosition(V()));
  const head=bones.find(b=>/head/i.test(b.name)),c=box.getCenter(V()),f=head?head.getWorldPosition(V()).sub(c):V().set(0,0,1);
  const find=r=>g.animations.find(a=>r.test(a.name));
  if(n.startsWith('dog_'))s.traverse(o=>{if(!o.isSkinnedMesh)return;const c=o.geometry.attributes.color,l=new Float32Array(c.count),q=new Float32Array(c.count*3);for(let i=0;i<c.count;i++){l[i]=c.itemSize>3?c.getW(i):.2;q[i*3]=c.getX(i);q[i*3+1]=c.getY(i);q[i*3+2]=c.getZ(i)}o.geometry.setAttribute('fLen',new THREE.BufferAttribute(l,1));o.geometry.setAttribute('color',new THREE.BufferAttribute(q,3));o.userData.fur=true});
  animals[n]={scene:s,k:h/(box.max.y-box.min.y),min:box.min.y,yaw:Math.atan2(f.z,f.x),idle:find(/idle|survey/i),walk:find(/walk$|walking$|walk\b/i)||find(/walk/i)}}
}
const FM={};export function animal(name){if(name==='dog')name='dog_'+breed();const a=animals[name],dog=name.startsWith('dog_'),mv=dog?animals.dog_labrador:a,root=new THREE.Group(),turn=new THREE.Group(),m=clone(a.scene);m.scale.multiplyScalar(a.k);m.position.y=-a.min*a.k;turn.add(m);turn.rotation.y=a.yaw;root.add(turn);
 m.traverse(o=>{if(o.isMesh){o.castShadow=true;o.frustumCulled=false}});if(dog){const F=matchMedia('(pointer:coarse)').matches?5:10,l=[];m.traverse(o=>{if(o.isSkinnedMesh&&o.userData.fur)l.push(o)});for(const o of l){o.material=FM[0]||=furred(new THREE.MeshStandardMaterial({roughness:.75}),0,F);for(let k=1;k<=F;k++){const q=new THREE.SkinnedMesh(o.geometry,FM[k]||=furred(new THREE.MeshStandardMaterial({roughness:.9,side:THREE.DoubleSide}),k,F));q.bind(o.skeleton,o.bindMatrix);q.frustumCulled=false;q.position.copy(o.position);q.quaternion.copy(o.quaternion);q.scale.copy(o.scale);q.receiveShadow=true;o.parent.add(q)}}}
 const mixer=new THREE.AnimationMixer(m);let cur;
 return{root,kind:name,x:0,z:0,a:R()*6.3,t:0,speed:0,tick(dt){const want=this.speed>.05&&mv.walk?mv.walk:mv.idle||mv.walk;if(want!==cur){if(cur)mixer.stopAllAction();mixer.clipAction(want).play();cur=want;mixer.setTime(R()*3)}mixer.update(dt);root.position.set(this.x,this.y||0,this.z);root.rotation.y=-this.a}}}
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
export function makeGrass(scene,isGrass,HI,LO){
 const few=matchMedia('(pointer:coarse)').matches,BOX=few?20:32,NEAR=few?4:6,C=96,S=.5;
 const data=new Uint8Array(C*C),mask=new THREE.DataTexture(data,C,C,THREE.RedFormat);mask.wrapS=mask.wrapT=THREE.RepeatWrapping;mask.minFilter=mask.magFilter=THREE.NearestFilter;mask.needsUpdate=true;
 const root=new THREE.Group(),U=[],make=(src,box,lo,hi)=>{const N=box*box,g=new THREE.InstancedBufferGeometry();g.index=src.index;for(const k of['position','normal'])g.setAttribute(k,src.attributes[k]);const a=new Float32Array(N*2);for(let i=0;i<N;i++){a[i*2]=i%box+.5;a[i*2+1]=(i/box|0)+.5}g.setAttribute('aG',new THREE.InstancedBufferAttribute(a,2));g.instanceCount=N;
  const u={uT:{value:0},uP:{value:new THREE.Vector2()},tMask:{value:mask}},mat=new THREE.MeshStandardMaterial({color:'#fff',side:THREE.DoubleSide,roughness:.82});U.push(u);
  mat.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=`attribute vec2 aG;uniform float uT;uniform vec2 uP;uniform sampler2D tMask;varying vec3 vG;float gh(vec2 p){return fract(sin(dot(p,vec2(12.99,78.23)))*43758.5);}float gn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(gh(i),gh(i+vec2(1,0)),f.x),mix(gh(i+vec2(0,1)),gh(i+vec2(1,1)),f.x),f.y);}\n`+s.vertexShader.replace('#include <begin_vertex>',`vec2 gp=mod(aG-uP,${box}.)-${(box/2).toFixed(1)}+uP;vec2 id=floor(gp);float q=gh(id),an=floor(q*4.)*1.5708,dd=distance(gp,uP);vec3 transformed=position;transformed.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*transformed.xz;transformed.xz+=gp;
   float on=step(.5,texture2D(tMask,transformed.xz/${(C*S).toFixed(1)}).r)*step(${lo.toFixed(1)},dd)*step(dd,${hi.toFixed(1)})*(1.-smoothstep(${(BOX/2-4).toFixed(1)},${(BOX/2).toFixed(1)},dd));float pl=gn(transformed.xz*.22),pf=gn(transformed.xz*1.7);transformed.y*=on*(.55+pl*.75+pf*.35);if(on<.5)transformed.y=-.2;
   transformed.x+=sin(uT*1.7+gp.x*.7+gp.y*.5)*position.y*position.y*1.6;vG=mix(mix(vec3(.075,.108,.030),vec3(.155,.185,.058),pf),vec3(.27,.225,.095),smoothstep(.50,.95,pl)*.65+step(.965,gh(floor(transformed.xz*90.)))*.5);vG*=.45+clamp(position.y*9.,0.,1.)*.85;`);s.fragmentShader='varying vec3 vG;\n'+s.fragmentShader.replace('#include <color_fragment>','diffuseColor.rgb=vG;')};mat.customProgramCacheKey=()=>'grass3'+box;
  const im=new THREE.Mesh(g,mat);im.frustumCulled=false;im.receiveShadow=true;root.add(im)};
 make(HI,NEAR*2+2,0,NEAR);make(LO,BOX,NEAR,99);scene.add(root);
 let cx=1e9,cz=1e9;const h=C/2,mod=v=>((v%C)+C)%C,set=(x,z)=>{data[mod(z)*C+mod(x)]=isGrass((x+.5)*S,(z+.5)*S)?255:0},queue=[];
 const tick=(x,z,t)=>{for(const u of U){u.uT.value=t;u.uP.value.set(x,z)}const nx=Math.floor(x/S),nz=Math.floor(z/S);if(Math.abs(nx-cx)>=h||Math.abs(nz-cz)>=h){cx=nx;cz=nz;queue.length=0;data.fill(0);for(let k=0;k<C;k++)queue.push([0,cz-h+(k%2?h+(k>>1):h-1-(k>>1)),cx-h])}
  else{while(cx!==nx){const d=Math.sign(nx-cx);cx+=d;queue.push([1,d>0?cx+h-1:cx-h,cz-h])}while(cz!==nz){const d=Math.sign(nz-cz);cz+=d;queue.push([0,d>0?cz+h-1:cz-h,cx-h])}}
  if(!queue.length)return;const q=performance.now();while(queue.length&&performance.now()-q<1.2){const[k,l,s0]=queue.shift();for(let i=0;i<C;i++)k?set(l,s0+i):set(s0+i,l)}mask.needsUpdate=true};tick.mesh=root;tick.mask=data;return tick}
/* ---- pets on the street and a small zoo ---- */
export function makeFauna(scene,spot,zooAt,walkOff=()=>5){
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
  for(let i=pets.length-1;i>=0;i--){const c=pets[i];if(Math.hypot(c.x-px,c.z-pz)>60){scene.remove(c.root);pets.splice(i,1)}else wander(c,dt,c.home)}
  if(pets.length<1&&R()<.0006){const q=spot(18,45);if(q){const c=animal(R()<.5?'dog':'cat'),a=Math.atan2(q.s.d-q.s.b,q.s.c-q.s.a),o=(walkOff(q)+1.4)*(R()<.5?-1:1);c.x=q.x-Math.sin(a)*o;c.z=q.z+Math.cos(a)*o;c.a=a;c.home=[c.x,c.z,1.1];scene.add(c.root);pets.push(c)}}}}}
