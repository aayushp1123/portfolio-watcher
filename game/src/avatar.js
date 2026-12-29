// Textured people: Microsoft Rocketbox avatars (MIT), Rocketbox walk/run/idle clips,
// and Quaternius Universal Animation Library moves (CC0) transferred onto the same skeleton.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {skin} from './fx.js';
import {model as KITMODEL} from './kit.js';
import {A,group} from './assets.js';
import {clone} from 'three/addons/utils/SkeletonUtils.js';
const loader=new GLTFLoader(),texL=new THREE.TextureLoader(),load=u=>loader.loadAsync(u);
const tex=(u,srgb)=>{const t=texL.load(u);t.flipY=false;if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.wrapS=t.wrapT=THREE.RepeatWrapping;return t};
const FIRST=['yn1','Male_Adult_01','Female_Adult_01','Male_Adult_12','Female_Adult_12','Male_Adult_17','Business_Female_01','Male_Adult_10','Female_Party_02','ynb','ync','ynd'];
const LOWER=/^Bip01($|_Pelvis|_[LR]_(Thigh|Calf|Foot|Toe))/;
const MAP={'DEF-hips':'Pelvis','DEF-spine001':'Spine','DEF-spine002':'Spine1','DEF-spine003':'Spine2','DEF-neck':'Neck','DEF-head':'Head'};
for(const s of['L','R']){Object.assign(MAP,{['DEF-shoulder'+s]:s+'_Clavicle',['DEF-upper_arm'+s]:s+'_UpperArm',['DEF-forearm'+s]:s+'_Forearm',['DEF-hand'+s]:s+'_Hand',['DEF-thigh'+s]:s+'_Thigh',['DEF-shin'+s]:s+'_Calf',['DEF-foot'+s]:s+'_Foot',['DEF-toe'+s]:s+'_Toe0'});
 ['thumb','f_index','f_middle','f_ring','f_pinky'].forEach((f,i)=>{['01','02','03'].forEach((n,j)=>MAP['DEF-'+f+n+s]=s+'_Finger'+i+(j?j:''))})}
const AIM={L_UpperArm:'L_Forearm',L_Forearm:'L_Hand',R_UpperArm:'R_Forearm',R_Forearm:'R_Hand',L_Thigh:'L_Calf',L_Calf:'L_Foot',R_Thigh:'R_Calf',R_Calf:'R_Foot'};
const bases=[],V=()=>new THREE.Vector3(),Q=()=>new THREE.Quaternion();
const wp=o=>o.getWorldPosition(V()),wq=o=>o.getWorldQuaternion(Q());
function facing(get){const l=wp(get('L_Foot')),t=wp(get('L_Toe0')),r=wp(get('R_Foot')),u=wp(get('R_Toe0'));const d=t.sub(l).add(u.sub(r));d.y=0;return d.normalize()}
function split(name,tracks,dur){const lo=tracks.filter(t=>LOWER.test(t.name)),hi=tracks.filter(t=>!LOWER.test(t.name));return{lo:new THREE.AnimationClip(name+'_lo',dur,lo),hi:new THREE.AnimationClip(name+'_hi',dur,hi)}}
// Transfer a clip from the mannequin onto the avatar skeleton by copying world-space rotation changes.
function retarget(lib,clip,base){
 const src=lib.scene,sm=new THREE.AnimationMixer(src),rest=lib.animations.find(a=>a.name==='A_TPose');
 sm.clipAction(rest).play();sm.setTime(0);src.updateMatrixWorld(true);
 const sb=n=>src.getObjectByName(n),srcRest={},srcPos={};
 for(const n in MAP)if(sb(n)){srcRest[MAP[n]]=wq(sb(n));srcPos[MAP[n]]=wp(sb(n))}
 sm.stopAllAction();
 const rig=clone(base.scene);rig.updateMatrixWorld(true);const tb=n=>rig.getObjectByName('Bip01_'+n);
 const F=Q().setFromUnitVectors(new THREE.Vector3(0,0,1),base.fwd),Fi=F.clone().invert(),tRest={};
 for(const k of Object.values(MAP))if(tb(k)&&srcRest[k]){let q=wq(tb(k));const c=AIM[k];
  if(c&&tb(c)&&srcPos[c]){const a=wp(tb(c)).sub(wp(tb(k))).normalize(),b=srcPos[c].clone().sub(srcPos[k]).applyQuaternion(F).normalize();q=Q().setFromUnitVectors(a,b).multiply(q)}
  tRest[k]=q}
 const order=[];rig.traverse(o=>{if(o.name.startsWith('Bip01'))order.push(o)});
 const local=new Map(order.map(o=>[o,o.quaternion.clone()])),rootParent=wq(order[0].parent);
 sm.clipAction(clip).play();const n=Math.max(2,Math.ceil(clip.duration*30)),times=[],vals={};
 for(let i=0;i<n;i++){const t=clip.duration*i/(n-1);times.push(t);sm.setTime(Math.min(t,clip.duration-1e-4));src.updateMatrixWorld(true);
  const world=new Map();
  for(const o of order){const parent=world.get(o.parent)||rootParent,k=o.name.slice(6),s=tRest[k]&&sb(Object.keys(MAP).find(m=>MAP[m]===k));let w,l;
   if(s){const delta=wq(s).multiply(srcRest[k].clone().invert());w=F.clone().multiply(delta).multiply(Fi).multiply(tRest[k]);l=parent.clone().invert().multiply(w);(vals[o.name]||=[]).push(l.x,l.y,l.z,l.w)}
   else w=parent.clone().multiply(local.get(o));
   world.set(o,w)}}
 sm.stopAllAction();sm.uncacheClip(clip);
 return split(clip.name,Object.entries(vals).map(([k,v])=>new THREE.QuaternionKeyframeTrack(k+'.quaternion',times,v)),clip.duration)}
