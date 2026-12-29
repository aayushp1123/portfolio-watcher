// Blender-made parts, fitted to every building and street on the map.
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {flatten,loadGLB,packPart} from './merge.js';
import {behind,roomGlass,refractive,clearGlass,brushed,coat,boxUV} from './fx.js';
import {hoodAt,pick} from './hoods.js';
export const KIT={};
const SWAP={},ROOMY=['window','archwindow','pediwindow','bay','dormer'];let ROOM;
function upgrade(n,m){const k=m.name,c='#'+m.color.getHexString();if(k==='glass'&&ROOMY.includes(n.replace('_lo','')))return ROOM||=roomGlass();if(k==='refr')return clearGlass();if(k==='labels')return LABELS();if(k==='bottle')return SWAP.bottle||=refractive('#a8722c',.12);
 if(['anodized','busbody'].includes(k)&&n!=='fin'&&n!=='spandrel')return SWAP[k]||=brushed(c,k==='busbody'?.38:.3);if(['busred','busblue','cab','bikepaint','scoot'].includes(k))return SWAP[k]||=coat(c);return m}
export const PANE={geo:new THREE.PlaneGeometry(1.18,1.74),room:()=>ROOM||=roomGlass()};
const V=new THREE.Vector3(),Q=new THREE.Quaternion(),S=new THREE.Vector3(),UP=new THREE.Vector3(0,1,0),M=new THREE.Matrix4();
const INDOOR='gondola wallshelf books bottles shoes counter fridge deli table booth bar backbar barber station oven grill espresso pastry rack mannequin buckets desk pew altar schooldesk board bed tread weights bag atm teller lift tools pendant panel menu art plinth sofa plant tank cooler phonetable column aisle foodwall produce selfcheck checkout aislesign cart freezer washer dryer foldtable soap lcart seats bed2 wardrobe tv kitchen homefridge dining bath window coffeet floorlamp reception lumber'.split(' ').map(k=>'i_'+k),LABELS=()=>SWAP.labels||=(()=>{const t=new THREE.TextureLoader().load('m/labels.webp');t.colorSpace=THREE.SRGBColorSpace;t.flipY=false;t.anisotropy=8;const m=new THREE.MeshStandardMaterial({map:t,roughness:.5});m.userData.keep=m.userData.labels=true;return m})();
const NAMES=['plywood','blockup','ivy','metalawn','dish','steelsash','dock','stack','gatehouse','schoolentry','churchfront','steeple','engine','cornerstore','stepgable','peakgable','window','cornice','stoop','porch','bay','fireescape','chimney','roofgear','watertank','downpipe','column','bicycle','scooter','beer','weed','computer','archwindow','pediwindow','engaged','pilaster','belt','cornicebig','quoins','dormer','rustic','portal','fin','spandrel','pole','greebleA','greebleB','shelter','cityhall','cityhall_low','cobra','signal','signpost','namepost','hydrant','planter2','mailbox','g_pistol','g_shotgun','g_rifle','bollard','bench2','streetbin','bikerack','treepit','doorleaf','doorhw','doorknob','tent','tailtable','cooler','grill','cornhole','campuslamp','bluephone','grasstuft','grasstuft_lo','l_can','l_canb','l_cup','l_needle','l_paper','l_wrap','l_sack','l_bag','l_box','l_tent','pigeon','pigeonwing','turret','stoopm','alleywall','g_sniper','g_lmg','g_mag','b_cone','b_barrel','b_saw','b_can','b_lid','b_chair','b_news','b_crate','b_sign','b_bumper','b_hubcap','b_mirror','b_grate','b_blanket','b_dumpster','b_container','b_digger','pave_brick','pave_flag','pave_sett','awning','shutter','lantern','banner','champion','gate','ballpark','gridiron','arena',...INDOOR],LOW=['stepgable','ivy','peakgable','cornerstore','churchfront','schoolentry','engine','steelsash','blockup','plywood','window','archwindow','pediwindow','engaged','cornicebig','rustic','dormer','stoop'];
const TINTED=['awning','shutter','banner'],BIG=['cityhall','cityhall_low','champion','gate','ballpark','gridiron','arena','column','cobra','signal','signpost','namepost','hydrant','planter2','mailbox','g_pistol','g_shotgun','g_rifle','bollard','bench2','streetbin','bikerack','treepit','doorleaf','doorhw','doorknob','tent','tailtable','cooler','grill','cornhole','campuslamp','bluephone','grasstuft','grasstuft_lo','l_can','l_canb','l_cup','l_needle','l_paper','l_wrap','l_sack','l_bag','l_box','l_tent','pigeon','pigeonwing','g_sniper','g_lmg','g_mag','b_cone','b_barrel','b_saw','b_can','b_lid','b_chair','b_news','b_crate','b_sign','b_bumper','b_hubcap','b_mirror','b_grate','b_blanket','b_dumpster','b_container','b_digger','pave_brick','pave_flag','pave_sett'];
export async function loadKit(progress){let n=0;
 await Promise.all([...NAMES,...LOW.map(k=>k+'_lo')].map(async k=>{const s=(await loadGLB(`k/${k}.glb`)).scene;s.traverse(o=>{if(o.isMesh)o.material=upgrade(k,o.material)});flatten(s);s.updateMatrixWorld(true);const parts=[];
  s.traverse(o=>{if(!o.isMesh)return;const g=o.geometry.applyMatrix4(o.matrixWorld);if(o.material.userData.uv)boxUV(g);const col=g.attributes.color;if(col&&!BIG.includes(k)&&!k.startsWith('i_'))for(let i=0;i<col.count;i++)col.setXYZ(i,.28+.72*col.getX(i),.28+.72*col.getY(i),.28+.72*col.getZ(i));g.computeBoundingSphere();parts.push([BIG.includes(k)?g:packPart(g),o.material])});KIT[k]={parts};progress?.(++n)}));
 for(const k of LOW)KIT[k].lo=KIT[k+'_lo'];
 /* the same sash, glass and furnished rooms go behind all three kinds of window */
 const IN=[],raw=async n=>{const s=(await loadGLB(`k/${n}.glb`)).scene,l=[];s.updateMatrixWorld(true);s.traverse(o=>{if(o.isMesh)l.push([o.geometry.applyMatrix4(o.matrixWorld),o.material])});return l};
 for(const[g,m]of await raw('winsash')){const n=m.name;IN.push([g,n==='in_glass'?PANEM():behind(new THREE.MeshStandardMaterial({color:m.color,roughness:n==='in_reveal'?.9:.45,vertexColors:!!g.attributes.color}),'frame')])}
 const RM=behind(new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide}),'room'),rooms=(await Promise.all([0,1,2,3].map(i=>raw('winroom'+i)))).flat();{const g=mergeGeometries(rooms.map(([g])=>{const q=new THREE.BufferGeometry();for(const k of['position','normal','uv','color'])q.setAttribute(k,g.attributes[k]);q.setIndex(g.index);return q}));IN.push([g,RM])}
 for(const[g]of IN){g.computeBoundingSphere()}for(const k of['window','archwindow','pediwindow'])KIT[k].parts=[...KIT[k].parts.filter(p=>p[1]!==ROOM),...IN]}
