import * as THREE from 'three';
import {Sky} from 'three/addons/objects/Sky.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const mats_={},mat=(c,o={})=>mats_[c+JSON.stringify(o)]||=new THREE.MeshStandardMaterial({color:c,roughness:.8,...o});
import {loadAvatars,makeHuman,releaseHuman,person,animate,hold} from './avatar.js';
import {A,loadAssets,group,instances} from './assets.js';
import {loadWorld,makeGrass,makeFauna} from './world.js';
import {FX,LABEL,U,patchShaders,makeFX,waterMaterial,wettable,roomTower} from './fx.js';
import {makeParticles,cobbles} from './particles.js';
import {loadProps,chunkProps} from './props.js';
import {loadCity,groundScans,infill,finishInfill,monuments,outfit} from './city.js';
import {loadPlaces,assignShops,shopFronts,setPane,placesNight,civicAt} from './places.js';
import {roomJob,tickRooms,dropRooms,roomAt,rooms} from './inside.js';
import {inLot,initPlaces3,tickPlaces,placesLive,lift,board,slope,underDeck,rails,highRoad,underBridge,BR,PLACES3} from './places3d.js';
import {reach,twist,fold,pointAt,film,laugh,lookYaw,sip,bend,frame as bodyFrame,aimBone} from './body.js';
import {isRide,ridePose,rideStep,rideTilt,makeRideout} from './rides.js';
import {loadLawns,lawnAt,lawnMeshes} from './lawns.js';
import {initLoose,walkInto,driveInto,shootAt,tickLoose,toss,looseCount} from './loose.js';
import {dentCar,mend} from './vehicles.js';
import {gesture,grip,stumble,sleeper} from './body.js';
import {initBig,tickMarket,marketReady,marketAt,inMarket,replaced,BIGP} from './places3d.js';
import {makePaving} from './paving.js';
import {vents,tickSleepers,initScenes,sceneTick,daySpots,busyHere,week,joinGroup,groupMode,groupPose,roofPeople,tailgate} from './scenes.js';
import {makeMap} from './map.js';
import {setKensington,chunkStreet,nodders} from './street.js';
import {roomNight,flatten,flattenSteps,loadTrim,pack as packMesh,Atlas} from './merge.js';
import {loadHoods,hoodAt,castFor,ROUGH} from './hoods.js';
import {initWalls,wallMaterial} from './walls.js';
import {makeCuller} from './cull.js';
import {flavor,flavorNight} from './flavor.js';
import {sound} from './sfx.js';
import {playIntro,letteringSVG} from './intro.js';
import {bays,floorsOf,styleOf,KIT,model as kitModel,loadKit,dress,popPane,zeroAt} from './kit.js';
import {loadLife,lifeRenderer,plant,treeLOD,dropGroves,planters,shatter,tickShards,makeFlock} from './life.js';
import {flagMesh} from './flags.js';
import {makePad,helpHTML} from './pad.js';
import {buildLandmarks,SPOT} from './landmarks.js';
import {makeHUD,loadType} from './hud.js';
import {makeRouter,makeStory} from './missions.js';
import {loadStreet,real,initStreets,runs,others,cornerArc,furnish,sigs,light,groupOf,dirOf} from './streets.js';
import {initAction,stain,say,tickSay,stars,hurt,tickHealth,laneOf,drive,vsVehicle,makePolice} from './action.js';
import {loadVehicles,vehicle,parkingLot,tickBeams,SIZE} from './vehicles.js';
let LM;
const $=i=>document.getElementById(i),R=Math.random,TAU=Math.PI*2,clamp=(v,a,b)=>v<a?a:v>b?b:v;
const rng=s=>()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296;
const WID=[18,14,11,8.5,7],SW=2.8,CH=100,CELL=64,T=2000;
/* ---------- renderer and sky ---------- */
patchShaders();
const renderer=new THREE.WebGLRenderer({antialias:false,powerPreference:'high-performance'});
const coarse=matchMedia('(pointer:coarse)').matches;
renderer.setPixelRatio(Math.min(devicePixelRatio,coarse?1.3:1.75));renderer.setSize(innerWidth,innerHeight);
renderer.shadowMap.enabled=true;renderer.shadowMap.autoUpdate=false;renderer.shadowMap.type=THREE.PCFSoftShadowMap;renderer.toneMapping=THREE.ACESFilmicToneMapping;
document.body.prepend(renderer.domElement);
const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(60,innerWidth/innerHeight,.16,4000);
addEventListener('resize',()=>{camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight)});
const sky=new Sky();sky.scale.setScalar(3800);scene.add(sky);
const sun=new THREE.DirectionalLight('#fff',3),hemi=new THREE.HemisphereLight('#bcd4ff','#6a5a48',.8);
sun.castShadow=true;sun.shadow.mapSize.setScalar(coarse?1024:2048);Object.assign(sun.shadow.camera,{left:-55,right:55,top:55,bottom:-55,far:400});sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;
scene.add(sun,sun.target,hemi);scene.fog=new THREE.Fog('#b9c6d4',140,900);
const pmrem=new THREE.PMREMGenerator(renderer);
let hour=16.5,night=0,day=1,envRT,envAt=-99;const lit=[];
const C=h=>new THREE.Color(h),mix=(a,b,t)=>C(a).lerp(C(b),t),smooth=(a,b,v)=>{const t=clamp((v-a)/(b-a),0,1);return t*t*(3-2*t)};
const envScene=new THREE.Scene(),envDome=new THREE.Mesh(new THREE.SphereGeometry(10,24,16),new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.BackSide}));
envDome.geometry.setAttribute('color',new THREE.BufferAttribute(new Float32Array(envDome.geometry.attributes.position.count*3),3));envScene.add(envDome);
function sunlight(force){
 const el=Math.sin((hour-6)/13.5*Math.PI)*(hour>6&&hour<19.5?58:18),up=el>0?el:el*1;day=smooth(-6,14,up);night=1-smooth(-3,9,up);const gold=1-smooth(4,28,up);
 const az=90+(hour-6)/13.5*180,p=new THREE.Vector3().setFromSphericalCoords(1,(90-up)*Math.PI/180,(180-az)*Math.PI/180);
 const photo=up>12;sky.visible=!photo;scene.background=photo?A.sky:null;scene.backgroundIntensity=.45+.55*day;if(FX.clouds){sky.visible=false;scene.background=null}
 const u=sky.material.uniforms;u.sunPosition.value.copy(p);u.turbidity.value=4+gold*4;u.rayleigh.value=1.1+gold*1.6;u.mieCoefficient.value=.005;u.mieDirectionalG.value=.82;
 sun.userData.dir=up>2?p:new THREE.Vector3(.35,.8,.4).normalize();sun.intensity=up>2?1+4.0*day:.7;sun.color.copy(up>2?mix('#ff9450','#fff0d6',1-gold):C('#8fa8ff'));
 hemi.intensity=1.7-1.4*day;hemi.color.copy(mix('#7d93d6','#bcd4ff',day));
 sun.intensity*=1-.8*U.uRain.value;hemi.intensity*=1-.25*U.uRain.value;U.trueSun.copy(p);U.uSun.value.copy(sun.userData.dir);U.uSunCol.value.copy(sun.color).multiplyScalar(sun.intensity);U.uNight.value=night;roomNight.value=night;roomNight.value=night;scene.fog.near=FX.air?5e4:140;scene.fog.far=FX.air?1e5:900;placesNight(night);flavorNight(night);if(signs)signs.mat.emissiveIntensity=.1+night*1.4;if(force)fx?.redraw();
 scene.fog.color.copy(mix('#121828',gold>.5&&day>.5?'#d9b79a':'#b4c6da',day));renderer.toneMappingExposure=.62+.4*(1-day);
 if(force||Math.abs(hour-envAt)>.35){envAt=hour;const top=mix('#0b1026','#6f9fd8',day),mid=mix('#1b2138','#d7e2ec',day),low=mix('#15161c','#7a7368',day),g=envDome.geometry,q=g.attributes.position,col=g.attributes.color;
  for(let i=0;i<q.count;i++){const y=q.getY(i)/10,c=y>0?mid.clone().lerp(top,y):mid.clone().lerp(low,Math.min(1,-y*4));col.setXYZ(i,c.r,c.g,c.b)}col.needsUpdate=true;
  envRT?.dispose();envRT=pmrem.fromScene(envScene,0,.1,100);scene.environment=envRT.texture}
 if(photo)scene.environment=A.sky;else if(envRT)scene.environment=envRT.texture;
 for(const m of lit)m.emissiveIntensity=Math.max(m.userData.day||0,m.userData.e*night)}
const clock=()=>{const h=Math.floor(hour),m=Math.floor(hour%1*60);return((h+11)%12+1)+':'+String(m).padStart(2,'0')+(h<12?' AM':' PM')};
/* ---------- painted textures ---------- */
function tex(w,h,fn,rep=true){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;if(rep)t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;return t}
function speck(k,w,h,n,a){for(let i=0;i<n;i++){k.fillStyle=`rgba(${R()<.5?'0,0,0':'255,255,255'},${R()*a})`;k.fillRect(R()*w,R()*h,1+R()*2,1+R()*2)}}
const std=(o)=>new THREE.MeshStandardMaterial({roughness:.9,...o});
// one facade tile = 2.6 m bay x 3.1 m floor
function facade(wall,mortar,brick,frame,glassy,photo){
 const map=tex(256,304,(k,w,h)=>{k.fillStyle=mortar;k.fillRect(0,0,w,h);
  if(brick)for(let y=0;y<h;y+=8)for(let x=-((y/8%2)*12);x<w;x+=25){k.fillStyle=wall;k.fillRect(x,y,23,6.5);k.fillStyle=`rgba(${R()<.5?'0,0,0':'255,220,190'},${R()*.25})`;k.fillRect(x,y,23,6.5)}
  else{k.fillStyle=wall;k.fillRect(0,0,w,h)}
  if(photo){const im=A.brick[photo].diff;k.filter=photo.includes('white')?'brightness(1.0) saturate(.38)':'brightness(1.5) saturate(1.05)';k.drawImage(im,0,0,w,h);k.filter='none'}
  speck(k,w,h,2500,.12);const x=glassy?8:66,y=glassy?14:62,ww=glassy?240:124,hh=glassy?270:178;
  k.fillStyle='#0006';k.fillRect(x-6,y-6,ww+12,hh+14);k.fillStyle=frame;k.fillRect(x-4,y-4,ww+8,hh+8);
  const gr=k.createLinearGradient(x,y,x+ww,y+hh);gr.addColorStop(0,'#5a7288');gr.addColorStop(.5,'#1d2a36');gr.addColorStop(1,'#34485a');k.fillStyle=gr;k.fillRect(x+3,y+3,ww-6,hh-6);
  if(!glassy){k.fillStyle='#d9d2c0aa';k.fillRect(x+3,y+3,ww-6,hh*.28);k.fillStyle=frame;k.fillRect(x,y+hh/2-3,ww,6);k.fillRect(x+ww/2-2,y,4,hh);k.fillStyle='#d8d2c4';k.fillRect(x-12,y+hh+4,ww+24,12);k.fillRect(x-10,y-18,ww+20,13)}
  else{k.fillStyle=frame;k.fillRect(x+ww/2,y,5,hh)}});
 const em=tex(256,304,(k,w,h)=>{k.fillStyle='#000';k.fillRect(0,0,w,h);k.fillStyle='#ffcf7a';glassy?k.fillRect(14,20,108,258):k.fillRect(70,66,116,82)});
 const m=std({map,bumpMap:map,bumpScale:.6,emissive:'#fff',emissiveMap:em,emissiveIntensity:0,roughness:glassy?.25:.9,metalness:glassy?.4:0,side:THREE.DoubleSide});m.userData.e=.7;lit.push(m);if(photo){const t=new THREE.Texture(A.brick[photo].nor);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.needsUpdate=true;m.bumpMap=null;m.normalMap=t}return m}
let FAC;const makeFacades=()=>FAC=[facade('#4a5a68','#4a5a68',0,'#9aa7b0',1),facade('#7d8b96','#7d8b96',0,'#c4ccd2',1)];
const asphalt=tex(512,512,(k,w,h)=>{k.fillStyle='#3b3b3e';k.fillRect(0,0,w,h);speck(k,w,h,16000,.22);
 for(let i=0;i<7;i++){k.fillStyle=`rgba(20,20,22,${.15+R()*.25})`;k.fillRect(R()*w,R()*h,30+R()*90,20+R()*70)}
 k.strokeStyle='#1b1b1dbb';k.lineWidth=1.5;for(let i=0;i<14;i++){let x=R()*w,y=R()*h;k.beginPath();k.moveTo(x,y);for(let j=0;j<12;j++){x+=R()*30-15;y+=R()*30-15;k.lineTo(x,y)}k.stroke()}});
const concrete=tex(256,256,(k,w,h)=>{k.fillStyle='#9b978f';k.fillRect(0,0,w,h);speck(k,w,h,7000,.15);k.strokeStyle='#0005';k.lineWidth=2;k.strokeRect(0,0,128,128);k.strokeRect(128,128,128,128);k.strokeRect(0,128,128,128);k.strokeRect(128,0,128,128);for(let i=0;i<25;i++){k.fillStyle='#0003';k.beginPath();k.arc(R()*w,R()*h,1+R()*3,0,TAU);k.fill()}});
const grass=tex(256,256,(k,w,h)=>{k.fillStyle='#4f6b33';k.fillRect(0,0,w,h);speck(k,w,h,9000,.25)});
const wood=tex(256,256,(k,w,h)=>{for(let x=0;x<w;x+=32){k.fillStyle=`hsl(26,40%,${24+R()*10}%)`;k.fillRect(x,0,31,h)}speck(k,w,h,2000,.1)});
const M={road:std({map:asphalt,bumpMap:asphalt,bumpScale:1.2,roughness:.82}),walk:std({map:concrete,bumpMap:concrete,bumpScale:.8}),ground:std({map:concrete,color:'#8d8a84'}),grass:std({map:grass}),water:std({color:'#2c4a55',roughness:.08,metalness:.6}),
 roof:std({color:'#3d3b3a',side:THREE.DoubleSide}),trim:std({color:'#e4ded0'}),stoop:std({color:'#b9b3a6'}),yellow:std({color:'#d9a622'}),white:std({color:'#d8d6cf'}),dark:std({color:'#222326',metalness:.5,roughness:.5}),
 hole:std({color:'#0c0b0a',roughness:1}),rim:std({color:'#4a4845'}),patch:std({color:'#2f3032',roughness:.95}),leafa:std({color:'#8a6a1f',side:THREE.DoubleSide}),leafb:std({color:'#6e4a1e',side:THREE.DoubleSide}),plaster:std({color:'#d8ccb6',side:THREE.DoubleSide}),floor:std({map:wood,side:THREE.DoubleSide}),glass:std({color:'#10181f',roughness:.05,metalness:.8}),bark:std({color:'#4a382a'}),leaf:std({color:'#4d6a2c'}),
 rat:std({color:'#4c4038'}),bag:std({color:'#17181a',roughness:.35}),wire:std({color:'#111'}),red:std({color:'#a8201c'})};
/* ---------- map data ---------- */
let MAP,roads=[],grid=new Map(),nodes=new Map();
const key=(x,y)=>x*65536+y;
function segD(x,z,s){const dx=s.c-s.a,dz=s.d-s.b,t=clamp(((x-s.a)*dx+(z-s.b)*dz)/(dx*dx+dz*dz||1),0,1),px=s.a+dx*t,pz=s.b+dz*t;return{d:Math.hypot(x-px,z-pz),x:px,z:pz,s}}
function near(x,z,rad=1){let best=null;const cx=Math.floor(x/CELL),cz=Math.floor(z/CELL);for(let i=-rad;i<=rad;i++)for(let j=-rad;j<=rad;j++)for(const s of grid.get(key(cx+i,cz+j))||[]){const q=segD(x,z,s);if(!best||q.d<best.d)best=q}return best}
function onAsphalt(x,z,pad=0){const cx=Math.floor(x/CELL),cz=Math.floor(z/CELL);for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(const s of grid.get(key(cx+i,cz+j))||[])if(segD(x,z,s).d<WID[s.r.c]/2+pad)return true;return false}
function loadMap(){
 for(const r of MAP.roads){let q=r.slice(2);if(!r[0]&&/Betsy Ross|North–South|Schuylkill Exp/.test(MAP.names[r[1]])){const o=[q[0],q[1]];for(let i=2;i<q.length;i+=2){const L=Math.hypot(q[i]-q[i-2],q[i+1]-q[i-1]),n=Math.ceil(L/60);for(let k=1;k<=n;k++)o.push(q[i-2]+(q[i]-q[i-2])*k/n,q[i-1]+(q[i+1]-q[i-1])*k/n)}q=o}const rd={c:r[0],n:r[1],p:q};roads.push(rd);const p=rd.p;
  for(const e of[0,p.length-2]){const k=p[e]+','+p[e+1];if(!nodes.has(k))nodes.set(k,[]);nodes.get(k).push({r:rd,dir:e?-1:1})}
  for(let i=0;i+3<p.length;i+=2){const s={a:p[i],b:p[i+1],c:p[i+2],d:p[i+3],r:rd};for(let x=Math.floor(Math.min(s.a,s.c)/CELL);x<=Math.floor(Math.max(s.a,s.c)/CELL);x++)for(let z=Math.floor(Math.min(s.b,s.d)/CELL);z<=Math.floor(Math.max(s.b,s.d)/CELL);z++){const k=key(x,z);if(!grid.has(k))grid.set(k,[]);grid.get(k).push(s)}}}
 for(const[list,m,y]of[[MAP.water,M.water,.015],[MAP.park,M.grass,.01]])for(const rings of list){
  const v=r=>{const o=[];for(let i=0;i<r.length-2;i+=2)o.push(new THREE.Vector2(r[i],r[i+1]));return o};
  const sh=new THREE.Shape(v(rings[0]));sh.holes=rings.slice(1).map(h=>new THREE.Path(v(h)));
  const g=new THREE.ShapeGeometry(sh);const p=g.attributes.position,uv=g.attributes.uv,n=g.attributes.normal;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getY(i);p.setXYZ(i,x,y,z);uv.setXY(i,x/6,z/6);n.setXYZ(i,0,1,0)}
  const ix=g.index.array;for(let i=0;i<ix.length;i+=3){const t=ix[i+1];ix[i+1]=ix[i+2];ix[i+2]=t}const mesh=new THREE.Mesh(g,m);mesh.receiveShadow=true;scene.add(mesh)}
}
/* ---------- building tiles ---------- */
const tiles=new Map(),blds=new Map(); // blds: chunk key -> footprints
const packs=new Map(),pack=k=>packs.get(k)||packs.set(k,fetch(`b/${k}.json`).then(r=>r.ok?r.json():{}).catch(()=>({}))).get(k);
function wantTiles(x,z){const jobs=[];for(const dx of[-350,350])for(const dz of[-350,350]){const tx=Math.floor((x+dx)/T),tz=Math.floor((z+dz)/T),k=tx+'_'+tz;
 if(!tiles.has(k))tiles.set(k,{done:false,p:pack(Math.floor(tx/4)+'_'+Math.floor(tz/4)).then(all=>{const list=all[k]||[];
  for(const a of list){if(replaced(a[0],tx*T+a[1]/10,tz*T+a[2]/10)&&a.length>15)continue;let px=0,pz=0,cx=0,cz=0;const pts=[];for(let i=1;i<a.length;i+=2){px+=a[i];pz+=a[i+1];const q=[tx*T+px/10,tz*T+pz/10];pts.push(q);cx+=q[0];cz+=q[1]}
   cx/=pts.length;cz/=pts.length;const H=underDeck(pts,a[0]/10);if(!H)continue;const ck=key(Math.floor(cx/CH),Math.floor(cz/CH));if(!blds.has(ck))blds.set(ck,[]);blds.get(ck).push({h:H,pts,cx,cz})}
  tiles.get(k).done=true})});
 jobs.push(tiles.get(k))}return jobs}
