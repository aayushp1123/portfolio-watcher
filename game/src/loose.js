// Things on the street that can be bumped, kicked, shot or driven through. They stand still in one draw until touched, then become real tumbling bodies.
import * as THREE from 'three';
import * as C from 'cannon-es';
import {KIT,model} from './kit.js';
import {sound} from './sfx.js';
const R=Math.random,ZERO=new THREE.Matrix4().makeScale(0,0,0),M4=new THREE.Matrix4(),Q4=new THREE.Quaternion(),UP=new THREE.Vector3(0,1,0),ONE=new THREE.Vector3();
/* half sizes, weight in kg, what it sounds like, and how fast a car must go to tear it loose */
export const SPEC={b_cone:[.18,.35,.18,3,'soft'],b_barrel:[.29,.5,.29,12,'soft'],b_saw:[.9,.55,.3,14,'wood'],b_can:[.27,.36,.27,11,'tin'],b_lid:[.28,.05,.28,2,'tin'],b_chair:[.21,.45,.24,5,'tin'],b_news:[.24,.58,.21,32,'tin',4],b_crate:[.25,.15,.2,6,'wood'],b_sign:[.3,.48,.2,8,'wood'],b_bumper:[.11,.1,.86,6,'soft'],b_hubcap:[.19,.03,.19,1.5,'tin'],b_mirror:[.06,.07,.11,1,'soft'],l_bag:[.24,.2,.24,4,'bag'],l_box:[.4,.14,.32,1.5,'soft'],
 hydrant:[.18,.36,.18,90,'tin',6],mailbox:[.27,.62,.27,80,'tin',5],streetbin:[.3,.5,.3,45,'tin',4],signpost:[.05,1.5,.05,16,'tin',5],namepost:[.05,1.75,.05,20,'tin',5],bench2:[.8,.42,.3,60,'wood',5],bollard:[.09,.5,.09,70,'tin',8],bikerack:[.4,.4,.05,30,'tin',5],planter2:[.5,.4,.5,120,'stone',5]};
let world,scene,wallHit,ground=()=>0,player,rider,parts;const bodies=[],mats={};
export function initLoose(x){scene=x.scene;wallHit=x.wallHit;ground=x.ground;parts=x.parts;world=new C.World({gravity:new C.Vec3(0,-9.82,0),allowSleep:true});world.broadphase=new C.SAPBroadphase(world);world.solver.iterations=6;world.defaultContactMaterial.friction=.45;world.defaultContactMaterial.restitution=.22;
 const g=new C.Body({mass:0,shape:new C.Plane()});g.quaternion.setFromEuler(-Math.PI/2,0,0);g.position.y=.055;world.addBody(g);
 player=new C.Body({mass:0,type:C.Body.KINEMATIC,shape:new C.Cylinder(.3,.3,1.7,8)});world.addBody(player);rider=new C.Body({mass:0,type:C.Body.KINEMATIC,shape:new C.Box(new C.Vec3(2.35,.6,.92))});rider.position.y=-50;world.addBody(rider)}
/* set out a batch of one kind: list of [x,y,z,turn,scale] */
export function stand(ch,g,k,list,tint){const ims=KIT[k].parts.map(([geo,m])=>{const im=new THREE.InstancedMesh(geo,m,list.length);list.forEach(([x,y,z,r,s=1],i)=>im.setMatrixAt(i,M4.compose(new THREE.Vector3(x,y,z),Q4.setFromAxisAngle(UP,r),ONE.setScalar(s))));im.castShadow=im.receiveShadow=true;im.computeBoundingSphere();g.add(im);return im});
 const S=SPEC[k];list.forEach(([x,y,z,r,s=1],i)=>{let p=ch.posts.find(p=>!p.k&&p[0]===x&&p[1]===z);if(!p)ch.posts.push(p=[x,z,Math.max(.07,Math.min(S[0],S[2]))*s]);Object.assign(p,{k,i,ims,y,ry:r,s})});return ims}