let PM;const PANEM=()=>PM||=(()=>{const m=behind(new THREE.MeshStandardMaterial({color:'#0a1012',roughness:.03,metalness:0,envMapIntensity:1.6,transparent:true,depthWrite:false}),'glass');m.userData.pane=true;return m})();
export function model(n){const g=new THREE.Group();for(const[geo,m]of KIT[n].parts){const o=new THREE.Mesh(geo,m);if(m.userData.glass)o.layers.set(4);o.castShadow=o.receiveShadow=true;g.add(o)}return g}
function lettering(text,bg,fg,w,h){const c=document.createElement('canvas');c.width=768;c.height=96;const k=c.getContext('2d');k.fillStyle=bg;k.fillRect(0,0,768,96);k.fillStyle=fg;k.font='bold 60px system-ui';k.textAlign='center';k.textBaseline='middle';k.fillText(text,384,50,740);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t}))}
export const hash=(x,z)=>{const v=Math.sin(x*12.9898+z*78.233)*43758.5453;return v-Math.floor(v)};
/* whole numbers of bays and floors, shared by the painted walls and the modelled parts */
export const bays=L=>L<1.75?0:Math.max(1,Math.round(L/2.6)),floorsOf=h=>Math.max(1,Math.floor((h+.5)/3.1));
/* GPU instancing: near and far versions of a part share one matrix buffer */
const tint=new THREE.Color();
function inst(n,list,hi,lo){const kit=KIT[n];let shared,room,cols;
 const mk=(parts,into,cast)=>{for(const[geo,m]of parts){const im=new THREE.InstancedMesh(geo,m,list.length);const glass=m===ROOM||m===PM;
   if(glass&&room)im.instanceMatrix=room;else if(!glass&&shared)im.instanceMatrix=shared;else{list.forEach(([x,y,z,ry,sx=1,sy=1,sz=1],i)=>im.setMatrixAt(i,M.compose(V.set(x,y,z),Q.setFromAxisAngle(UP,ry),S.set(sx,sy,sz))));if(glass)room=im.instanceMatrix;else shared=im.instanceMatrix}
   if(TINTED.includes(n)&&!glass){if(cols)im.instanceColor=cols;else{list.forEach((l,i)=>im.setColorAt(i,tint.set(l[7]||'#888')));cols=im.instanceColor}}
   if(m.userData.glass)im.layers.set(4);im.castShadow=cast;im.receiveShadow=true;im.computeBoundingSphere();into.add(im)}};
 mk(kit.parts,hi,false);if(lo)mk((kit.lo||kit).parts,lo,false);return room}
