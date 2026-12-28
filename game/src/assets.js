// CC0 scans and photos from Poly Haven.
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {loadGLB} from './merge.js';
import {RGBELoader} from 'three/addons/loaders/RGBELoader.js';
export const A={};
export async function loadAssets(){
 const img=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=u});
 const model=async(n,size,axis)=>{const s=(await loadGLB(`m/${n}.glb`)).scene;s.updateMatrixWorld(true);
  const box=new THREE.Box3().setFromObject(s),dim=box.getSize(new THREE.Vector3()),c=box.getCenter(new THREE.Vector3()),k=size/(axis==='y'?dim.y:Math.max(dim.x,dim.z));
  const parts=[];s.traverse(o=>{if(!o.isMesh)return;const g=o.geometry.clone().applyMatrix4(o.matrixWorld);g.translate(-c.x,axis==='c'?-c.y:-box.min.y,-c.z);g.scale(k,k,k);if(o.material.transparent){o.material.transparent=false;o.material.alphaTest=.4}parts.push([g,o.material])});
  return{parts,alongX:dim.x>=dim.z}};
 A.tree=trunk();[A.shrub,A.rat,A.pistol,A.knife]=await Promise.all([model('shrub_02',1.1,'y'),model('street_rat',.42,'x'),model('service_pistol',.22,'c'),model('fish_knife',.3,'c')]);
 A.brick={};for(const n of['brick_wall_10','brown_brick_02','castle_brick_02_white'])A.brick[n]={diff:await img(`m/${n}_diff.jpg`),nor:await img(`m/${n}_nor_gl.jpg`)};
 A.sky=await new RGBELoader().loadAsync('m/sky.hdr');A.sky.mapping=THREE.EquirectangularReflectionMapping}
function trunk(){const l=[new THREE.CylinderGeometry(.11,.19,3.6,7).translate(0,1.8,0)];for(let i=0;i<7;i++){const b=new THREE.CylinderGeometry(.025,.07,2,5).translate(0,1,0);b.rotateZ(.5+i%3*.22);b.rotateY(i*2.4);b.translate(0,2.6+i*.18,0);l.push(b)}
 return{parts:[[mergeGeometries(l),new THREE.MeshStandardMaterial({color:'#4a3a2b',roughness:1})]],alongX:true}}
export function group(m){const g=new THREE.Group();for(const[geo,mat]of m.parts){const o=new THREE.Mesh(geo,mat);o.castShadow=true;g.add(o)}return g}
export function instances(m,list,cast=true){const out=new THREE.Group(),d=new THREE.Object3D();for(const[geo,mat]of m.parts){const im=new THREE.InstancedMesh(geo,mat,list.length);list.forEach(([x,y,z,r,s],i)=>{d.position.set(x,y,z);d.rotation.set(0,r,0);d.scale.setScalar(s);d.updateMatrix();im.setMatrixAt(i,d.matrix)});im.castShadow=cast;im.computeBoundingSphere();out.add(im)}return out}
