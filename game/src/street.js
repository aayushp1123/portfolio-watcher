// Street litter everywhere, and the Kensington Avenue corridor as it looks in the drug crisis.
import * as THREE from 'three';
import {mergeSteps} from './merge.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {KIT} from './kit.js';
import {fold} from './body.js';
let K,R=Math.random;
/* packed parts back to plain numbers so many can be joined */
const flatAttr=g=>{for(const n of['position','normal']){const a=g.attributes[n];if(a.array instanceof Float32Array&&!a.isInterleavedBufferAttribute)continue;const o=new Float32Array(a.count*3);for(let i=0;i<a.count;i++){o[i*3]=a.getX(i);o[i*3+1]=a.getY(i);o[i*3+2]=a.getZ(i)}g.setAttribute(n,new THREE.BufferAttribute(o,3))}return g};
export function setKensington(ll){const a=ll(-75.1340,39.9855),b=ll(-75.1085,40.0010);K=[a,b]}
export function inKensington(x,z){const[a,b]=K,dx=b[0]-a[0],dz=b[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz)));return Math.hypot(x-a[0]-dx*t,z-a[1]-dz*t)<520}
const mats=new Map(),std=(c,o={})=>{const k=c+JSON.stringify(o);return mats.get(k)||mats.set(k,new THREE.MeshStandardMaterial({color:c,roughness:.85,side:THREE.DoubleSide,...o})).get(k)};
let paper;const news=()=>{if(paper)return paper;const c=document.createElement('canvas');c.width=256;c.height=192;const k=c.getContext('2d');k.fillStyle='#d9d5c8';k.fillRect(0,0,256,192);k.fillStyle='#222';k.font='bold 30px Georgia';k.fillText('THE PHLY HERALD',8,32);k.fillRect(8,40,240,3);for(let y=54;y<186;y+=7)for(let x=8;x<240;x+=84)k.fillRect(x,y,40+R()*36,3);k.fillStyle='#777';k.fillRect(92,60,72,52);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return paper=new THREE.MeshStandardMaterial({map:t,roughness:1,side:THREE.DoubleSide})};
const BOX=new THREE.BoxGeometry(1,1,1),CYL=new THREE.CylinderGeometry(1,1,1,8),BALL=new THREE.IcosahedronGeometry(1,0),FLAT=new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),TENT=new THREE.CylinderGeometry(1,1,1,3,1).rotateZ(Math.PI/2).rotateX(Math.PI),TORUS=new THREE.TorusGeometry(1,.12,6,14);
export function* chunkStreet(ch,segs,inside,rand,WID,zone={litter:1}){
 const parts=new Map(),put=(m,geo,x,y,z,sx,sy,sz,ry=0,rz=0)=>{const g=geo.index?geo.toNonIndexed():geo.clone();g.deleteAttribute('uv2');g.scale(sx,sy,sz);g.rotateZ(rz);g.rotateY(ry);g.translate(x,y,z);if(!parts.has(m))parts.set(m,[]);parts.get(m).push(g)};
 const kit=(n,x,y,z,ry,k=1,tint)=>{for(const[g0,m0]of KIT[n]?.parts||[]){const g=g0.index?g0.toNonIndexed():g0.clone(),c=new THREE.BufferGeometry();for(const a of['position','normal'])c.setAttribute(a,g.attributes[a]);const f=flatAttr(c);f.scale(k,k,k);f.rotateY(ry);f.translate(x,y,z);const m=tint&&m0.name==='domeb'?std(tint):m0;let l=parts.get(m);if(!l)parts.set(m,l=[]);l.push(f)}};
 let n_=0;for(const s of segs){if(s.r.c===0)continue;const L=Math.hypot(s.c-s.a,s.d-s.b);if(!L||!inside((s.a+s.c)/2,(s.b+s.d)/2))continue;yield;
  const ux=(s.c-s.a)/L,uz=(s.d-s.b)/L,w=WID[s.r.c]/2,at=(t,o)=>[s.a+ux*t-uz*o,s.b+uz*t+ux*o],ang=-Math.atan2(uz,ux),K_=inKensington(...at(L/2,0)),side=()=>rand()<.5?-1:1;
  for(let t=rand()*3;t<L;t+=((K_?.35:3.2)+rand()*(K_?.7:4))/Math.max(.12,zone.litter)*(K_?2:1)){if(++n_%5===0)yield;const p=at(t,side()*(w-.5+rand()*3)),k=rand(),r=rand()*6.3,y=.062;
   if(k<.12)put(news(),FLAT,p[0],y+.012,p[1],.55,1,.4,r);
   else if(k<.32)kit(rand()<.5?'l_can':'l_canb',p[0],y,p[1],r);
   else if(k<(K_?.52:.35))kit('l_needle',p[0],y,p[1],r);
   else if(k<.55)kit('l_wrap',p[0],y,p[1],r,.7+rand()*.6);
   else if(k<.76)kit('l_paper',p[0],y,p[1],r,.7+rand()*.7);
   else if(k<.88)kit('l_cup',p[0],y,p[1],r);
   else if(k<.96)kit('l_sack',p[0],y,p[1],r,.8+rand()*.5);
   else kit('l_bag',p[0],y,p[1],r,.55+rand()*.35)}
  if(!K_||s.r.c<2&&rand()<.5)continue;
  for(let t=6+rand()*8;t<L-4;t+=9+rand()*16){yield;const sd=side(),p=at(t,sd*(w+1.9)),k=rand();
   if(k<.3){kit('l_tent',p[0],.05,p[1],ang+(rand()<.5?0:Math.PI)+rand()*.2,1,['#2d4f7c','#4d5a3a','#7a3030','#55565a','#8a6a2c'][rand()*5|0]);ch.posts.push([p[0],p[1],1])}
   else if(k<.45){kit('i_cart',p[0],.05,p[1],ang+rand());kit('l_bag',p[0],.42,p[1],rand()*6,.8);ch.posts.push([p[0],p[1],.5])}
   else if(k<.8){for(let i=0;i<2+rand()*3;i++)kit(rand()<.55?'l_box':'l_bag',p[0]+rand()*1.6-.8,.05+i*.004,p[1]+rand()*1.6-.8,rand()*6,.8+rand()*.4)}}}
 for(const[m,l]of parts){yield;const o=new THREE.Mesh(yield*mergeSteps(l),m);o.receiveShadow=true;ch.group.add(o)}}
