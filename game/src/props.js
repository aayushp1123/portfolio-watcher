// Street furniture, graffiti, wires, billboards, construction and service vehicles. All signs and art are original.
import * as THREE from 'three';
import {loadGLB} from './merge.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {instances} from './assets.js';
import {stand} from './loose.js';
import {model as kitModel,KIT} from './kit.js';
import {highRoad} from './places3d.js';
const S={},BOX=new THREE.BoxGeometry(1,1,1),CYL=new THREE.CylinderGeometry(1,1,1,10),BALL=new THREE.IcosahedronGeometry(1,1),R=Math.random;
export async function loadProps(){
 await Promise.all(Object.entries({can:['metal_trash_can',1.05],bag:['trashbag',.6],cam:['security_camera_01',.35],ac:['exterior_aircon_unit',1.1],barrier:['concrete_road_barrier',.9],chair:['plastic_monobloc_chair_01',.85]}).map(async([k,[n,h]])=>{
  const s=(await loadGLB(`m/${n}.glb`)).scene;s.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(s),c=b.getCenter(new THREE.Vector3()),f=h/(b.max.y-b.min.y),parts=[];
  s.traverse(o=>{if(!o.isMesh)return;const g=o.geometry.clone().applyMatrix4(o.matrixWorld);g.translate(-c.x,-b.min.y,-c.z);g.scale(f,f,f);parts.push([g,o.material])});S[k]={parts}}))}
const mats={},M=(c,o={})=>mats[c+JSON.stringify(o)]||=new THREE.MeshStandardMaterial({color:c,roughness:.8,...o});
function art(w,h,draw,o={}){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return new THREE.MeshStandardMaterial({map:t,roughness:.7,...o})}
const words=(txt,bg,fg,w=512,h=256,size=70)=>art(w,h,k=>{k.fillStyle=bg;k.fillRect(0,0,w,h);k.strokeStyle=fg;k.lineWidth=h*.022;k.beginPath();k.roundRect(h*.035,h*.035,w-h*.07,h-h*.07,h*.09);k.stroke();k.fillStyle=fg;k.font=`bold ${size}px system-ui`;k.textAlign='center';k.textBaseline='middle';const l=txt.split('|');l.forEach((s,i)=>k.fillText(s,w/2,h/2+(i-(l.length-1)/2)*size*1.15,w-24))},{side:THREE.DoubleSide});
let G,B,T,SG;
function init(){
 G=['JAWN','215 LIFE','DIZZY','SOUTHSIDE','WOODER','YERP','MOTTO','KAZ'].map((t,i)=>art(512,256,k=>{k.clearRect(0,0,512,256);k.font=`italic 900 ${t.length>6?84:120}px Impact,system-ui`;k.textAlign='center';k.textBaseline='middle';k.lineJoin='round';k.translate(256,128);k.rotate((i%3-1)*.08);
  k.lineWidth=22;k.strokeStyle='#111';k.strokeText(t,0,0);k.lineWidth=9;k.strokeStyle='#fff';k.strokeText(t,0,0);const gr=k.createLinearGradient(0,-60,0,60),h=i*47;gr.addColorStop(0,`hsl(${h},90%,62%)`);gr.addColorStop(1,`hsl(${h+70},90%,45%)`);k.fillStyle=gr;k.fillText(t,0,0);
  for(let j=0;j<16;j++){k.fillStyle=`hsl(${h+70},90%,45%)`;k.fillRect(-200+R()*400,35,3,20+R()*60)}},{transparent:true,alphaTest:.1,polygonOffset:true,polygonOffsetFactor:-2}));
 B=[['HUNGRY, HON?|DOUBLE WIT STEAKS','#7a1f16','#ffd45a'],['BROAD ST. MOTORS|NO CREDIT? NO JAWN.','#10253f','#ffffff'],['SCHUYLKILL ZOO|COME SEE THE ZEBRAS','#1f4d2b','#fff3c4'],['STAY WOODERED|WOODER ICE','#0f6f7a','#ffffff'],['DELCO INJURY LAW|WE FIGHT. YOU REST.','#e9e4d8','#111111'],['LIBERTY FIZZ|TASTE THE CRACK','#3b1f5c','#ffdd55']].map(([t,a,b])=>words(t,a,b,768,320,70));
 T=[['STOP','#b3151b','#fff',256,256,84],['SPEED|LIMIT|25','#f4f4f0','#111',256,300,70],['ONE WAY  ➜','#111','#fff',384,128,56],['NO PARKING|ANY TIME','#f4f4f0','#b3151b',256,300,46],['95|SOUTH','#1b3f8b','#fff',256,256,84],['676|WEST','#1b3f8b','#fff',256,256,84],['EXIT 22|CENTER CITY','#0d5a37','#fff',768,256,80]].map(a=>words(...a));
 SG=M('#1b1b1f')}
