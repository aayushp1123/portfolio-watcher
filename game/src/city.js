// Ground scans, infill rowhomes, monuments and waterfront, people extras, smoothness.
import * as THREE from 'three';
import {loadGLB} from './merge.js';
import {instances,group} from './assets.js';
import {deep,worn} from './fx.js';
const BOX=new THREE.BoxGeometry(1,1,1),CYL=new THREE.CylinderGeometry(1,1,1,16),R=Math.random,S={};
export async function loadCity(){
 await Promise.all(Object.entries({gothic:['gothic_statue',3.4],bust:['marble_bust_01',1],horse:['horse_statue_01',5],lion:['lion_head',1.5],flower:['flower_gazania',.45],pot:['potted_plant_04',.8],laptop:['classic_laptop',.24],wine:['wine_bottles_01',.35],bananas:['bananas',.18]}).map(async([k,[n,h]])=>{
  const s=(await loadGLB(`m/${n}.glb`)).scene;s.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(s),c=b.getCenter(new THREE.Vector3()),f=h/(b.max.y-b.min.y),parts=[];
  s.traverse(o=>{if(!o.isMesh)return;const g=o.geometry.clone().applyMatrix4(o.matrixWorld);g.translate(-c.x,-b.min.y,-c.z);g.scale(f,f,f);const m=o.material;if(m.transparent){m.transparent=false;m.alphaTest=.4}parts.push([g,m])});S[k]={parts}}))}
/* ---- photo ground ---- */
function slabHeight(map){const c=document.createElement('canvas');c.width=c.height=256;const k=c.getContext('2d');k.drawImage(map.image,0,0,256,256);const d=k.getImageData(0,0,256,256),q=d.data;for(let i=0;i<q.length;i+=4){const v=Math.max(0,Math.min(255,(q[i]-60)*2.2));q[i]=q[i+1]=q[i+2]=v}k.putImageData(d,0,0);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;return t}
export function groundScans(M){
 const L=new THREE.TextureLoader(),t=(n,srgb,rep=1)=>{const x=L.load(`m/${n}.jpg`);x.wrapS=x.wrapT=THREE.RepeatWrapping;x.anisotropy=16;x.repeat.set(rep,rep);if(srgb)x.colorSpace=THREE.SRGBColorSpace;return x};
 const set=(m,n,color,rep,ns=1)=>{m.map=t(n+'_diff',1,rep);m.bumpMap=null;m.normalMap=t(n+'_nor_gl',0,rep);m.normalScale.set(ns,ns);m.color.set(color);m.needsUpdate=true};
 set(M.road,'road','#d2cabd',1,1.2);const slabs=M.walk.map;M.walk.normalMap=t('walk_nor_gl',0,2);M.walk.bumpMap=null;M.walk.map=slabs;M.walk.color.set('#fff');M.walk.needsUpdate=true;deep(M.walk,slabHeight(slabs),1.8);set(M.ground,'paving','#b5aba0',1.6,1.3);set(M.grass,'grass','#cdc793',2.5,1.4);
 const ht=(n,rep)=>{const x=t(n,0,rep);return x};deep(M.road,ht('road_disp',1),2.2);deep(M.ground,ht('paving_disp',1.6),4.5,30);deep(M.grass,ht('grass_disp',2.5),5,18);
 worn(M.road,'#8a7258',.45,.30);worn(M.ground,'#8d7759',.4,.2);worn(M.walk,'#94836a',.35,.16);worn(M.grass,'#9a8148',.42,.12);M.dirt=new THREE.MeshStandardMaterial({roughness:1});set(M.dirt,'dirt','#cfc2ae',1.5,1.4)}