function noise(kind,v){if(v<1.2)return;const a=Math.min(1,v/9);if(kind==='tin')sound.tin?.(a);else if(kind==='wood')sound.knockOver?.(a);else if(kind==='stone')sound.stone();else sound.thud(a*.45)}
export function toss(k,x,y,z,ry,vel,spin=1,s=1){const S=SPEC[k];if(!S)return null;const b=new C.Body({mass:S[3],position:new C.Vec3(x,y+S[1]*s,z),linearDamping:.12,angularDamping:.28,allowSleep:true,sleepSpeedLimit:.25,sleepTimeLimit:.6});
 if(k==='b_hubcap'||k==='b_can'||k==='b_barrel'||k==='b_lid')b.addShape(new C.Cylinder(S[0]*s,S[0]*s,S[1]*2*s,12));else if(k==='l_bag')b.addShape(new C.Sphere(S[1]*s*1.15));else b.addShape(new C.Box(new C.Vec3(S[0]*s,S[1]*s,S[2]*s)));
 b.quaternion.setFromAxisAngle(new C.Vec3(0,1,0),ry);b.velocity.set(vel[0],vel[1],vel[2]);b.angularVelocity.set((R()-.5)*3*spin+vel[2]*.9*spin,(R()-.5)*4*spin,(R()-.5)*3*spin-vel[0]*.9*spin);world.addBody(b);
 const m=model(k),o=new THREE.Group();m.position.y=-S[1]*s;m.scale.setScalar(s);o.add(m);scene.add(o);const it={b,o,k,s,t:0,hit:0};b.addEventListener('collide',e=>{const v=Math.abs(e.contact.getImpactVelocityAlongNormal());if(v>1.2&&it.t-it.hit>.16){it.hit=it.t;noise(S[4],v)}});bodies.push(it);if(bodies.length>70)drop(0);return it}
function drop(i){const it=bodies.splice(i,1)[0];world.removeBody(it.b);scene.remove(it.o)}
/* a standing thing comes loose */
export function knock(ch,p,vel){const S=SPEC[p.k];if(p.gone)return;p.gone=true;for(const im of p.ims){im.setMatrixAt(p.i,ZERO);im.instanceMatrix.needsUpdate=true}for(const o of p.tags||[])o.visible=false;const j=ch.posts.indexOf(p);if(j>=0)ch.posts.splice(j,1);noise(S[4],Math.hypot(...vel)+2);
 const it=toss(p.k,p[0],p.y||0,p[1],p.ry,vel,p.k==='signpost'||p.k==='namepost'?.35:1,p.s);if(it&&p.tags)for(const o of p.tags){const q=o.clone();q.visible=true;const L=new THREE.Matrix4().compose(new THREE.Vector3(p[0],(p.y||0)+S[1],p[1]),new THREE.Quaternion().setFromAxisAngle(UP,p.ry),new THREE.Vector3(1,1,1)).invert();q.updateMatrix();q.applyMatrix4(L);it.o.add(q)}
 if(p.k==='b_can'){toss('b_lid',p[0],.75,p[1],0,[vel[0]*.8+R()-.5,vel[1]+2,vel[2]*.8+R()-.5]);toss('l_bag',p[0],.5,p[1],0,[vel[0]*.6,1.4,vel[2]*.6],1,.7)}if(p.k==='hydrant')jets.push([p[0],p[1],14]);if(p.k==='b_crate')parts.burst('dust',p[0],.3,p[1],10,[0,.3,0],1.5);return it}
