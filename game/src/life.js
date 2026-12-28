// Trees grown by space colonization, flocking birds, and things that shatter.
import * as THREE from 'three';
import {loadGLB,packPart} from './merge.js';
import {leafy} from './fx.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const R=Math.random,TREES=[],SHARD={};
function leafTexture(){const c=document.createElement('canvas');c.width=c.height=256;const k=c.getContext('2d');k.clearRect(0,0,256,256);
 for(let i=0;i<900;i++){const a=R()*6.283,r=Math.sqrt(R())*104,x=128+Math.cos(a)*r,y=128+Math.sin(a)*r,s=5+R()*4.5;k.save();k.translate(x,y);k.rotate(R()*6.283);const h=62+R()*34,l=26+R()*24;k.fillStyle=`hsl(${h},${38+R()*22}%,${l}%)`;k.beginPath();k.moveTo(0,-s);k.bezierCurveTo(s*.75,-s*.45,s*.6,s*.5,0,s);k.bezierCurveTo(-s*.6,s*.5,-s*.75,-s*.45,0,-s);k.fill();k.strokeStyle=`hsl(${h},35%,${l+14}%)`;k.lineWidth=1;k.beginPath();k.moveTo(0,-s);k.lineTo(0,s);k.stroke();k.restore()}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
export async function loadLife(){
 const leaf=leafy(new THREE.MeshStandardMaterial({map:leafTexture(),alphaTest:.28,side:THREE.DoubleSide,roughness:.75})),bark=new THREE.MeshStandardMaterial({color:'#5d4d3d',roughness:.95,vertexColors:false});
 for(const n of['treeA','treeB','treeC']){const s=(await loadGLB(`k/${n}.glb`)).scene;s.updateMatrixWorld(true);const parts=[];s.traverse(o=>{if(!o.isMesh)return;const g=o.geometry.applyMatrix4(o.matrixWorld),lf=o.material.name==='leaves';
   if(lf){const p=g.attributes.position,q=g.attributes.normal;for(let i=0;i<p.count;i++){const v=new THREE.Vector3(p.getX(i),p.getY(i)-4.6,p.getZ(i)).normalize();q.setXYZ(i,v.x,v.y,v.z)}} // light the crown as one soft volume
   parts.push([g,lf?leaf:bark])});TREES.push(parts)}
 imposters(leaf);for(const t of TREES)for(const q of t)packPart(q[0]);
 for(const n of['glass_frac','planter_frac']){const s=(await loadGLB(`k/${n}.glb`)).scene;s.updateMatrixWorld(true);const l=[];s.traverse(o=>{if(!o.isMesh)return;let g=o.geometry.clone().applyMatrix4(o.matrixWorld);if(g.index)g=g.toNonIndexed();for(const a of Object.keys(g.attributes))if(a!=='position'&&a!=='normal')g.deleteAttribute(a);g.computeBoundingBox();const c=g.boundingBox.getCenter(new THREE.Vector3()),n=g.attributes.position.count,A=new Float32Array(n*3),B=new Float32Array(n*3),r=[R(),R(),R()];for(let i=0;i<n;i++){c.toArray(A,i*3);B.set(r,i*3)}g.setAttribute('aC',new THREE.BufferAttribute(A,3));g.setAttribute('aR',new THREE.BufferAttribute(B,3));l.push(g)});SHARD[n]=mergeGeometries(l)}}
const M=new THREE.Matrix4(),V=new THREE.Vector3(),Q=new THREE.Quaternion(),S=new THREE.Vector3(),UP=new THREE.Vector3(0,1,0),compose=(x,y,z,ry,s=1)=>M.compose(V.set(x,y,z),Q.setFromAxisAngle(UP,ry),S.setScalar(s));
/* billboard imposters: each tree is photographed once, and far trees are drawn as that photo */
const FLAT=[];let ren;export const lifeRenderer=r=>ren=r;
function imposters(leaf){for(const parts of TREES){const s=new THREE.Scene(),cam=new THREE.OrthographicCamera(-4.4,4.4,9.2,-.2,.1,40);cam.position.z=20;const ms=[];for(const[g,m]of parts){const lf=m===leaf,b=new THREE.MeshBasicMaterial({map:m.map,color:lf?'#fff':m.color,alphaTest:lf?.3:0,side:THREE.DoubleSide});b.onBeforeCompile=x=>{if(lf){x.vertexShader='varying vec3 vP;\n'+x.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvP=position;');x.fragmentShader='varying vec3 vP;\n'+x.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.rgb*=.62+.5*smoothstep(-2.5,2.6,vP.z+(vP.y-5.)*.35);')}};const o=new THREE.Mesh(g,b);s.add(o);ms.push(b)}
  const t=new THREE.WebGLRenderTarget(256,256,{generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,samples:4});t.texture.colorSpace=THREE.SRGBColorSpace;const tm=ren.toneMapping,cc=ren.getClearAlpha();ren.toneMapping=THREE.NoToneMapping;ren.setRenderTarget(t);ren.setClearColor('#56692f',0);ren.clear();ren.render(s,cam);ren.setRenderTarget(null);ren.toneMapping=tm;ren.setClearColor(0,cc);
  const m=leafy(new THREE.MeshStandardMaterial({map:t.texture,alphaTest:.35,roughness:.9,side:THREE.DoubleSide}));const old=m.onBeforeCompile;m.onBeforeCompile=(x,r)=>{old.call(m,x,r);x.vertexShader=x.vertexShader.replace('#include <project_vertex>',`vec3 c_=instanceMatrix[3].xyz;vec2 f_=normalize(cameraPosition.xz-c_.xz);float s_=length(instanceMatrix[1].xyz);vec3 w_=c_+vec3(f_.y,0.,-f_.x)*transformed.x*s_+vec3(0.,transformed.y*s_,0.);vec4 mvPosition=viewMatrix*vec4(w_,1.);gl_Position=projectionMatrix*mvPosition;`).replace('#include <beginnormal_vertex>','vec2 fn_=normalize(cameraPosition.xz-instanceMatrix[3].xz);vec3 objectNormal=normalize(vec3(fn_.x+fn_.y*position.x*.22,.35+(position.y-5.)*.16,fn_.y-fn_.x*position.x*.22));')};m.customProgramCacheKey=()=>'imposter';
  FLAT.push([[new THREE.PlaneGeometry(8.8,9.4).translate(0,4.5,0),m]])}}