/* ---------- chunk meshes ---------- */
const paved=z=>!(z.china||z.stoop&&z.litter<.45),groundFor=z=>z.busy<.7||z.lots===0&&z.busy>1.2&&!z.pack?M.lot:z.tree>1.3||z.porch>.35?M.yard:M.slab;
const chunks=new Map(),doors=[],TIME={value:0};let signs,names,cull;
function* typed(a){const o=new Float32Array(a.length);for(let i=0;i<a.length;i++){if(i%60000===59999)yield;o[i]=a[i]}return o}
class Batch{constructor(){this.m=new Map()}
 quad(m,a,b,c,d,uv){let o=this.m.get(m);if(!o)this.m.set(m,o={p:[],u:[]});for(const i of[0,1,2,0,2,3]){o.p.push(...[a,b,c,d][i]);o.u.push(...uv[i])}}
 flat(m,a,b,c,d,y,s=4){const v=q=>[q[0],y,q[1]],u=q=>[q[0]/s,q[1]/s];this.quad(m,v(a),v(d),v(c),v(b),[u(a),u(d),u(c),u(b)])}
 geo(m,g,x,y,z,ry=0,sx=1,sy=1,sz=1){let o=this.m.get(m);if(!o)this.m.set(m,o={p:[],u:[]});const P=g.attributes.position,T=g.attributes.uv,I=g.index,n=I?I.count:P.count,c=Math.cos(ry),s=Math.sin(ry),q=n>300?g.attributes.normal:null,N=q&&new Float32Array(n*3);if(q)(o.s||=[]).push([o.p.length,N]);for(let i=0;i<n;i++){const j=I?I.getX(i):i,a=P.getX(j)*sx,b=P.getZ(j)*sz;o.p.push(a*c+b*s+x,P.getY(j)*sy+y,b*c-a*s+z);if(T)o.u.push(T.getX(j),T.getY(j));else o.u.push(0,0);if(q){const e=q.getX(j)/sx,f=q.getY(j)/sy,h=q.getZ(j)/sz,l=Math.hypot(e,f,h)||1;N[i*3]=(e*c+h*s)/l;N[i*3+1]=f/l;N[i*3+2]=(h*c-e*s)/l}}}
 *steps(group,cast){for(const[m,o]of this.m){yield;const g=new THREE.BufferGeometry();const P=yield*typed(o.p),N=new Float32Array(P.length);g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('uv',new THREE.BufferAttribute(yield*typed(o.u),2));/* flat normals, a slice at a time */for(let i=0;i<P.length;i+=9){if(i%45000===0&&i)yield;const ax=P[i+3]-P[i],ay=P[i+4]-P[i+1],az=P[i+5]-P[i+2],bx=P[i+6]-P[i],by=P[i+7]-P[i+1],bz=P[i+8]-P[i+2],x=ay*bz-az*by,y=az*bx-ax*bz,z=ax*by-ay*bx,l=Math.hypot(x,y,z)||1;for(let k=0;k<9;k+=3){N[i+k]=x/l;N[i+k+1]=y/l;N[i+k+2]=z/l}}for(const[at,n]of o.s||[])N.set(n,at);/* rounded things keep their own smooth shading */g.setAttribute('normal',new THREE.BufferAttribute(N,3));const mesh=new THREE.Mesh(g,m);mesh.castShadow=cast;mesh.receiveShadow=true;group.add(mesh)}}}
const BOX=new THREE.BoxGeometry(1,1,1),CYL=new THREE.CylinderGeometry(1,1,1,8),BALL=new THREE.IcosahedronGeometry(1,1),DISC=new THREE.CircleGeometry(1,28).rotateX(-Math.PI/2),
 wob=(n,r,k,s)=>{const g=new THREE.CircleGeometry(1,n).rotateX(-Math.PI/2),p=g.attributes.position;for(let i=1;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),q=r*(1+k*(Math.sin(a*3+s)*.5+Math.sin(a*5+s*2.3)*.3+Math.sin(a*8+s*4.1)*.25));p.setX(i,Math.cos(a)*q);p.setZ(i,Math.sin(a)*q*.72)}return g},POTS=[1,2.4,4.2,5.7].map(s=>[wob(26,1.18,.22,s),wob(26,.86,.26,s+.2)]),PATCH=new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),
 LEAFG=(()=>{const s=new THREE.Shape();s.moveTo(-.045,0);s.quadraticCurveTo(-.01,.034,.045,0);s.quadraticCurveTo(-.01,-.034,-.045,0);return new THREE.ShapeGeometry(s,4).rotateX(-Math.PI/2)})(),CAN=new THREE.CylinderGeometry(.033,.033,.12,12).rotateZ(Math.PI/2),
 BAG=(()=>{const g=new THREE.IcosahedronGeometry(.3,3),p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i),a=Math.atan2(z,x),f=1+.07*Math.sin(a*7+y*9)+.05*Math.sin(a*13-y*17),t=(y+.3)/.6;f*=t>.78?1-(t-.78)*3.4:1;p.setXYZ(i,x*f,Math.max(-.2,y*(t>.78?1.22:.86)*(1+.04*Math.sin(a*5)))+.2,z*f)}g.computeVertexNormals();return g})();
const signCache=new Map();
function sign(text){if(!signCache.has(text))signCache.set(text,std({map:tex(512,96,(k,w,h)=>{k.fillStyle='#0d5a37';k.fillRect(0,0,w,h);k.strokeStyle='#fff';k.lineWidth=5;k.strokeRect(5,5,w-10,h-10);k.fillStyle='#fff';k.font='bold 52px system-ui';k.textAlign='center';k.textBaseline='middle';k.fillText(text,w/2,h/2+3,w-30)},false),side:THREE.DoubleSide}));return signCache.get(text)}
function wallQuad(b,m,A,B,y0,y1,h=y1){const L=Math.hypot(B[0]-A[0],B[1]-A[1]),u=bays(L)||Math.min(.22,L/2.6),v=y=>y/h*floorsOf(h);b.quad(m,[A[0],y0,A[1]],[B[0],y0,B[1]],[B[0],y1,B[1]],[A[0],y1,A[1]],[[0,v(y0)],[u,v(y0)],[u,v(y1)],[0,v(y1)]])}
function building(B,ch,bt,rand){
 const n=B.pts.length;if(LM)for(const v of LM.solid)if(Math.hypot(B.cx-v.x,B.cz-v.z)<v.r&&(!v.big||n>20)){if(v.keep)for(let i=0;i<n;i++)ch.walls.push([B.pts[i],B.pts[(i+1)%n]]);return}
 let area=0;for(let i=0;i<n;i++){const a=B.pts[i],c=B.pts[(i+1)%n];area+=a[0]*c[1]-c[0]*a[1]}
 const sgn=area>0?1:-1;area=Math.abs(area/2);
 const h=B.h||(area>600?9+rand()*5:area<45?3:6.3+(rand()<.3?3.1:0)),glassy=h>30&&rand()<.72,st=styleOf(B,h,area,glassy,civicAt(B.cx,B.cz,clamp(Math.sqrt(area)*.62,9,42)),near);
 const m=glassy?FAC[rand()*2|0]:wallMaterial(st.k==='tower'?(rand()<.5?'concrete':'limestone'):st.wall,st.k==='mill'?'window':st.up||'window',st.tone);if(h>ch.top)ch.top=h;
 let door=null;
 if(h<20&&area>35&&area<900){let best=26;for(let i=0;i<n;i++){const a=B.pts[i],c=B.pts[(i+1)%n],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<2.2)continue;const mx=(a[0]+c[0])/2,mz=(a[1]+c[1])/2,q=near(mx,mz);if(q&&q.d<best){best=q.d;door={i,L}}}}
 for(let i=0;i<n;i++){const a=B.pts[i],c=B.pts[(i+1)%n],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<.05)continue;ch.fronts.push({a,c,L,h,m,B,area,glassy,sgn,i,door:!!door&&door.i===i,col:['#3a1f18','#16324a','#1f3d2c','#7c1f1f','#e0ddd4'][rand()*5|0]})}
 B.glassy=glassy;ch.roofs.push([B.cx,h,B.cz,area,B]);
 const shape=B.pts.map(p=>new THREE.Vector2(p[0],p[1]));
 for(const t of THREE.ShapeUtils.triangulateShape(shape,[])){const[a,b,c]=t.map(i=>B.pts[i]);bt.quad(M.roof,[a[0],h,a[1]],[b[0],h,b[1]],[c[0],h,c[1]],[c[0],h,c[1]],[[0,0],[1,0],[1,1],[1,1]])}
}
function* raiseWalls(ch,bt){let k=0;const all=new Set(ch.fronts.map(f=>f.B));for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(const B of blds.get(key(ch.x+i,ch.z+j))||[])all.add(B);for(const B of all)B.rad??=Math.max(...B.pts.map(p=>Math.hypot(p[0]-B.cx,p[1]-B.cz)));
 const shared=(B,x,z)=>{for(const o of all)if(o!==B&&Math.hypot(o.cx-x,o.cz-z)<o.rad&&inPts(x,z,o.pts))return true;return false};
 for(const f of ch.fronts){if(++k%40===0)yield;const{a,c,L,h,m,B,area,glassy,sgn,i}=f,ux=(c[0]-a[0])/L,uz=(c[1]-a[1])/L,ox=uz*sgn,oz=-ux*sgn,at=(t,o=0)=>[a[0]+ux*t+ox*o,a[1]+uz*t+oz*o],nb=bays(L)||Math.min(.22,L/2.6),fl=floorsOf(h),K=Math.floor(Math.abs(Math.sin(a[0]*1.7+c[1]*3.1))*61),party=shared(B,...at(L*.5,.5))&&shared(B,...at(L*.25,.5))||shared(B,...at(L*.5,.5))&&shared(B,...at(L*.75,.5)),tight=party||shared(B,...at(L*.5,2.4)),q=(ta,tb,y0,y1)=>{if(tb-ta<.01||y1-y0<.01)return;const A=at(ta),C=at(tb),u=t=>t/L*nb+K,v=y=>y/h*fl;bt.quad(m,[A[0],y0,A[1]],[C[0],y0,C[1]],[C[0],y1,C[1]],[A[0],y1,A[1]],[[u(ta),v(y0)],[u(tb),v(y0)],[u(tb),v(y1)],[u(ta),v(y1)]])};
  if(f.shops){let t=0;for(const s of f.shops.sort((x,y)=>x.t0-y.t0)){q(t,s.t0,0,h);if(s.t0-t>.05)ch.walls.push([at(t),at(s.t0)]);q(s.t0,s.t1,3.01,h);s.h=h;t=s.t1}q(t,L,0,h);if(L-t>.05)ch.walls.push([at(t),c]);ch.faces.push({a,b:c,h,B,area,glassy,ox,oz,party,tight});continue}
  if(f.door){const w=1.15,t0=clamp(L*.28-w/2,.35,L-w-.35),t1=t0+w;q(0,t0,0,h);q(t1,L,0,h);q(t0,t1,2.45,h);const ang=Math.atan2(uz,ux),mid=at(t0+w/2,.06);for(const t of[t0-.06,t1+.06]){const p=at(t,.04);bt.geo(M.trim,BOX,p[0],1.25,p[1],-ang,.12,2.5,.12)}bt.geo(M.trim,BOX,mid[0],2.55,mid[1],-ang,1.45,.2,.16);
   const x=at(t0+w/2)[0],z=at(t0+w/2)[1],d={col:f.col,p0:at(t0),base:-ang,sgn,open:0,want:0,x,z,seg:[at(t0),at(t1)],B,ch,inner:false,i,t0,t1,locked:Math.abs(Math.sin(x*3.1+z*7.7))>.55};if(B.style?.empty||B.style?.civic==='worship')d.locked=d.shut=true;doors.push(d);ch.doors.push(d);ch.walls.push([a,at(t0)],[at(t1),c]);ch.faces.push({a,b:at(t0),h,B,area,glassy,ox,oz,party,tight},{a:at(t1),b:c,h,B,area,glassy,ox,oz,party,tight});continue}
  q(0,L,0,h);ch.walls.push([a,c]);ch.faces.push({a,b:c,h,B,area,glassy,ox,oz,party,tight})}}
function interior(d){d.inner=true;const{B,ch}=d,n=B.pts.length,a=B.pts[d.i],c=B.pts[(d.i+1)%n],L=Math.hypot(c[0]-a[0],c[1]-a[1]),ux=(c[0]-a[0])/L,uz=(c[1]-a[1])/L,ox=uz*d.sgn,oz=-ux*d.sgn,ry=Math.atan2(ox,oz),rx=Math.cos(ry),rz=-Math.sin(ry),ok=(x,e)=>inPts(d.x+rx*x-ox*e,d.z+rz*x-oz*e,B.pts);
 // the biggest rectangle that fits behind this door
 let l=.9,r=.9;for(const e of[.4,.8,1.2,1.6,2,2.4,2.8,3.2]){if(ok(-e-.12,.3)&&ok(-e-.12,3))l=Math.max(l,e)}for(const e of[.4,.8,1.2,1.6,2,2.4,2.8,3.2]){if(ok(e+.12,.3)&&ok(e+.12,3))r=Math.max(r,e)}let D=2.5;for(let e=2.5;e<=10.5;e+=.25){if(ok(-l+.05,e+.1)&&ok(r-.05,e+.1)&&ok(0,e+.1))D=e;else break}
 const m=(r-l)/2,u={kind:'home',home:true,on:true,v:0,x:d.x+rx*m,z:d.z+rz*m,ux,uz,ox,oz,ry,rx,rz,w:l+r,D,door:-m,side:-1,zone:hoodAt(d.x,d.z).s,ch};ch.units.push(u);const at=(x,e)=>[u.x+rx*x-ox*e,u.z+rz*x-oz*e],W=u.w/2;ch.walls.push([at(-W,0),at(-W,D)],[at(W,0),at(W,D)],[at(-W,D),at(W,D)])}
const roomLight=new THREE.PointLight('#ffd9a0',0,9,2);scene.add(roomLight);
const cellsSegs=(cx,cz)=>{const set=new Set();for(let i=Math.floor(cx*CH/CELL);i<=Math.floor((cx+1)*CH/CELL);i++)for(let j=Math.floor(cz*CH/CELL);j<=Math.floor((cz+1)*CH/CELL);j++)for(const s of grid.get(key(i,j))||[])set.add(s);return set};
function* makeChunk(cx,cz){
 const ch={x:cx,z:cz,top:6,group:new THREE.Group(),small:new THREE.Group(),fronts:[],trees:[],lamps:[],steam:[],flags:[],civic:[],faces:[],roofs:[],shops:[],weeds:[],flowers:[],pots:[],walls:[],doors:[],cars:[],posts:[],holes:[]},bt=new Batch(),flat=new Batch(),rand=rng((cx*73856093^cz*19349663)>>>0);
 const inside=(x,z)=>x>=cx*CH&&z>=cz*CH&&x<(cx+1)*CH&&z<(cz+1)*CH,segs=cellsSegs(cx,cz),zone=hoodAt((cx+.5)*CH,(cz+.5)*CH).s,mapped=real('tree',cx,cz).length>2;let work=0;
ph='roads'; for(const s of segs){yield;
  const L=Math.hypot(s.c-s.a,s.d-s.b);if(!L||!inside((s.a+s.c)/2,(s.b+s.d)/2)||highRoad((s.a+s.c)/2,(s.b+s.d)/2,s.r.c))continue;
  const ux=(s.c-s.a)/L,uz=(s.d-s.b)/L,nx=-uz,nz=ux,w=WID[s.r.c]/2,at=(t,o)=>[s.a+ux*t+nx*o,s.b+uz*t+nz*o],ang=-Math.atan2(uz,ux);
  const strip=(m,t0,t1,o0,o1,y)=>flat.flat(m,at(t0,o0),at(t1,o0),at(t1,o1),at(t0,o1),y);
  const oth=others(s),cross=oth.filter(o=>o.r!==s.r);strip(M.walk,-.5,L+.5,-w-SW,w+SW,.03);strip(M.road,-.3,L+.3,-w,w,.05+s.r.c*-.001);
  flat.geo(M.road,DISC,s.a,.048,s.b,0,w,1,w);flat.geo(M.road,DISC,s.c,.0475,s.d,0,w,1,w);for(const e of[[s.a,s.b],[s.c,s.d]])flat.geo(M.walk,DISC,e[0],.029,e[1],0,w+SW,1,w+SW);
  const gapd=(o0,o1,dash)=>{for(const[t0,t1]of runs(s,(o0+o1)/2,cross,dash?1:4.6))if(!dash)strip(M.yellow,t0,t1,o0,o1,.06);else for(let t=t0+2;t<t1-3;t+=7)strip(M.white,t,t+3,o0,o1,.06)};
  if(s.r.c<3){gapd(-.18,-.06);gapd(.06,.18);if(s.r.c<2)for(const o of[-w*.5,w*.5])gapd(o-.06,o+.06,true)}
  const kerb=(x,z,a,l)=>bt.geo(M.stoop,BOX,x,.075,z,a,l,.15,.17);
  for(const o of[-w-.06,w+.06])for(const[t0,t1]of runs(s,o,oth,.02)){const n=Math.max(1,Math.ceil((t1-t0)/24));for(let i=0;i<n;i++){const p=at(t0+(t1-t0)*(i+.5)/n,o);kerb(p[0],p[1],ang,(t1-t0)/n)}}
  for(const e of[[s.a,s.b],[s.c,s.d]])cornerArc(e[0]+','+e[1],e[0],e[1],w,kerb);
  yield;// street life
  for(let t=rand()*14;t<L;t+=9+rand()*22){ // potholes
   const r=Math.min(w*.16,.22+rand()*.4),o=(rand()*2-1)*(w-1.2-r*1.4),p=at(t,o),ha=rand()*6,H=POTS[rand()*POTS.length|0];
   if(rand()<.55){flat.geo(M.patch,PATCH,p[0],.0615,p[1],ang,.9+rand()*2.2,1,.7+rand()*1.1);continue}
   flat.geo(M.rim,H[0],p[0],.062,p[1],ha,r,1,r);flat.geo(M.hole,H[1],p[0],.064,p[1],ha,r,1,r);if(s.r.c<=3&&rand()<.05)ch.steam.push(p);ch.holes.push([p[0],p[1],r])}
  yield;for(let t=1;t<L;t+=1.3+rand()*4){if(++work%14===0)yield;const side=rand()<.5?-1:1,p=at(t,side*(w+(rand()<.7?.25:rand()*SW))),k=rand();
   const y=onAsphalt(p[0],p[1])?.053:.034;if(k<.5)flat.geo([M.leafa,M.leafb,M.leafb,M.trim][rand()*4|0],LEAFG,p[0],y+.004,p[1],rand()*6,.7+rand()*.6,1,.7+rand()*.6);
   else if(k<.6)bt.geo([M.red,M.dark,M.trim][rand()*3|0],KIT.l_can.parts[0][0],p[0],y+.004,p[1],rand()*6,1,1,1)}
  yield;for(let t=8+rand()*10;t<L-4;t+=24+rand()*14){const side=rand()<.5?-1:1,p=at(t,side*(w+.55)),k=rand();
   if(k<.34){ // utility pole with arm and wires
    bt.geo(M.bark,CYL,p[0],4,p[1],0,.14,8,.14);bt.geo(M.bark,BOX,p[0],7.6,p[1],ang,.12,.12,1.6);
    for(const z of[-.7,0,.7]){const q=at(t+14,side*(w+.55)+z);bt.geo(M.wire,BOX,(q[0]+p[0]+nx*z)/2,7.7,(q[1]+p[1]+nz*z)/2,ang,28,.015,.015)}
    bt.geo(M.dark,CYL,p[0]+nx*.2,6.9,p[1]+nz*.2,0,.17,.62,.17);ch.posts.push([p[0],p[1],.2])}
   else if(k<.5){}
   else if(k<.75){for(let i=0;i<2+rand()*4;i++)bt.geo(M.bag,KIT.l_bag.parts[0][0],p[0]+rand()-.5,.03,p[1]+rand()-.5,rand()*6,.8+rand()*.3,.8+rand()*.3,.8+rand()*.3);bt.geo(M.dark,CYL,p[0]+ux*.9,.5,p[1]+uz*.9,0,.3,1,.3);ch.posts.push([p[0]+ux*.9,p[1]+uz*.9,.35])}
   else if(!mapped&&rand()<zone.tree*.62){ch.trees.push([p[0],0,p[1],rand()*6,.75+rand()*.45]);ch.posts.push([p[0],p[1],.18])}}
  if(s.r.c>=1&&L>14)for(const side of[-1,1])for(const[t0,t1]of runs(s,side*(w-1.05),cross,6.5))for(let t=t0+3;t<t1-3;t+=6.4)if(rand()<(s.r.c===4?.05:.13+zone.busy*.05)){const p=at(t,side*(w-1.05));if(!inside(...p)||rushing()&&!carPool.length)continue;yield;ch.cars.push(makeCar(p[0],p[1],s.r.c>=3?Math.atan2(uz,ux):Math.atan2(uz*side,ux*side)))}
 }

 {const g=paved(zone)?groundFor(zone):null;if(g){const a=[cx*CH,cz*CH],b=[(cx+1)*CH,cz*CH],c=[(cx+1)*CH,(cz+1)*CH],d=[cx*CH,(cz+1)*CH];flat.flat(g,a,b,c,d,-.008)}}yield;
ph='buildings'; for(const B of blds.get(key(cx,cz))||[]){building(B,ch,bt,rand);if(++work%7===0)yield}
ph='infill'; yield*infill(cx,cz,CH,segs,inside,rand,WID,blds,onAsphalt,(x,z)=>openLand(x,z)||inLot(x,z,2),building,ch,bt,flat,M);
ph='assign'; assignShops(ch,cx,cz,CH,near,blds);yield;ph='walls';yield*raiseWalls(ch,bt);
 if(ch.doors.length)hang(ch);
 ch.sign=(a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz)||1;let ox=dz/L,oz=-dx/L;const mx=a[0]+dx/2,mz=a[1]+dz/2,q=near(mx,mz);if(q&&(q.x-mx)*ox+(q.z-mz)*oz<0){ox=-ox;oz=-oz}return[ox,oz]};
 yield;const main=ch.group;ch.group=ch.small;ph='signs';yield*furnish(ch,segs,inside,flat,M,names,onAsphalt,rand);yield;ph='props';chunkProps(ch,segs,inside,rand,WID,onAsphalt);yield;ph='street';yield*chunkStreet(ch,segs,inside,rand,WID,zone);yield;ch.group=main;