const native={},shared={},byName=new Map(),asked=new Map();let lib;
/* clothes get a different dye per person; skin tones are left alone */
const dyed=(m)=>{m.onBeforeCompile=s=>{s.uniforms.uDye=m.userData.dye;s.fragmentShader='uniform vec3 uDye;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
 {vec3 c=diffuseColor.rgb;float mx=max(c.r,max(c.g,c.b)),mn=min(c.r,min(c.g,c.b)),sat=(mx-mn)/(mx+1e-4);float hue=c.r-c.b;float skin=smoothstep(.10,.22,hue/(mx+1e-4))*step(c.b,c.g)*step(c.g,c.r)*smoothstep(.12,.25,sat);float a=uDye.x,cs=cos(a),sn=sin(a);vec3 k=vec3(.57735);vec3 d=c*cs+cross(k,c)*sn+k*dot(k,c)*(1.-cs);d=mix(vec3(dot(d,vec3(.3,.59,.11))),d,min(uDye.y,1.5))*uDye.z;if(uDye.y>2.){float l=dot(c,vec3(.3,.59,.11));d=vec3(.015,.21,.13)*(.45+l*1.9);}diffuseColor.rgb=mix(max(d,0.),c,skin);}`)};m.customProgramCacheKey=()=>'dye';return m};
/* how fast the body really travels in a clip: the speed at which a planted foot slides back under it */
function strideOf(rig,mx,T){const N=60,ft=['L_Foot','R_Foot'].map(n=>rig.getObjectByName('Bip01_'+n)),P=[];for(let i=0;i<=N;i++){mx.setTime(T*i/N*.9999);rig.updateMatrixWorld(true);P.push(ft.map(b=>wp(b)))}const lo=Math.min(...P.flat().map(p=>p.y)),hi=Math.max(...P.flat().map(p=>p.y)),v=[];for(let i=0;i<N;i++)for(const f of[0,1]){const a=P[i][f],b=P[i+1][f];if(a.y<lo+(hi-lo)*.16&&b.y<lo+(hi-lo)*.16)v.push(Math.hypot(b.x-a.x,b.z-a.z)/(T/N))}v.sort((a,b)=>a-b);return v.length?v[v.length>>1]:0}
/* clothes built piece by piece in Blender: folds are baked, colours are chosen here per piece, and a fine knit shows up close */
export const FITS={night:['#26262d','#212128','#2f2f37','#e9e8e3','#17171a','#dcd8cc','#4a4e56','#8b9097','#fff','#c9ced4'],
 smoke:['#5d6167','#3d4d66','#6a6e75','#e9e8e3','#2a2c30','#c9a268','#a9793f','#8b9097','#fff','#e6e7e8'],gold:['#1a1a1c','#1d2027','#26262a','#e9e8e3','#17171a','#e6e2d6','#1c1c1f','#8b9097','#fff','#e2b21c'],
 royal:['#1f3f8f','#16181d','#2a4da5','#e9e8e3','#17171a','#f0efe9','#dcdad2','#8b9097','#fff','#f2f2f2'],green:['#0f5a3c','#8b9097','#14704b','#e9e8e3','#17171a','#f0efe9','#f2f1ec','#c9ced4','#fff','#eef2ee'],
 red:['#8f1f24','#1a1a1d','#a32a30','#e9e8e3','#17171a','#efece2','#20201f','#8b9097','#fff','#f2f2f2'],sand:['#b9a384','#5a5346','#c6b293','#f2efe6','#2b2a28','#e0d6c0','#b98a4c','#8b9097','#fff','#4a4438'],white:['#e4e3de','#1b2434','#efeeea','#1b1b1e','#17171a','#efece2','#f2f1ec','#8b9097','#fff','#1b2434']};const SHEEN=[.86,.84,.92,.9,.7,.55,.78,.38,.9,.35];let KNIT;
const paint=(u,l)=>l.forEach((c,i)=>u[i].set(c));
function wearable(base,name){const m=new THREE.MeshStandardMaterial({map:tex(`av/${name}_wear_color.webp`),normalMap:tex(`av/${name}_wear_normal.webp`),roughness:.85});KNIT||=tex('m/knit_nor_gl.webp');const pal=Array.from({length:10},()=>new THREE.Color());paint(pal,FITS.night);m.userData.pal=pal;return stitched(m)}
const stitched=m=>{m.onBeforeCompile=s=>{s.uniforms.uPal={value:m.userData.pal};s.uniforms.uSh={value:SHEEN};s.uniforms.tKnit={value:KNIT};s.vertexShader='attribute float _part;varying float vPart;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvPart=_part;');
 s.fragmentShader='varying float vPart;uniform vec3 uPal[10];uniform float uSh[10];uniform sampler2D tKnit;\n'+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\nint ip_=int(vPart+.5);diffuseColor.rgb*=uPal[ip_];').replace('#include <roughnessmap_fragment>','float roughnessFactor=uSh[ip_];').replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 {float near_=smoothstep(4.,1.2,length(vViewPosition));if(near_>0.&&ip_!=5&&ip_!=7&&ip_!=9){vec3 k_=texture2D(tKnit,vMapUv*110.).xyz*2.-1.;normal=normalize(normal+(tbn*vec3(k_.xy,0.))*.30*near_);}}`)};m.customProgramCacheKey=()=>'wear';return m};
