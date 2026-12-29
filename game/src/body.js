// Poses worked out on top of the recorded movements: reaching for a real point, bending, pointing, holding a phone up.
import * as THREE from 'three';
const V=()=>new THREE.Vector3(),pq=new THREE.Quaternion(),wq=new THREE.Quaternion(),rq=new THREE.Quaternion(),lq=new THREE.Quaternion(),A=V(),B=V(),C=V(),D=V(),E=V(),UP=new THREE.Vector3(0,1,0);
export const frame=h=>{const a=-h.root.rotation.y;return{f:new THREE.Vector3(Math.cos(a),0,Math.sin(a)),r:new THREE.Vector3(-Math.sin(a),0,Math.cos(a))}}; // forward and right in the world
/* turn a bone about a world axis */
export function bend(h,name,axis,ang){const b=h.bone(name);if(!b)return;b.parent.getWorldQuaternion(pq);rq.setFromAxisAngle(axis,ang);b.quaternion.premultiply(lq.copy(pq).invert().multiply(rq).multiply(pq));b.updateWorldMatrix(false,true)}
/* point a bone's child along a world direction */
export function aimBone(h,name,child,dir,w=1){const b=h.bone(name),c=h.bone(child);if(!b||!c||w<=0)return;b.getWorldPosition(A);c.getWorldPosition(B).sub(A).normalize();rq.setFromUnitVectors(B,D.copy(dir).normalize());b.getWorldQuaternion(wq).premultiply(rq);b.parent.getWorldQuaternion(pq);b.quaternion.slerp(lq.copy(pq).invert().multiply(wq),w);b.updateWorldMatrix(false,true)}
/* two-bone reach: the hand goes to the point, the elbow stays down and out */
export function reach(h,side,to,w=1,pole=null){const S=h.bone(side+'_UpperArm'),F=h.bone(side+'_Forearm'),H=h.bone(side+'_Hand');if(!S||!F||!H||w<=0)return 9;h.root.updateMatrixWorld(true);const s=S.getWorldPosition(V()),e=F.getWorldPosition(V()),k=H.getWorldPosition(V()),a=s.distanceTo(e),b=e.distanceTo(k),d=V().subVectors(to,s),L=Math.min(d.length(),(a+b)*.995),n=d.clone().normalize();
 const{r}=frame(h),p=pole||V().set(0,-1,0).addScaledVector(r,side==='R'?.35:-.35);p.addScaledVector(n,-p.dot(n)).normalize();const x=(a*a-b*b+L*L)/(2*L),y=Math.sqrt(Math.max(0,a*a-x*x)),el=s.clone().addScaledVector(n,x).addScaledVector(p,y);
 aimBone(h,side+'_UpperArm',side+'_Forearm',V().subVectors(el,s),w);aimBone(h,side+'_Forearm',side+'_Hand',V().addScaledVector(n,L).add(s).sub(F.getWorldPosition(V())),w);return H.getWorldPosition(V()).distanceTo(to)}
/* roll the hand about its own forearm: a knob being turned */
export function twist(h,side,ang){const F=h.bone(side+'_Forearm').getWorldPosition(V()),H=h.bone(side+'_Hand').getWorldPosition(V());bend(h,side+'_Hand',H.sub(F).normalize(),ang)}
/* folded over at the waist, knees soft, arms hanging, head down */
export function fold(h,k,sway=0){h.root.updateMatrixWorld(true);const{f,r}=frame(h),lat=V().crossVectors(UP,f).normalize();
 for(const s of['L','R']){bend(h,s+'_Thigh',lat,-.40*k);bend(h,s+'_Calf',lat,.78*k);bend(h,s+'_Foot',lat,-.38*k)}
 for(const[n,a]of[['Spine',.72],['Spine1',.66],['Spine2',.50],['Neck',.28],['Head',.34]])bend(h,n,lat,a*k);bend(h,'Spine',f,sway*.10);
 for(const s of['L','R']){const d=V().set(0,-1,0).addScaledVector(f,.10+sway*.06).addScaledVector(r,s==='R'?.06:-.06);aimBone(h,s+'_UpperArm',s+'_Forearm',d,k);aimBone(h,s+'_Forearm',s+'_Hand',d.addScaledVector(f,.10),k)}}
export function pointAt(h,yaw,up=.05,w=1){const d=V().set(Math.cos(yaw),up,Math.sin(yaw));aimBone(h,'R_UpperArm','R_Forearm',d,w);aimBone(h,'R_Forearm','R_Hand',d,w)}
/* phone held up to film: both hands before the face */
export function film(h,w=1){h.root.updateMatrixWorld(true);const{f,r}=frame(h),e=h.bone('Head').getWorldPosition(V()).addScaledVector(f,.36);e.y+=.03;reach(h,'R',e.clone().addScaledVector(r,.05),w);reach(h,'L',e.addScaledVector(r,-.05),w)}
export function laugh(h,t){const{f}=frame(h),lat=V().crossVectors(UP,f),k=.5+.5*Math.sin(t*.8);bend(h,'Spine1',lat,(.10+.05*Math.sin(t*15))*k);bend(h,'Head',lat,(-.28+.06*Math.sin(t*15))*k)}
export function lookYaw(h,yaw,w=1){const a=-h.root.rotation.y,d=Math.atan2(Math.sin(yaw-a),Math.cos(yaw-a)),k=Math.max(-.9,Math.min(.9,d))*w;bend(h,'Neck',UP,-k*.4);bend(h,'Head',UP,-k*.6)}
/* something in the raised hand: cup or can lifted now and then */
export function sip(h,t,phase){const c=(t*.16+phase)%1,k=c<.18?Math.sin(c/.18*Math.PI):0,{f,r}=frame(h);h.root.updateMatrixWorld(true);const ch=h.bone('Spine2').getWorldPosition(V()).addScaledVector(f,.34).addScaledVector(r,.12);ch.y-=.08;const m=h.bone('Head').getWorldPosition(V()).addScaledVector(f,.16);reach(h,'R',ch.lerp(m,k),.95)}