const inRing=(x,z,p)=>{let c=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const a=p[i],b=p[j];if((a[1]>z)!==(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
/* ---- rowhomes on any empty frontage ---- */
export function* infill(cx,cz,CH,segs,inside,rand,WID,blds,onAsphalt,blocked,building,ch,bt,flat,M){
 const near=[];for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)near.push(...blds.get((cx+i)*65536+cz+j)||[]);
 const placed=[];
 let work=0;for(const s of segs){if(s.r.c<2)continue;yield;const L=Math.hypot(s.c-s.a,s.d-s.b);if(L<14||!inside((s.a+s.c)/2,(s.b+s.d)/2))continue;
  const ux=(s.c-s.a)/L,uz=(s.d-s.b)/L,w=WID[s.r.c]/2;
  for(const side of[-1,1]){const nx=-uz*side,nz=ux*side,tall=rand()<.4;
   for(let t=6;t<L-9;){if(++work%10===0)yield;const W=4.4+rand()*1.3,D=8+rand()*3,o0=w+4.1,at=(a,o)=>[s.a+ux*a+nx*o,s.b+uz*a+nz*o];
    const pts=[at(t,o0),at(t+W,o0),at(t+W,o0+D),at(t,o0+D)],mid=at(t+W/2,o0+D/2),probe=[...pts,mid,at(t+W/2,o0),at(t+W/2,o0+D)];t+=W+.04;
    if(placed.some(p=>Math.hypot(p[0]-mid[0],p[1]-mid[1])<(p[2]+W/2)*.92))continue;
    if(probe.some(q=>onAsphalt(q[0],q[1],3)||blocked(q[0],q[1])))continue;
    if(near.some(B=>Math.hypot(B.cx-mid[0],B.cz-mid[1])<60&&(probe.some(q=>inRing(q[0],q[1],B.pts))||B.pts.some(q=>inRing(q[0],q[1],pts)))))continue;
    // and never in front of, or tight behind, a real building
    const clear=[at(t-W+.1,o0-1.6),at(t-.14,o0-1.6),at(t-.14,o0+D+1.4),at(t-W+.1,o0+D+1.4)];
    if(near.some(B=>Math.hypot(B.cx-mid[0],B.cz-mid[1])<70&&B.pts.some((p,i)=>{const q=B.pts[(i+1)%B.pts.length],n=Math.ceil(Math.hypot(q[0]-p[0],q[1]-p[1])/.9);for(let k=0;k<n;k++)if(inRing(p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n,clear))return true;return false})))continue;
    // only fill gaps inside blocks that are really built up
    let around=0;for(const B of near)if(Math.hypot(B.cx-mid[0],B.cz-mid[1])<38&&++around>5)break;if(around<=5)continue;
    placed.push([mid[0],mid[1],Math.max(W,D)/2]);
    if(rand()<(blocked.zone?.(mid[0],mid[1])??.07)){flat.flat(M.dirt,...pts,.035,3);for(let i=0;i<4;i++){const p=at(t-rand()*W,o0+rand()*D);ch.weeds.push([p[0],0,p[1],rand()*6,.4+rand()*.9])}continue}
    const h=(tall?9.4:6.4)+(rand()<.15?.8:0);
    building({h,pts,cx:mid[0],cz:mid[1],row:true},ch,bt,rand);
    const ang=-Math.atan2(uz,ux),front=at(t-W/2,o0-.45);
    bt.geo(M.dark,BOX,at(t-W*.2,o0+D*.6)[0],h+.55,at(t-W*.2,o0+D*.6)[1],ang,.6,1.1,.6);
    bt.geo(M.stoop,CYL,at(t-W*.75,o0+D*.35)[0],h+.4,at(t-W*.75,o0+D*.35)[1],0,.09,.8,.09);
    if(rand()<.06)ch.flowers.push([front[0],0,front[1],rand()*6,1]);
    else if(rand()<.06)ch.pots.push([front[0],0,front[1],rand()*6,1]);
   }}}}
export function finishInfill(ch){
 if(ch.weeds.length)ch.group.add(instances(S.flower,ch.weeds,false));
 if(ch.flowers.length)ch.group.add(instances(S.flower,ch.flowers,false));
 if(ch.pots.length)ch.group.add(instances(S.pot,ch.pots,false))}
/* ---- monuments, Parkway canopy, Penn's Landing, bridges ---- */
function signMat(text,bg='#1f3a5c',fg='#f4ecd8'){const c=document.createElement('canvas');c.width=1024;c.height=160;const k=c.getContext('2d');k.fillStyle=bg;k.fillRect(0,0,1024,160);k.fillStyle=fg;k.font='bold 92px Georgia';k.textAlign='center';k.textBaseline='middle';k.fillText(text,512,84,990);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return new THREE.MeshStandardMaterial({map:t,side:THREE.DoubleSide})}
export function monuments(scene,ll,walls,labels,plant){
 const stone=new THREE.MeshStandardMaterial({color:'#b7ab97',roughness:.85}),bronze=new THREE.MeshStandardMaterial({color:'#4d6b5a',metalness:.7,roughness:.45}),steel=new THREE.MeshStandardMaterial({color:'#5f7f96',metalness:.6,roughness:.4}),wood=new THREE.MeshStandardMaterial({color:'#7a5b3c'});
 const add=(p,m,x,y,z,sx,sy,sz,ry=0,geo=BOX)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.rotation.y=ry;o.castShadow=o.receiveShadow=true;p.add(o);return o};
 const at=(k,x,y,z,ry=0,s=1)=>{const g=group(S[k]);g.position.set(x,y,z);g.rotation.y=ry;g.scale.setScalar(s);scene.add(g);return g};
 const tint=(g,m)=>g.traverse(o=>{if(o.isMesh)o.material=m});
 const museum=ll(-75.1810,39.9656),hall=ll(-75.1636,39.9526),a=Math.atan2(hall[1]-museum[1],hall[0]-museum[0]),u=[Math.cos(a),Math.sin(a)],v=[-u[1],u[0]],P=(s,t)=>[museum[0]+u[0]*s+v[0]*t,museum[1]+u[1]*s+v[1]*t];
 // equestrian monument below the steps
 {const[x,z]=P(150,0);add(scene,stone,x,.6,z,13,1.2,13,-a);add(scene,stone,x,2,z,8,1.6,8,-a);add(scene,stone,x,4.4,z,4,3.4,6,-a);tint(at('horse',x,6.1,z,-a+Math.PI/2),bronze);
  for(const[dx,dz]of[[-5,-5],[5,-5],[-5,5],[5,5]])tint(at('gothic',x+dx,1.2,z+dz,Math.atan2(dx,dz),.65),bronze);walls.push([[x-6,z-6],[x+6,z-6]],[[x+6,z-6],[x+6,z+6]],[[x+6,z+6],[x-6,z+6]],[[x-6,z+6],[x-6,z-6]])}
 for(const t of[-20,20]){const[x,z]=P(100,t);add(scene,stone,x,1,z,2.6,2,2.6,-a);tint(at('lion',x,2,z,-a+Math.PI/2,1.3),bronze)}
 // two dense rows of trees either side of the Parkway
 const trees=[];for(let s=185;s<1500;s+=8.5)for(const t of[-44,-33,33,44]){const[x,z]=P(s+R()*2,t+R()*3-1.5);trees.push([x,0,z,R()*6,1.15+R()*.55])}
 for(let i=0;i<trees.length;i+=64)scene.add(plant(trees.slice(i,i+64).map(t=>(t[4]*=.95,t))));
 // busts around Old City
 const oc=ll(-75.1500,39.9489);for(let i=0;i<4;i++){const x=oc[0]+i*4,z=oc[1];add(scene,stone,x,.75,z,.8,1.5,.8);at('bust',x,1.5,z,Math.PI/2)}}
/* ---- things people carry and wear ---- */
export function outfit(h,kind){
 if(kind==='backpack'){h.root.updateMatrixWorld(true);const b=h.bone('Spine2'),p=b.getWorldPosition(new THREE.Vector3()),g=new THREE.Group(),c=['#22303f','#5a2b2b','#2f4a37','#3b3b3f','#6b5a2e'][Math.random()*5|0];for(const[x,y,z,sx,sy,sz,k]of[[-.2,-.02,0,.17,.4,.29,c],[-.3,-.08,0,.07,.24,.23,c],[-.02,.1,-.1,.24,.035,.05,'#1a1a1c'],[-.02,.1,.1,.24,.035,.05,'#1a1a1c']]){const o=new THREE.Mesh(PACK,mat(k));o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.castShadow=true;g.add(o)}h.root.add(g);g.position.copy(h.root.worldToLocal(p));b.attach(g);h.extras.push(g);return}
 h.root.updateMatrixWorld(true);const put=(bone,list)=>{const b=h.bone(bone);if(!b)return;const s=b.getWorldScale(new THREE.Vector3()).x,p=b.getWorldPosition(new THREE.Vector3()),g=new THREE.Group();
  for(const[col,x,y,z,sx,sy,sz]of list){const o=new THREE.Mesh(BOX,mat(col));o.position.set(x,y,z);o.scale.set(sx,sy,sz);g.add(o)}
  // place in the body's own frame, then let the bone carry it
  h.root.add(g);g.position.copy(h.root.worldToLocal(p.clone()));b.attach(g);h.extras.push(g)};
 if(kind==='phone'){put('R_Hand',[['#15161a',0,0,.02,.03,.15,.075],['#8fd0ff',.017,0,.02,.004,.13,.065]])}
 else{const cop=kind==='officer',cap=cop?'#121a33':'#2f6b3a',vest=cop?'#16203d':'#c8e02a';
  put('Head',[[cap,0,.15,0,.21,.09,.2],[cap,.12,.11,0,.09,.02,.17],['#d9b84a',.108,.155,0,.008,.035,.04]]);
  put('Spine2',[[vest,.01,0,0,.27,.34,.37],['#d9b84a',.15,.07,.09,.008,.06,.05],['#e8e8e8',.147,-.08,0,.008,.03,.3]])}}
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const PACK=new RoundedBoxGeometry(1,1,1,2,.22);
const mats={},mat=c=>mats[c]||=new THREE.MeshStandardMaterial({color:c,roughness:.7});