async function loadPerson(name){
 const g=/Female|Medical_F/.test(name)?'f':'m',gl=await load(`av/${name}.glb`),scene=gl.scene;
 scene.traverse(o=>{if(!o.isMesh)return;const[p,part]=o.material.name.split('_');if(part==='wear'){o.material=wearable(null,p==='yn'?name:p);o.userData.wear=true;o.frustumCulled=false;o.receiveShadow=true;return}const base={map:tex(`av/${p}_${part}_color.webp`,true),vertexColors:!!o.geometry.attributes.color};
  o.material=part==='opacity'?new THREE.MeshStandardMaterial({...base,alphaTest:.35,side:THREE.DoubleSide,roughness:.75}):new THREE.MeshStandardMaterial({...base,normalMap:tex(`av/${p}_${part}_normal.webp`),roughness:part==='hair'?.62:part==='head'?.46:part==='helmet'?.35:.8});if(part==='head')skin(o.material);if(part==='body'){o.material.userData.dye={value:new THREE.Vector3(0,1,1)};o.userData.dye=true}
  o.frustumCulled=false;o.receiveShadow=true});
 scene.updateMatrixWorld(true);const get=b=>scene.getObjectByName('Bip01_'+b),fwd=facing(get),height=wp(get('Head')).y-wp(get('L_Toe0')).y,base={name,scene,fwd,scale:1.62/height,g,clips:{},free:[],used:0};
 if(!shared[g]){ // movements are worked out once per body type and shared by everyone with that skeleton
  const c={},names=new Set();scene.traverse(o=>names.add(o.name));
  for(const k of['idle','walk','jog','sprint','look']){const n=native[g+k],s=split(k,n.tracks.filter(t=>t.name.endsWith('.quaternion')&&names.has(t.name.split('.')[0])),n.duration),probe=clone(scene),mx=new THREE.AnimationMixer(probe);mx.clipAction(s.lo).play();mx.clipAction(s.hi).play();mx.setTime(0);probe.updateMatrixWorld(true);const d=facing(b=>probe.getObjectByName('Bip01_'+b));s.yaw=Math.atan2(d.z,d.x);if(k==='walk'||k==='jog'||k==='sprint')s.stride=strideOf(probe,mx,n.duration)*1.62/height;c[k]=s}
  for(const[k,n]of[['crouch','Crouch_Idle_Loop'],['sneak','Crouch_Fwd_Loop'],['jump','Jump_Loop'],['land','Jump_Land'],['roll','Roll'],['sit','Driving_Loop'],['reach','Interact'],['aim','Pistol_Aim_Neutral'],['shoot','Pistol_Shoot'],['reload','Pistol_Reload'],['stab','Sword_Attack'],['knife','Sword_Idle'],['death','Death01'],['talk','Idle_Talking_Loop'],['dance','Dance_Loop']]){c[k]=retarget(lib,lib.animations.find(a=>a.name===n),base);c[k].yaw=Math.atan2(fwd.z,fwd.x);await new Promise(r=>setTimeout(r))}
  shared[g]=c}
 base.clips=shared[g];bases.push(base);byName.set(name,base);return base}
