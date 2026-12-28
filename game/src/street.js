// Street litter everywhere, and the Kensington Avenue corridor as it looks in the drug crisis.
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
let K,R=Math.random;
export function setKensington(ll){const a=ll(-75.1340,39.9855),b=ll(-75.1085,40.0010);K=[a,b]}
export function inKensington(x,z){const[a,b]=K,dx=b[0]-a[0],dz=b[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz)));return Math.hypot(x-a[0]-dx*t,z-a[1]-dz*t)<520}
const mats=new Map(),std=(c,o={})=>{const k=c+JSON.stringify(o);return mats.get(k)||mats.set(k,new THREE.MeshStandardMaterial({color:c,roughness:.85,side:THREE.DoubleSide,...o})).get(k)};
let paper;const news=()=>{if(paper)return paper;const c=document.createElement('canvas');c.width=256;c.height=192;const k=c.getContext('2d');k.fillStyle='#d9d5c8';k.fillRect(0,0,256,192);k.fillStyle='#222';k.font='bold 30px Georgia';k.fillText('THE PHLY HERALD',8,32);k.fillRect(8,40,240,3);for(let y=54;y<186;y+=7)for(let x=8;x<240;x+=84)k.fillRect(x,y,40+R()*36,3);k.fillStyle='#777';k.fillRect(92,60,72,52);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return paper=new THREE.MeshStandardMaterial({map:t,roughness:1,side:THREE.DoubleSide})};
const BOX=new THREE.BoxGeometry(1,1,1),CYL=new THREE.CylinderGeometry(1,1,1,8),BALL=new THREE.IcosahedronGeometry(1,0),FLAT=new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),TENT=new THREE.CylinderGeometry(1,1,1,3,1).rotateZ(Math.PI/2).rotateX(Math.PI),TORUS=new THREE.TorusGeometry(1,.12,6,14);
export function chunkStreet(ch,segs,inside,rand,WID,zone={litter:1}){
 const parts=new Map(),put=(m,geo,x,y,z,sx,sy,sz,ry=0,rz=0)=>{const g=geo.index?geo.toNonIndexed():geo.clone();g.scale(sx,sy,sz);g.rotateZ(rz);g.rotateY(ry);g.translate(x,y,z);if(!parts.has(m))parts.set(m,[]);parts.get(m).push(g)};
 for(const s of segs){if(s.r.c===0)continue;const L=Math.hypot(s.c-s.a,s.d-s.b);if(!L||!inside((s.a+s.c)/2,(s.b+s.d)/2))continue;
  const ux=(s.c-s.a)/L,uz=(s.d-s.b)/L,w=WID[s.r.c]/2,at=(t,o)=>[s.a+ux*t-uz*o,s.b+uz*t+ux*o],ang=-Math.atan2(uz,ux),K_=inKensington(...at(L/2,0)),side=()=>rand()<.5?-1:1;
  for(let t=rand()*3;t<L;t+=((K_?.35:3.2)+rand()*(K_?.7:4))/Math.max(.12,zone.litter)*(K_?2:1)){const p=at(t,side()*(w-.5+rand()*3)),k=rand(),r=rand()*6.3,y=.075+rand()*.008;
   if(k<.14)put(news(),FLAT,p[0],y,p[1],.55,1,.4,r);
   else if(k<.34)put(std(['#b7bcc2','#b3251f','#1d5fa8','#2f7d3a'][rand()*4|0],{metalness:.7,roughness:.35}),CYL,p[0],.105,p[1],.033,.12,.033,r,Math.PI/2);
   else if(k<.52){put(std('#e8e8e4'),BOX,p[0],y+.012,p[1],.11,.016,.016,r);put(std('#f07d1a'),BOX,p[0]+Math.cos(r)*.068,y+.012,p[1]-Math.sin(r)*.068,.028,.024,.024,r);put(std('#c8ccd0',{metalness:1}),BOX,p[0]-Math.cos(r)*.08,y+.012,p[1]+Math.sin(r)*.08,.05,.005,.005,r)}
   else if(k<.64)put(std('#cfd6dc',{roughness:.3}),FLAT,p[0],y,p[1],.06,1,.05,r);
   else if(k<.8)put(std(['#e9e4d6','#d8c28f','#a9b4bd'][rand()*3|0]),BALL,p[0],.11,p[1],.08+rand()*.07,.05,.07+rand()*.06,r);
   else if(k<.9){put(std('#f1efe8'),CYL,p[0],.12,p[1],.04,.13,.04,r,Math.PI/2)}
   else put(std(rand()<.5?'#17181a':'#e6e6e2',{roughness:.4}),BALL,p[0],.18,p[1],.22+rand()*.15,.14,.2+rand()*.12,r)}
  if(!K_||s.r.c<2&&rand()<.5)continue;
  for(let t=6+rand()*8;t<L-4;t+=9+rand()*16){const sd=side(),p=at(t,sd*(w+1.9)),k=rand();
   if(k<.3){const col=std(['#2d4f7c','#4d5a3a','#7a3030','#55565a','#2b2c30'][rand()*5|0]);put(col,TENT,p[0],.45,p[1],1.9,.9,.95,ang);put(std('#6b5a3e'),FLAT,p[0],.08,p[1],2.6,1,1.7,ang);ch.posts.push([p[0],p[1],.8])}
   else if(k<.45){const m=std('#9aa0a6',{metalness:.8,roughness:.35});for(let i=0;i<=5;i++){for(const o of[-.28,.28])put(m,BOX,p[0]+ux*(i*.16-.4)-uz*o,.7,p[1]+uz*(i*.16-.4)+ux*o,.02,.45,.02,ang)}for(const y of[.48,.92])for(const o of[-.28,.28])put(m,BOX,p[0]-uz*o,y,p[1]+ux*o,.86,.025,.025,ang);for(const[f,o]of[[-.35,-.25],[.35,-.25],[-.35,.25],[.35,.25]])put(std('#222'),TORUS,p[0]+ux*f-uz*o,.1,p[1]+uz*f+ux*o,.08,.08,.08,ang);for(let i=0;i<4;i++)put(std('#1b1c1f',{roughness:.4}),BALL,p[0]+ux*(rand()*.6-.3),.75+rand()*.15,p[1]+uz*(rand()*.6-.3),.22,.18,.2,rand()*6);ch.posts.push([p[0],p[1],.5])}
   else if(k<.75){for(let i=0;i<5+rand()*7;i++)put(std(rand()<.6?'#8d7553':'#17181a'),rand()<.6?BOX:BALL,p[0]+rand()*1.6-.8,.12+rand()*.15,p[1]+rand()*1.6-.8,.2+rand()*.4,.1+rand()*.3,.2+rand()*.3,rand()*6,rand()*.5)}}}
 for(const[m,l]of parts){const o=new THREE.Mesh(mergeGeometries(l),m);o.receiveShadow=true;ch.group.add(o)}}