export function chunkProps(ch,segs,inside,rand,WID,onRoad){
 G||init();const lists={can:[],bag:[],chair:[],barrier:[],cam:[],ac:[],cone:[],barrel:[],saw:[],news:[],crate:[],sign:[]},hw={hw_barrier:[],hw_lamp:[],hw_gantry:[]},g=ch.group,parts=new Map();
 const put=(mat,geo,x,y,z,sx,sy,sz,ry=0,rz=0)=>{const q=geo.index?geo.toNonIndexed():geo.clone();q.scale(sx,sy,sz);q.rotateZ(rz);q.rotateY(ry);q.translate(x,y,z);if(!parts.has(mat))parts.set(mat,[]);parts.get(mat).push(q)};
 const plane=(m,w,h,x,y,z,ry)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(x,y,z);o.rotation.y=ry;g.add(o);return o};
 for(const s of segs){const L=Math.hypot(s.c-s.a,s.d-s.b);if(!L||!inside((s.a+s.c)/2,(s.b+s.d)/2))continue;
  const ux=(s.c-s.a)/L,uz=(s.d-s.b)/L,nx=-uz,nz=ux,w=WID[s.r.c]/2,at=(t,o)=>[s.a+ux*t+nx*o,s.b+uz*t+nz*o],ang=-Math.atan2(uz,ux),face=Math.atan2(-ux,-uz),side=()=>rand()<.5?-1:1;
  if(s.r.c===0){ // highway: median barriers, tall lamps, shields
   const high=p=>highRoad(p[0],p[1],0);
   for(let t=1.55;t<L;t+=3.06){const p=at(t,0);if(!high(p))hw.hw_barrier.push([p[0],0,p[1],ang,1])}
   for(let t=10;t<L;t+=32){const p=at(t,w+.8);if(!high(p)){hw.hw_lamp.push([p[0],0,p[1],Math.atan2(-nx,-nz),1]);ch.posts?.push([p[0],p[1],.2])}}
   if(L>30&&rand()<.3){const p=at(L/2,0);if(!high(p)){hw.hw_gantry.push([p[0],0,p[1],face,1]);for(const[m,sw,sh,o,y]of[[T[6],6,2,0,6.7],[T[rand()<.5?4:5],1.5,1.5,4.3,6.75]])plane(m,sw,sh,p[0]+nx*o-ux*.655,y,p[1]+nz*o-uz*.655,face)}}
   continue}
  for(let t=6+rand()*20;t<L-3;t+=18+rand()*30){const sd=side(),p=at(t,sd*(w+2.1)),k=rand();
   if(k<.3){lists.can.push([p[0],0,p[1],rand()*6,1]);for(let i=0;i<rand()*4;i++)lists.bag.push([p[0]+ux*(.6+rand()),0,p[1]+uz*(.6+rand()),rand()*6,.8+rand()*.4]);}
   else if(k<.37)lists.news.push([p[0],0,p[1],face+(sd>0?Math.PI/2:-Math.PI/2),1]);
   else if(k<.45){lists.chair.push([p[0],0,p[1],rand()*6,1]);if(rand()<.5)lists.chair.push([p[0]+ux*.8,0,p[1]+uz*.8,rand()*6,1])}
   else if(k<.52)for(let i=0;i<1+rand()*3;i++)lists.crate.push([p[0]+ux*i*.6,0,p[1]+uz*i*.6,ang+rand()*.3,1]);
   else if(k<.60&&s.r.c<4)lists.sign.push([p[0],0,p[1],face+(rand()<.5?0:Math.PI),1]);
   else if(k<.66)for(let i=0;i<3+rand()*3;i++){const q=at(t+i*1.7,sd*(w-.9));(rand()<.6?lists.cone:lists.barrel).push([q[0],.05,q[1],rand()*6,1])}
   }
  if(s.r.c>=3&&L>20&&rand()<.5){ // cable lines across the block, sometimes with sneakers
   const t=L*(.2+rand()*.6),a=at(t,-w-1),b=at(t+rand()*6-3,w+1),len=Math.hypot(b[0]-a[0],b[1]-a[1]),ry=-Math.atan2(b[1]-a[1],b[0]-a[0]);
   for(const o of[0,.25,.5])put(SG,BOX,(a[0]+b[0])/2,6.6+o,(a[1]+b[1])/2,len,.018,.018,ry);
   for(const e of[a,b])put(M('#4a382a'),CYL,e[0],3.7,e[1],.12,7.4,.12);
   if(rand()<.45){const k=.3+rand()*.4,x=a[0]+(b[0]-a[0])*k,z=a[1]+(b[1]-a[1])*k;for(const d of[-.11,.13]){put(M('#ddd'),BOX,x+d,6.2+d*.4,z,.015,.75,.015,0,d);put(M(rand()<.5?'#c23b30':'#e9e9e9'),BOX,x+d*1.6,5.8+d*.5,z,.14,.13,.3,rand()*6,d*3);put(M('#222'),BOX,x+d*1.6,5.73+d*.5,z,.15,.04,.31,rand()*6,d*3)}}}
  if(s.r.c<=2&&s.r.c>0&&L>25&&rand()<.09){const sd=side(),p=at(L/2,sd*(w+4.5));for(const o of[-2.2,2.2])put(M('#555a60',{metalness:.6}),CYL,p[0]+ux*o,3,p[1]+uz*o,.14,6,.14);plane(B[rand()*B.length|0],6.6,2.75,p[0],7.2,p[1],Math.atan2(-nx*sd,-nz*sd));put(SG,BOX,p[0]+nx*sd*.08,7.2,p[1]+nz*sd*.08,6.8,2.9,.08,ang)}
  if(rand()<.035&&L>20){const sd=side(),p=at(L/2,sd*(w+13));if(inside(...p)&&![-11,-6,0,6,11].some(f=>[-7,0,7].some(l=>{const c=Math.cos(ang),q=Math.sin(ang),x=p[0]+c*f+q*l,z=p[1]-q*f+c*l;return onRoad(x,z,3.4)||ch.faces.some(w=>Math.hypot((w.a[0]+w.b[0])/2-x,(w.a[1]+w.b[1])/2-z)<5)})))site(put,p,ang,rand,ch)}}
 for(const w of ch.walls){const[a,b]=w,dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz);if(L<3.2)continue;
  const mx=a[0]+dx/2,mz=a[1]+dz/2;if(onRoad(mx,mz,10)||!onRoad(mx,mz,26))continue;const out=ch.sign(a,b),ry=Math.atan2(out[0],out[1]),k=rand();
  if(k<.035)plane(G[rand()*G.length|0],Math.min(L-.4,3.8),1.9,mx+out[0]*.07,1.25,mz+out[1]*.07,ry);
  else if(k<.07)put(M('#4b4f55',{metalness:.8,roughness:.4}),CYL,a[0]+dx*.06+out[0]*.1,3,a[1]+dz*.06+out[1]*.1,.07,6,.07);
  else if(k<.09)lists.cam.push([mx+out[0]*.18,3.2,mz+out[1]*.18,ry,1]);
  else if(k<.11)lists.ac.push([mx+out[0]*.3,3.6,mz+out[1]*.3,ry,.8])}
 for(const[k,l]of Object.entries(lists))if(l.length){const n={can:'b_can',bag:'l_bag',chair:'b_chair',cone:'b_cone',barrel:'b_barrel',saw:'b_saw',news:'b_news',crate:'b_crate',sign:'b_sign'}[k];if(n)stand(ch,g,n,l);else g.add(instances(S[k],l,false))}
 for(const k in hw)if(hw[k].length)g.add(instances(KIT[k],hw[k],true));
 for(const[m,l]of parts){const o=new THREE.Mesh(mergeGeometries(l),m);o.castShadow=o.receiveShadow=true;g.add(o)}}
