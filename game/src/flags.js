// Waving real-world flags: one instanced mesh, one atlas (m/flags.png), wave done in the vertex shader.
import * as THREE from 'three';
export const FLAG={us:0,PHL:1,PA:2,it:3,ie:4,pl:5,pr:6,fr:7,de:8,gb:9,gr:10,ua:11,cn:12,vn:13,jm:14,ng:15,in:16,kr:17,mx:18,br:19,il:20,se:21,jp:22,ca:23,cu:24,do:25,ht:26,lr:27,ph:28,za:29,es:30,pt:31};
const H=.66,AMP=.12; // cloth height and largest wave offset, as fractions of the width
let geo,tex;
function atlas(){
 if(!tex){tex=new THREE.TextureLoader().load(new URL('./m/flags.png',import.meta.url).href);tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8}
 return tex}
function cloth(){ // unit width, top-left corner at the origin, hanging down and flying to +x
 if(!geo){geo=new THREE.PlaneGeometry(1,H,16,8);geo.translate(.5,-H/2,0)}
 return geo}
const VERT=`attribute float aCell;
uniform float uTime;
varying vec2 vFlagUv;
varying vec2 vFlagCell;
// returns offset z and its slopes along x and y
vec3 flagWave(vec2 p,float ph){
 float a=8.*p.x+1.6*p.y-uTime*5.6+ph,b=13.*p.x-3.*p.y-uTime*8.3+ph*1.7;
 float g=p.x*(1.25-.25*p.x),dg=1.25-.5*p.x; // still at the hoist, widest at the fly
 float w=.075*sin(a)+.035*sin(b);
 return vec3(g*w,dg*w+g*(.600*cos(a)+.455*cos(b)),g*(.120*cos(a)-.105*cos(b)));
}
void main() {`;
const NORM=`
 float flagPh=dot(instanceMatrix[3].xyz,vec3(1.31,.73,1.97));
 vec3 flagW=flagWave(position.xy,flagPh);
 float flagSag=.05+.02*sin(uTime*1.3+flagPh); // droop, y falls by sag*x*x
 vec3 objectNormal=normalize(vec3(-flagW.y-flagW.z*2.*flagSag*position.x,-flagW.z,1.));`;
const POS=`
 vec3 transformed=vec3(position.x*(1.-.09*position.x),position.y-flagSag*position.x*position.x,flagW.x);`;
const MAP=`
 { // clamp to the cell by half a texel of the mip in use, so neighbours never bleed in
  vec2 cells=vec2(8.,4.),dx=dFdx(vFlagUv)/cells,dy=dFdy(vFlagUv)/cells;
  vec2 inset=min(max(.5/vec2(256.,192.),.5*max(abs(dx),abs(dy))*cells),vec2(.5));
  diffuseColor*=textureGrad(map,(vFlagCell+clamp(vFlagUv,inset,1.-inset))/cells,dx,dy);
 }`;
// sunlight on the far side of the cloth glows through, tinted by the dye
const THROUGH=`#include <lights_fragment_end>
 #if NUM_DIR_LIGHTS > 0
 {
  float back=max(-dot(normal,directionalLights[0].direction),0.);
  #if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
   DirectionalLightShadow fs=directionalLightShadows[0];
   if(receiveShadow&&back>0.)back*=getShadow(directionalShadowMap[0],fs.shadowMapSize,fs.shadowBias,fs.shadowRadius,vDirectionalShadowCoord[0]);
  #endif
  reflectedLight.directDiffuse+=directionalLights[0].color*back*.45*BRDF_Lambert(material.diffuseColor);
 }
 #endif`;
/** list: [x,y,z,ry,code,width]; uTime: shared {value:seconds} */
export function flagMesh(list,uTime){
 const g=new THREE.BufferGeometry(),src=cloth(),n=list.length,cell=new Float32Array(n);
 g.index=src.index;for(const k in src.attributes)g.setAttribute(k,src.attributes[k]);
 const mat=new THREE.MeshStandardMaterial({map:atlas(),roughness:.85,metalness:0,side:THREE.DoubleSide});
 mat.onBeforeCompile=s=>{s.uniforms.uTime=uTime;
  s.vertexShader=s.vertexShader.replace('void main() {',VERT)
   .replace('#include <uv_vertex>','#include <uv_vertex>\n vFlagUv=uv;vFlagCell=vec2(mod(aCell+.5,8.)-.5,3.-floor((aCell+.5)/8.));')
   .replace('#include <beginnormal_vertex>',NORM).replace('#include <begin_vertex>',POS);
  s.fragmentShader=s.fragmentShader.replace('void main() {','varying vec2 vFlagUv;\nvarying vec2 vFlagCell;\nvoid main() {')
   .replace('#include <map_fragment>',MAP).replace('#include <lights_fragment_end>',THROUGH)};
 mat.customProgramCacheKey=()=>'flags-1';
 const m=new THREE.InstancedMesh(g,mat,n),o=new THREE.Object3D(),box=new THREE.Box3(),c=new THREE.Vector3();
 let widest=0;
 list.forEach(([x,y,z,ry,code,w],i)=>{
  if(!(code in FLAG))console.warn('flags.js: no flag for',code);
  o.position.set(x,y,z);o.rotation.y=ry;o.scale.setScalar(w);o.updateMatrix();m.setMatrixAt(i,o.matrix);cell[i]=FLAG[code]??0;
  box.expandByPoint(c.set(x,y,z));widest=Math.max(widest,w)});
 g.setAttribute('aCell',new THREE.InstancedBufferAttribute(cell,1));
 // furthest any cloth point gets from its origin: fly end, full drop plus droop, full wave
 const reach=widest*Math.hypot(1,H+.07,AMP);
 m.boundingSphere=new THREE.Sphere();if(n){box.getBoundingSphere(m.boundingSphere);m.boundingSphere.radius+=reach}
 g.boundingSphere=new THREE.Sphere(new THREE.Vector3(.5,-H/2-.035,0),Math.hypot(.5,H/2+.035,AMP));
 m.receiveShadow=true;return m}