/* ---- people nodding off: bent at the waist, barely moving; scenery only, not targets ---- */
const list=[],q=new THREE.Quaternion(),pq=new THREE.Quaternion(),axis=new THREE.Vector3();
import {releaseHuman} from './avatar.js';
export function nodders(dt,now,P,scene,spot,makeHuman,animate,WID){
 for(let i=list.length-1;i>=0;i--){const n=list[i];if(Math.hypot(n.x-P.x,n.z-P.z)>70){releaseHuman(n.h);list.splice(i,1)}}
 if(list.length<9&&inKensington(P.x,P.z)&&R()<.2){const s=spot(7,40);if(s){const a=Math.atan2(s.s.d-s.s.b,s.s.c-s.s.a),o=(WID[s.s.r.c]/2+1.2+R()*1.3)*(R()<.5?-1:1),h=makeHuman(),x=s.x-Math.sin(a)*o,z=s.z+Math.cos(a)*o;
  if(inKensington(x,z)&&!list.some(n=>Math.hypot(n.x-x,n.z-z)<1.5)){const n={h,x,z,a:R()*6.3,deep:.6+R()*.45,t:R()*9};h.root.position.set(x,0,z);h.root.rotation.y=-n.a;scene.add(h.root);list.push(n)}}}
 for(const n of list){animate(n.h,dt*.15,'idle',0);n.h.root.updateMatrixWorld(true);
  const k=n.deep*(.85+.15*Math.sin(now*.35+n.t));axis.set(Math.sin(n.a),0,-Math.cos(n.a));
  for(const[name,ang]of[['Spine',.6],['Spine1',.55],['Spine2',.3],['Head',.35]]){const b=n.h.bone(name);if(!b)continue;b.parent.getWorldQuaternion(pq);q.setFromAxisAngle(axis,ang*k*1.1);b.quaternion.premultiply(pq.clone().invert().multiply(q).multiply(pq));b.updateMatrixWorld(true)}}}