const WHEEL=new THREE.CylinderGeometry(.55,.55,.35,14).rotateX(Math.PI/2);
function rig(p,ang){const c=Math.cos(ang),s=Math.sin(ang);return(f,l)=>[p[0]+c*f+s*l,p[1]-s*f+c*l]}
function garbageTruck(put,p,ang){const at=rig(p,ang),box=(m,f,y,l,sx,sy,sz)=>{const q=at(f,l);put(m,BOX,q[0],y,q[1],sx,sy,sz,ang)};
 box(M('#2c6e49',{metalness:.3}),-.9,2,0,4.6,2.3,2.4);box(M('#d9dde0'),2.6,1.7,0,1.9,2,2.35);box(M('#0f1720',{metalness:.8,roughness:.1}),3.2,2.25,0,.75,.8,2.4);box(M('#20241f'),-3.5,1.5,0,.6,1.6,2.3);box(M('#111'),0,.75,0,7,.3,2);box(M('#ff9d00',{emissive:'#7a4a00'}),2.6,2.85,0,.3,.18,.9);
 for(const f of[-2.3,-.9,2.6])for(const l of[-1.1,1.1]){const q=at(f,l);put(M('#111'),WHEEL,q[0],.55,q[1],1,1,1,ang)}}
function site(put,p,ang,rand,ch){const at=rig(p,ang),concrete=M('#a8a49c'),steel=M('#8a4b2a',{metalness:.5}),yellow=M('#e8a914',{metalness:.2}),box=(m,f,y,l,sx,sy,sz,rz=0)=>{const q=at(f,l);put(m,BOX,q[0],y,q[1],sx,sy,sz,ang,rz)};
 /* steel frame going up, deck by deck */
 const floors=3+rand()*4|0;for(let i=0;i<=floors;i++){box(concrete,-1,i*3.4+.15,-1,12,.3,8);for(const l of[-4.9,2.9])box(steel,-1,i*3.4-.2,l,12,.4,.2);for(const f of[-6.8,-1,4.8])box(steel,f,i*3.4-.2,-1,.2,.4,8)}for(const f of[-6.8,-1,4.8])for(const l of[-4.8,2.8]){box(steel,f,(floors+1)*1.7,l,.09,(floors+1)*3.4,.30);for(const e of[-.15,.15])box(steel,f+e,(floors+1)*1.7,l,.03,(floors+1)*3.4,.32)}
 const h=floors*3.4+16;for(const[f,l]of[[7.6,-.6],[8.8,-.6],[7.6,.6],[8.8,.6]])box(yellow,f,h/2,l,.14,h,.14);for(let y=1;y<h;y+=1.6){box(yellow,8.2,y,-.6,1.7,.08,.08,.8);box(yellow,8.2,y,.6,1.7,.08,.08,-.8)}for(let f=-9;f<14;f+=1.2){box(yellow,f,h+.5,0,1.5,.07,.07,.8);box(yellow,f,h+.5,0,1.5,.07,.07,-.8)}for(const y of[0,1])box(yellow,2,h+y,y?0:-.5,24,.12,.12);box(yellow,2,h,.5,24,.12,.12);box(concrete,11.8,h-.5,0,2.4,1,1.2);box(M('#111'),-5,h-4,0,.03,8,.03);box(steel,-5,h-8.2,0,3.4,.3,.2);
 const g=ch.group,set=(k,f,l,r)=>{const q=at(f,l);g.add(Object.assign(kitModel(k),{}));const o=g.children[g.children.length-1];o.position.set(q[0],.04,q[1]);o.rotation.y=ang+r;return q};
 const a=set('b_digger',-3.5,6.6,.25),b=set('b_dumpster',4,6.4,.05),c=set('b_container',-9.4,-1.5,Math.PI/2);for(const[q,r]of[[a,1.9],[b,1.8],[c,1.9]])ch.posts.push([q[0],q[1],r]);ch.site=[...(ch.site||[]),at(0,4.6)];
 const l1=[],l2=[],l3=[];for(let f=-10;f<=9;f+=2.1){const q=at(f,9.2);(((f*10)|0)%3?l1:l2).push([q[0],0,q[1],ang,1])}for(let i=0;i<5;i++){const q=at(8+rand()*1.5,4+rand()*4);l3.push([q[0],0,q[1],rand()*6,1])}stand(ch,g,'b_saw',l1);stand(ch,g,'b_barrel',l2);stand(ch,g,'b_cone',l3);
 const w=[at(-7.2,-5.2),at(5.2,-5.2),at(5.2,3.2),at(-7.2,3.2)];for(let i=0;i<4;i++)ch.walls.push([w[i],w[(i+1)%4]])}