/* Slate mansard roof drawn from the real footprint */
let slate;const slateMat=()=>{if(slate)return slate;const c=document.createElement('canvas');c.width=c.height=256;const k=c.getContext('2d');k.fillStyle='#2d333b';k.fillRect(0,0,256,256);for(let y=0;y<16;y++)for(let x=-1;x<12;x++){const l=30+Math.random()*12;k.fillStyle=`hsl(${205+Math.random()*20},11%,${l}%)`;k.beginPath();k.roundRect(x*22+(y%2)*11,y*16,20.5,15,[0,0,6,6]);k.fill()}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;return slate=new THREE.MeshStandardMaterial({map:t,bumpMap:t,bumpScale:1.5,roughness:.62,side:THREE.DoubleSide})};
function mansard(pts,cx,cz,h,rise,inset,out){const n=pts.length,q=pts.map(([x,z])=>{const d=Math.hypot(x-cx,z-cz)||1,k=Math.max(.35,1-inset*1.35/d);return[cx+(x-cx)*k,cz+(z-cz)*k]});
 const tri=(a,b,c,ua,ub,uc)=>{out.p.push(...a,...b,...c);out.u.push(...ua,...ub,...uc)};
 for(let i=0;i<n;i++){const j=(i+1)%n,A=pts[i],B=pts[j],C=q[j],D=q[i],L=Math.hypot(B[0]-A[0],B[1]-A[1])/2.4;tri([A[0],h,A[1]],[B[0],h,B[1]],[C[0],h+rise,C[1]],[0,0],[L,0],[L*.85,1.1]);tri([A[0],h,A[1]],[C[0],h+rise,C[1]],[D[0],h+rise,D[1]],[0,0],[L*.85,1.1],[L*.15,1.1])}
 for(const t of THREE.ShapeUtils.triangulateShape(q.map(p=>new THREE.Vector2(p[0],p[1])),[])){const[a,b,c]=t.map(i=>q[i]);tri([a[0],h+rise,a[1]],[b[0],h+rise,b[1]],[c[0],h+rise,c[1]],[a[0]/2.4,a[1]/2.4],[b[0]/2.4,b[1]/2.4],[c[0]/2.4,c[1]/2.4])}}