const jets=[];
const near=(chunks,x,z,r,f)=>{for(const c of chunks.values()){if(Math.abs((c.x+.5)*100-x)>62+r||Math.abs((c.z+.5)*100-z)>62+r)continue;for(let i=c.posts.length-1;i>=0;i--){const p=c.posts[i];if(p.k&&Math.abs(p[0]-x)<r&&Math.abs(p[1]-z)<r&&f(p,c)===true)return true}}return false};
/* feet and hands: light things move when walked into, heavy ones only take a shove */
export function walkInto(chunks,P){let trip=0;near(chunks,P.x,P.z,1.2,(p,c)=>{const S=SPEC[p.k],d=Math.hypot(p[0]-P.x,p[1]-P.z);if(d<p[2]+.40&&P.speed>.8&&S[3]<16){const v=P.speed*.75,a=Math.atan2(p[1]-P.z,p[0]-P.x);knock(c,p,[Math.cos(a)*v,.5+v*.12,Math.sin(a)*v]);if(P.speed>6&&S[3]>2.5)trip=1}else if(d<p[2]+.36&&P.speed>6.6&&S[3]>=16)trip=2});return trip}
/* returns how much speed the car keeps and whether it was a real crash */
export function driveInto(chunks,c){const u=Math.cos(c.a),v=Math.sin(c.a),sp=Math.abs(c.v);let keep=1,hard=0;near(chunks,c.x,c.z,c.half+1.4,(p,ch)=>{const dx=p[0]-c.x,dz=p[1]-c.z,f=dx*u+dz*v,s=-dx*v+dz*u,S=SPEC[p.k];if(Math.abs(f)<c.half+p[2]+.18&&Math.abs(s)<c.wide+p[2]+.08&&(S[3]<16?sp>1:sp>(S[5]||4))){const t=Math.sign(c.v),k=.7+R()*.5;knock(ch,p,[(u*t*k-v*s*.35)*sp,1.2+sp*.16,(v*t*k+u*s*.35)*sp]);keep*=1-Math.min(.3,S[3]/320);if(S[3]>14)hard=Math.max(hard,sp*S[3]/90)}});return{keep,hard}}
export function shootAt(chunks,x,y,z,a){for(const it of bodies){const q=it.b.position;if(Math.hypot(q.x-x,q.y-y,q.z-z)<.45){it.b.wakeUp();it.b.applyImpulse(new C.Vec3(Math.cos(a)*9,3,Math.sin(a)*9),new C.Vec3(0,.12,0));return true}}
 return near(chunks,x,z,1,(p,c)=>{const S=SPEC[p.k];if(y<S[1]*2&&Math.hypot(p[0]-x,p[1]-z)<p[2]+.12){if(S[3]<33)knock(c,p,[Math.cos(a)*3,1.6,Math.sin(a)*3]);else{noise(S[4],6);if(p.k==='hydrant')knock(c,p,[Math.cos(a)*2,3,Math.sin(a)*2])}return true}})}
export function tickLoose(dt,P,o={x:0,z:0}){if(!bodies.length&&!jets.length)return;const c=P.car,y=ground(P);player.position.set(P.x,c?-60:y+.85+(P.y||0),P.z);if(!c)player.velocity.set(Math.cos(P.a)*P.speed,0,Math.sin(P.a)*P.speed);else player.velocity.setZero();
 if(c){rider.position.set(c.x,.72,c.z);rider.quaternion.setFromAxisAngle(new C.Vec3(0,1,0),-c.a);rider.velocity.set(Math.cos(c.a)*c.v,0,Math.sin(c.a)*c.v)}else{rider.position.y=-50;rider.velocity.setZero()}
 for(const it of bodies)if(it.b.sleepState===2&&Math.hypot(it.b.position.x-P.x,it.b.position.z-P.z)<(c?4.5:1))it.b.wakeUp();world.step(1/60,dt,3);
 for(let i=bodies.length-1;i>=0;i--){const it=bodies[i],q=it.b;it.t+=dt;if(Math.hypot(q.position.x-P.x,q.position.z-P.z)>120||q.position.y<-8){drop(i);continue}if(q.sleepState!==2){o.x=q.position.x;o.z=q.position.z;o.up=null;if(q.velocity.lengthSquared()>.05&&wallHit(o,.2)){const nx=o.x-q.position.x,nz=o.z-q.position.z,l=Math.hypot(nx,nz)||1,vn=(q.velocity.x*nx+q.velocity.z*nz)/l;q.position.x=o.x;q.position.z=o.z;if(vn<0){q.velocity.x-=nx/l*vn*1.35;q.velocity.z-=nz/l*vn*1.35;noise(SPEC[it.k][4],-vn)}}}
  it.o.position.copy(q.position);it.o.quaternion.copy(q.quaternion)}
 for(let i=jets.length-1;i>=0;i--){const j=jets[i];j[2]-=dt;parts.burst('water',j[0],.35,j[1],5,[(R()-.5)*.12,1,(R()-.5)*.12],9);if(j[2]<0)jets.splice(i,1)}}
export const looseCount=()=>bodies.length;