ph='fronts'; shopFronts(ch,near,onAsphalt,signs);yield;
ph='dress'; yield*dress(ch,near,onAsphalt,WID,segs,inside,CH);yield;ph='flavor';flavor(ch,segs,inside,near,onAsphalt,WID,signs,rand);yield;
 finishInfill({...ch,group:ch.small});
 if(ch.flags.length)ch.small.add(flagMesh(ch.flags,TIME));if(ch.planters.length){ch.pots3=planters(ch.planters);ch.small.add(ch.pots3);for(const p of ch.planters)ch.posts.push(p.post=[p[0],p[1],.6])}
 if(ch.lamps.length)ch.small.add(lampPools(ch.lamps));yield;
ph='batch'; yield*bt.steps(ch.group,true);yield*flat.steps(ch.group,false);ph='flat';yield*flattenSteps(ch.group,true);ph='flat2';yield*flattenSteps(ch.small,true);
ph='tail'; if(ch.trees.length){ch.grove=plant(ch.trees);main.add(ch.grove)}main.add(ch.small);
 const lo=new THREE.Vector3(cx*CH-3,-1,cz*CH-3),hi=new THREE.Vector3((cx+1)*CH+3,ch.top+7,(cz+1)*CH+3);ch.see=cull.add(lo,hi);
 for(const t of ch.tiles)t.see=cull.add(new THREE.Vector3(t.x-CH/4-2,-1,t.z-CH/4-2),new THREE.Vector3(t.x+CH/4+2,Math.min(ch.top,34)+5,t.z+CH/4+2));
 return ch}
const KN=[1.04,1.05],doorMat=std({roughness:.45}),dummy=new THREE.Object3D(),turnM=new THREE.Matrix4(),knobAt=new THREE.Matrix4(),rotZ=new THREE.Matrix4(),dv=new THREE.Vector3();
/* a street's doors share four kinds of part; each door keeps its number in the list */
function hang(ch){const k=ch.doors.length,mk=(n,knob)=>KIT[n].parts.map(([g,m])=>{const paint=m.name==='doorpaint',im=new THREE.InstancedMesh(g,paint?doorMat:m,k);im.userData.knob=knob;im.userData.paint=paint;im.castShadow=!knob;im.receiveShadow=true;return im}),near_=[...mk('doorleaf'),...mk('doorhw'),...mk('doorknob',true)],far_=[...mk('doorleaf_lo'),...mk('doorhw_lo')],l=[...near_,...far_];ch.doorLod=[near_,far_];for(const m of near_)m.visible=false;ch.doors.forEach((d,i)=>{d.n=i;d.set=l;for(const m of l)if(m.userData.paint)m.setColorAt(i,new THREE.Color(d.col));swing(d)});for(const m of l){m.computeBoundingSphere();ch.small.add(m)}}
function swing(d){dummy.position.set(d.p0[0],0,d.p0[1]);dummy.rotation.set(0,d.base-d.open*1.6*d.sgn,0);dummy.updateMatrix();knobAt.makeTranslation(KN[0],KN[1],0).multiply(rotZ.makeRotationZ(d.turn||0));for(const m of d.set){m.setMatrixAt(d.n,m.userData.knob?turnM.multiplyMatrices(dummy.matrix,knobAt):dummy.matrix);m.instanceMatrix.needsUpdate=true}}
/* where the knob is right now, on the side facing (x,z) */
function knobPos(d,x,z,out){const a=d.base-d.open*1.6*d.sgn,c=Math.cos(a),q=Math.sin(a),nx=q,nz=c,s=Math.sign((x-d.p0[0])*nx+(z-d.p0[1])*nz)||1;return out.set(d.p0[0]+c*KN[0]+nx*.085*s,KN[1],d.p0[1]-q*KN[0]+nz*.085*s)}
let leaves;function leafCards(){if(leaves)return leaves;const t=tex(256,256,(k,w,h)=>{k.clearRect(0,0,w,h);for(let i=0;i<520;i++){const a=R()*TAU,r=Math.sqrt(R())*112,x=128+Math.cos(a)*r,y=128+Math.sin(a)*r;k.fillStyle=`hsl(${70+R()*45},${40+R()*30}%,${20+R()*26}%)`;k.beginPath();k.ellipse(x,y,9+R()*5,4+R()*3,R()*TAU,0,TAU);k.fill()}},false);
 const m=new THREE.MeshStandardMaterial({map:t,alphaTest:.5,side:THREE.DoubleSide,roughness:.8}),cards=[],r=rng(7);
 for(let i=0;i<38;i++){const g=new THREE.PlaneGeometry(1.5,1.5);g.rotateX(r()*3-1.5);g.rotateY(r()*6.3);const a=r()*TAU,d=Math.sqrt(r())*1.9;g.translate(Math.cos(a)*d,4.3+(r()-.5)*2.6,Math.sin(a)*d);cards.push(g)}
 return leaves={parts:[[mergeGeometries(cards),m]]}}
let poolGeo,poolMat;function lampPools(list){poolGeo||=new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2);poolMat||=new THREE.ShaderMaterial({uniforms:{uNight:U.uNight},vertexShader:'varying vec2 vP;void main(){vP=position.xz*2.;gl_Position=projectionMatrix*viewMatrix*modelMatrix*instanceMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 vP;uniform float uNight;void main(){float d=length(vP);if(d>1.)discard;float k=pow(1.-d,1.7)*uNight;gl_FragColor=vec4(vec3(9.,5.6,2.7)*k,1.);}',transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.DstColorFactor,blendDst:THREE.OneFactor,polygonOffset:true,polygonOffsetFactor:-6});
 const im=new THREE.InstancedMesh(poolGeo,poolMat,list.length),d=new THREE.Object3D();list.forEach((l,i)=>{d.position.set(l[0],.085,l[2]);d.scale.setScalar(l[1]*3.1);d.updateMatrix();im.setMatrixAt(i,d.matrix)});im.computeBoundingSphere();im.renderOrder=2;im.userData.pool=true;return im}
const lampMat=std({color:'#fff2cc',emissive:'#ffca70'});lampMat.userData.e=4;lampMat.emissiveIntensity=0;lit.push(lampMat);
let idle=false,job=null;const BUDGET=coarse?3:4.5,showing=[];
function dropChunk(k,c){dropRooms(c,scene);scene.remove(c.group);cull.remove(c.see);for(const t of c.tiles)cull.remove(t.see);dropGroves(c.grove);c.group.traverse(o=>{if(o.isInstancedMesh){if(!o.userData.shared)o.dispose();return}if(o.isMesh&&!o.isLOD&&!o.geometry.userData.shared&&o.geometry!==BOX&&o.geometry!==BALL&&o.parent!==null&&!isKit(o.geometry))o.geometry.dispose()});
 for(const d of c.doors){const i=doors.indexOf(d);if(i>=0)doors.splice(i,1)}for(const car of c.cars)if(car!==P.car&&!car.moved)dropCar(car);chunks.delete(k)}
let kitGeos;const isKit=g=>(kitGeos||=new Set(Object.values(KIT).flatMap(k=>k.parts.map(p=>p[0])))).has(g);
function* stream(){for(;;){const cx=Math.floor(P.x/CH),cz=Math.floor(P.z/CH);let best=null,bd=1e9;const fx=Math.cos(cam.yaw)*.6,fz=Math.sin(cam.yaw)*.6;
  for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++){const k=key(cx+i,cz+j);if(chunks.has(k))continue;const t=tiles.get(Math.floor((cx+i+.5)*CH/T)+'_'+Math.floor((cz+j+.5)*CH/T));if(!t||!t.done)continue;const d=Math.hypot(i-fx,j-fz);if(d<bd){bd=d;best=[k,cx+i,cz+j]}}
  for(const[k,c]of chunks)if(Math.abs(c.x-cx)>4||Math.abs(c.z-cz)>4){dropChunk(k,c);yield}
  if(!best){yield true;continue}
  const ch=yield*makeChunk(best[1],best[2]);ph='attach';const kids=[...ch.group.children];ch.group.clear();scene.add(ch.group);chunks.set(best[0],ch);let n=0;for(const o of kids){ch.group.add(o);if(++n%5===0)yield}}}
function work(ms){job||=stream();const t=performance.now();do{const q=performance.now(),v=job.next().value,e=performance.now()-q;if(window.__prof){const k=ph;(__prof[k]||=[0,0,0]);__prof[k][0]++;__prof[k][1]+=e;__prof[k][2]=Math.max(__prof[k][2],e)}if(v===true)return true}while(performance.now()-t<ms);return false}
let ph='';const lap=(k,f)=>{if(!window.__prof)return f();const q=performance.now(),r=f(),e=performance.now()-q,p=__prof[k]||=[0,0,0];p[0]++;p[1]+=e;p[2]=Math.max(p[2],e);return r};
/* ---------- cars ---------- */
function extrude(pts,depth,bevel){const s=new THREE.Shape(pts.map(p=>new THREE.Vector2(...p)));const g=new THREE.ExtrudeGeometry(s,{depth,bevelEnabled:true,bevelSize:bevel,bevelThickness:bevel,bevelSegments:3});g.translate(0,0,-depth/2);return g}
const HULL=extrude([[-2.2,.42],[-1.75,.4],[-1.6,.68],[-1.15,.68],[-1.0,.4],[1.0,.4],[1.15,.68],[1.6,.68],[1.75,.4],[2.2,.45],[2.25,.75],[1.9,.92],[.85,1.02],[-1.55,1.05],[-2.2,.95]],1.66,.09),
 CABIN=extrude([[-1.6,1.03],[.85,1.0],[.25,1.46],[-.95,1.48]],1.46,.07),ROOF=extrude([[-.95,1.47],[.2,1.45],[.1,1.53],[-.85,1.55]],1.44,.05),
 WHEEL=new THREE.CylinderGeometry(.34,.34,.24,20).rotateX(Math.PI/2),HUB=new THREE.CylinderGeometry(.19,.19,.26,8).rotateX(Math.PI/2),DOOR=new THREE.BoxGeometry(1.15,.52,.06).translate(-.575,0,0);
const PAINT=['#8c1d1d','#1d3a6b','#d7d9dc','#15161a','#4d5258','#1e4d3a','#c9a227','#6e6f74'];
function mesh(g,m,x=0,y=0,z=0){const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o}
const part=(g,x,y,z,sx=1,sy=1,sz=1)=>{const o=g.index?g.toNonIndexed():g.clone();o.scale(sx,sy,sz);o.translate(x,y,z);return o};
const wheelSet=[-1.37,1.37].flatMap(x=>[-.82,.82].map(z=>[x,z]));
const CARGEO=[mergeGeometries([part(HULL,0,0,0),part(ROOF,0,0,0)]),part(CABIN,0,0,0),mergeGeometries(wheelSet.map(([x,z])=>part(WHEEL,x,.34,z))),mergeGeometries(wheelSet.map(([x,z])=>part(HUB,x,.34,z))),
 mergeGeometries([-.6,.6].map(z=>part(BOX,-2.24,.84,z,.08,.16,.34))),mergeGeometries([-.6,.6].map(z=>part(BOX,2.24,.72,z,.1,.14,.32)))];
const carPool=[],rushing=()=>(P.pace||0)>9;function dropCar(c){scene.remove(c.g);mend(c.g);if(c.plain!==false&&carPool.length<40)carPool.push(c.g)}
function makeCar(x,z,a){const g=carPool.length&&(rushing()||R()<.8)?carPool.splice(R()*carPool.length|0,1)[0]:vehicle(),door=new THREE.Group();g.position.set(x,0,z);g.rotation.y=-a;scene.add(g);return own({g,x,z,a,v:0,door,open:0,moved:false})}
const own=c=>{const k=c.g.userData.kind,v=c.g.userData.vstate;c.kind=k;[c.half,c.wide]=SIZE[k];Object.assign(v,{on:0,brake:0,siren:0,steer:0});return c};
function special(x,z,a,kind,color){const g=vehicle(kind,color);g.position.set(x,0,z);g.rotation.y=-a;scene.add(g);return own({g,x,z,a,v:0,door:new THREE.Group(),open:0,moved:true,plain:false})}
function syncCar(c){const v=c.g.userData.vstate;if(c.spin){v.spin+=c.spin*.34/c.g.userData.wheel;if(v.spin>6283)v.spin-=6283.185}c.lift=lift(c);c.g.rotation.order='YZX';c.g.position.set(c.x,(c.bump||0)+c.lift+(c.up?.04:0),c.z);c.g.rotation.y=-c.a;c.g.rotation.z=c.up?Math.atan(slope(c)):0;c.door.rotation.y=-c.open*1.15;if(isRide(c.kind)){c.mine=c===P.car;rideTilt(c)}}
/* ---------- traffic ---------- */
let carId=1,police;const traffic=[];
function aiStart(c,r,dir,i){c.ai={r,dir,i}}
function aiStep(o,c,speed,dt,offset,others,turn=6){const A=c.ai,p=A.r.p,i=A.i,n=p.length/2,pi=clamp(i-A.dir,0,n-1);
 const dx=p[i*2]-p[pi*2],dz=p[i*2+1]-p[pi*2+1],L=Math.hypot(dx,dz)||1,side=offset(A.r.c);
 const tx=p[i*2]-dz/L*side,tz=p[i*2+1]+dx/L*side,d=Math.hypot(tx-o.x,tz-o.z),want=Math.atan2(tz-o.z,tx-o.x);
 o.a+=Math.atan2(Math.sin(want-o.a),Math.cos(want-o.a))*Math.min(1,dt*turn);
 if(d<Math.max(1.2,speed*dt*2,others?0:Math.min(5.5,speed*.55))||(!others&&d<9&&(tx-o.x)*dx+(tz-o.z)*dz<0)){A.i+=A.dir;if(A.i<0||A.i>=n){const e=A.dir>0?n-1:0,list=nodes.get(p[e*2]+','+p[e*2+1])||[];let opts=list.filter(q=>q.r!==A.r);if(!opts.length)opts=list;if(others){const ok=opts.filter(q=>q.r.c>0);if(ok.length)opts=ok}else{const ok=opts.filter(q=>q.r.c<3||q.dir>0),wide=ok.filter(q=>q.r.c<4);opts=wide.length?wide:ok.length?ok:opts;if(c.cop&&opts.length>1)opts=[opts.reduce((m,q)=>{const e=q.r.p,j=q.dir>0?2:e.length-4,s=Math.hypot(e[j]-P.x,e[j+1]-P.z);return!m||s<m.s?{q,s}:m},null).q]}const q=opts[R()*opts.length|0];aiStart(c,q.r,q.dir,q.dir>0?1:q.r.p.length/2-2)}}
 o.x+=Math.cos(o.a)*speed*dt;o.z+=Math.sin(o.a)*speed*dt}
function spot(min,max){for(let t=0;t<25;t++){const a=R()*TAU,d=min+R()*(max-min),q=near(P.x+Math.cos(a)*d,P.z+Math.sin(a)*d);if(q&&Math.hypot(q.x-P.x,q.z-P.z)>min*.8)return q}}
function seedOn(q,dir){const r=q.s.r,p=r.p;let i=0;while(i+3<p.length&&!(p[i]===q.s.a&&p[i+1]===q.s.b))i+=2;return[r,dir,clamp(i/2+(dir>0?1:0),0,p.length/2-1)]}
/* ---------- people and critters ---------- */
const locals=[],npcs=[],rats=[],birds=[];
function addNPC(){const ev=R()<.8&&daySpots(P.x,P.z,hour),pick1=ev&&ev.length?ev.sort((a,b)=>Math.hypot(a.x-P.x,a.z-P.z)-Math.hypot(b.x-P.x,b.z-P.z))[Math.min(ev.length-1,Math.floor(R()*R()*ev.length))]:null,half=!pick1&&R()<.5&&npcs.find(n=>n.grp?.kind==='street'&&!n.dead&&npcs.filter(o=>o.grp===n.grp||o.grp&&o.grp.x===n.grp.x&&o.grp.z===n.grp.z).length<3+(n.grp.x|0)%2);if(pick1||half)return addGrouped(pick1,half);const sp=gatherSpot(),q=sp?near(sp[0],sp[1]):spot(npcs.length<14?8:35,75);if(!q||!sp&&q.s.r.c===0)return;const z=hoodAt(q.x,q.z).s,alley=!sp&&q.s.r.c===4&&R()<.55,want=freshFace(q.x,q.z,alley?'alley':null),b=person(want),h=makeHuman({name:b?want:undefined,avoid:npcs.map(n=>n.h.base.name)}),side=R()<.5?-1:1,dir=R()<.5?1:-1,k=R();
 const n={h,x:0,z:0,a:R()*TAU,side,mode:sp?(k<.45?'phone':k<.6?'flex':'idle'):alley?(k<.5?'idle':k<.75?'phone':'walk'):k<.68?'walk':k<.74?'jog':k<.88?'phone':'idle'};if(sp&&n.mode==='flex'&&!sp[3])n.mode='idle';if((n.mode==='phone'||R()<.18)&&!/Police/.test(h.base.name))outfit(h,'phone');if(z.pack&&R()<z.pack&&/Adult|Party/.test(h.base.name))outfit(h,'backpack');
 const a=Math.atan2(q.s.d-q.s.b,q.s.c-q.s.a),o=(WID[q.s.r.c]/2+1.5)*side*dir;n.x=q.x-Math.sin(a)*o;n.z=q.z+Math.cos(a)*o;if(sp){const r=1+R()*sp[2],t=R()*TAU;n.x=sp[0]+Math.cos(t)*r;n.z=sp[1]+Math.sin(t)*r;n.a=Math.atan2(sp[1]-n.z,sp[0]-n.x);n.stay=true}aiStart(n,...seedOn(q,dir));n.side=side;if(!sp)board(n,q.s.r.c);h.root.position.set(n.x,gh(n),n.z);scene.add(h.root);npcs.push(n);if(!sp&&n.mode==='idle'&&!n.up)joinGroup(n,n.x+Math.cos(n.a)*.8,n.z+Math.sin(n.a)*.8,'street')}