const convex=p=>{let s=0;for(let i=0;i<p.length;i++){const a=p[i],b=p[(i+1)%p.length],c=p[(i+2)%p.length],k=(b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]);if(Math.abs(k)<.4)continue;if(s&&Math.sign(k)!==s)return false;s=Math.sign(k)}return true};

/* The grammar: building -> style; style -> base, shaft, crown; floor -> bays; bay -> window between piers.
   A whole row of houses shares one seed, so a block reads as one builder's work, with the odd house changed since. */
export function rowSeed(B,near){if(B.seed!==undefined)return B.seed;const q=near(B.cx,B.cz);if(!q)return B.seed=hash(B.cx,B.cz);const s=q.s,side=Math.sign((s.c-s.a)*(B.cz-s.b)-(s.d-s.b)*(B.cx-s.a));return B.seed=hash(s.a+side*3.7,s.b+s.c*.13)}
export function styleOf(B,h,area,glassy,civic,near){if(B.style)return B.style;const z=hoodAt(B.cx,B.cz).s,own=hash(B.cx,B.cz),r=own<.13?own*7.6:rowSeed(B,near),r2=(r*7.31)%1,r3=(r*13.7)%1,ok=convex(B.pts),pickw=l=>l[Math.floor(r2*l.length)%l.length];
 let k;if(glassy||h>=32)k={k:'tower'};
 else if(z.modern&&r2<z.modern&&(area>200||h>7))k={k:'modern',up:'window',low:'window',belt:1,pier:r3<.5?'pilaster':null};
 else if(z.trucks===undefined&&z.busy<=.6&&area>420||area>1500&&h<9.5&&!civic&&z.litter>1)k={k:'mill',up:'steelsash',low:'steelsash',pier:'pilaster',belt:0,roof:0};
 else if(civic||area>650&&h>7)k={k:'hall',up:'pediwindow',low:'archwindow',pier:'engaged',belt:1,roof:ok&&B.pts.length<=14&&r<Math.max(.25,z.roof)?3.4:0};
 else if(h>=9.3)k={k:'block',up:pickw(z.up),low:pickw(z.low),pier:r3<.45?'pilaster':null,belt:1,quoin:r3>.62,roof:area<650&&ok&&r<z.roof?2.8:0};
 else k={k:'row',up:pickw(z.up),low:pickw(z.low),belt:r3<.4,roof:area>28&&area<260&&h>5.5&&ok&&r<z.roof?2.3:0};
 k.dormer=z.dormer&&k.roof;k.shut=z.shutters&&k.k==='row'&&r3<.75;k.awn=z.awnings&&k.k==='row'&&own<z.awnings;k.civic=civic;k.wall=civic==='worship'?(r3<.5?'schist':'limestone'):k.k==='mill'?'red':pick(z.walls,(r*5.77)%1);
 /* how the block is doing: some houses stand empty, more of them where the city really has more */
 k.empty=(k.k==='row'||k.k==='block'||k.k==='mill')&&!civic&&hash(B.cz,B.cx)<Math.max(0,z.litter-.7)*.13?1+Math.floor(own*3):0;if(k.empty){k.awn=k.shut=false}k.tone=own;k.trimc=['#1d3b2a','#1c2733','#6e1f1c','#2b2b2b'][Math.floor(r3*4)];return B.style=k}
