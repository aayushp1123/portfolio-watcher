// Dirt bikes and the open buggy: how you sit on them, how they lean and lift, and the rideout that rolls down Broad.
import * as THREE from 'three';
import {frame,bend,reach,grip,aimBone} from './body.js';
const V=()=>new THREE.Vector3(),UP=new THREE.Vector3(0,1,0),R=Math.random,cl=(v,a,b)=>Math.max(a,Math.min(b,v));
/* seat, grips and pegs in each machine's own space (x forward, y up, z right) */
const FIT={mx:{seat:[-.30,1.04,0],hands:[.262,1.185,.36],feet:[-.15,.43,.20],lean:-.10},buggy:{seat:[.10,.71,-.29],hands:[.585,1.02,.15,-.29],feet:[.78,.50,.11,-.29],lean:-.10}};
export const isRide=k=>k in FIT;
/* two-bone leg: the foot goes to the peg, the knee points forward and out */
function plant(h,s,to,pole){const T=h.bone(s+'_Thigh'),C=h.bone(s+'_Calf'),F=h.bone(s+'_Foot');if(!T||!C||!F)return;h.root.updateMatrixWorld(true);const a0=T.getWorldPosition(V()),k0=C.getWorldPosition(V()),f0=F.getWorldPosition(V()),a=a0.distanceTo(k0),b=k0.distanceTo(f0),d=V().subVectors(to,a0),L=Math.min(d.length(),(a+b)*.995),n=d.normalize(),p=pole.clone().addScaledVector(n,-pole.dot(n)).normalize(),x=(a*a-b*b+L*L)/(2*L),y=Math.sqrt(Math.max(0,a*a-x*x)),kn=a0.clone().addScaledVector(n,x).addScaledVector(p,y);
 aimBone(h,s+'_Thigh',s+'_Calf',V().subVectors(kn,a0));aimBone(h,s+'_Calf',s+'_Foot',V().addScaledVector(n,L).add(a0).sub(C.getWorldPosition(V())))}
/* call from the figure's pose step: g is the machine's group, already placed for this frame */
export function ridePose(h,g,{down=0,up=0}={}){const f=FIT[g.userData.kind];if(!f)return;g.updateMatrixWorld(true);const W=(x,y,z)=>g.localToWorld(V().set(x,y,z)),bike=g.userData.kind==='mx';h.ride=true;h.lift.position.y=0;h.root.rotation.order='YZX';h.root.rotation.set(g.rotation.x,g.rotation.y,g.rotation.z);h.root.updateMatrixWorld(true);
 const lat=V().set(0,0,1).applyQuaternion(g.getWorldQuaternion(new THREE.Quaternion())),seat=W(f.seat[0]-up*.10,f.seat[1]+up*.14,f.seat[2]),p=h.bone('Pelvis').getWorldPosition(V());h.root.position.add(seat).sub(p);h.root.updateMatrixWorld(true);
 /* a still animation leaves last frame's bend in place: put the back straight before bending it again */
 const back=['Spine','Spine1','Head'].map(n=>h.bone(n)).filter(Boolean),mem=h.back||=new Map();for(const b of back){const m=mem.get(b);if(m&&m.post.angleTo(b.quaternion)<1e-4)b.quaternion.copy(m.pre);mem.set(b,{pre:b.quaternion.clone(),post:m?.post||new THREE.Quaternion(9,0,0,0)})}h.root.updateMatrixWorld(true);
 bend(h,'Spine',lat,-f.lean*.55-up*.18);bend(h,'Spine1',lat,-f.lean*.45);bend(h,'Head',lat,f.lean*.8);for(const b of back)mem.get(b).post=b.quaternion.clone();h.root.updateMatrixWorld(true);
 const z0=f.hands[3]||0;for(const[s,m]of[['R',1],['L',-1]]){const pole=V().set(0,-.35,0).addScaledVector(lat,m*(bike?.9:.4));reach(h,s,W(f.hands[0],f.hands[1],z0+m*f.hands[2]),1,pole);grip(h,s,1);const fz=f.feet[3]||0,out=V().set(1,.35,m*(bike?.55:.12)).transformDirection(g.matrixWorld);
  if(down&&s==='L')plant(h,s,W(-.02,.10-g.rotation.x*.2,-.40),out);else plant(h,s,W(f.feet[0],f.feet[1],fz+m*f.feet[2]),out)}}
/* lean into turns, lift the front wheel about the rear axle */
export function rideStep(c,dt,{steer=0,lift=0}={}){const mx=c.kind==='mx',v=Math.abs(c.v);c.lean=(c.lean||0)+((mx?cl(steer*v*.055,-.62,.62):cl(steer*v*.006,-.07,.07))-(c.lean||0))*Math.min(1,dt*6);if(!mx)return;
 const want=lift&&v>3?.62+Math.sin(performance.now()/420+(c.id||0))*.07:0;c.wv=(c.wv||0)+((want-(c.whl||0))*(want?16:26)-(c.wv||0)*7)*dt;c.whl=Math.max(0,(c.whl||0)+c.wv*dt);if(c.whl===0&&c.wv<0)c.wv=0}