/* people who know each other stand in a ring, facing in */
function addGrouped(sc,mate){let gx,gz,kind;if(sc?.kind==='vendor'){if(npcs.some(n=>n.work&&Math.hypot(n.x-sc.x,n.z-sc.z)<.5))return;const nm=R()<.35?'Chef_Female_01':freshFace(sc.x,sc.z,null);person(nm);const h=makeHuman({name:person(nm)?nm:undefined}),n={h,x:sc.x,z:sc.z,a:sc.face,side:1,fear:0,work:'vendor',sells:sc.sells,stay:true,mode:'idle',fixed:true};h.root.position.set(n.x,.055,n.z);scene.add(h.root);npcs.push(n);return}if(sc){const k=Math.max(1,Math.floor(sc.r/1.4)),i=R()*k|0,a=i*2.4+sc.x%3,d=i?sc.r*.75:0;gx=sc.x+Math.cos(a)*d;gz=sc.z+Math.sin(a)*d;kind=sc.kind}else{gx=mate.grp.x;gz=mate.grp.z;kind='street'}const peers=npcs.filter(o=>o.grp&&!o.dead&&Math.abs(o.grp.x-gx)<.01&&Math.abs(o.grp.z-gz)<.01);if(peers.length>=5)return;const want=freshFace(gx,gz,null,kind==='tail'),b=person(want),h=makeHuman({name:b?want:undefined,avoid:npcs.map(n=>n.h.base.name)}),a=(peers.length?Math.atan2(peers[0].z-gz,peers[0].x-gx):R()*TAU)+[0,2.5,-1.9,1.25,-.8][peers.length],rr=.85+R()*.2,n={h,x:gx+Math.cos(a)*rr,z:gz+Math.sin(a)*rr,a:a+Math.PI,side:1,fear:0};joinGroup(n,gx,gz,kind);if(LM.height(n.x,n.z)<.01&&wallHit({x:n.x,z:n.z},.3)){releaseHuman(h);return}aiStart(n,...seedOn(near(gx,gz,3)||near(P.x,P.z,3),1));if(kind==='campus'&&R()<.6&&/Adult|Party/.test(h.base.name))outfit(h,'backpack');if(n.role==='film'||n.role==='phone')outfit(h,'phone');h.root.position.set(n.x,gh(n),n.z);scene.add(h.root);npcs.push(n)}
/* nobody nearby should be wearing the same outfit */
function freshFace(x,z,spot,off){let w;for(let i=0;i<14;i++){w=castFor(x,z,spot);if(off&&/Construction|Medical|Chef|Delivery/.test(w))continue;if(!npcs.some(n=>n.h.base.name===w&&Math.hypot(n.x-x,n.z-z)<45))break}return w}
/* places where people gather: the PHL sculpture, food trucks, the museum steps */
function gatherSpot(){if(R()>.42)return null;const l=[];for(const g of LM.gather)if(Math.hypot(g[0]-P.x,g[1]-P.z)<70)l.push(g,g);for(const c of chunks.values())for(const g of c.gather||[])if(Math.hypot(g[0]-P.x,g[1]-P.z)<60)l.push(g);return l.length?l[R()*l.length|0]:null}
const crowd=()=>{const b=busyHere(P.x,P.z,hour);return Math.round(Math.max((coarse?12:20)*hoodAt(P.x,P.z).s.busy,coarse?b*.5:b))};
const ratBody=()=>{const g=new THREE.Group();const b=mesh(BALL,M.rat,0,.08,0);b.scale.set(.17,.08,.09);const h=mesh(BALL,M.rat,.17,.09,0);h.scale.set(.07,.05,.05);const t=mesh(BOX,mat('#a5776b'),-.27,.05,0);t.scale.set(.24,.014,.014);g.add(b,h,t);for(const s of[-.035,.035]){const e=mesh(BALL,M.rat,.18,.14,s);e.scale.setScalar(.022);g.add(e)}return g};
const birdBody=()=>{const g=new THREE.Group(),m=mat('#6d7480');const b=mesh(BALL,m,0,.14,0);b.scale.set(.15,.09,.09);const h=mesh(BALL,mat('#3f5560',{metalness:.5}),.12,.25,0);h.scale.setScalar(.05);g.add(b,h);const w=[-1,1].map(s=>{const q=new THREE.Group();q.position.set(0,.17,s*.07);const f=mesh(BOX,m,0,0,s*.09);f.scale.set(.14,.012,.18);q.add(f);g.add(q);return q});g.userData.w=w;return g};
function critters(dt){
 for(const[list,make,max]of[[rats,()=>{const g=new THREE.Group(),m=group(A.rat);m.rotation.y=A.rat.alongX?0:Math.PI/2;g.add(m);return g},16],[birds,birdBody,12]]){
  for(let i=list.length-1;i>=0;i--){const c=list[i];if(Math.hypot(c.x-P.x,c.z-P.z)>55||c.y>14){scene.remove(c.g);list.splice(i,1)}}
  if(list.length<max&&R()<.3){const q=spot(8,45);if(q){const a=Math.atan2(q.s.d-q.s.b,q.s.c-q.s.a),o=(WID[q.s.r.c]/2+(list===rats?.3+R()*2:R()*2))*(R()<.5?-1:1),g=make();scene.add(g);list.push({g,x:q.x-Math.sin(a)*o,z:q.z+Math.cos(a)*o,y:0,a:R()*TAU,t:R()*2,run:0,fly:0})}}}
 for(const c of rats){const d=Math.hypot(c.x-P.x,c.z-P.z);c.t-=dt;if(d<5){c.a=Math.atan2(c.z-P.z,c.x-P.x)+Math.sin(c.t*9)*.6;c.run=1.2}else if(c.t<0){c.t=.5+R()*2.5;c.a+=R()*4-2;c.run=R()<.5?R()*.8:0}
  if(c.run>0){c.run-=dt;const s=d<5?4.5:1.3;c.x+=Math.cos(c.a)*s*dt;c.z+=Math.sin(c.a)*s*dt}c.g.position.set(c.x,.03,c.z);c.g.rotation.y=-c.a}
 for(const c of birds){if(!c.fly&&Math.hypot(c.x-P.x,c.z-P.z)<(P.speed>2?7:3)){c.fly=1;c.a=Math.atan2(c.z-P.z,c.x-P.x)+R()-.5}
  c.t+=dt;if(c.fly){c.x+=Math.cos(c.a)*6*dt;c.z+=Math.sin(c.a)*6*dt;c.y+=3*dt}c.g.position.set(c.x,c.y,c.z);c.g.rotation.y=-c.a;c.g.rotation.z=!c.fly&&Math.sin(c.t*5)>.7?-.5:0;c.g.userData.w.forEach((w,i)=>w.rotation.x=c.fly?Math.sin(c.t*25)*(i?-1:1):0)}}
/* ---------- player ---------- */
const P={x:0,z:0,y:0,vy:0,a:0,speed:0,state:'idle',car:null,weapon:0,ammo:12,act:0,actName:null,heat:0,hp:100,armor:50,cash:250,roll:-1,land:0,crouch:false,walk:false,busy:null};
let fx,parts,stones,bigMap,flock,pad,hero,grassTick,fauna,openLand=()=>false;const WEAPONS=[null,'pistol','knife','shotgun','rifle','sniper','lmg'],NEXT=[1,3,0,4,5,6,2],GUN={1:{mag:12,gap:.28,n:1,s:0,k:.5},3:{mag:6,gap:.85,n:7,s:.055,k:1.6,big:1},4:{mag:30,gap:.11,n:1,s:.012,k:.35},5:{mag:5,gap:1.25,n:1,s:.001,k:1.9,big:1},6:{mag:100,gap:.085,n:1,s:.022,k:.4}},isGun=w=>!!GUN[w];
function seen(x,z){const c=chunks.get(key(Math.floor(x/CH),Math.floor(z/CH)));if(!c)return true;const t=c.tiles[(x>=(c.x+.5)*CH?1:0)+(z>=(c.z+.5)*CH?2:0)];return t.see.seen}
const cam={side:0,yaw:-Math.PI/2,pitch:.08,dist:5,cur:5};
function segPush(o,r,a,b){const q=segD(o.x,o.z,{a:a[0],b:a[1],c:b[0],d:b[1]});if(q.d<r&&q.d>1e-6){o.x+=(o.x-q.x)/q.d*(r-q.d);o.z+=(o.z-q.z)/q.d*(r-q.d);return true}return false}
const WC=9;function wallsNear(c,o){const n=c.walls.length;if(!c.wg||c.wg.n!==n||c.wg.last!==c.walls[n-1]){const m=new Map();for(const w of c.walls){const x0=Math.floor((Math.min(w[0][0],w[1][0])-1.4)/WC),x1=Math.floor((Math.max(w[0][0],w[1][0])+1.4)/WC),z0=Math.floor((Math.min(w[0][1],w[1][1])-1.4)/WC),z1=Math.floor((Math.max(w[0][1],w[1][1])+1.4)/WC);for(let x=x0;x<=x1;x++)for(let z=z0;z<=z1;z++){const k=key(x,z);let l=m.get(k);if(!l)m.set(k,l=[]);l.push(w)}}c.wg={n,last:c.walls[n-1],m}}return c.wg.m.get(key(Math.floor(o.x/WC),Math.floor(o.z/WC)))||NONE}
const NONE=[],LMW={walls:null},gh=o=>LM.height(o.x,o.z)+(o.lift||0);
function collide(o,r){if(o.up)return rails(o,r);let hit=false;if(LM&&(LMW.walls=LM.walls))for(const w of wallsNear(LMW,o))if(segPush(o,r,w[0],w[1]))hit=true;const cx=Math.floor(o.x/CH),cz=Math.floor(o.z/CH);
 for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const c=chunks.get(key(cx+i,cz+j));if(!c)continue;
  for(const w of wallsNear(c,o))if(segPush(o,r,w[0],w[1]))hit=true;
  for(const d of c.doors)if(d.open<.5&&segPush(o,r,d.seg[0],d.seg[1]))hit=true;
  for(const p of c.posts){const dx=o.x-p[0],dz=o.z-p[1],d=Math.hypot(dx,dz);if(d<r+p[2]&&d){o.x+=dx/d*(r+p[2]-d);o.z+=dz/d*(r+p[2]-d);hit=true}}}
 return hit}
function wallHit(o,r){if(o.up)return false;let hit=false;if(LM&&(LMW.walls=LM.walls))for(const w of wallsNear(LMW,o))if(segPush(o,r,w[0],w[1]))hit=true;const cx=Math.floor(o.x/CH),cz=Math.floor(o.z/CH);for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const c=chunks.get(key(cx+i,cz+j));if(!c)continue;for(const w of wallsNear(c,o))if(segPush(o,r,w[0],w[1]))hit=true;for(const d of c.doors)if(d.open<.5&&segPush(o,r,d.seg[0],d.seg[1]))hit=true}return hit}
const allCars=()=>{const l=[...traffic];if(rideout?.pack)l.push(...rideout.pack);for(const c of chunks.values())l.push(...c.cars);return l};
function carPush(o){for(const c of allCars()){if(c===P.car||o.y>1.1||(c.up||null)!==(o.up||null))continue;const dx=o.x-c.x,dz=o.z-c.z,u=Math.cos(c.a),v=Math.sin(c.a),f=dx*u+dz*v,s=-dx*v+dz*u,ox=c.half+.3-Math.abs(f),oz=c.wide+.3-Math.abs(s);
 if(ox>0&&oz>0){if(oz<ox){const k=oz*Math.sign(s||1);o.x+=-v*k;o.z+=u*k}else{const k=ox*Math.sign(f||1);o.x+=u*k;o.z+=v*k}}}}
function nearestUse(){/* walled-up doors do not open */
 if(P.car)return{kind:'exit',label:'E — get out'};
 let best=null,bd=3.2;for(const c of allCars()){const d=Math.max(0,Math.hypot(c.x-P.x,c.z-P.z)-Math.max(0,c.half-2.4));if(c.kind!=='bus'&&c.kind!=='garbage'&&d<bd){bd=d;best={kind:'car',c,label:c.kind==='mx'?'E — Get on the bike':'E — Get in vehicle'}}}
 for(const d of doors){if(d.shut)continue;const q=Math.hypot(d.x-P.x,d.z-P.z);if(q<1.9&&q<bd){bd=q;best={kind:'door',d,label:d.locked?'Locked: nobody home':d.want?'E — Close door':'E — Open door'}}}
 if(!P.car&&!P.busy){const q=server();if(q&&(!best||q.d<bd))best={kind:'order',q,label:'E — Order'}}
 return best}
const FOOD=['roast pork sandwich','cheesesteak wit','soft pretzel','hot coffee','cherry wooder ice','breakfast scrapple','sticky bun','hoagie'],
 SELLS={mart:[['turkey hoagie',9],['Italian hoagie',10],['soft pretzel',2],['hot coffee',2],['iced tea',3]],steak:[['cheesesteak wit',14],['cheesesteak witout',14],['pizza steak',15],['cheese fries',7]],diner:[['plate of scrapple and eggs',12],['short stack',10],['hot coffee',3]],pizza:[['slice of tomato pie',4],['plain slice',4],['pepperoni stromboli',13]],bar:[['cold lager',6],['basket of wings',12]],coffee:[['hot coffee',3],['iced latte',6],['sticky bun',5]],bakery:[['sticky bun',5],['ricotta cannoli',5],['seeded roll',2]],deli:[['Italian hoagie',12],['roast pork sandwich',13],['turkey hoagie',11]],market:[['bag of hot chips',3],['iced tea',2],['hoagie',9]],chinese:[['order of wings and fried rice',11],['shrimp dumplings',8]],taqueria:[['three al pastor tacos',12],['horchata',4]],flowers:[['bunch of tulips',12]],pharmacy:[['box of bandages',6]],hardware:[['roll of tape',5]],books:[['used paperback',6]],liquor:[['bottle of rye',28]],barber:[['fresh lineup',25]],nails:[['fresh set',45]],laundry:[['load of wash',5]]},EDIBLE=/steak|diner|pizza|bar$|coffee|bakery|deli|market|chinese|taqueria|food|cafe|restaurant/;
/* whoever is working the counter in front of you */
function server(){let b=null;for(const n of npcs)if(n.work==='vendor'&&!n.dead&&!n.down&&!(n.fear>0)){const d=Math.hypot(n.x-P.x,n.z-P.z);if(d<3.4&&(!b||d<b.d))b={d,n,food:true,kind:n.sells}}if(!b)for(const r of rooms.values()){if(!r.keeper||!r.people?.length||r.u.home)continue;const p=r.people[0],q=p.h.root.position,d=Math.hypot(q.x-P.x,q.z-P.z);if(d<3&&(!b||d<b.d))b={d,p,kind:r.u.kind,food:EDIBLE.test(r.u.kind),n:p.who||=({h:p.h,x:q.x,z:q.z,work:'vendor'})}}return b}
function order({q}){const n=q.n;n.hush=0;n.look=[P.x,P.z,4];P.a=Math.atan2(n.z-P.z,n.x-P.x);P.busy={t:3.2,T:3.2,state:'idle',talk:n,then(){const l=SELLS[q.kind],[what,cost]=l?l[R()*l.length|0]:q.food?[FOOD[R()*FOOD.length|0],9]:['something small',4];P.cash-=cost;if(q.food){P.hp=Math.min(100,P.hp+25);P.ate=TIME.value}toast('You got '+(/^(fresh|hot|iced)|s$/.test(what)&&!/slice|^fresh/.test(what)?'':/^[aeiou]/i.test(what)?'an ':'a ')+what+' · $'+cost)}};say(n,'hey');setTimeout(()=>{n.hush=0;say(n,'order')},1700);if(q.p)q.p.gest=n}
let toastT;function toast(t){P.toast=t;clearTimeout(toastT);toastT=setTimeout(()=>P.toast=null,2600)}
/* ---------- what is written over the picture ---------- */
let hud,story,rideout,buggy;
/* on game day the hype man waits in the lot beside the green buggy */
/* the striped coupe waits at the kerb where the bridge road comes down; it is only there while you are close */
let gt=null;function gtSpot(){if(!SPOT.gt){const B=BR[0],q=near(B.x-Math.cos(B.a)*(B.L+B.R+90),B.z-Math.sin(B.a)*(B.L+B.R+90),6),a=Math.atan2(q.s.d-q.s.b,q.s.c-q.s.a),o=WID[q.s.r.c]/2-1.3;SPOT.gt=[q.x-Math.sin(a)*o,q.z+Math.cos(a)*o,a]}return SPOT.gt}
function meetCoupe(){if(frame%20||story?.n[0]!==4||P.car===gt&&gt)return;const p=gtSpot();if(Math.hypot(P.x-p[0],P.z-p[1])<130&&!allCars().includes(gt)){gt=special(...p,'coupegt','#f1f1ee');traffic.push(gt)}}
function meetBuggy(){if(frame%30||!tailgate()?.g)return;const t=tailgate(),on=t.g.visible;if(!on||buggy)return;const c=Math.cos(t.ry),s=Math.sin(t.ry),W=(a,b)=>[t.x+a*c+b*s,t.z-a*s+b*c],p=W(3.1,-5.2),q=W(.9,-4.4);buggy=special(p[0],p[1],-t.ry,'buggy','#0c5a3a');traffic.push(buggy);SPOT.buggy=p;const nm='ync',mk=()=>{const h=makeHuman({name:nm,fit:'green',keep:true}),n={h,x:q[0],z:q[1],a:-t.ry+1.2,side:1,fear:0,mode:'idle',stay:true,hype:true,t:0};h.root.position.set(n.x,gh(n),n.z);scene.add(h.root);npcs.push(n);joinGroup(n,p[0],p[1],'street');n.role='talk'};if(person(nm))mk();else setTimeout(()=>person(nm)&&mk(),4000)}
const askAt=new THREE.Vector3();
function hudFrame(dt){if(!playing){hud.ask(null);return}
 story?.frame(dt);const st=stars(P),c=P.car;hud.frame(dt,{stars:st,cash:P.cash,weapon:c?0:P.weapon,ammo:isGun(P.weapon)?`${P.ammo}-${GUN[P.weapon].mag}`:'',hp:P.hp,armor:P.armor,special:c?100-Math.min(100,(c.hurt||0)*12):null,yaw:cam.yaw});
 if(bigMap){bigMap.way=story?.way;bigMap.red=st>0;if(frame%8===0){const d=[];if(story?.at)d.push({x:story.at[0],z:story.at[1],s:'tri',c:'#5fe04a'});if(st)for(const n of npcs)if(n.cop&&Math.hypot(n.x-P.x,n.z-P.z)<260)d.push({x:n.x,z:n.z,s:'star'});bigMap.dots=d}}
 if(frame%30===0){const q=near(P.x,P.z),h=hoodAt(P.x,P.z).name;$('where').textContent='';if(!c||frame%240===0)hud.place(h,(q&&MAP.names[q.s.r.n]||'Philadelphia')+', PA')}
 if(P.toast){hud.ask(P.toast,'');return}
 if(story?.step?.hint&&(!story.at||Math.hypot(story.at[0]-P.x,story.at[1]-P.z)<(story.step.r||6))&&!P.busy){hud.ask(story.step.hint[0],pad.label(story.step.hint[1]));return}
 const u=!P.busy&&nearestUse();if(!u||u.kind==='exit'){hud.ask(null);return}
 const o=u.c||u.d||u.q?.n;askAt.set(o.x,(u.d?1.15:u.c?1.25:1.7)+gh(o),o.z).project(camera);const seen=askAt.z<1&&Math.abs(askAt.x)<1.1;hud.ask(u.label.replace(/^E — /,''),u.d?.locked?'':pad.label('use'),seen?{x:(askAt.x*.5+.5)*innerWidth,y:(-askAt.y*.5+.5)*innerHeight+26}:null)}