export async function loadAvatars(progress){
 lib=await load('av/moves.glb');await Promise.all(['m','f'].flatMap(g=>[['idle','idle_neutral_01'],['walk','walk_neutral'],['jog','run_slow_01'],['sprint','run_fast_01'],['look','idle_look_around_01']].map(async([k,f])=>{native[g+k]=(await load(`av/${g}_${f}.glb`)).animations[0]})));
 let n=0;for(const name of FIRST.slice(0,2)){progress?.('Teaching people to walk…');await loadPerson(name)}await Promise.all(FIRST.slice(2).map(async x=>{await loadPerson(x);progress?.(`Loading people ${++n}/${FIRST.length-2}…`)}))}
/* the wider cast arrives in the background, as neighborhoods call for them */
let busy=0;export function person(name){const b=byName.get(name);if(b)return b;if(!asked.has(name)&&busy<2){busy++;asked.set(name,loadPerson(name).catch(()=>asked.delete(name)).finally(()=>busy--))}return null}
export const castSize=()=>byName.size;
export const hasUpper=s=>['aim','shoot','reload','stab','knife'].includes(s);
const ONCE=new Set(['fall','land','roll','shoot','reload','stab','death','reach']);
/* object pool: people who leave the street are reused, not rebuilt */
export function makeHuman(look={}){
 let base=look.name&&byName.get(look.name);if(!base){const l=look.avoid?bases.filter(b=>!look.avoid.includes(b.name)&&!/Police|Construction/.test(b.name)):bases;base=(l.length?l:bases)[Math.random()*(l.length||bases.length)|0]}let h=look.keep?null:base.free.pop();
 if(!h){const model=clone(base.scene),root=new THREE.Group(),turn=new THREE.Group(),lift=new THREE.Group();turn.add(model);lift.add(turn);root.add(lift);
  const meshes=[];model.traverse(o=>{if(o.isMesh){meshes.push(o);if(o.userData.wear){const pal=o.material.userData.pal.map(c=>c.clone());o.material=o.material.clone();o.material.userData={pal};stitched(o.material);(model.userData.wear||=[]).push(pal)}if(o.userData.dye){const d={value:new THREE.Vector3(0,1,1)};o.material=o.material.clone();o.material.userData={dye:d};dyed(o.material);model.userData.dye=d}}});
  const bone=n=>model.getObjectByName('Bip01_'+n),mixer=new THREE.AnimationMixer(model);
  h={root,turn,lift,model,mixer,base,bone,meshes,now:{},extras:[],rest:model.scale.clone(),probe:[['L_Toe0',.02],['R_Toe0',.02],['L_Foot',.08],['R_Foot',.08],['Pelvis',.13],['Head',.12],['L_Hand',.04],['R_Hand',.04]].map(([n,r])=>[bone(n),r])}}
 h.model.scale.copy(h.rest).multiplyScalar(base.scale*(look.height||.95+Math.random()*.1));for(const o of h.meshes)o.castShadow=true;h.root.visible=true;h.lift.position.y=0;
 if(h.model.userData.wear)for(const p of h.model.userData.wear)paint(p,FITS[look.fit]||(look.keep?FITS.night:Object.values(FITS)[Math.random()*8|0]));const plain=look.keep||/^yn/.test(base.name)||/Police|Construction|Medical|Chef/.test(base.name);if(h.model.userData.dye)h.model.userData.dye.value.set(plain?0:(Math.random()-.5)*5.6,plain?1:.55+Math.random()*.7,plain?1:.72+Math.random()*.5);return h}