export function* dress(ch,near,onAsphalt,WID,segs,inside,CH){
 const main={},tiles=Array.from({length:4},()=>({})),roofs={p:[],u:[]},put=(o,n,...a)=>(o[n]||=[]).push(a),tileOf=(x,z)=>(x>=(ch.x+.5)*CH?1:0)+(z>=(ch.z+.5)*CH?2:0),near1=(n,...a)=>{const t=tileOf(a[0],a[2]);put(tiles[t],n,...a);return[t,tiles[t][n].length-1]};
 const facing=(a,b,w)=>{if(w?.party)return;const dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz);if(L<1.6&&w)return;const mx=a[0]+dx/2,mz=a[1]+dz/2,q=near(mx,mz);if(!q||q.d>34)return;let ox=dz/L,oz=-dx/L;const to=(q.x-mx)*ox+(q.z-mz)*oz;if(w?.ox!==undefined){ox=w.ox;oz=w.oz;if((q.x-mx)*ox+(q.z-mz)*oz<.25*q.d)return}else if(to<0){ox=-ox;oz=-oz}return{L,mx,mz,ox,oz,ux:dx/L,uz:dz/L,ry:Math.atan2(ox,oz),q}};
 const skip=[...ch.shops];ch.wins=[];ch.planters=[];const roofOf=new Map();let work=0;
 for(const[x,h,z,area,B]of ch.roofs){const st=B.style;if(st?.roof){mansard(B.pts,x,z,h,st.roof,st.roof*.55,roofs);roofOf.set(B,st.roof)}}
 yield;
 for(const d of ch.doors){if(++work%25===0)yield;const[a,b]=d.seg,f=facing(a,b);if(!f)continue;const zn=hoodAt(d.x,d.z).s,r=hash(d.x,d.z),rs=(rowSeed(d.B,near)*3.3)%1,small=d.B.style?.k==='row',at=(o,s=0)=>[d.x+f.ox*o+f.ux*s,d.z+f.oz*o+f.uz*s],shop=ch.shops.some(s=>Math.hypot(s[0]-d.x,s[1]-d.z)<s[2]);
  if(shop||onAsphalt(...at(1.7)))continue;const porch=small&&rs<zn.porch,p=at(0);
  if(d.B.style?.empty){near1('stoop',p[0],0,p[1],f.ry);near1('blockup',p[0],0,p[1],f.ry);continue}
  if(small&&!zn.modern&&!d.B.style?.roof){const g=(rowSeed(d.B,near)*17.3)%1,L=Math.min(6.2,Math.max(3.6,d.L_||4.8));if(porch&&g<.42){near1('peakgable',p[0],d.B.h+.1,p[1],f.ry,L/5,L/5,.8)}else if(!porch&&g<.13)near1('stepgable',p[0],d.B.h+.35,p[1],f.ry,L/5,L/5,1)}
  if(small&&hash(d.x+7,d.z)<.22){const q=at(0,1.9);near1('dish',q[0],d.B.h-.5,q[1],f.ry)}
  if(porch)near1('porch',p[0],0,p[1],f.ry);else{near1(zn.stoop||rs>.55?'stoopm':'stoop',p[0],0,p[1],f.ry);if(d.B.style?.k!=='modern')near1('portal',p[0],0,p[1],f.ry,.84,.89,1);if(d.B.style?.awn&&r<.55)near1('metalawn',p[0],2.75,p[1],f.ry);else if(d.B.style?.awn)near1('awning',p[0],2.75,p[1],f.ry,1.05,1,1,['#2f5d43','#7a2323','#e4e0d2','#274a6b'][Math.floor(r*4)])}
  if(small&&rs>.8&&d.B.h>6&&!zn.modern){near1(zn.porch>.35?'turret':'bay',p[0],zn.porch>.35?3.1:4.6,p[1],f.ry);skip.push([p[0],p[1],1.3,1])}
  const s=hash(d.z,d.x);if(s<.04*zn.litter){const p=at(1.25,1);near1('beer',p[0],.04,p[1],s*90)}else if(s>.2&&s<.215){const p=at(.45,-1.1);near1('weed',p[0],.04,p[1],s*90)}
  else if(s>.3&&s<(zn.pack?.4:.335)&&!onAsphalt(...at(1.9,1.4))){const p=at(1.9,1.4);near1('bicycle',p[0],0,p[1],Math.atan2(-f.uz,f.ux))}
  else if(s>.5&&s<(zn.pack?.56:.52)&&!onAsphalt(...at(1.7,-1.6))){const p=at(1.7,-1.6);near1('scooter',p[0],0,p[1],s*60)}
  else if(s>(zn.flags||zn.flagset?.88:.95)){const p=at(.95,1.3),l=zn.flagset||['us','PHL'];ch.flags.push([p[0],3.6,p[1],Math.atan2(-f.oz,f.ox),l[Math.floor(s*997)%l.length],1.1])}}
 yield;
 /* the street front of every special building gets the piece that says what it is */
 const best=new Map();for(const w of ch.faces){const st=w.B.style;if(!st||!(st.civic||st.k==='mill'))continue;const f=facing(w.a,w.b,w);if(!f)continue;const busy=ch.shops.some(s=>Math.abs((s[0]-f.mx)*f.ux+(s[1]-f.mz)*f.uz)<f.L/2&&Math.abs((s[0]-f.mx)*f.ox+(s[1]-f.mz)*f.oz)<1),v=f.L-(busy?18:0)-f.q.d*.2,o=best.get(w.B);if(!o||v>o.v)best.set(w.B,{v,f,w,busy})}
 for(const[B,{f,w,busy}]of best){const st=B.style,L=f.L,h=w.h,area=w.area,at=(t,o=0)=>[f.mx+f.ux*t+f.ox*o,f.mz+f.uz*t+f.oz*o],free=busy?Math.min(L/2-4.2,8.5):0,cl=(n,t,wd,s=1,y=0)=>{const p=at(t);if(L<wd*s||onAsphalt(...at(t,2.2)))return false;near1(n,p[0],y,p[1],f.ry,s,s,s);skip.push([p[0],p[1],wd*s*.5,0]);return true};
  if(st.civic==='worship'){if(!busy&&L>6)cl('churchfront',0,11,Math.min(1.25,Math.max(.6,L/11.4)));if(area>160){const s=Math.min(1.1,.45+area/1100),p=at(0,-2.4*s-.6);put(main,'steeple',p[0],h-.3,p[1],f.ry,s,s,s)}}
  else if((st.civic==='school'||st.civic==='library')&&L>9&&h>6)cl('schoolentry',free,7.6,Math.min(1.1,Math.max(.8,h/9)));
  else if(st.civic==='hospital'&&L>14&&area>500)cl('gatehouse',busy?free+1:0,9.2);
  else if(st.civic==='fire')for(let k=0;k<Math.min(3,Math.floor((L-(busy?8:0))/5.2));k++)cl('engine',L/2-2.7-k*5.2,5.2);
  else if(st.k==='mill'){for(let k=0;k<Math.min(5,Math.floor(L/7));k++)if(hash(f.mx+k,f.mz)<.55)cl('dock',-L/2+3.5+k*7,3.8);if(area>1200&&hash(B.cx,B.cz)<.4){const p=at(0,-Math.min(9,Math.sqrt(area)*.3));put(main,'stack',p[0],Math.max(0,h-6),p[1],f.ry,1,1,1)}}}
 for(const w of ch.faces){if(++work%30===0)yield;const f=facing(w.a,w.b,w);if(!f)continue;const{L,ox,oz,ux,uz,ry}=f,h=w.h,st=w.B.style;if(!st)continue;const r=hash(f.mx,f.mz),at=(t,o=0)=>[w.a[0]+ux*t+ox*o,w.a[1]+uz*t+oz*o],mid=at(L/2),nb0=bays(L),bw=nb0?L/nb0:L,floors=floorsOf(h),fh=h/floors,shopAt=p=>ch.shops.some(s=>Math.hypot(s[0]-p[0],s[1]-p[1])<s[2]);
  if(st.k==='tower'){put(main,'spandrel',mid[0],h-.2,mid[1],ry,L,3,1.6);if(L>3)for(let k=0;k<=nb0;k++){const p=at(k*bw);put(main,'fin',p[0],0,p[1],ry,1,h/3.1,1)}for(let y=fh;y<Math.min(h,64);y+=fh)near1('spandrel',mid[0],y,mid[1],ry,L,1,1);if(L>8)for(let k=0;k<L-1;k+=2){const p=at(k+1);near1('rustic',p[0],0,p[1],ry,2,1,1)}continue}
  const z0=hoodAt(f.mx,f.mz).s,plain=st.k==='modern',winY=.503*fh,winS=fh/3.1,sill=(winY-1.25*winS)/.85;put(main,'belt',mid[0],h+(plain?-.05:.12),mid[1],ry,L+.12,plain?3:2.2,1.5);
  if(!plain){const nc=Math.max(1,Math.round(L/1.7)),cs=L/nc;for(let k=0;k<nc;k++){const p=at((k+.5)*cs);near1('cornicebig',p[0],h+(st.k==='row'?.3:.4),p[1],ry,cs,st.k==='row'?.8:1.15,st.k==='row'?.75:1.15)}}
  const nb=Math.max(1,Math.round(L/2.6)),bs=L/nb;for(let k=0;k<nb;k++){const p=at((k+.5)*bs);if(!shopAt(p))near1('rustic',p[0],0,p[1],ry,bs,Math.max(.2,Math.min(st.k==='row'?.5:.62,sill)),1)}
  if(st.belt)for(let fl=1;fl<floors;fl++)near1('belt',mid[0],fl*fh+.1,mid[1],ry,L,plain?1.8:1,1);
  for(let k=0;k<nb0;k++){const p=at((k+.5)*bw);for(let fl=0;fl<floors;fl++){const y=(fl+.503)*fh;if(skip.some(s=>Math.hypot(s[0]-p[0],s[1]-p[1])<s[2]&&(s[3]===fl||(!s[3]&&fl===0))))continue;const n=fl&&fl===floors-1&&st.k!=='row'&&!plain?'window':fl?st.up:st.low,mill=st.k==='mill',dead=st.empty&&hash(p[0]+fl,p[1]),[t,i]=near1(n,p[0],y,p[1],ry,bw/2.6,mill?Math.min(1,fh/3.1):fh/3.1,1);if(!mill)ch.wins.push([p[0],y,p[1],ry,n,i,t]);if(dead){if(fl===0||dead<.55)near1('plywood',p[0],y,p[1],ry,bw/2.6,fh/3.1,1);else if(dead<.8)(ch.broken||=[]).push(ch.wins.length-1);if(st.empty===2&&fl===0&&dead<.6)near1('ivy',p[0]+ux*.9,0,p[1]+uz*.9,ry,1,Math.min(1.5,h/5.6),1)}else if(st.k==='row'&&fl&&hash(p[1],p[0]+fl)<.10*(z0.litter||1))near1('alleywall',p[0],y-.55,p[1],ry,1,1,1);if(st.shut)near1('shutter',p[0],y,p[1],ry,bw/2.6,fh/3.1,1,st.trimc);else if(st.awn&&fl)near1('awning',p[0],y+.8,p[1],ry,1,1,.8,'#e4e0d2')}}
  if(st.pier&&L>4&&bw>=2.15)for(let k=0;k<=nb0;k++){const t=Math.min(L-.18,Math.max(.18,k*bw)),p=at(t);for(let fl=shopAt(p)?2:0;fl<floors;fl++)near1(st.pier,p[0],fl*fh,p[1],ry,1,fh/3.1,1)}
  if(st.quoin)for(const t of[.2,L-.2]){const p=at(t,-.2);for(let fl=0;fl<floors;fl++)near1('quoins',p[0],fl*fh,p[1],ry,.9,fh/3.1,.9)}
  if(st.dormer&&L>3)for(let k=st.k==='row'?0:1;k<nb0;k+=st.k==='row'?1:2){const p=at((k+.5)*bw,-.35);near1('dormer',p[0],h+.45,p[1],ry,1,st.roof>3?1.15:.9,1)}
  if(st.k==='hall'&&L>9&&h>7)for(let t=2.6;t<L-2;t+=5.2){const p=at(t,3);if(!onAsphalt(p[0],p[1],.7)&&!ch.shops.some(s=>Math.hypot(s[0]-p[0],s[1]-p[1])<4))ch.planters.push([p[0],p[1],ry])}
  if(st.k==='block'&&L>5&&r<.16)for(let y=3.6;y<h-1;y+=3.1)near1('fireescape',mid[0],y,mid[1],ry);else if(r>.85&&L>3&&!st.quoin&&!st.pier){const p=at(.3);near1('downpipe',p[0],0,p[1],ry,1,h/6,1)}}
 yield;
 for(const[x,h,z,area,B]of ch.roofs){const r=hash(x,z),up=roofOf.get(B)||0;if(h>30&&area>180){const s=Math.min(2.6,Math.sqrt(area)*.42/7);put(main,r<.5?'greebleA':'greebleB',x,h-.1,z,Math.floor(r*8)*Math.PI/2,s,Math.min(1.7,s),s);continue}
  if(area>30&&r<.55)put(main,'chimney',x+(r-.25)*2.4,h+up*.75,z+(r*7%1-.5)*1.6,r*6);if(!up){if(area>90&&r>.45)put(main,'roofgear',x+1.2,h,z-1,r*9);if(area>1200)put(main,r<.5?'greebleA':'greebleB',x-4,h-.6,z,0,.9,.7,.9);if(h>13&&area>160&&r<.12)put(main,'watertank',x-2,h,z+2,0)}}
 for(const s of segs){if(s.r.c<1||s.r.c>2)continue;const L=Math.hypot(s.c-s.a,s.d-s.b);if(L<26||!inside((s.a+s.c)/2,(s.b+s.d)/2)||hash(s.a,s.d)>.3)continue;const ux=(s.c-s.a)/L,uz=(s.d-s.b)/L,o=(WID[s.r.c]/2+1.75),x=s.a+ux*L*.35-uz*o,z=s.b+uz*L*.35+ux*o;near1('shelter',x,.03,z,Math.atan2(uz,-ux));for(const t of[-1.9,0,1.9])ch.posts.push([x+ux*t-uz*.6,z+uz*t+ux*.6,.25])}
 if(roofs.p.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(roofs.p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(roofs.u,2));g.computeVertexNormals();const m=new THREE.Mesh(g,slateMat());m.castShadow=m.receiveShadow=true;ch.group.add(m)}
 yield;for(const[n,l]of Object.entries(main)){const g=new THREE.Group();inst(n,l,g);ch.group.add(g)}
 ch.tiles=[];for(let t=0;t<4;t++){const hi=new THREE.Group(),lo=new THREE.Group(),rooms={};for(const[n,l]of Object.entries(tiles[t])){rooms[n]=inst(n,l,hi,lo);yield}hi.visible=lo.visible=false;ch.tiles.push({hi,lo,rooms,x:(ch.x+.25+(t&1)*.5)*CH,z:(ch.z+.25+(t>>1)*.5)*CH});ch.group.add(hi,lo)}for(const i of ch.broken||[]){const w=ch.wins[i];if(w&&popPane(ch,w))w.gone=true}}
/* take the pane out of one window */
const ZERO=new THREE.Matrix4().makeScale(0,0,0);
export function popPane(ch,w){const b=ch.tiles[w[6]].rooms[w[4]];if(!b)return false;ZERO.toArray(b.array,w[5]*16);b.needsUpdate=true;return true}
export const zeroAt=(im,i)=>{im.setMatrixAt(i,ZERO);im.instanceMatrix.needsUpdate=true};