function use(){if(P.busy||P.roll>=0)return;const u=nearestUse();if(!u)return;
 if(u.kind==='order')return order(u);
 if(u.kind==='door'){const d=u.d;P.a=Math.atan2(knobPos(d,P.x,P.z,dv).z-P.z,dv.x-P.x);P.busy={t:d.locked?.95:1.25,T:d.locked?.95:1.25,state:'idle',door:d};return}
 if(u.kind==='car'){const c=u.c,side=[c.x+Math.sin(c.a)*1.45+Math.cos(c.a)*.1,c.z-Math.cos(c.a)*1.45+Math.sin(c.a)*.1];P.x=side[0];P.z=side[1];P.a=c.a+Math.PI/2;
  const i=traffic.indexOf(c);sound.car();P.busy={t:.9,T:.9,state:'reach',car:c,then(){if(i>=0)traffic.splice(traffic.indexOf(c),1);c.ai=null;c.moved=true;for(const ch of chunks.values()){const k=ch.cars.indexOf(c);if(k>=0)ch.cars.splice(k,1)}if(P.last&&P.last!==c)traffic.push(P.last),P.last.ai=null;const h=rideout?.take(c);if(h){const n={h,x:c.x-Math.sin(c.a)*.9,z:c.z+Math.cos(c.a)*.9,a:c.a,side:1,fear:0,mode:'idle',t:R()};const q=near(n.x,n.z);if(q)aiStart(n,...seedOn(q,1));npcs.push(n);floor(n,-Math.sin(c.a)*2.5,Math.cos(c.a)*2.5);P.heat=Math.min(100,P.heat+8)}P.car=c;P.last=null}}}
 if(u.kind==='exit'){const c=P.car;if(Math.abs(c.v)>2)return;P.car=null;P.last=c;traffic.push(c);P.x=c.x+Math.sin(c.a)*1.6;P.z=c.z-Math.cos(c.a)*1.6;P.a=c.a;P.busy={t:.7,state:'idle',car:c}}}
/* reach, turn, push, let go */
function doorStep(b,dt){const d=b.door,u=1-b.t/b.T;knobPos(d,P.x,P.z,dv);const dx=P.x-dv.x,dz=P.z-dv.z,L=Math.hypot(dx,dz)||1,want=.56;if(u<.35||!d.locked&&u>.55&&u<.85){const k=Math.min(1,dt*7);P.x+=(dv.x+dx/L*want-P.x)*k;P.z+=(dv.z+dz/L*want-P.z)*k}P.a=Math.atan2(dv.z-P.z,dv.x-P.x);
 d.turn=u<.3?0:u<.48?(u-.3)/.18*.95:u<.72?.95:Math.max(0,.95-(u-.72)*6);if(d.locked){d.turn=u>.3&&u<.8?.16*Math.sin(u*50):0;if(!b.done&&u>.35){b.done=1;sound.knock()}}else if(!b.done&&u>.5){b.done=1;d.want=d.want?0:1;if(d.want&&!d.inner)interior(d);sound.door()}if(b.t<=0)d.turn=0;swing(d)}
/* what the hands are doing this frame, laid over the recorded movement */
const hv=new THREE.Vector3(),gv=new THREE.Vector3(),gd=new THREE.Vector3(),FORE={pistol:[.0,-.035,.02],shotgun:[.31,-.012,0],rifle:[.265,.0,0],sniper:[.22,-.005,0],lmg:[.31,.01,0]};let magM;
function heroPose(h){const b=P.busy;if(P.car&&isRide(P.car.kind)){ridePose(h,P.car.g,{down:Math.abs(P.car.v)<.6,up:P.car.whl||0});return}if(h.ride){h.ride=false;h.root.rotation.set(0,-P.a,0)}if(magM)magM.visible=false;if(P.fall){if(P.fall.kind!=='flat')stumble(h,P.fall.t/.5);if(h.held)grip(h,'R',1);return}
 if(b?.door){const u=1-b.t/b.T,w=u<.3?u/.3:u<.86?1:Math.max(0,1-(u-.86)/.14);knobPos(b.door,P.x,P.z,hv);hv.y+=gh(P);b.miss=reach(h,'R',hv,w*w*(3-2*w));twist(h,'R',(b.door.turn||0)*.9);return}
 if(b?.car&&!b.out){const c=b.car,u=1-b.t/(b.T||.9),w=u<.35?u/.35:u<.7?1:Math.max(0,1-(u-.7)/.3);hv.set(c.x+Math.sin(c.a)*(c.wide+.02)-Math.cos(c.a)*.28,.93+(c.lift||0),c.z-Math.cos(c.a)*(c.wide+.02)-Math.sin(c.a)*.28);b.miss=reach(h,'R',hv,w);return}
 if(b?.cheer){const u=1-b.t/b.T,w=Math.min(1,u*5,(1-u)*6),k=w*w*(3-2*w);h.root.updateMatrixWorld(true);const{f,r}=bodyFrame(h),hd=h.bone('Head').getWorldPosition(new THREE.Vector3()),pump=Math.sin(b.t*9)*.035;for(const[s,m]of[['R',1],['L',-1]]){hv.copy(hd).addScaledVector(r,m*.27).addScaledVector(f,-.03);hv.y+=.40+pump*m;reach(h,s,hv,k);grip(h,s,k)}return}
 if(b?.talk){const u=1-b.t/b.T;gesture(h,u<.5?'point':'chest',(u*2)%1,b.T-b.t);return}
 if(P.car||P.roll>=0||!h.held)return;if(!isGun(P.weapon)){grip(h,'R',1.05);return}gunPose(h,{k:WEAPONS[P.weapon],long:P.weapon!==1,act:P.act>0?P.actName:null,moving:P.speed>5&&!(P.act>0)&&!P.aiming,aim:P.aiming,pitch:P.aiming?-Math.tan(clamp(cam.pitch-.08,-.9,.9)):0,kick:P.kick||0,t:P.act,own:true,shell:P.weapon===3})}
/* both hands on the gun, barrel where it is aimed, fingers closed round the grip: the same for you and for the police */
function gunPose(h,{k,long,act,moving,aim,pitch,kick,t,own,shell}){h.root.updateMatrixWorld(true);const{f,r}=bodyFrame(h),sh=h.bone('R_UpperArm').getWorldPosition(new THREE.Vector3());
 gd.copy(f);gd.y=moving?-.55:act==='reload'?.25:pitch;if(moving)gd.addScaledVector(r,-.7);gd.y+=kick*.10;gd.normalize();
 if(long){hv.copy(sh).addScaledVector(f,(moving?.22:.24)-kick*.05).addScaledVector(r,-.07);hv.y+=moving?-.30:aim||act==='shoot'?-.07:-.17;reach(h,'R',hv,1)}else if(moving){grip(h,'R',1,true);return}
 /* turn the wrist until the barrel points where you look */
 const hand=h.bone('R_Hand');h.root.updateMatrixWorld(true);{const q0=h.held.getWorldQuaternion(new THREE.Quaternion()),up=new THREE.Vector3(0,1,0),sd=new THREE.Vector3().crossVectors(gd,up).normalize();up.crossVectors(sd,gd);const q1=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(gd,up,sd)),pw=hand.parent.getWorldQuaternion(new THREE.Quaternion()),hw=hand.getWorldQuaternion(new THREE.Quaternion());hand.quaternion.copy(pw.invert().multiply(q1.multiply(q0.invert())).multiply(hw));hand.updateWorldMatrix(false,true)}
 const p=FORE[k];hv.set(p[0]+.03,p[1]+.02,p[2]);h.held.localToWorld(hv);
 if(act==='reload'){const u=clamp(1-t/1.5,0,1),mag=gv.set(k==='pistol'?.0:.13,k==='pistol'?-.10:-.07,0);h.held.localToWorld(mag);const hip=h.bone('Spine').getWorldPosition(new THREE.Vector3()).addScaledVector(r,-.17).addScaledVector(f,.12),way=u<.25?u/.25:u<.5?1-(u-.25)/.25:u<.75?(u-.5)/.25:1;hv.copy(hip).lerp(mag,way);if(u>.75)hv.lerp(h.held.localToWorld(new THREE.Vector3(p[0]+.03,p[1]+.02,0)),(u-.75)/.25);
  grip(h,'R',1,true);if(own&&!shell){if(!magM){magM=kitModel('g_mag');scene.add(magM)}magM.visible=u>.12&&u<.74;reach(h,'L',hv,1);grip(h,'L',.7);const lh=h.bone('L_Hand').getWorldPosition(new THREE.Vector3());magM.position.copy(lh);magM.quaternion.copy(h.held.getWorldQuaternion(new THREE.Quaternion()));return}}
 reach(h,'L',hv,moving?.0:1);grip(h,'R',1,true);if(!moving)grip(h,'L',.8)}
const copPose=h=>gunPose(h,{k:'pistol',long:false,act:null,moving:false,aim:true,pitch:0,kick:0,t:0});
const K={},stick={x:0,y:0};let playing=false,mouseAim=false;
const PADKEY={jump:'Space',use:'KeyE',roll:'KeyQ',weapon:'KeyX',reload:'KeyR',attack:'KeyF',crouch:'KeyC',walk:'KeyZ',time:'KeyN',weather:'KeyB',cheer:'KeyT'};
const honk=on=>{if(on&&!sound.honk)scare(14);sound.horn(on)};
function padFrame(dt){if(!pad)return;if(intro&&!intro.over){if(pad.startA())intro.skip();return}pad.poll(dt);honk(!!P.car&&(pad.horn||!!K.KeyH)&&playing);if(!playing){if(!$('play').disabled&&!$('start').hidden&&pad.startA())$('play').click();return}
 if(pad.on&&!pad.menu){if(pad.last==='pad'){stick.x=pad.lx;stick.y=pad.ly}else if(!coarse)stick.x=stick.y=0;
  if(pad.rx||pad.ry){const s=P.aiming?1.5:2.9;cam.yaw+=pad.rx*s*dt;cam.pitch=clamp(cam.pitch+pad.ry*s*.62*dt,-.35,1.2);cam.hold=2}}else if(pad.menu)stick.x=stick.y=0;
 P.aiming=(pad.aim||mouseAim)&&isGun(P.weapon)&&!P.car&&P.roll<0;$('cross').hidden=!P.aiming}
function padPress(n){if(n==='recenter'){cam.yaw=P.a;cam.pitch=.12;return}if(n==='camera'){cam.dist=cam.dist<3.2?5:cam.dist<7?9:2.6;return}if(P.car&&['crouch','jump','roll','weapon','attack','reload','walk'].includes(n))return;if(PADKEY[n])press(PADKEY[n])}
function press(code){if(!playing)return;if(bigMap?.open&&code!=='KeyM')return;
 if(code==='KeyE')use();
 if(code==='KeyG'){const lite=FX.ao;for(const k of['ao','shafts','fog','planar','ssr','blur','displace'])fx.set(k,!lite)}
 if(code==='KeyT'&&!P.car&&!P.busy&&P.roll<0&&!P.y&&!P.fall){P.busy={t:3.4,T:3.4,state:'idle',cheer:true};P.cheered=TIME.value;const n=npcs.filter(n=>!n.dead&&!n.down&&!n.cop&&Math.hypot(n.x-P.x,n.z-P.z)<14)[0];if(n)setTimeout(()=>{n.hush=0;say(n,'fan')},900)}
 if(code==='KeyB')raining=raining?0:1;
 if(code==='KeyO')pad.openOptions();
 if(code==='KeyM')bigMap.toggle();
 if(code==='Equal'||code==='NumpadAdd')bigMap.miniZoom(1);if(code==='Minus'||code==='NumpadSubtract')bigMap.miniZoom(-1);
 if(code==='KeyX'&&!P.car)setWeapon(NEXT[P.weapon]);
 if(code==='KeyF'||code==='Fire')attack();
 if(code==='KeyR'&&isGun(P.weapon)){P.ammo=GUN[P.weapon].mag;P.actName='reload';P.act=1.5;sound.reload()}
 if(code==='KeyC')P.crouch=!P.crouch;
 if(code==='KeyZ')P.walk=!P.walk;
 if(code==='Space'&&!P.car&&P.y===0&&P.roll<0){P.vy=4.6;P.y=.001;P.crouch=false}
 if((code==='KeyQ'||code==='KeyV')&&!P.car&&P.y===0&&P.roll<0){P.roll=0;P.crouch=false}
 if(code==='KeyN'){hour+=3;if(hour>=24){hour-=24;week.next()}sunlight(true)}
 if(/^Digit[1-9]$/.test(code))travel(+code[5]-1)}
addEventListener('keydown',e=>{if(/Space|Arrow/.test(e.code))e.preventDefault();if(!e.repeat)press(e.code);K[e.code]=true});
addEventListener('keyup',e=>K[e.code]=false);addEventListener('blur',()=>{for(const k in K)K[k]=false});
let drag=null;
renderer.domElement.addEventListener('pointerdown',e=>{drag={id:e.pointerId,x:e.clientX,y:e.clientY,sx:e.clientX,sy:e.clientY,t:performance.now()}});
addEventListener('pointermove',e=>{if(!drag||drag.id!==e.pointerId)return;cam.yaw+=(e.clientX-drag.x)*.006;cam.pitch=clamp(cam.pitch+(e.clientY-drag.y)*.004,-.25,1.2);drag.x=e.clientX;drag.y=e.clientY;cam.hold=2});
addEventListener('contextmenu',e=>e.preventDefault());addEventListener('mousedown',e=>{if(e.button===2)mouseAim=true});addEventListener('mouseup',e=>{if(e.button===2)mouseAim=false});
addEventListener('pointerup',e=>{if(drag?.id===e.pointerId){if(e.button===0&&performance.now()-drag.t<250&&Math.hypot(e.clientX-drag.sx,e.clientY-drag.sy)<6)attack();drag=null}});addEventListener('wheel',e=>cam.dist=clamp(cam.dist+e.deltaY*.005,2,14));
if(coarse)document.body.classList.add('touch');
{const s=$('stick');let id=null;const mv=e=>{if(e.pointerId!==id)return;const r=s.getBoundingClientRect();let x=(e.clientX-r.left-65)/50,y=(e.clientY-r.top-65)/50,m=Math.hypot(x,y);if(m>1){x/=m;y/=m}stick.x=x;stick.y=y;$('knob').style.transform=`translate(${x*40}px,${y*40}px)`};
 s.onpointerdown=e=>{id=e.pointerId;s.setPointerCapture(id);mv(e)};s.onpointermove=mv;s.onpointerup=s.onpointercancel=()=>{id=null;stick.x=stick.y=0;$('knob').style.transform=''}}
for(const b of document.querySelectorAll('#btns button')){const k=b.dataset.k;b.onpointerdown=e=>{e.preventDefault();b.setPointerCapture(e.pointerId);K[k]=true;press(k)};b.onpointerup=b.onpointercancel=()=>K[k]=false}
const options=()=>[{key:'rain',label:'Rain',on:!!raining},{key:'day',label:'Sunday (game day)',on:week.day===0},...Object.entries(LABEL).map(([key,label])=>({key,label,on:FX[key]}))];
function setOption(k){if(k==='day'){week.day=week.day?0:1;return}if(k==='rain'){raining=raining?0:1;return}fx.set(k,!FX[k]);if(k==='clouds'||k==='air')sunlight(true)}
const PLACES=[['Art Museum steps',0,0],['City Hall',-75.1650,39.9518],['Old City',-75.1470,39.9500],['South Philly',-75.1665,39.9335],["Dom's Steaks",-75.15908,39.9332],['Jawnmart',-75.14567,39.92295],['Kensington',-75.1246,39.9912],['West Philly',-75.2240,39.9610],['Manayunk',-75.2240,40.0262],['Zoo',-75.1955,39.9714],['Chinatown',-75.1567,39.9529,-75.1566,39.9535],['Love Park',-75.1660,39.9546,-75.1654,39.9541],['Schuylkill Tech',-75.1893,39.9560],['Quaker City College',-75.1935,39.9515],['Philly U',-75.1553,39.9812],['Mantua',-75.1930,39.9650],['Italian Market',-75.1580,39.9385],['Fishtown',-75.1300,39.9720],['Chestnut Hill',-75.2070,40.0760],['Stadium District',-75.1690,39.9048,-75.1665,39.9061]];
const ll=(lon,lat)=>[(lon-MAP.lon)*MAP.kx,(MAP.lat-lat)*MAP.ky];
/* a place to stand by the street that is not inside a building: try both sidewalks, nearer the curb, then along the block */
function openSpot(q,a){const w=WID[q.s.r.c]/2,taken=(x,z)=>{const i=Math.floor(x/CH),j=Math.floor(z/CH);for(let m=-1;m<=1;m++)for(let n=-1;n<=1;n++)for(const B of blds.get(key(i+m,j+n))||[])if(Math.abs(B.cx-x)<130&&Math.abs(B.cz-z)<130&&inPts(x,z,B.pts))return true;return false};
 const clear=(x,z)=>!taken(x,z)&&!taken(x+.5,z)&&!taken(x-.5,z)&&!taken(x,z+.5)&&!taken(x,z-.5);for(const s of[0,4,-4,9,-9,16,-16])for(const o of[w+1.3,-w-1.3,w+.5,-w-.5,w-.4,0]){const x=q.x-Math.sin(a)*o+Math.cos(a)*s,z=q.z+Math.cos(a)*o+Math.sin(a)*s;if(clear(x,z))return[x,z]}return[q.x,q.z]}
async function travelTo(x,z){const l=PLACES.length;PLACES.push(['Marked spot',0,0]);const q=near(x,z,8);if(!q){PLACES.pop();return false}const inv=[MAP.lon+x/MAP.kx,MAP.lat-z/MAP.ky];PLACES[l]=['your marked spot',inv[0],inv[1]];await travel(l);PLACES.pop();return true}
async function travel(i){const steps=i===0,[x,z]=steps?[LM.start.x,LM.start.z]:ll(PLACES[i][1],PLACES[i][2]),q=near(x,z,6);if(!q)return;
 const a=Math.atan2(q.s.d-q.s.b,q.s.c-q.s.a),o=WID[q.s.r.c]/2+1.3;
 playing=false;$('where').textContent='Loading '+PLACES[i][0]+'…';
 {const f=openSpot(q,a);P.x=f[0];P.z=f[1]}P.a=a;cam.yaw=a;if(PLACES[i][0]==='Zoo'){P.x=x;P.z=z-22;P.a=cam.yaw=Math.PI/2}if(PLACES[i][3]){const[u,v]=ll(PLACES[i][3],PLACES[i][4]);P.a=cam.yaw=Math.atan2(v-P.z,u-P.x)}if(steps){P.x=x;P.z=z;P.a=cam.yaw=LM.start.a}if(P.car){traffic.push(P.car);P.car=null}
 for(const n of npcs)releaseHuman(n.h);npcs.length=0;for(const c of traffic)dropCar(c);traffic.length=0;P.last=null;
 await Promise.all(wantTiles(P.x,P.z).map(t=>t.p));if(!steps&&PLACES[i][0]!=='Zoo'){const f=openSpot(q,a);P.x=f[0];P.z=f[1];if(PLACES[i][3]){const[u,v]=ll(PLACES[i][3],PLACES[i][4]);P.a=cam.yaw=Math.atan2(v-P.z,u-P.x)}}
 for(const[k,c]of[...chunks])dropChunk(k,c);job=null;loading=true;while(!work(40))await new Promise(r=>setTimeout(r));loading=false;playing=true;const h=hoodAt(P.x,P.z);for(let i=0;i<4;i++)person(castFor(P.x,P.z))}