export function releaseHuman(h){h.root.removeFromParent();for(const e of h.extras)e.removeFromParent();h.extras.length=0;h.pose=null;h.mixer.stopAllAction();h.now={};if(h.held)hold(h,null);if(h.base.free.length<6)h.base.free.push(h);else{h.mixer.uncacheRoot(h.model);for(const o of h.meshes)if(o.userData.dye)o.material.dispose()}}
function play(h,layer,name,rate){
 const c=h.base.clips[name]||h.base.clips.idle,cur=h.now[layer];
 if(cur?.name!==name){const a=h.mixer.clipAction(c[layer]);a.reset();a.enabled=true;a.setLoop(ONCE.has(name)?THREE.LoopOnce:THREE.LoopRepeat);a.clampWhenFinished=true;a.play();if(cur){a.crossFadeFrom(cur.a,.18,false)}else a.fadeIn(.01);h.now[layer]={name,a}}
 const q=h.now[layer].a;if(rate<0&&q.paused&&q.time>.02)q.paused=false;q.timeScale=rate}
const tmp=V();
export function animate(h,dt,state,speed=0,extra=0,upper=null){
 let lower=state,rate=1;
 if(state==='walk'||state==='jog'||state==='sprint'){const s=h.base.clips[state].stride||{walk:1.35,jog:2.9,sprint:6}[state];rate=Math.max(.45,Math.min(1.7,speed/(s*h.model.scale.x/(h.rest.x*h.base.scale))))}
 if(state==='crouch'&&speed>.2){lower='sneak';rate=speed/1.2}
 if(state==='fall'||state==='getup'){lower='death';rate=state==='fall'?1.7:-1.25}if(state==='phone')lower='talk';if(state==='flex')lower='dance';
 if(state==='roll')rate=h.base.clips.roll.lo.duration/.75;if(state==='land')rate=2.5;if(state==='reach')rate=1.6;
 play(h,'lo',lower,rate);
 const up=upper||lower;play(h,'hi',up,up===lower?rate:up==='stab'?1.6:up==='reload'?1.2:1);
 h.mixer.update(dt);
 const yaw=(h.base.clips[lower]||h.base.clips.idle).yaw||0;h.turn.rotation.y=yaw;
 h.pose?.(h);h.root.updateMatrixWorld(true);if(h.ride)return;let low=1e9;for(const[b,r]of h.probe){b.getWorldPosition(tmp);low=Math.min(low,tmp.y-r)}
 const off=low-h.root.position.y;if(isFinite(off))h.lift.position.y-=state==='jump'?0:off/h.root.scale.y}
export function hold(h,kind){
 if(h.held){h.held.parent.remove(h.held);h.held=null}if(!kind)return;
 const hand=h.bone('R_Hand'),finger=h.bone('R_Finger2');h.root.updateMatrixWorld(true);
 const g=new THREE.Group(),gun=kind!=='knife',m=gun?KITMODEL('g_'+kind):group(A.knife);if(gun){m.position.set(.03,.02,0);g.userData.tip=new THREE.Vector3({pistol:.17,shotgun:.63,rifle:.59,sniper:.83,lmg:.71}[kind],.055,0)}else{m.rotation.y=A.knife.alongX?0:Math.PI/2;m.position.x=.14}g.add(m);
 const s=hand.getWorldScale(V()).x;g.scale.setScalar(1/s);
 const dir=hand.worldToLocal(wp(finger)).normalize();{const th=h.bone('R_Finger0'),up=th?hand.worldToLocal(wp(th)).normalize():new THREE.Vector3(0,1,0);up.addScaledVector(dir,-up.dot(dir)).normalize();const sd=new THREE.Vector3().crossVectors(dir,up);g.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(dir,up,sd))}g.position.copy(dir).multiplyScalar(.04/s);
 hand.add(g);h.held=g}