export function rideTilt(c){const g=c.g,w=c.whl||0,stand=c.kind==='mx'&&!c.rider&&!c.mine;g.rotation.x=stand?-.17:(c.lean||0);if(w){g.rotation.z+=w;const b=-.70*(1-Math.cos(w)),y=.70*Math.sin(w);g.position.x+=Math.cos(c.a)*b;g.position.z+=Math.sin(c.a)*b;g.position.y+=y}}
/* the rideout: a loose pack that keeps pace with you along a street, some of them on the back wheel */
const COL=['#1f4fbf','#e8e6df','#c7331f','#e2b21c','#1c7a43','#17181b','#e06a1c','#2a63c9'];
export function makeRideout({special,makeHuman,person,animate,release,drop,scene,P,route,traffic,height,sound}){
 let pack=null,path=null,cum=null;const at=s=>{let i=1;while(i<cum.length-1&&cum[i]<s)i++;const a=path[i-1],b=path[i],L=cum[i]-cum[i-1]||1,t=cl((s-cum[i-1])/L,0,1);return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,Math.atan2(b[1]-a[1],b[0]-a[0])]};
 const project=()=>{let best=[1e9,0];for(let i=1;i<path.length;i++){const a=path[i-1],b=path[i],dx=b[0]-a[0],dz=b[1]-a[1],L=dx*dx+dz*dz||1,t=cl(((P.x-a[0])*dx+(P.z-a[1])*dz)/L,0,1),d=Math.hypot(P.x-a[0]-dx*t,P.z-a[1]-dz*t);if(d<best[0])best=[d,cum[i-1]+Math.sqrt(L)*t]}return best[1]};
 return{get on(){return!!pack},get pack(){return pack},
  start(x,z,tx,tz,n=8){this.stop();path=route(x,z,tx,tz).filter((p,i,l)=>!i||Math.hypot(p[0]-l[i-1][0],p[1]-l[i-1][1])>2);if(path.length<2)return;cum=[0];for(let i=1;i<path.length;i++)cum.push(cum[i-1]+Math.hypot(path[i][0]-path[i-1][0],path[i][1]-path[i-1][1]));pack=[];
   for(let i=0;i<n;i++){const s=6+(i*3.1)%19,o=[-3.4,2.6,-1.2,4.2,.6,-4.4,3.4,-2.4][i%8],p=at(s),c=special(p[0]-Math.sin(p[2])*o,p[1]+Math.cos(p[2])*o,p[2],'mx',COL[i%COL.length]);c.id=900+i;c.kind='mx';const who=['ynb','ync','ynd'][i%3],h=makeHuman({name:person(who)?who:undefined,fit:['night','smoke','gold','royal','green'][i%5],keep:!!person(who)});scene.add(h.root);c.rider=h;h.pose=q=>ridePose(q,c.g,{down:c.v<.6,up:c.whl>.2?.6:0});c.pack={s,o,off:s-8+R()*6,w:R()*9};pack.push(c)}},
  stop(all=true){if(!pack)return;for(const c of pack){if(c.rider){c.rider.ride=false;c.rider.root.rotation.set(0,0,0);release(c.rider);c.rider=null}if(all)drop(c)}pack=null},
  /* returns the machine if a rider was pulled off it */
  take(c){if(!pack||!pack.includes(c))return null;pack.splice(pack.indexOf(c),1);const h=c.rider;c.rider=null;c.pack=null;c.whl=0;if(h){h.ride=false;h.pose=null;h.root.rotation.set(0,h.root.rotation.y,0)}return h},
  frame(dt){if(!pack)return;const riding=P.car?.kind==='mx',me=riding?project():0;for(const c of pack){const q=c.pack;q.w-=dt;if(q.w<-(2.5+q.o%1))q.w=3+R()*8;const goal=riding?me+q.off+6:q.s,want=riding&&P.speed>2?cl(P.speed+(goal-q.s)*.7,0,24):riding?cl((goal-q.s)*.6,0,6):0;c.v+=cl(want-c.v,-12*dt,7*dt);q.s=Math.min(q.s+c.v*dt,cum[cum.length-1]);const p=at(q.s),sw=q.o+Math.sin(q.s*.05+c.id)*.9,x=p[0]-Math.sin(p[2])*sw,z=p[1]+Math.cos(p[2])*sw;
    const da=Math.atan2(Math.sin(p[2]-c.a),Math.cos(p[2]-c.a)),t=Math.min(1,dt*4);c.a+=da*t;c.x+=(x-c.x)*Math.min(1,dt*5);c.z+=(z-c.z)*Math.min(1,dt*5);if(Math.hypot(P.x-c.x,P.z-c.z)<1.5&&!riding)c.v=0;rideStep(c,dt,{steer:cl(da*3+Math.cos(q.s*.05+c.id)*.12,-1,1),lift:q.w<0&&c.v>5});c.spin=c.v*dt/.34;const u=c.g.userData.vstate;u.on=1;u.steer=0}
  },
  draw(dt,sync){if(!pack)return;for(const c of pack){sync(c);c.spin=0;if(c.rider){const near=Math.hypot(c.x-P.x,c.z-P.z)<90;c.rider.root.visible=near;if(near){c.rider.root.position.set(c.x,0,c.z);animate(c.rider,dt,'sit')}}}}}}