/* ---------- combat ---------- */
let AC;
const flash=new THREE.PointLight('#ffc66b',0,9,2);scene.add(flash);
function scare(r){let yell=0;for(const n of npcs){const d=Math.hypot(n.x-P.x,n.z-P.z);if(n.dead||n.cop||d>r)continue;if(!(n.fear>0)){n.stun=R()*.35;n.veer=null}n.fear=9+R()*6;if(yell<5&&R()<.7){yell++;setTimeout(()=>{if(!n.dead)say(n,'panic',{loud:true})},R()*700)}}for(const c of traffic)if(!c.cop&&c.ai&&Math.hypot(c.x-P.x,c.z-P.z)<r)c.pace=1.7}
/* a real crash: the body folds where it was hit, glass goes, parts come off, people react */
function crash(c,nx,nz,v){if(!c||v<3)return;if(c.kind==='mx'){c.whl=0;if(c===P.car&&v>9){P.car=null;P.last=c;c.v=0;traffic.push(c);hero.ride=false;hero.root.rotation.set(0,-P.a,0);P.x-=nx*.6;P.z-=nz*.6;trip('flat')}sound.crash(.4);parts.burst('spark',c.x+nx,.4,c.z+nz,10,[nx*-.3,.4,nz*-.3],4);return}const u=Math.cos(c.a),w=Math.sin(c.a),f=nx*u+nz*w,sd=-nx*w+nz*u,lx=Math.abs(f)>.6?Math.sign(f)*c.half*.93:(R()-.5)*c.half*1.2,lz=Math.abs(f)>.6?(R()-.5)*c.wide*1.4:Math.sign(sd)*c.wide*.93,px=c.x+u*lx-w*lz,pz=c.z+w*lx+u*lz,k=Math.min(1,v/18);if(c.kind!=='bus')dentCar(c,lx,.62,lz,.10+k*.30);c.hurt=(c.hurt||0)+k;parts.burst('spark',px,.6,pz,8+k*20,[nx*-.3,.4,nz*-.3],4);parts.burst('dust',px,.5,pz,4,[0,.3,0],1.2);sound.crash(.35+k*.65);const st=c.g.userData.vstate;
 if(v>7&&!st.broken&&c.kind!=='bus'){st.broken=true;for(const o of c.g.userData.panes)o.visible=false;shatter(scene,'glass_frac',c.x+u*.6,1.15,c.z+w*.6,-c.a+Math.PI/2,[u*2,w*2],[1.4,.6]);sound.glass()}
 if(v>5&&(c.lost||0)<3&&c.kind!=='bus'){c.lost=(c.lost||0)+1;toss(['b_hubcap','b_bumper','b_mirror'][c.lost-1],px+nx*.4,.25,pz+nz*.4,-c.a,[(R()-.5)*4+u*v*.25,2.5,(R()-.5)*4+w*v*.25])}
 let yell=0;for(const n of npcs)if(!n.dead&&Math.hypot(n.x-px,n.z-pz)<22&&yell<3&&R()<.7){yell++;setTimeout(()=>say(n,'crash',{loud:true}),200+R()*900);n.look=[px,pz,3.5]}}
/* knocked off their feet: down, a moment on the ground, then up again */
function floor(n,vx,vz,hurt=0){if(n.dead||n.down)return;n.down={t:0,vx,vz,T:1.5+R()*1.6+hurt};n.h.pose=null;n.grp=null;say(n,'hurt',{loud:true});sound.thud(.6);if(hurt)bleed(n,Math.atan2(vz,vx))}
function downStep(n,dt){const d=n.down;d.t+=dt;const k=Math.exp(-d.t*3.2);n.x+=d.vx*k*dt;n.z+=d.vz*k*dt;collide(n,.3);if(d.t>d.T+1.5){n.down=null;n.fear=Math.max(n.fear,R()<.6?7:0);n.stay=false;n.mode=n.mode==='idle'?'walk':n.mode;return'idle'}return d.t<d.T?'fall':'getup'}
function trip(kind){if(P.fall||P.car||P.roll>=0)return;P.fall={t:0,kind};P.busy=null;P.act=0;if(kind==='flat'){sound.thud(.7);pad.rumble(.7,.4,160);hurt(P,4)}else pad.rumble(.3,.2,90)}
function carHit(c,o){const dx=o.x-c.x,dz=o.z-c.z,u=Math.cos(c.a),v=Math.sin(c.a);return Math.abs(dx*u+dz*v)<c.half+.35&&Math.abs(dz*u-dx*v)<c.wide+.3}
function kill(n,push){if(n.dead)return;const y=gh(n),a=P.a;if(n.cop&&n.life>1&&!push){n.life-=P.weapon===3?3:1;if(n.life>0){bleed(n,a);P.heat=Math.min(100,P.heat+8);return}}n.dead=15;if(push){n.x+=push[0]*.12;n.z+=push[1]*.12;sound.thud(1)}n.h.root.position.set(n.x,y,n.z);bleed(n,a);if(FX.blood)setTimeout(()=>stain(n.x+Math.cos(n.a)*-.4,y,n.z+Math.sin(n.a)*-.4,1.5,false,7),700);say(n,'dead',{loud:true});P.heat=Math.min(100,P.heat+(n.cop?34:22));scare(48)}
function bleed(n,a){if(!FX.blood)return;const y=gh(n);parts.burst('blood',n.x,y+1.25,n.z,26,[Math.cos(a)*.6,.15,Math.sin(a)*.6],3.2);stain(n.x+Math.cos(a)*(.7+R()*.6),y,n.z+Math.sin(a)*(.7+R()*.6),.9+R()*.7,true)}
function setWeapon(w){P.mags||={};if(isGun(P.weapon))P.mags[P.weapon]=P.ammo;P.weapon=w;if(isGun(w))P.ammo=P.mags[w]??GUN[w].mag;hold(hero,WEAPONS[w])}
let aimRay=null;const aimY=d=>aimRay?aimRay.o.y+aimRay.d.y*d:1.45+P.y+gh(P)-Math.tan(clamp(cam.pitch-.08,-.9,.9))*d;
function hitThings(x,z,d){const y=aimY(d);if(y>1)return false;for(const c of chunks.values())if(c.pots3)for(let i=0;i<c.planters.length;i++){const p=c.planters[i];if(!p.gone&&Math.hypot(p[0]-x,p[1]-z)<.6){crumble(c,p,i,[Math.cos(P.a)*2,Math.sin(P.a)*2]);return true}}return false}
const inside1=(x,z)=>{const i=Math.floor(x/CH),j=Math.floor(z/CH);for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(const B of blds.get(key(i+a,j+b))||[])if(Math.abs(B.cx-x)<60&&Math.abs(B.cz-z)<60&&inPts(x,z,B.pts))return true;return false};
/* what the ground is made of right here: 1 brick, 2 flagstones, 3 granite setts, 0 none of these */
let paveTick=()=>{};const NARROW=/Elfreth|Letitia|Cuthbert|Quarry|Bladen|Church St|Strawberry|Camac|Delancey|American St|Philip|Cypress|Panama|Quince|Jessup|Waverly|Addison|Naudain/;
function paveKind(x,z){const NO=[0,-1];if(inLot(x,z))return NO;const top=LM.height(x,z);if(top)return Math.abs(top-6)<.001?[4,1]:NO;if(inMarket(x,z))return marketReady()?[5,1]:NO;const cx=Math.floor(x/CELL),cz=Math.floor(z/CELL);let bd=1e9,bs=null;for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(const s of grid.get(key(cx+i,cz+j))||[]){const e=segD(x,z,s).d-WID[s.r.c]/2;if(e<bd){bd=e;bs=s}}if(!bs||bs.r.c===0)return NO;const h=hoodAt(x,z),old=/colonial|rittenhouse/.test(h.style),alley=bs.r.c===4,wide=(old||h.style==='downtown'||groundFor(h.s)===M.slab)&&bd>SW-.02&&!openLand(x,z)&&!inside1(x,z)?99:SW-.02;
 if(bd<0)return old&&alley&&NARROW.test(MAP.names[bs.r.n]||'')?[3,-bd]:[bd>-.4?2:0,bd-.17];const k=old||h.s.stoop>.5&&bs.r.c>2&&hash2(bs.a,bs.b)<.25?1:2;return bd>wide+.45?NO:[k,Math.min(bd-.17,wide-bd)]}
const hash2=(x,z)=>{const v=Math.sin(x*12.9898+z*78.233)*43758.5453;return v-Math.floor(v)};
function crumble(c,p,i,push){p.gone=true;zeroAt(c.pots3,i);const k=c.posts.indexOf(p.post);if(k>=0)c.posts.splice(k,1);shatter(scene,'planter_frac',p[0],0,p[1],p[2],push);parts.burst('dust',p[0],.5,p[1],22,[0,.3,0],2);sound.stone()}
function shopPane(x,z,d){const y=aimY(d);for(const c of chunks.values()){if(!c.panes)continue;for(let i=0;i<c.panes.length;i++){const p=c.panes[i];if(p.gone||Math.hypot(p.x-x,p.z-z)>p.sx*.62||Math.abs(p.y-y)>p.sy*.95)continue;p.gone=true;setPane(c,i,rooms.has(p.u));shatter(scene,'glass_frac',p.x+Math.sin(p.ry)*.05,p.y,p.z+Math.cos(p.ry)*.05,p.ry,[Math.cos(P.a)*1.6,Math.sin(P.a)*1.6],[p.sx,p.sy]);sound.glass();if(!p.door&&!p.top){const u=p.u,l=c.panes.filter(q=>q.u===u&&!q.top);if(l.every(q=>q.gone)){const k=c.walls.indexOf(u.glass);if(k>=0)c.walls.splice(k,1)}}return true}}return false}
function pane(x,z,d){const y=aimY(d);let best,bd=1.3;for(const c of chunks.values())for(const w of c.wins||[]){if(w.gone)continue;const q=Math.hypot(w[0]-x,w[2]-z)+Math.max(0,Math.abs(w[1]-y)-.9)*2;if(q<bd){bd=q;best=[c,w]}}if(!best)return;const[c,w]=best;if(popPane(c,w)){w.gone=true;shatter(scene,'glass_frac',w[0]+Math.sin(w[3])*.06,w[1],w[2]+Math.cos(w[3])*.06,w[3],[Math.sin(w[3])*1.2,Math.cos(w[3])*1.2]);sound.glass()}}
function attack(){if(P.car||P.roll>=0||P.busy||P.act>.05||!P.weapon)return;
 if(isGun(P.weapon)){const G=GUN[P.weapon];if(!P.ammo){P.ammo=G.mag;P.actName='reload';P.act=1.5;sound.reload();return}P.ammo--;P.a=cam.yaw;P.actName='shoot';P.act=G.gap+.05;P.kick=G.k;sound.shot(1,G.big||0);scare(60);flock.scare();pad.rumble(.4+G.k*.35,.4,90+G.k*60);P.heat=Math.min(100,P.heat+4);
  const mz=muzzle();flash.position.copy(mz);flash.intensity=60;parts.burst('spark',mz.x,mz.y,mz.z,5,[Math.cos(P.a),.05,Math.sin(P.a)],5);parts.burst('dust',mz.x,mz.y,mz.z,2,[Math.cos(P.a)*.6,.2,Math.sin(P.a)*.6],1);casing(mz);
  if(P.aiming){const d=camera.getWorldDirection(new THREE.Vector3());aimRay={o:camera.position.clone(),d}}else aimRay=null;for(let i=0;i<G.n;i++)shootRay((R()-.5)*2*G.s,(R()-.5)*2*G.s)}
 else{P.actName='stab';P.act=.7;sound.swing();const n=npcs.find(n=>{const dx=n.x-P.x,dz=n.z-P.z,d=Math.hypot(dx,dz);return!n.dead&&d<1.8&&(dx*Math.cos(P.a)+dz*Math.sin(P.a))/(d||1)>.4});if(n)kill(n)}}
function shootRay(da,dy){const cars=allCars().filter(c=>c.g.visible&&Math.hypot(c.x-P.x,c.z-P.z)<65),ray=aimRay;if(ray&&(da||dy)){const d=ray.d.clone(),c=Math.cos(da),s=Math.sin(da);aimRay={o:ray.o,d:new THREE.Vector3(d.x*c-d.z*s,d.y+dy,d.x*s+d.z*c)}}const a=P.a+(ray?0:da);
 for(let d=aimRay?cam.cur+.4:1;d<75;d+=.3){const x=aimRay?aimRay.o.x+aimRay.d.x*d:P.x+Math.cos(a)*d,z=aimRay?aimRay.o.z+aimRay.d.z*d:P.z+Math.sin(a)*d,o={x,z},y=aimY(d)+(aimRay?0:dy*d);if(y<LM.height(x,z)){parts.burst('dust',x,.1,z,6,[0,.5,0],1.4);break}if(y>40)break;const n=npcs.find(n=>!n.dead&&Math.hypot(n.x-x,n.z-z)<.45&&y<1.95+gh(n));if(n){kill(n);break}
  const car=y<1.75&&cars.find(c=>carHit(c,o)&&(y<1||Math.abs((x-c.x)*Math.cos(c.a)+(z-c.z)*Math.sin(c.a))<c.half*.55));if(car){parts.burst('spark',x,y,z,16,[-Math.cos(a)*.5,.3,-Math.sin(a)*.5],4);sound.clang();if(car.cop)P.heat=Math.min(100,P.heat+5);break}
  if(hitThings(x,z,d))break;if(shootAt(chunks,x,y,z,a))break;if(shopPane(x,z,d))continue;if(wallHit(o,.16)){pane(x,z,d);const w=Math.max(.1,y);parts.burst('spark',x-Math.cos(a)*.1,w,z-Math.sin(a)*.1,14,[-Math.cos(a)*.5,.2,-Math.sin(a)*.5],4);parts.burst('dust',x,w,z,5,[-Math.cos(a)*.4,.2,-Math.sin(a)*.4],1.2);break}}aimRay=ray}