/* trees: [x,y,z,turn,scale]; every group swaps between models and imposters by distance */
export const groves=new Set();
export function plant(list,cast=true,cell=45){const out=new THREE.Group(),cells=new Map();list.forEach((t,i)=>{const k=Math.floor(t[0]/cell)+','+Math.floor(t[2]/cell)+','+i%TREES.length;(cells.get(k)||cells.set(k,[]).get(k)).push(t)});
 for(const[k,part]of cells){const v=+k.split(',')[2],hi=new THREE.Group(),lo=new THREE.Group(),c=part.reduce((a,t)=>[a[0]+t[0]/part.length,a[1]+t[2]/part.length],[0,0]);let mat;for(const[src,into,sh]of[[TREES[v],hi,cast],[FLAT[v],lo,false]])for(const[g,m]of src){const im=new THREE.InstancedMesh(g,m,part.length);if(mat)im.instanceMatrix=mat;else{part.forEach(([x,y,z,r,s],i)=>im.setMatrixAt(i,compose(x,y,z,r,s)));mat=im.instanceMatrix}im.castShadow=sh;im.receiveShadow=sh;im.computeBoundingSphere();into.add(im)}hi.visible=false;out.add(hi,lo);const e={hi,lo,x:c[0],z:c[1]};groves.add(e);(out.userData.groves||=[]).push(e)}return out}
export function treeLOD(x,z,d=62){for(const g of groves){const n=Math.hypot(g.x-x,g.z-z)<d;g.hi.visible=n;g.lo.visible=!n}}
export const dropGroves=o=>{for(const g of o?.userData.groves||[])groves.delete(g)};
/* ---- Voronoi fracture: pieces fly in the vertex shader ---- */
const live=[];
export function planters(list){const m=new THREE.InstancedMesh(SHARD.planter_frac,stone(),list.length);list.forEach(([x,z,r],i)=>m.setMatrixAt(i,compose(x,0,z,r)));m.castShadow=m.receiveShadow=true;m.computeBoundingSphere();return m}
let stoneM;const stone=()=>stoneM||=new THREE.MeshStandardMaterial({color:'#a9a59b',roughness:.95});
export function shatter(scene,kind,x,y,z,ry,push,size=[1,1]){
 const glass=kind==='glass_frac',t={value:0},m=new THREE.MeshStandardMaterial(glass?{color:'#b9d8e2',roughness:.04,metalness:.25,transparent:true,opacity:.62,side:THREE.DoubleSide}:{color:'#a9a59b',roughness:.95,side:THREE.DoubleSide});
 const inv=new THREE.Vector3(push[0],0,push[1]).applyAxisAngle(UP,-ry);
 m.onBeforeCompile=s=>{s.uniforms.uT=t;s.uniforms.uPush={value:inv};s.uniforms.uFloor={value:.06-y};s.vertexShader=`attribute vec3 aC,aR;uniform float uT,uFloor;uniform vec3 uPush;
mat3 turn(vec3 a,float w){a=normalize(a);float c=cos(w),s=sin(w),k=1.-c;return mat3(c+a.x*a.x*k,a.y*a.x*k+a.z*s,a.z*a.x*k-a.y*s,a.x*a.y*k-a.z*s,c+a.y*a.y*k,a.z*a.y*k+a.x*s,a.x*a.z*k+a.y*s,a.y*a.z*k-a.x*s,c+a.z*a.z*k);}
`+s.vertexShader.replace('#include <beginnormal_vertex>',`#include <beginnormal_vertex>
 vec3 vel=uPush*(.6+aR.x*1.4)+vec3((aR.y-.5)*2.2,${glass?'.2':'1.4'}+aR.z*1.8,(aR.x-.5)*2.2);float rise=aC.y-uFloor,land=(vel.y+sqrt(max(0.,vel.y*vel.y+19.6*rise)))/9.8,tt=min(uT,land);
 mat3 rot=turn(aR-.5+.01,tt*(4.+aR.y*9.));objectNormal=rot*objectNormal;`).replace('#include <begin_vertex>',`vec3 transformed=rot*(position-aC)+aC+vel*tt-vec3(0.,4.9*tt*tt,0.);transformed.y=max(transformed.y,uFloor);transformed.xz+=vel.xz*(1.-exp(-3.*max(0.,uT-land)))*.12;`)};m.customProgramCacheKey=()=>'shard'+kind;
 const o=new THREE.Mesh(SHARD[kind],m);o.position.set(x,y,z);o.rotation.y=ry;o.scale.set(size[0],1,1);o.frustumCulled=false;o.castShadow=!glass;scene.add(o);live.push({o,t,m});if(live.length>14){const d=live.shift();scene.remove(d.o);d.m.dispose()}}