/* an original transit bus: teal and cream with a gold stripe */
export function bus(){const g=new THREE.Group(),m=(mat,x,y,z,sx,sy,sz)=>{const o=new THREE.Mesh(BOX,mat);o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.castShadow=o.receiveShadow=true;g.add(o)};
 const teal=M('#0f766e',{metalness:.4,roughness:.35}),cream=M('#f1ead6',{metalness:.3,roughness:.4}),dark=M('#10161d',{metalness:.8,roughness:.08});
 m(cream,0,2.55,0,11,.9,2.55);m(teal,0,1.05,0,11,1.1,2.6);m(M('#d8a72a',{metalness:.5}),0,1.65,0,11.04,.12,2.62);m(dark,0,2.05,0,10.6,.75,2.58);m(dark,5.5,2,0,.06,1.6,2.35);m(cream,0,3.1,0,7,.25,2);
 for(let x=-4.6;x<5;x+=1.5)m(cream,x,2.05,0,.1,.75,2.6);for(const s of[-1,1]){m(M('#fff7cf',{emissive:'#554a20'}),5.52,.9,s*.9,.05,.2,.35);m(M('#b3151b'),-5.52,.9,s*1,.05,.3,.2)}
 for(const x of[-3.4,3.6])for(const z of[-1.2,1.2]){const w=new THREE.Mesh(WHEEL,M('#111'));w.position.set(x,.55,z);g.add(w)}
 const sm=words('42  CITY HALL · PHLY TRANSIT','#111','#ffb000',768,96,44);const s=new THREE.Mesh(new THREE.PlaneGeometry(2.2,.28),sm);s.position.set(5.54,2.85,0);s.rotation.y=Math.PI/2;g.add(s);
 for(const z of[-1.31,1.31]){const t=new THREE.Mesh(new THREE.PlaneGeometry(3,.4),words('PHLY TRANSIT','#0f766e','#f1ead6',768,96,64));t.position.set(-1,1.05,z);t.rotation.y=z<0?Math.PI:0;g.add(t)}
 return g}