function muzzle(){const m=new THREE.Vector3();if(hero.held?.userData.tip){hero.root.updateMatrixWorld(true);return hero.held.localToWorld(m.copy(hero.held.userData.tip))}return m.set(P.x+Math.cos(P.a)*.8,1.45+P.y+gh(P),P.z+Math.sin(P.a)*.8)}
const shells=[];let shellM;function casing(p){if(shells.length>24){const o=shells.shift();scene.remove(o)}const o=new THREE.Mesh(shellM||=new THREE.CylinderGeometry(.005,.005,.022,8).rotateZ(Math.PI/2),P.weapon===3?mat('#a3201c',{roughness:.5}):mat('#c39a45',{metalness:1,roughness:.3}));if(P.weapon===3)o.scale.setScalar(2);o.position.set(P.x+Math.cos(P.a)*.35-Math.sin(P.a)*.22,p.y,P.z+Math.sin(P.a)*.35+Math.cos(P.a)*.22);o.v=[-Math.sin(P.a)*(1.4+R())+R()-.5,1.8+R(),Math.cos(P.a)*(1.4+R())+R()-.5];o.floor=gh(P)+.045;scene.add(o);shells.push(o)}
function tickShells(dt){for(const o of shells){if(!o.v)continue;o.v[1]-=9.8*dt;o.position.x+=o.v[0]*dt;o.position.y+=o.v[1]*dt;o.position.z+=o.v[2]*dt;o.rotation.y+=14*dt;o.rotation.z+=11*dt;if(o.position.y<o.floor){o.position.y=o.floor;o.rotation.z=0;if(o.v[1]<-1){o.v[1]*=-.35;o.v[0]*=.5;o.v[2]*=.5;sound.tink()}else o.v=null}}}
/* ---------- frame ---------- */
function update(dt){
 if(P.down){P.speed=0;if(P.car)P.car.v*=.9}
 let mx=(K.KeyD||K.ArrowRight?1:0)-(K.KeyA||K.ArrowLeft?1:0)+stick.x,my=(K.KeyW||K.ArrowUp?1:0)-(K.KeyS||K.ArrowDown?1:0)-stick.y;
 const mag=Math.min(1,Math.hypot(mx,my)),sprint=K.ShiftLeft||K.ShiftRight||pad.sprint;if(pad.menu||bigMap?.open||P.down)mx=my=0;if(P.kick>0){cam.pitch-=P.kick*dt*.9;P.kick=Math.max(0,P.kick-dt*7)}
 if(P.busy){P.busy.t-=dt;const b=P.busy;if(b.car){b.car.open=clamp(b.t>.3?b.car.open+dt*3:b.car.open-dt*3.4,0,1);syncCar(b.car)}if(b.door)doorStep(b,dt);if(b.t<=0){b.then?.();if(b.car){b.car.open=0;syncCar(b.car)}P.busy=null}mx=my=0}
 if(P.fall){P.fall.t+=dt;const f=P.fall;if(f.kind==='flat'){P.speed*=Math.exp(-dt*4);if(f.t>2.5)P.fall=null;mx=my=0}else if(f.t>.5){P.fall=null;if(f.kind==='trip'&&P.speed>5.5)trip('flat')}}
 if(P.car){const c=P.car;if(pad.last==='pad'&&pad.on){my=clamp(pad.rt-pad.lt,-1,1);mx=pad.lx}c.v+=(my>0?my*9:my<0?(c.v>.5?20:5)*my:0)*dt;c.v-=c.v*.18*dt;if(K.Space||pad.brake)c.v-=Math.sign(c.v)*Math.min(Math.abs(c.v),14*dt);c.v=clamp(c.v,-7,32);
  c.a+=clamp(mx,-1,1)*clamp(c.v/5,-1,1)*(1.9/(1+Math.abs(c.v)/18))*dt;c.x+=Math.cos(c.a)*c.v*dt;c.z+=Math.sin(c.a)*c.v*dt;
  for(const f of[1.5,-1.5]){const o={x:c.x+Math.cos(c.a)*f,z:c.z+Math.sin(c.a)*f,up:c.up},bx=o.x,bz=o.z;if(collide(o,1)){const L_=Math.hypot(bx-o.x,bz-o.z)||1;if(!(c.crT>0)){const into=Math.abs((bx-o.x)/L_*Math.cos(c.a)+(bz-o.z)/L_*Math.sin(c.a))*Math.abs(c.v)+.2*Math.abs(c.v);if(into>3){crash(c,(bx-o.x)/L_,(bz-o.z)/L_,into);c.crT=.35}}c.x+=o.x-bx;c.z+=o.z-bz;if(Math.abs(c.v)>3){sound.thud(Math.min(1,Math.abs(c.v)/16));pad.rumble(.9,.5,140)}c.v*=.6}}
  c.crT=Math.max(0,(c.crT||0)-dt);{const q=driveInto(chunks,c);c.v*=q.keep;if(q.hard>1.5&&!(c.crT>0)){crash(c,Math.cos(c.a)*Math.sign(c.v),Math.sin(c.a)*Math.sign(c.v),Math.min(9,q.hard*3));c.crT=.3}if(q.keep<1)pad.rumble(.6,.6,110)}
  for(const o of allCars()){if(o===c)continue;const h=vsVehicle(c,o);if(h>.01){{const dx=o.x-c.x,dz=o.z-c.z,L_=Math.hypot(dx,dz)||1,rv=Math.abs((c.v*Math.cos(c.a)-(o.v||0)*Math.cos(o.a))*dx/L_+(c.v*Math.sin(c.a)-(o.v||0)*Math.sin(o.a))*dz/L_);if(rv>3&&!(c.crT>0)){crash(c,dx/L_,dz/L_,rv);crash(o,-dx/L_,-dz/L_,rv);c.crT=.35;if(o.ai)o.stall=3+R()*3}}if(Math.abs(c.v)>3){sound.thud(Math.min(1,Math.abs(c.v)/14));pad.rumble(.9,.5,140);parts.burst('spark',(c.x+o.x)/2,.6,(c.z+o.z)/2,10,[0,.3,0],3);if(o.cop)P.heat=Math.min(100,P.heat+6);else P.heat=Math.min(100,P.heat+1.2)}c.v*=.55;if(o.ai)o.v*=.5}}
  {const v=c.g.userData.vstate;v.on=1;v.brake=my<0&&c.v>.3||K.Space||pad.brake||Math.abs(c.v)<.05?1:0;v.steer+=(-clamp(mx,-1,1)*.55-v.steer)*Math.min(1,dt*9)}
  if(Math.abs(c.v)>4)for(const h of chunks.values())if(h.pots3)h.planters.forEach((p,i)=>{if(!p.gone&&Math.hypot(p[0]-c.x-Math.cos(c.a)*1.8,p[1]-c.z-Math.sin(c.a)*1.8)<1.7){crumble(h,p,i,[Math.cos(c.a)*c.v*.6,Math.sin(c.a)*c.v*.6]);c.v*=.75;pad.rumble(1,.8,200)}});
  // potholes jolt the car
  const ch=chunks.get(key(Math.floor(c.x/CH),Math.floor(c.z/CH)));if(ch&&Math.abs(c.v)>3)for(const h of ch.holes)if(Math.hypot(h[0]-c.x,h[1]-c.z)<h[2]+.7&&!c.jolt){c.jolt=.3;c.v*=.96}
  if(c.jolt){c.jolt=Math.max(0,c.jolt-dt);c.bump=-Math.sin(c.jolt/.3*Math.PI)*.09}
  if(isRide(c.kind))rideStep(c,dt,{steer:clamp(mx,-1,1),lift:K.ShiftLeft||pad.lift});
  c.spin=c.v*dt/.34;syncCar(c);c.spin=0;P.x=c.x;P.z=c.z;P.a=c.a;P.speed=Math.abs(c.v);P.state='sit';P.up=c.up;P.lift=c.lift}
 else{
  let top=P.crouch?1.7:(P.walk||mag<.55)?1.6:sprint?8.4:3.8;const want=mag>.1?top:0;
  P.speed+=(want-P.speed)*Math.min(1,dt*(want>P.speed?5:9));
  if(mag>.1){const t=cam.yaw+Math.atan2(mx,my);P.a+=Math.atan2(Math.sin(t-P.a),Math.cos(t-P.a))*Math.min(1,dt*11)}
  let sp=P.speed;
  if(P.roll>=0){P.roll+=dt/.75;sp=5.2;if(P.roll>=1){P.roll=-1;P.speed=Math.min(P.speed,3.8)}}
  P.x+=Math.cos(P.a)*sp*dt;P.z+=Math.sin(P.a)*sp*dt;{const ox=P.x,oz=P.z,hit=collide(P,.32),lost=Math.hypot(P.x-ox,P.z-oz);if(hit&&P.speed>7&&lost>sp*dt*.75&&!P.fall){P.speed=1;trip('flat')}}carPush(P);lift(P);{const w=walkInto(chunks,P);if(w&&!P.fall)trip(w===2?'trip':'stumble')}if(P.speed>6.5&&!P.fall&&P.roll<0&&!P.y){const on=onAsphalt(P.x,P.z);if(P.curb!==undefined&&P.curb&&!on&&R()<.05)trip('trip');P.curb=on}else P.curb=undefined;
  if(P.speed>3.6&&!P.fall)for(const n of npcs)if(!n.dead&&!n.down&&!n.cop&&!n.up&&Math.hypot(n.x-P.x,n.z-P.z)<.62){const a=Math.atan2(n.z-P.z,n.x-P.x);if(P.speed>6)floor(n,Math.cos(a)*P.speed*.55,Math.sin(a)*P.speed*.55);else{n.stag=.55;n.x+=Math.cos(a)*.25;n.z+=Math.sin(a)*.25;n.hush=0;say(n,'bump',{loud:true})}trip('stumble');P.speed*=.55;break}
  if(P.y>0){P.vy-=12*dt;P.y+=P.vy*dt;if(P.y<=0){P.y=0;P.land=.18;sound.land()}}
  P.land-=dt;
  P.state=P.fall?.kind==='flat'?(P.fall.t<1.35?'fall':'getup'):P.busy?P.busy.state:P.roll>=0?'roll':P.y>0?'jump':P.land>0?'land':P.crouch?'crouch':P.speed<.15?'idle':P.speed<2.1?'walk':P.speed<5.2?'jog':'sprint'}
 const c=P.car;hero.root.position.set(c&&isRide(c.kind)?c.x:c?P.x-Math.cos(c.a)*.15+Math.sin(c.a)*.36:P.x,c?-.16+(c.lift||0):P.y+gh(P),c?P.z-Math.sin(c.a)*.15-Math.cos(c.a)*.36:P.z);if(c&&isRide(c.kind)){hero.root.position.set(c.x,0,c.z)}hero.root.rotation.y=-P.a;
 P.act-=dt;const upper=P.car||P.roll>=0||P.busy||P.fall?null:P.act>0?P.actName:isGun(P.weapon)?'aim':P.weapon===2&&P.speed<.2?'knife':null;
 if(isGun(P.weapon)&&!P.car&&P.roll<0&&(P.act>0||P.speed<.2))P.a+=Math.atan2(Math.sin(cam.yaw-P.a),Math.cos(cam.yaw-P.a))*Math.min(1,dt*10);
 rideout?.frame(dt);rideout?.draw(dt,syncCar);meetBuggy();meetCoupe();
 lap('hero',()=>animate(hero,dt,P.down&&!P.car?(P.down.why==='BUSTED'?'crouch':'death'):P.state,P.speed,P.vy,upper));
 // doors swing
 for(const d of doors){if(Math.abs(d.open-d.want)>.001){d.open+=clamp(d.want-d.open,-dt*1.8,dt*1.8);swing(d)}}
 while(npcs.length<crowd()&&R()<.5){const n=npcs.length;lap('addNPC',addNPC);if(npcs.length===n)break}
 for(let i=npcs.length-1;i>=0;i--){const n=npcs[i],d=Math.hypot(n.x-P.x,n.z-P.z);if(d>95){releaseHuman(n.h);npcs.splice(i,1);continue}
  if(n.gone){releaseHuman(n.h);npcs.splice(i,1);continue}if(n.dead){n.dead-=dt;if(n.dead<=0){releaseHuman(n.h);npcs.splice(i,1)}else animate(n.h,dt,'death');continue}
  if(n.down){const st=downStep(n,dt);n.h.root.position.set(n.x,gh(n),n.z);animate(n.h,dt,st);continue}let st=n.grp?groupMode(n,TIME.value):n.mode,sp=st==='walk'?1.35:st==='jog'?3.2:0,up=null;if(st==='lie')st='death';if(n.grp){if(n.fear>0){n.h.pose=null;n.grp=null;n.stay=false;n.mode='walk'}else if(d<30){groupPose(n,npcs,TIME.value);if(R()<dt*.05&&d<16)say(n,n.grp.kind==='tail'?'tail':n.grp.kind==='campus'?'campus':'chat')}else n.h.pose=null}n.fear-=dt;const near=d<7&&P.car&&P.speed>5&&!n.cop;if(P.car&&P.speed>5&&d<2.6){const q={x:n.x,z:n.z};if(carHit(P.car,q)){if(P.speed<11)floor(n,Math.cos(P.car.a)*P.speed*.8,Math.sin(P.car.a)*P.speed*.8,2);else kill(n,[Math.cos(P.car.a)*P.speed*.5,Math.sin(P.car.a)*P.speed*.5]);P.heat=Math.min(100,P.heat+10);dentCar(P.car,P.car.half*.9,.7,(R()-.5)*P.car.wide,.08);P.car.v*=.86}if(n.dead||n.down)continue}
  if(n.cop){[st,sp,up]=police.act(n,dt);n.h.pose=n.h.held&&sp<1?copPose:n.h.held?h=>grip(h,'R',1,true):null}
  else if(n.fear>0||near){if(near&&!(n.fear>0))say(n,'car',{loud:true});if(n.stun>0){n.stun-=dt;st='look';sp=0;n.a=Math.atan2(P.z-n.z,P.x-n.x)}else{st='sprint';sp=6.4;const away=Math.atan2(n.z-P.z,n.x-P.x);n.veer??=(R()-.5)*1.3;n.a+=Math.atan2(Math.sin(away+n.veer-n.a),Math.cos(away+n.veer-n.a))*Math.min(1,dt*8);const bx=n.x,bz=n.z;n.x+=Math.cos(n.a)*sp*dt;n.z+=Math.sin(n.a)*sp*dt;if(frame%6===0){const o={x:n.x+Math.cos(n.a)*.8,z:n.z+Math.sin(n.a)*.8,up:n.up};if(wallHit(o,.2))n.veer+=(n.veer>0?1:-1)*.7}if(R()<dt*.25)say(n,'panic',{loud:true})}}
  else if(sp&&!n.stay){if(!P.car&&d<.9){sp=0;st='idle';if(P.speed>1.5)say(n,'bump')}else aiStep(n,n,sp,dt,c=>(WID[c]/2+1.5)*n.side,npcs)}else if(!P.car&&d<2.6&&R()<dt*.25)say(n,'hey');
  if(P.aiming&&!n.cop&&d<14&&!(n.fear>0)&&((P.x-n.x)*Math.cos(cam.yaw)+(P.z-n.z)*Math.sin(cam.yaw))/-d>.985){say(n,'aim',{loud:true});n.fear=6;n.stun=1.2}
  if(n.look&&(n.look[2]-=dt)>0&&!sp&&!(n.fear>0))n.a+=Math.atan2(Math.sin(Math.atan2(n.look[1]-n.z,n.look[0]-n.x)-n.a),Math.cos(Math.atan2(n.look[1]-n.z,n.look[0]-n.x)-n.a))*Math.min(1,dt*5);else if(n.look)n.look=null;if(!n.fixed||n.fear>0)collide(n,.3);lift(n);n.h.root.position.set(n.x,gh(n)+(n.hgt||0),n.z);n.h.root.rotation.y=-n.a;n.h.root.visible=d<65&&(d<14||seen(n.x,n.z));const sh=d<22;if(sh!==n.sh){n.sh=sh;for(const o of n.h.meshes)o.castShadow=sh}n.tick=(n.tick||0)+dt;if(n.gest||n.stag>0){const base=n.cop?n.h.pose:n.grp?n.h.pose:null,g=n.gest,sg=n.stag;if(g){g.t+=dt;if(g.t>g.T)n.gest=null}if(n.stag>0)n.stag-=dt;n.h.pose=h=>{base?.(h);if(sg>0)stumble(h,1-sg/.55);else if(g&&(st==='idle'||st==='walk'||st==='phone'||st==='look'||g.k==='up'||g.k==='hands'))gesture(h,g.k,g.t/g.T,g.t)};n.posed=true}else if(n.posed&&!n.cop&&!n.grp){n.h.pose=null;n.posed=false}const every=d<16?0:d<35?.033:.066;if(n.h.root.visible&&n.tick>=every){lap('npc anim',()=>animate(n.h,n.tick,st,sp,0,up));n.tick=0}}
 for(let t=0;t<2&&traffic.length<(coarse?9:14);t++){const q=spot(45,150);if(!q)break;const wild=R(),kind=wild<.09?'bus':wild<.15?'truck':wild<.18?'garbage':wild<.27?'taxi':wild<.30?'police':undefined;if(q.s.r.c>2&&(kind==='bus'))continue;const dir=q.s.r.c>=3||R()<.5?1:-1,a=Math.atan2((q.s.d-q.s.b)*dir,(q.s.c-q.s.a)*dir),o=laneOf(q.s.r.c,WID),x=q.x-Math.sin(a)*o,z=q.z+Math.cos(a)*o;if(traffic.some(c=>Math.hypot(c.x-x,c.z-z)<c.half+9)||P.car&&Math.hypot(P.x-x,P.z-z)<30)continue;
  const c=lap('car',()=>kind?special(x,z,a,kind):makeCar(x,z,a));c.id=carId++;board(c,q.s.r.c);aiStart(c,...seedOn(q,dir));c.moved=true;c.v=4;traffic.push(c)}
 lap('traffic',()=>{const veh=P.car?[...traffic,P.car]:traffic;for(let i=traffic.length-1;i>=0;i--){const c=traffic[i];if(c.gone||Math.hypot(c.x-P.x,c.z-P.z)>230){dropCar(c);traffic.splice(i,1);continue}if(P.busy&&P.busy.car===c)continue;if(!c.ai){c.v=0;continue}if(c.stall>0){c.stall-=dt;c.v*=Math.exp(-dt*5);syncCar(c);continue}
  if(!(c.cop&&police.units.includes(c)&&police.chase(c,dt)))drive(c,veh,npcs,P,dt,{WID,aiStep,time:TIME.value});if(c.free)for(const o of veh)if(o!==c&&vsVehicle(c,o)>.02)c.v*=.6;syncCar(c);c.spin=0}});
 lap('police',()=>police.update(dt));tickHealth(P,dt);if(frame%2===0)tickBeams(scene,P.car?[P.car,...traffic]:traffic,night);
 tickShells(dt);lap('loose',()=>tickLoose(dt,P));if((K.KeyF||K.Fire||pad.fire)&&(P.weapon===4||P.weapon===6)&&P.act<=.06)attack();
 lap('critters',()=>critters(dt));lap('rooms',()=>tickRooms(frame,dt,P,chunks,scene,idle?6:2.5));
 lap('fauna',()=>fauna.update(dt,P.x,P.z));lap('flock',()=>flock.update(dt,P,TIME.value));tickShards(scene,dt);
 if(frame%10===0){tickPlaces(P);tickMarket(P,scene);sceneTick(P,hour)}for(const q of roofPeople)animate(q.h,dt,q.mode);tickSleepers(dt,P,animate,say);nodders(dt,performance.now()/1000,P,scene,spot,makeHuman,animate,WID);
 for(const l of locals)if(Math.hypot(l.h.root.position.x-P.x,l.h.root.position.z-P.z)<70)animate(l.h,dt,l.mode);
 if(frame%10===0)for(const c of allCars())c.g.visible=Math.hypot(c.x-P.x,c.z-P.z)<120;
}
const lampLights=[0,1,2].map(()=>new THREE.PointLight('#ffb469',0,19,1.8));let lampNear=[];
function nearLamps(c,out){if(frame%15===0||!lampNear.length){lampNear=[];for(const k of chunks.values())if(Math.hypot((k.x+.5)*CH-c.x,(k.z+.5)*CH-c.z)<190){for(const l of k.lamps)lampNear.push([l[0],l[1],l[2],Math.hypot(l[0]-c.x,l[2]-c.z)])}lampNear.sort((a,b)=>a[3]-b[3])}
 out.forEach((v,i)=>{const l=lampNear[i];l?v.set(l[0],l[1],l[2],1-smooth(60,150,l[3])):v.set(0,-99,0,0)})}
let raining=0;function weather(dt){const k=Math.min(1,dt*.45);U.uRain.value+=(raining-U.uRain.value)*k;U.uWet.value+=((raining?.9:.18)-U.uWet.value)*k*(raining?1:.3);fx.cover.value+=((raining?1.05:.43)-fx.cover.value)*k;
 lampLights.forEach((l,i)=>{const q=lampNear[i];if(q)l.position.set(q[0],q[1]-.4,q[2]);l.intensity=q&&night>.05?night*70:0});
 if(frame%30===0){const v=[];for(const s of vents)v.push([s,Math.hypot(s[0]-P.x,s[1]-P.z)-12]);for(const c of chunks.values())for(const s of c.steam)v.push([s,Math.hypot(s[0]-P.x,s[1]-P.z)]);v.sort((a,b)=>a[1]-b[1]);parts.vents.forEach((o,i)=>v[i]?o.set(v[i][0][0],.08,v[i][0][1]):o.set(0,-99,0))}
 parts.all.visible=FX.particles&&!P.room;parts.tick();flock.mesh.visible=FX.birds;if(frame%20===0)stones.ok=!paved(hoodAt(P.x,P.z).s)&&![[0,0],[7,0],[-7,0],[0,7],[0,-7]].some(o=>openLand(P.x+o[0],P.z+o[1]));stones.mesh.visible=FX.displace&&!!stones.ok;stones.at(P.x,P.z)}
let frame=0,last=performance.now(),loading=false,intro=null;
function loop(now){if(loading){last=now;requestAnimationFrame(loop);return}const dt=Math.min(.05,(now-last)/1000);last=now;frame++;TIME.value+=dt;padFrame(dt);
 if(playing){lap('update all',()=>update(dt));{const d=Math.hypot(P.x-(P.px??P.x),P.z-(P.pz??P.z));P.px=P.x;P.pz=P.z;if(d<20)P.pace=(P.pace||0)*.92+.08*d/Math.max(dt,.004)}lap('tiles',()=>wantTiles(P.x,P.z));idle=work(BUDGET);if(idle&&frame%20===0&&carPool.length<12&&!rushing())carPool.push(vehicle())}
 // camera
 const room=!P.car&&roomAt(P.x,P.z);P.room=room;const mk=!P.car&&inMarket(P.x,P.z);if(mk&&frame%10===0){roomLight.intensity=9;roomLight.position.set(P.x,4.2,P.z)}const inside=!P.car&&(!!room||doors.some(d=>d.inner&&inPts(P.x,P.z,d.B.pts)));if(room&&frame%10===0)roomLight.intensity=7,roomLight.position.set(room.u.x-room.u.ox*room.u.D*.5,2.7,room.u.z-room.u.oz*room.u.D*.5);
 if(P.car&&!(cam.hold>0))cam.yaw+=Math.atan2(Math.sin(P.a-cam.yaw),Math.cos(P.a-cam.yaw))*Math.min(1,dt*3);cam.hold-=dt;
 let want=P.aiming?1.75:P.car?cam.dist+2.6:inside?1.9:cam.dist;const fov=P.aiming?P.weapon===5?20:44:P.car?60+Math.min(10,Math.abs(P.car.v)*.4):60;if(Math.abs(fov-camera.fov)>.05){camera.fov+=(fov-camera.fov)*Math.min(1,dt*9);camera.updateProjectionMatrix()}const eye=new THREE.Vector3(P.x,(P.car?1.5:P.crouch||P.roll>=0?1.05:1.55)+P.y+(P.car?P.lift||0:gh(P)),P.z),pitch=inside?Math.min(cam.pitch,.3):cam.pitch;
 const dir=new THREE.Vector3(-Math.cos(cam.yaw)*Math.cos(pitch),Math.sin(pitch),-Math.sin(cam.yaw)*Math.cos(pitch));
 for(let d=.3;d<want;d+=.25){const o={x:eye.x+dir.x*d,z:eye.z+dir.z*d};if(!P.up&&eye.y+dir.y*d<20&&collide(o,.2)){want=Math.max(.5,d-.3);break}}
 cam.cur+=(want-cam.cur)*Math.min(1,dt*(want<cam.cur?20:4));
 camera.position.copy(eye).addScaledVector(dir,cam.cur);{const f=.3+(P.lift||0);if(camera.position.y<f)camera.position.y=f}camera.lookAt(eye);
 cam.side+=((P.aiming?.62:0)-cam.side)*Math.min(1,dt*10);if(cam.side>.01){camera.position.x-=Math.sin(cam.yaw)*cam.side;camera.position.z+=Math.cos(cam.yaw)*cam.side}
 hero.root.visible=cam.cur>.8;
 flash.intensity*=.6;if(frame%2===0||!playing){const s=110/sun.shadow.mapSize.x*8,x=Math.round(P.x/s)*s,z=Math.round(P.z/s)*s;sun.position.set(x,0,z).addScaledVector(sun.userData.dir,150);sun.target.position.set(x,0,z);renderer.shadowMap.needsUpdate=true}
 sky.position.set(P.x,0,P.z);ground.position.set(P.x,-.02,P.z);concrete.offset.set(0,0);const gu=ground.geometry.attributes.uv;if(frame%10===0){for(let i=0;i<4;i++)gu.setXY(i,(P.x+(i%2?400:-400))/4,(P.z+(i<2?-400:400))/4*-1);gu.needsUpdate=true}
 if(playing){hour+=dt/60;if(hour>=24){hour-=24;week.next()}}
 if(frame%20===0)sunlight(false);
 LM.sky(P.x,P.z,now/1000,day,FX.clouds||!sky.visible);if(frame%8===0||bigMap?.open)lap('minimap',()=>bigMap?.tick(dt,P,cam.yaw,frame));
 if(intro&&!intro.over)intro.frame(dt);
 tickSay(camera,P,(x,z)=>LM.height(x,z));camera.updateMatrixWorld();cull.update(FX.occlude);const lod=FX.near?62:34;
 for(const c of chunks.values()){const d=Math.hypot((c.x+.5)*CH-P.x,(c.z+.5)*CH-P.z),casts=d<112;c.group.visible=c.see.seen||casts||d<170;c.small.visible=d<150&&(c.see.seen||casts);if(c.doorLod&&(frame+c.x*3+c.z*7)%12===0){const n=c.doors.some(d=>Math.abs(d.x-camera.position.x)<20&&Math.abs(d.z-camera.position.z)<20);for(const m of c.doorLod[0])m.visible=n;for(const m of c.doorLod[1])m.visible=!n}for(const t of c.tiles){const q=Math.hypot(t.x-camera.position.x,t.z-camera.position.z),v=(t.see.seen||t.see.inView&&q<95)&&q<165;t.hi.visible=v&&q<lod;t.lo.visible=v&&q>=lod}}
 if(frame%12===0)treeLOD(camera.position.x,camera.position.z);
 lap('grass',()=>grassTick(P.x,P.z,now/1000));if(frame%4===1)lap('paving',()=>{const m=marketReady();if(m!==paveTick.mk){paveTick.mk=m;paveTick.fresh=true}paveTick(P.x,P.z)});
 weather(dt);sound.frame(dt,{rain:U.uRain.value,wet:U.uWet.value,high:clamp(camera.position.y/60,0,1),busy:hoodAt(P.x,P.z).s.busy,car:!!P.car&&playing,v:P.car?.v||0,gas:P.car?Math.max(K.KeyW?1:0,pad?.rt||0):0,skid:!!P.car&&(K.Space||pad?.brake)&&Math.abs(P.car.v)>6,ground:playing&&P.y===0,speed:P.speed,soft:frame%30?P.soft:(P.soft=openLand(P.x,P.z)&&!gh(P)),night});if(!window.__bsh?.dry)fx.render(dt,TIME.value);
 if(hud)hudFrame(dt);
 requestAnimationFrame(loop)}
