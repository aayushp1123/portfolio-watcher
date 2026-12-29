// Landmarks modelled in Blender from surveyed outlines: they arrive as you come near and leave when you go.
import * as THREE from 'three';
import {flatten,loadGLB} from './merge.js';
import {boxUV} from './fx.js';
import {A} from './assets.js';
const LL={lon:-75.280266,lat:40.1379593,kx:85276.067,ky:111132},ll=(lon,lat)=>[(lon-LL.lon)*LL.kx,(LL.lat-lat)*LL.ky];
/* name, x, z, turn, see it from, scale, what stops you */
const mus=ll(-75.1810,39.9656),hub=ll(-75.1636,39.9526),MA=Math.atan2(hub[1]-mus[1],hub[0]-mus[0]);
export const MUSEUM={x:mus[0],z:mus[1],a:MA};
/* big bridges: middle, heading, half length of the high deck, deck height, ramp length, half width */
export const BR=[{n:'ben',x:12456,z:20559.6,a:.2246,L:485.2,H:41.3,R:450,w:18.6,name:'Ben Franklin Bridge',long:'North–South'},{n:'whitman',x:12874,z:25874,a:.2193,L:539.8,H:46.3,R:450,w:13,name:'Walt Whitman Bridge',long:'Schuylkill Exp'},{n:'betsy',x:18430,z:17114,a:.507,L:222,H:41.3,R:450,w:14.2,name:'Betsy Ross Bridge',long:'Betsy Ross'}];
const along=(b,x,z)=>{const c=Math.cos(b.a),s=Math.sin(b.a),dx=x-b.x,dz=z-b.z;return[dx*c+dz*s,-dx*s+dz*c]},rise=(b,s)=>{s=Math.abs(s);if(s<b.L)return b.H;const t=1-(s-b.L)/b.R;return t<=0?0:b.H*t*t*(3-2*t)};
/* how high the road deck carries you; you only get on at the foot of a ramp */
export function lift(o){for(const b of BR){if(Math.abs(o.x-b.x)>1050||Math.abs(o.z-b.z)>700)continue;const[s,t]=along(b,o.x,o.z);if(Math.abs(t)>b.w+2||Math.abs(s)>b.L+b.R)continue;const h=rise(b,s);if(h<2.4||o.up===b){o.up=b;return o.lift=h}}o.up=null;return o.lift=0}
export const board=(o,road)=>{for(const b of BR){const[s,t]=along(b,o.x,o.z);if(road===0&&Math.abs(t)<b.w+2&&Math.abs(s)<b.L+b.R)o.up=b}};
export const slope=o=>{const b=o.up;if(!b)return 0;const[s]=along(b,o.x,o.z),k=Math.sign(s)||1;return Math.cos(o.a-b.a)*(rise(b,s+1)-rise(b,s-1))/2};
export function rails(o,r){const b=o.up,[s,t]=along(b,o.x,o.z),m=b.w-.7-r;if(Math.abs(t)<=m)return false;const d=Math.sign(t)*m-t;o.x+=-Math.sin(b.a)*d;o.z+=Math.cos(b.a)*d;return true}
export const highRoad=(x,z,c)=>c===0&&BR.some(b=>{const[s,t]=along(b,x,z);return Math.abs(t)<b.w+6&&rise(b,s)>.35});
export const underBridge=(x,z)=>BR.some(b=>{const[s,t]=along(b,x,z);return Math.abs(t)<b.w+2&&Math.abs(s)<b.L+b.R});
const fr=(cx,cz,ang,half,depth,out)=>[cx+Math.cos(ang)*(half-depth/2+out),cz+Math.sin(ang)*(half-depth/2+out),Math.atan2(Math.cos(ang),Math.sin(ang))];
const hall=(n,label,cx,cz,ang,half,w,d,sx=1,out=2)=>{const[x,z,ry]=fr(cx,cz,ang,half,d,out);return{n,x,z,ry,far:650,s:[sx,1,1],box:[[-w*sx/2,-d/2,w*sx/2,d/2]],label}};
export const PLACES3=[
 {n:'museum',x:mus[0],z:mus[1],ry:-MA,far:1500,label:null},
 {n:'dilworth',x:9954,z:20612,ry:0,far:420,label:'Dilworth Park'},
 {n:'harbor',x:11851,z:21506,ry:0,far:650,label:"Penn's Landing"},{n:'tallship',x:11905,z:21330,ry:1.45,far:900},
 hall('hall_green','College Hall',7377,20723.2,1.716,22.2,56,15,1.32),hall('hall_brick','Quaker Hall',7366.9,20783,-1.403,16.4,52,15,1.3),
 hall('hall_orange','Schuylkill Tech Main',7966,20431.9,1.731,30.3,50,34,1.15),hall('hall_mint','Liberty Community College',9776,19498.6,1.731,31,74,26,1.35),hall('hall_gothic',"St. Jerome's",3609.1,15856.1,1.024,29,46,15,1.5),
 {n:'belltower',x:10736.1,z:17402.6,ry:0,far:900,label:'Philly U Bell Tower',box:[[-2.5,-2.5,2.5,2.5]]},
 ...BR.map(b=>({n:b.n,x:b.x,z:b.z,ry:-b.a,far:3600,label:b.name})),...BR.flatMap(b=>[0,Math.PI].map(t=>({n:'ramp_'+b.n,x:b.x+Math.cos(b.a+t)*b.L,z:b.z+Math.sin(b.a+t)*b.L,ry:-b.a-t,far:1800,mid:[b.x+Math.cos(b.a+t)*(b.L+225),b.z+Math.sin(b.a+t)*(b.L+225)]}))),
];
const mats=new Map(),cache=new Map();let X;
const texOf=(img,srgb)=>{const t=new THREE.Texture(img);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(.42,.42);t.anisotropy=8;if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;return t};
const BRICK={brickr:['brick_wall_10','#ffffff'],brickt:['brown_brick_02','#ffffff'],brickred:['brick_wall_10','#f2e6e0'],serp:['castle_brick_02_white','#8fae92'],limest:['castle_brick_02_white','#efe3c8'],mgold:['castle_brick_02_white','#e8c98e'],schist:['castle_brick_02_white','#a39a8a'],brickor:['brick_wall_10','#ffd9a8']};
function dress(m){const k=m.name+'#'+m.color.getHexString();if(mats.has(k))return mats.get(k);let o=m;const b=BRICK[m.name];
 if(b&&A.brick[b[0]]){o=new THREE.MeshStandardMaterial({color:b[1],map:texOf(A.brick[b[0]].diff,true),normalMap:texOf(A.brick[b[0]].nor),roughness:.88});o.userData.uv=true}
 else if(m.name==='pool'||m.name==='water')o=X.pool;else if(m.name==='lawn'){o=X.grass;}else if(m.emissive?.getHex()){m.userData.e=3;m.emissiveIntensity=0;X.lit.push(m)}
 if(['stained','cglass'].includes(m.name)){o.roughness=.06;o.metalness=.35;o.envMapIntensity=1.4}mats.set(k,o);return o}