export function tickShards(scene,dt){for(let i=live.length-1;i>=0;i--){const l=live[i];l.t.value+=dt;if(l.t.value>25){scene.remove(l.o);l.m.dispose();live.splice(i,1)}}}
/* ---- boids: separation, alignment, cohesion, and fear of loud noises ---- */
export function makeFlock(scene,N=matchMedia('(pointer:coarse)').matches?45:110){
 const g=new THREE.BufferGeometry(),tri=[[.22,0,0,-.16,0,-.05,-.16,0,.05],[.06,0,-.03,-.1,0,-.03,-.08,.0,-.42],[.06,0,.03,-.08,0,.42,-.1,0,.03],[-.14,0,0,-.28,0,-.07,-.28,0,.07]].flat();g.setAttribute('position',new THREE.Float32BufferAttribute(tri,3));g.computeVertexNormals();
 const time={value:0},m=new THREE.MeshStandardMaterial({color:'#2b2f36',side:THREE.DoubleSide,roughness:.8});m.onBeforeCompile=s=>{s.uniforms.uT=time;s.vertexShader='uniform float uT;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ntransformed.y+=abs(position.z)*sin(uT*14.+float(gl_InstanceID)*1.9)*.75;')};
 const im=new THREE.InstancedMesh(g,m,N);im.frustumCulled=false;scene.add(im);const p=new Float32Array(N*3),v=new Float32Array(N*3);let set=false,fear=0;const X=new THREE.Vector3(1,0,0),d=new THREE.Vector3();
 return{mesh:im,scare(){fear=3},update(dt,P,t){time.value=t;if(!im.visible)return;const cx=P.x+Math.cos(t*.05)*45,cz=P.z+Math.sin(t*.065)*45,cy=24+Math.sin(t*.11)*9;
  if(!set||Math.hypot(p[0]-cx,p[2]-cz)>320){set=true;for(let i=0;i<N;i++){p[i*3]=cx+R()*24-12;p[i*3+1]=cy+R()*8;p[i*3+2]=cz+R()*24-12;v[i*3]=6;v[i*3+2]=R()*4-2;v[i*3+1]=0}}
  fear=Math.max(0,fear-dt);for(let i=0;i<N;i++){const a=i*3;let sx=0,sy=0,sz=0,ax=0,ay=0,az=0,mx=0,my=0,mz=0,n=0;
   for(let j=0;j<N;j++){if(i===j)continue;const b=j*3,dx=p[b]-p[a],dy=p[b+1]-p[a+1],dz=p[b+2]-p[a+2],q=dx*dx+dy*dy+dz*dz;if(q>49)continue;n++;ax+=v[b];ay+=v[b+1];az+=v[b+2];mx+=dx;my+=dy;mz+=dz;if(q<2.6){const w=1/(q+.1);sx-=dx*w;sy-=dy*w;sz-=dz*w}}
   let fx=(cx-p[a])*.06,fy=(cy-p[a+1])*.16,fz=(cz-p[a+2])*.06;if(n){fx+=sx*3+(ax/n-v[a])*1.1+mx/n*.55;fy+=sy*3+(ay/n-v[a+1])*1.1+my/n*.55;fz+=sz*3+(az/n-v[a+2])*1.1+mz/n*.55}
   if(fear>0){const dx=p[a]-P.x,dz=p[a+2]-P.z,q=Math.hypot(dx,dz)+1;fx+=dx/q*26;fz+=dz/q*26;fy+=14}
   v[a]+=fx*dt;v[a+1]+=fy*dt;v[a+2]+=fz*dt;const sp=Math.hypot(v[a],v[a+1],v[a+2])||1,w=Math.min(fear>0?17:10,Math.max(5.5,sp))/sp;v[a]*=w;v[a+1]*=w;v[a+2]*=w;p[a]+=v[a]*dt;p[a+1]=Math.max(9,p[a+1]+v[a+1]*dt);p[a+2]+=v[a+2]*dt;
   d.set(v[a],v[a+1],v[a+2]).normalize();im.setMatrixAt(i,M.compose(V.set(p[a],p[a+1],p[a+2]),Q.setFromUnitVectors(X,d),S.setScalar(1.25)))}im.instanceMatrix.needsUpdate=true}}}