function inRing(x,z,p){let c=false;for(let i=0,j=p.length-2;i<p.length;j=i,i+=2)if((p[i+1]>z)!==(p[j+1]>z)&&x<(p[j]-p[i])*(z-p[i+1])/(p[j+1]-p[i+1])+p[i])c=!c;return c}
function inPts(x,z,p){let c=false;for(let i=0,j=p.length-1;i<p.length;j=i++)if((p[i][1]>z)!==(p[j][1]>z)&&x<(p[j][0]-p[i][0])*(z-p[i][1])/(p[j][1]-p[i][1])+p[i][0])c=!c;return c}
const ground=new THREE.Mesh(new THREE.PlaneGeometry(800,800).rotateX(-Math.PI/2),M.ground);ground.receiveShadow=true;scene.add(ground);
(async()=>{try{MAP=await(await fetch('map.json')).json();const say=t=>$('play').textContent=t;say('Loading the city…');lifeRenderer(renderer);await Promise.all([loadType(),loadTrim(),loadHoods(),loadAssets(),loadWorld(),loadVehicles(),loadProps(),loadStreet(),loadCity(),loadPlaces(),loadKit(n=>say(`Building the city… ${Math.round(n/55*100)}%`))]);await loadLife();initWalls(renderer,lit);signs=new Atlas(renderer,4,40,512,96,{lit:true});names=new Atlas(renderer,8,42,256,48);cull=makeCuller(renderer,camera);groundScans(M);M.lot=M.road.clone();M.lot.color.set('#d8d6d2');M.yard=M.grass.clone();M.yard.color.set('#c2bf94');M.slab=M.walk.clone();M.slab.color.set('#b9b4aa');for(const[g,o]of[[M.lot,M.road],[M.yard,M.grass],[M.slab,M.walk]]){g.onBeforeCompile=o.onBeforeCompile;g.userData={key:o.userData.key};g.customProgramCacheKey=o.customProgramCacheKey;}M.ground.polygonOffset=true;M.ground.polygonOffsetFactor=1;M.ground.polygonOffsetUnits=2;wettable(M.lot);wettable(M.slab);wettable(M.road);wettable(M.walk);wettable(M.ground);
 const tl=new THREE.TextureLoader(),rep=t=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=8;return t};U.tRipple.value=rep(await tl.loadAsync('m/ripple_nor.png'));const bed=rep(await tl.loadAsync('m/dirt_diff.jpg'));bed.colorSpace=THREE.SRGBColorSpace;
 M.water=waterMaterial(2.6);M.pool=waterMaterial(.5);M.plaza=M.ground.clone();M.plaza.color.set('#efe3cc');M.plaza.onBeforeCompile=M.ground.onBeforeCompile;M.plaza.userData={key:M.ground.userData.key};M.plaza.customProgramCacheKey=M.ground.customProgramCacheKey;for(const w of[M.water,M.pool])w.uniforms.tBed.value=bed;
 makeFacades();roomTower(FAC[0]);roomTower(FAC[1]);loadMap();initStreets({nodes,grid,key,CELL,WID,MAP});await loadAvatars(t=>$('play').textContent=t);hero=makeHuman({name:'yn1',keep:true,height:1.02});hero.pose=heroPose;scene.add(hero.root);await loadLawns();const early=new Set(scene.children);LM=await buildLandmarks({scene,MAP,std,mat,lit,roads,pool:M.pool,plaza:M.plaza});sunlight(true);await initBig(LM.walls,LM.labels);await initPlaces3({scene,lit,labels:LM.labels,walls:LM.walls,pool:M.pool,grass:M.grass,asphalt:M.lot});
 const inHouse=(x,z)=>{const i=Math.floor(x/CH),j=Math.floor(z/CH);for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(const B of blds.get(key(i+a,j+b))||[])if(Math.abs(B.cx-x)<45&&Math.abs(B.cz-z)<45&&inPts(x,z,B.pts))return true;return false},yardy=(x,z)=>{const s=hoodAt(x,z).s;return paved(s)&&groundFor(s)===M.yard};
 const inGrass=(x,z)=>!onAsphalt(x,z,3)&&!LM.height(x,z)&&(lawnAt(x,z)||yardy(x,z)&&!wet(x,z)||parks.some(o=>x>=o.b[0]&&x<=o.b[2]&&z>=o.b[1]&&z<=o.b[3]&&inRing(x,z,o.r)))&&!inHouse(x,z);const wet=(x,z)=>waters.some(o=>x>=o.b[0]&&x<=o.b[2]&&z>=o.b[1]&&z<=o.b[3]&&inRing(x,z,o.r));
 const boxed=rings=>{const r=rings[0],xs=r.filter((_,i)=>i%2===0),zs=r.filter((_,i)=>i%2);return{r,b:[Math.min(...xs),Math.min(...zs),Math.max(...xs),Math.max(...zs)]}},parks=MAP.park.map(boxed),waters=MAP.water.map(boxed),zoo=ll(-75.1955,39.9714);
 for(const m of lawnMeshes(M.grass))scene.add(m);paveTick=makePaving(scene,['pave_brick','pave_flag','pave_sett','pave_slab','pave_tile'].map(k=>[KIT[k].parts[0],KIT[k+'_lo'].parts[0]]),paveKind,(x,z)=>{const h=LM.height(x,z);if(h)return LM.start.a;const q=near(x,z);return q?Math.atan2(q.s.d-q.s.b,q.s.c-q.s.a):0},(x,z,k)=>k===4?LM.height(x,z)||0:0);grassTick=makeGrass(scene,inGrass,KIT.grasstuft.parts[0][0],KIT.grasstuft_lo.parts[0][0]);fauna=makeFauna(scene,spot,ll(-75.1955,39.9714),q=>WID[q.s.r.c]/2);LM.walls.push(...fauna.walls);
 setKensington(ll);monuments(scene,ll,LM.walls,LM.labels,plant);
 const still=new THREE.Group();for(const o of[...scene.children])if(!early.has(o)&&(o.isGroup||o.isMesh&&!o.isInstancedMesh&&o.material.side!==THREE.BackSide&&!o.material.transparent))still.add(o);scene.add(flatten(still));LM.venues(kitModel,scene);{const list=[];for(const v of LM.solid.slice(1)){for(let gx=-26;gx<=26;gx++)for(let gz=-32;gz<=32;gz++){if(gz%4===0||gx%13===0)continue;const c=Math.cos(v.ry),q=Math.sin(v.ry),lx=gx*6.4*1.02,lz=gz*2.9*(gz%2?1:1),x=v.x+lx*c+lz*q,z=v.z-lx*q+lz*c,d=Math.hypot(lx,lz);if(d<v.r*(v.r>130?1.02:1.03)+8||d>v.r+75||R()<.42||onAsphalt(x,z,4)||LM.solid.some(o=>o!==v&&Math.hypot(o.x-x,o.z-z)<o.r+6))continue;list.push([x,z,-v.ry+(R()<.5?0:Math.PI)+(R()-.5)*.05])}}LM.lot=list;const lotPosts=[];initScenes({scene,foot:LM.solid[1],lots:list,labels:LM.labels,vehicle,parking:parkingLot,makeHuman,release:releaseHuman,posts:lotPosts,blocked:(x,z)=>onAsphalt(x,z,3)||LM.solid.some(o=>Math.hypot(o.x-x,o.z-z)<o.r-6),clear(x,z,q){for(let i=list.length-1;i>=0;i--)if(Math.abs(list[i][0]-x)<q+2&&Math.abs(list[i][1]-z)<q+4)list.splice(i,1)}});for(const p of lotPosts)LM.walls.push([[p[0]-.12,p[1]-.12],[p[0]+.12,p[1]+.12]]);scene.add(parkingLot(list))}{const lod=new THREE.LOD(),hi=new THREE.Group(),lo=new THREE.Group();for(const[g,m]of KIT.cityhall.parts){if(m.emissive.getHex()){m.userData.e=2.4;lit.push(m)}const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;hi.add(o)}for(const[g,m]of KIT.cityhall_low.parts){const k=m.clone();k.fog=false;lo.add(new THREE.Mesh(g,k))}lod.addLevel(hi,0);lod.addLevel(lo,650);lod.position.set(LM.hall.x,0,LM.hall.z);lod.rotation.y=-.148;scene.add(lod)}
 scene.add(flagMesh(LM.flags,TIME));flock=makeFlock(scene);
 openLand=(x,z)=>LM.height(x,z)>0||parks.some(o=>x>=o.b[0]&&x<=o.b[2]&&z>=o.b[1]&&z<=o.b[3]&&inRing(x,z,o.r))||waters.some(o=>x>=o.b[0]&&x<=o.b[2]&&z>=o.b[1]&&z<=o.b[3]&&inRing(x,z,o.r))||Math.hypot(x-zoo[0],z-zoo[1])<70||Math.hypot(x-LM.start.x,z-LM.start.z)<190;
 rideout=makeRideout({special,makeHuman,person,animate,release:releaseHuman,drop:dropCar,scene,P,route:makeRouter(nodes,near)});initAction(scene);parts=makeParticles(scene);initLoose({scene,wallHit,ground:gh,parts});police=makePolice({P,npcs,traffic,special,near,makeHuman,person,scene,wallHit,WID,aiStart,seedOn,drop:dropCar,hold,parts,collide,aiStep,hAt:(x,z)=>LM.height(x,z),respawn:()=>{const c=P.car;if(c){traffic.push(c);c.ai=null;P.car=null}const q=spot(70,140);if(q){const a=Math.atan2(q.s.d-q.s.b,q.s.c-q.s.a),o=WID[q.s.r.c]/2+1.5;P.x=q.x-Math.sin(a)*o;P.z=q.z+Math.cos(a)*o;P.a=cam.yaw=a}setWeapon(0)}});stones=cobbles(scene,M.ground);for(const l of lampLights)scene.add(l);
 fx=await makeFX({renderer,scene,camera,sun,lamps:nearLamps,movers:()=>{const l=traffic.map(c=>({root:c.g,fast:!!c.ai}));if(P.car)l.push({root:P.car.g,fast:Math.abs(P.car.v)>2});return l},cull,focus:()=>({x:P.car?P.car.x:P.x,y:1.15+gh(P),z:P.car?P.car.z:P.z,hide:[P.car?.g,hero.root,grassTick.mesh,parts.all]}),hide:()=>[...[...chunks.values()].flatMap(c=>[c.small,...c.tiles.map(t=>t.hi),...c.tiles.map(t=>t.lo)]),grassTick.mesh,stones.mesh,parts.all],
  isWater:p=>{for(const r of[0,60,140])for(let i=0;i<(r?10:1);i++){const x=p.x+Math.cos(i*.628)*r,z=p.z+Math.sin(i*.628)*r;if(waters.some(o=>x>=o.b[0]&&x<=o.b[2]&&z>=o.b[1]&&z<=o.b[3]&&inRing(x,z,o.r)))return true}return false}});fx.rivers.push(M.water);sunlight(true);
 openLand.zone=(x,z)=>hoodAt(x,z).s.lots;
 await travel(0);
 for(const[id,s,t,mode]of[[1,-2,-2.4,'flex'],[4,-1.5,2.4,'phone']]){const a=LM.start.a,x=LM.start.x+Math.cos(a)*(s+4)-Math.sin(a)*t,z=LM.start.z+Math.sin(a)*(s+4)+Math.cos(a)*t,h=makeHuman({name:id===1?'Female_Adult_01':'Male_Adult_12',keep:true,height:1});h.root.position.set(x,LM.height(x,z),z);h.root.rotation.y=-(a+Math.PI);scene.add(h.root);locals.push({h,mode})}playing=false;
 $('play').disabled=false;$('play').textContent='Play';hud=makeHUD();story=makeStory({hud,route:makeRouter(nodes,near),P,list:missions(),pay(n){P.cash+=n}});bigMap=makeMap({MAP,grid,CELL,blds,CH,key,labels:LM.labels,wantTiles,chunks,near,pad:()=>pad,go:(x,z)=>travelTo(x,z),places:()=>PLACES,ll});pad=makePad({onMap:()=>bigMap.toggle(),onPress:padPress,onMenu(k,v){if(k==='travel')travel(v);else setOption(v)},places:PLACES.map(p=>p[0]),options});$('help').innerHTML=helpHTML();$('logo').innerHTML=letteringSVG();window.__bsh={dry:false,get rideout(){return rideout},get buggy(){return buggy},ll,SPOT,hud,story,openSpot,crash,floor,trip,looseCount,marketReady,marketAt,server,say,nearestUse,week,tailgate,placesLive,BR,PLACES3,grassTick,roofPeople,heroPose,knobPos,use,KIT,roomJob,rooms,PLACES,options,setOption,chunkMs:[],get frame(){return frame},get map(){return bigMap},get intro(){return intro},cull,hoodAt,sound,work,castFor,hero,flock,pad,press,set hour(h){hour=h;sunlight(true)},travel,get police(){return police},stars,vehicle,special,setWeapon,P,npcs,doors,traffic,blds,chunks,cam,renderer,allCars,FX,U,fx,get chunksN(){return chunks.size},rain(v){raining=v},near,LM};requestAnimationFrame(loop)}
 catch(e){$('play').textContent='Could not load: '+e.message;console.error(e)}})();

const missions=()=>[
 {end:'Champ of the steps',prize:500,steps:[{say:'Climb up to the champ statue.',at:()=>SPOT.champ,r:7},{say:'Throw your hands up like the champ.',at:()=>SPOT.champ,r:9,hint:['Raise your fists','cheer'],start(){P.cheered=0},until:P=>P.cheered}]},
 {end:'Best sandwich in the city',prize:300,steps:[{say:'Drive to the steak corner on 9th Street.',at:()=>[10336,22756],r:22},{say:'Order a cheesesteak. Say it right.',start(){P.ate=0},until:P=>P.ate}]},
 {end:'Broad Street rideout',prize:750,steps:[{say:'Meet the rideout at City Hall.',at:()=>ll(-75.16415,39.9503),r:22,start(){rideout.start(...ll(-75.16415,39.9503),...ll(-75.1689,39.9285))}},{say:'Grab a dirt bike.',start(){if(!rideout.on)rideout.start(P.x,P.z,...ll(-75.1689,39.9285))},until:P=>P.car?.kind==='mx'},{say:'Ride down Broad with the pack. Hold the wheelie.',at:()=>ll(-75.1672,39.9365),r:24,done(){setTimeout(()=>rideout.stop(false),9000)}}]},
 {end:'Sunday at the lot',prize:400,steps:[{say:'Get to the stadium lot for the tailgate.',at:()=>[tailgate().x,tailgate().z],r:40,start(){week.day=0;hour=13;sunlight(true)}},{say:'Meet the hype man at the green buggy.',at:()=>SPOT.buggy||[tailgate().x,tailgate().z],r:5},{say:'Get in the buggy.',until:P=>P.car?.kind==='buggy'},{say:'Take it round the stadium.',at:()=>[LM.solid[1].x+(LM.solid[1].x-tailgate().x)*.95,LM.solid[1].z+(LM.solid[1].z-tailgate().z)*.95],r:45}]},
 {end:'Over the river',prize:600,steps:[{say:'Pick up the striped coupe by the bridge.',at:()=>gtSpot(),r:5},{say:'Get in the coupe.',until:P=>P.car?.kind==='coupegt'},{say:'Take it up onto the big blue bridge.',at:()=>[BR[0].x,BR[0].z],r:30},{say:'Take it down to Jawnmart in South Philly.',at:()=>[11485,23895],r:20},{say:'Go in and get a hoagie at the counter.',start(){P.ate=0},until:P=>P.ate}]}];

/* opening shots, all filmed live in the city near where you start */
function openingShots(){const a=LM.start.a,O=[LM.start.x,LM.start.z],w=(s,t,y)=>[O[0]+Math.cos(a)*s-Math.sin(a)*t,y,O[1]+Math.sin(a)*s+Math.cos(a)*t],H=6;
 return[{t:5.5,hour:6.9,from:w(330,-70,46),to:w(250,-30,34),look:w(900,40,60),look2:w(1100,20,70),text:'Between two rivers',fov:38},
  {t:4.6,hour:12.5,from:w(210,-6,1.2),to:w(190,-6,2.3),look:w(420,-2,7),look2:w(420,0,9),text:'One long street',fov:46},
  {t:4.6,hour:17.9,from:w(24,-16,3),to:w(15,-13,8.6),look:w(-3,6,8.4),look2:w(-3.2,8.5,9),text:'Seventy-two steps, and then the hard part',fov:36},
  {t:6.2,hour:20.2,from:w(-11,-5,9.4),to:w(-9,3,10.2),look:w(500,0,38),look2:w(620,0,46),title:true,fov:44}]}
$('play').onclick=()=>{try{AC=new AudioContext();sound.start(AC)}catch(e){}$('start').hidden=true;document.body.classList.add('film');last=performance.now();const h0=hour;
 intro=playIntro({camera,shots:openingShots(),setHour:h=>{hour=h;sunlight(true)},skipLabel:navigator.getGamepads?.().some?.(g=>g)?'A to skip':'Skip',done(){hour=16.5;sunlight(true);document.body.classList.remove('film');playing=true;last=performance.now()}})};
if(!matchMedia('(pointer:coarse)').matches)document.body.classList.remove('touch');
