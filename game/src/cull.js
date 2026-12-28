// What not to draw: off-screen blocks, blocks hidden behind buildings, and detail too far away to see.
import * as THREE from 'three';
const box=new THREE.BoxGeometry(1,1,1);
export function makeCuller(renderer,camera){
 const gl=renderer.getContext(),group=new THREE.Group(),mat=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false,side:THREE.DoubleSide}),frustum=new THREE.Frustum(),vp=new THREE.Matrix4(),b=new THREE.Box3(),v=new THREE.Vector3(),near=new THREE.Vector3(),items=new Set();let active=null,frame=0;const stats={drawn:0,frustum:0,hidden:0};
 /* an item is a street block (or a quarter of one): it owns a box and is told whether it can be seen */
 function add(min,max){const m=new THREE.Mesh(box,mat);b.min.copy(min);b.max.copy(max);b.getCenter(m.position);b.getSize(m.scale);m.updateMatrixWorld();m.matrixAutoUpdate=false;m.frustumCulled=false;m.layers.set(4);m.renderOrder=-1;const it={m,box:b.clone(),q:gl.createQuery(),wait:false,miss:0,open:true,inView:false,on:true,ask:false};
  m.onBeforeRender=()=>{gl.beginQuery(gl.ANY_SAMPLES_PASSED_CONSERVATIVE,it.q);active=it};m.onAfterRender=()=>{gl.endQuery(gl.ANY_SAMPLES_PASSED_CONSERVATIVE);it.wait=true;active=null};items.add(it);return it}
 function remove(it){if(!it)return;items.delete(it);group.remove(it.m);gl.deleteQuery(it.q)}
 return{add,remove,stats,items,
  update(on){frame++;vp.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);frustum.setFromProjectionMatrix(vp);stats.drawn=stats.frustum=stats.hidden=0;
   for(const it of items){if(it.wait&&gl.getQueryParameter(it.q,gl.QUERY_RESULT_AVAILABLE)){it.wait=false;if(gl.getQueryParameter(it.q,gl.QUERY_RESULT))it.miss=0,it.open=true;else if(++it.miss>2)it.open=false}
    const was=it.inView;it.inView=frustum.intersectsBox(it.box);if(it.inView&&!was){it.open=true;it.miss=0} // coming into view: show first, check after
    b.copy(it.box).clampPoint(camera.position,near);it.close=near.distanceTo(camera.position)<28;if(it.close||!on){it.open=true;it.miss=0}
    it.seen=it.inView&&it.open;if(!it.inView)stats.frustum++;else if(!it.open)stats.hidden++;else stats.drawn++;it.ask=on&&it.on&&it.inView&&!it.close&&!it.wait&&(it.open?(frame+it.m.id)%4===0:true)}},
  /* boxes the graphics card tests against the depth just drawn; answers arrive a frame or two later */
  boxes(){group.clear();let n=0;for(const it of items)if(it.ask){group.add(it.m);n++}return n?group:null}}}