/* ---- people nodding off: bent at the waist, barely moving; scenery only, not targets ---- */
const list=[],q=new THREE.Quaternion(),pq=new THREE.Quaternion(),axis=new THREE.Vector3();
import {releaseHuman} from './avatar.js';
export function nodders(dt,now,P,scene,spot,makeHuman,animate,WID){
 for(let i=list.length-1;i>=0;i--){const n=list[i];if(Math.hypot(n.x-P.x,n.z-P.z)>70){releaseHuman(n.h);list.splice(i,1)}}
 if(list.length<9&&inKensington(P.x,P.z)&&R()<.2){const s=spot(7,40);if(s){const a=Math.atan2(s.s.d-s.s.b,s.s.c-s.s.a),o=(WID[s.s.r.c]/2+1.2+R()*1.3)*(R()<.5?-1:1),h=makeHuman(),x=s.x-Math.sin(a)*o,z=s.z+Math.cos(a)*o;
  if(inKensington(x,z)&&!list.some(n=>Math.hypot(n.x-x,n.z-z)<1.5)){const n={h,x,z,a:R()*6.3,deep:R()<.75?.86+R()*.2:.45+R()*.3,t:R()*9};h.root.position.set(x,0,z);h.root.rotation.y=-n.a;scene.add(h.root);list.push(n)}}}
 for(const n of list){const k=Math.min(1.06,n.deep*(.94+.06*Math.sin(now*.35+n.t)));n.h.pose=h=>fold(h,k,Math.sin(now*.5+n.t));animate(n.h,dt*.15,'idle',0)}}