/* hands that match the words */
export function gesture(h,k,u,t){h.root.updateMatrixWorld(true);const{f,r}=frame(h),w=Math.min(1,Math.sin(Math.min(1,Math.max(0,u))*Math.PI)*2.6);if(w<=.01)return;const ch=h.bone('Spine2').getWorldPosition(V()),hd=h.bone('Head').getWorldPosition(V()),P=(fx,rx,y,b=ch)=>b.clone().addScaledVector(f,fx).addScaledVector(r,rx).add(D2.set(0,y,0)),lat=V().crossVectors(UP,f).normalize(),beat=Math.sin(t*7);
 if(k==='point'){const d=f.clone().multiplyScalar(.75).addScaledVector(r,.65);d.y=.12+beat*.04;aimBone(h,'R_UpperArm','R_Forearm',d,w);aimBone(h,'R_Forearm','R_Hand',d,w);bend(h,'Head',UP,-.35*w)}
 else if(k==='shrug'){reach(h,'R',P(.26,.42,-.02),w);reach(h,'L',P(.26,-.42,-.02),w);bend(h,'Head',f,.16*w)}
 else if(k==='wave'){reach(h,'R',P(.18,.30+beat*.09,.30,hd),w)}
 else if(k==='up'){reach(h,'R',P(.20,.30,.16,hd),w);reach(h,'L',P(.20,-.30,.16,hd),w);bend(h,'Spine1',lat,-.10*w)}
 else if(k==='hands'){reach(h,'R',P(.34,.30,.12+beat*.10),w);reach(h,'L',P(.34,-.30,.12+beat*.10),w);bend(h,'Spine1',lat,.10*w)}
 else if(k==='no')bend(h,'Head',UP,Math.sin(t*9)*.38*w);
 else if(k==='nod')bend(h,'Head',lat,(.12+Math.sin(t*8)*.14)*w);
 else if(k==='chest')reach(h,'R',P(.17,.03,-.02),w);
 else if(k==='beckon'){reach(h,'R',P(.38-.10*beat,.16,.08+.09*beat),w)}
 else if(k==='count'){reach(h,'L',P(.32,-.05,-.04),w);reach(h,'R',P(.33,.05,.02+Math.abs(beat)*.05),w)}
 else if(k==='laugh')laugh(h,t);
 else if(k==='cover'){reach(h,'R',P(.13,.05,-.02,hd),w);bend(h,'Head',lat,.22*w)}
 else{reach(h,'R',P(.34,.22,-.06+beat*.07),w);reach(h,'L',P(.30,-.22,-.10-beat*.05),w*.7)}}
const D2=new THREE.Vector3();
/* fingers close round whatever the hand holds; the first finger rests by the trigger */
const FA=V(),FB=V(),FC=V(),FD=V(),AX=V();
export function grip(h,side,k=1,trigger=false){const H=h.bone(side+'_Hand'),f2=h.bone(side+'_Finger2'),th=h.bone(side+'_Finger0'),f1=h.bone(side+'_Finger1'),f4=h.bone(side+'_Finger4');if(!f2||!f1||!f4)return;H.updateWorldMatrix(true,true);H.getWorldPosition(FA);f2.getWorldPosition(FB).sub(FA).normalize();f1.getWorldPosition(FC);f4.getWorldPosition(FD);FC.sub(FD).normalize();AX.copy(FC).multiplyScalar(side==='R'?1:-1);
 for(const i of[1,2,3,4])for(const[j,a]of[['',.85],['1',1.15],['2',.7]])bend(h,side+'_Finger'+i+j,AX,a*k*(trigger&&i===1?.42:1));if(th){bend(h,side+'_Finger0',AX,.35*k);bend(h,side+'_Finger01',AX,.45*k)}}
/* losing your footing: pitched forward, arms out */
export function stumble(h,u){const{f}=frame(h),lat=V().crossVectors(UP,f).normalize(),w=Math.sin(Math.min(1,u)*Math.PI);bend(h,'Spine',lat,.42*w);bend(h,'Spine1',lat,.22*w);bend(h,'Head',lat,-.35*w);h.root.updateMatrixWorld(true);const{r}=frame(h),c=h.bone('Spine2').getWorldPosition(V());for(const[s,q]of[['R',1],['L',-1]]){const p=c.clone().addScaledVector(f,.42).addScaledVector(r,q*(.42+.1*Math.sin(u*16+q)));p.y+=.02+.12*Math.sin(u*13+q*2);reach(h,s,p,w)}}
/* a sleeper on their back, one arm over the eyes */
export function sleeper(h){h.root.updateMatrixWorld(true);const hd=h.bone('Head').getWorldPosition(V());hd.y+=.13;reach(h,'R',hd,1)}