async function get(n){if(!cache.has(n))cache.set(n,loadGLB(`k/${n}.glb`).then(g=>{const s=g.scene;s.updateMatrixWorld(true);s.traverse(o=>{if(!o.isMesh)return;o.material=dress(o.material);if(o.material.userData.uv||o.material===X.grass||o.material===X.pool){const q=o.geometry=o.geometry.clone().applyMatrix4(o.matrixWorld);if(o.material.userData.uv)boxUV(q);else{const p=q.attributes.position,u=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){u[i*2]=p.getX(i)/6;u[i*2+1]=p.getZ(i)/6}q.setAttribute('uv',new THREE.BufferAttribute(u,2))}o.matrixWorld.identity();o.userData.done=true}});
  const r=new THREE.Group();s.traverse(o=>{if(!o.isMesh)return;const m=new THREE.Mesh(o.geometry,o.material);if(!o.userData.done){m.matrixAutoUpdate=false;m.matrix.copy(o.matrixWorld)}m.castShadow=m.receiveShadow=true;r.add(m)});return r}));return cache.get(n)}
export async function initPlaces3(x){X=x;const w=X.walls;
 for(const p of PLACES3){const c=Math.cos(p.ry),s=Math.sin(p.ry),W=(a,b)=>[p.x+a*c+b*s,p.z-a*s+b*c];for(const[x0,z0,x1,z1]of p.box||[]){const q=[W(x0,z0),W(x1,z0),W(x1,z1),W(x0,z1)];q.forEach((a,i)=>w.push([a,q[(i+1)%4]]))}if(p.label)X.labels.push([p.label,p.x,p.z])}
 /* every river and creek crossing in the city gets a real bridge under its road */
 const g=await get('riverbridge'),B=await(await fetch('bridges.json')).json(),M=new THREE.Matrix4(),Q=new THREE.Quaternion(),U=new THREE.Vector3(0,1,0),near=new THREE.Group();const cells=new Map();for(const b of B){const k=Math.floor(b[0]/1500)+','+Math.floor(b[1]/1500);(cells.get(k)||cells.set(k,[]).get(k)).push(b);const cs=Math.cos(b[3]),sn=Math.sin(b[3]);for(const t of[-1,1]){const o=t*(b[4]/2-.3),a=[b[0]-cs*b[2]/2-sn*o,b[1]-sn*b[2]/2+cs*o],e=[b[0]+cs*b[2]/2-sn*o,b[1]+sn*b[2]/2+cs*o];w.push([a,e])}}
 for(const l of cells.values())for(const o of g.children){const im=new THREE.InstancedMesh(o.geometry,o.material,l.length);l.forEach((b,i)=>im.setMatrixAt(i,M.compose(new THREE.Vector3(b[0],-4.40,b[1]),Q.setFromAxisAngle(U,-b[3]),new THREE.Vector3(b[2]/92,1,b[4]/28)).multiply(o.matrix)));im.computeBoundingSphere();im.receiveShadow=true;near.add(im)}X.scene.add(near)}
let busy=0;const live=new Map();
export function tickPlaces(P){for(const p of PLACES3){const[mx,mz]=p.mid||[p.x,p.z],d=Math.hypot(P.x-mx,P.z-mz),on=live.get(p);if(!on&&d<p.far&&busy<2){busy++;live.set(p,{});get(p.n).then(g=>{const o=g.clone();o.position.set(p.x,p.y||0,p.z);o.rotation.y=p.ry;if(p.s)o.scale.set(...p.s);o.updateMatrixWorld(true);X.scene.add(o);live.set(p,{o})}).catch(e=>console.error('place',p.n,e)).finally(()=>busy--)}
  else if(on?.o&&d>p.far*1.25){X.scene.remove(on.o);live.delete(p)}}}
export const placesLive=()=>[...live.entries()].filter(e=>e[1].o).map(e=>e[0].n);
export const placesBusy=()=>busy;
