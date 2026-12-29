// Places with something going on: the Sunday tailgate, campuses between classes, people out in the parks and on the river walk.
import * as THREE from 'three';
import {model,KIT} from './kit.js';
import {pointAt,film,laugh,lookYaw,sip,sleeper} from './body.js';
import {PLACES3,BIGP,marketAt} from './places3d.js';
const R=Math.random,WD=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
export const week={day:0,get name(){return WD[this.day]},next(){this.day=(this.day+1)%7}};
const spots=[],grates=[],sleepers=[];export const vents=grates;let tail,X; // {x,z,r,kind,when}
export const daySpots=(x,z,hour,far=75)=>spots.filter(s=>Math.hypot(s.x-x,s.z-z)<far+s.r&&s.when(hour,week.day));
export const busyHere=(x,z,hour)=>spots.reduce((m,s)=>Math.hypot(s.x-x,s.z-z)<60+s.r&&s.when(hour,week.day)?Math.max(m,s.crowd):m,0);
const always=h=>h>7&&h<23,classes=(h,d)=>d>0&&d<6?h>8&&h<20:h>10&&h<18,game=(h,d)=>d===0&&h>8&&h<20;
export const gameDay=h=>game(h,week.day);
const inst=(n,list,tints)=>{const g=new THREE.Group(),M=new THREE.Matrix4(),Q=new THREE.Quaternion(),U=new THREE.Vector3(0,1,0),c=new THREE.Color();for(const[geo,m]of KIT[n].parts){const im=new THREE.InstancedMesh(geo,m,list.length);list.forEach((l,i)=>{im.setMatrixAt(i,M.compose(new THREE.Vector3(l[0],l[3]||0,l[1]),Q.setFromAxisAngle(U,l[2]),new THREE.Vector3(1,1,1)));if(tints)im.setColorAt(i,c.set(tints[i%tints.length]))});im.castShadow=im.receiveShadow=true;im.computeBoundingSphere();g.add(im)}return g};
/* lots: the parked cars round the stadium; the fullest patch of the lot becomes the party */
export function initScenes(x){X=x;const F=x.foot,lots=x.lots,c=Math.cos(F.ry),s=Math.sin(F.ry),W=(cx,cz,a,b)=>[cx+a*c+b*s,cz-a*s+b*c];let best=null,bn=-1;for(const l of lots){if(Math.hypot(l[0]-F.x,l[1]-F.z)>F.r+72)continue;let n=0;for(const o of lots)if(Math.abs(o[0]-l[0])<34&&Math.abs(o[1]-l[1])<30)n++;if(n>bn){bn=n;best=l}}
 if(best){const[cx,cz]=best;x.clear(cx,cz,40);const L={tent:[],tailtable:[],cooler:[],grill:[],cornhole:[],cars:[]};
  for(let row=-3;row<=3;row++)for(let k=-5;k<=5;k++){const p=W(cx,cz,k*6.2,row*11.2),q=W(cx,cz,k*6.2,row*11.2+4.9);if(x.blocked(...p)||x.blocked(...q))continue;L.cars.push([p[0],p[1],-F.ry+Math.PI/2+(row%2?Math.PI:0)]);const v=(row*7+k*13+200)%6,t=-F.ry*0+F.ry;
    if(k%2===0){L.tent.push([q[0],q[1],t]);const a=W(cx,cz,k*6.2-.6,row*11.2+5.2),b=W(cx,cz,k*6.2+1.1,row*11.2+5.6);L.tailtable.push([a[0],a[1],t]);L.cooler.push([b[0],b[1],t+.3]);spots.push({x:q[0],z:q[1]+.2,r:2.6,kind:'tail',when:game,crowd:42})}
    else if(v<3){const g=W(cx,cz,k*6.2+.4,row*11.2+4.7);L.grill.push([g[0],g[1],t+v]);const b=W(cx,cz,k*6.2-1,row*11.2+5);L.cooler.push([b[0],b[1],t-.4]);spots.push({x:g[0]+.7,z:g[1]+.7,r:1.8,kind:'tail',when:game,crowd:42})}
    else if(v===4){const g=W(cx,cz,k*6.2,row*11.2+5);L.cornhole.push([g[0],g[1],t]);spots.push({x:g[0],z:g[1],r:3,kind:'tail',when:game,crowd:42})}}
  tail={x:cx,z:cz,L,ry:F.ry,g:null,bus:W(cx,cz,-41,0)};x.labels.push(['Sunday Tailgate',cx,cz])}
 const at=(n,dx,dz,r,when,crowd,kind='campus')=>{const p=PLACES3.find(p=>p.n===n);if(!p)return;const c=Math.cos(p.ry),s=Math.sin(p.ry);spots.push({x:p.x+dx*c+dz*s,z:p.z-dx*s+dz*c,r,when,crowd,kind})};
 for(const[n,d]of[['hall_green',8],['hall_brick',8],['hall_orange',17],['hall_mint',13],['hall_gothic',8]]){for(const e of[-14,0,14])at(n,e,d+8+Math.abs(e)*.3,4,classes,34)}for(let i=0;i<6;i++)at('belltower',Math.cos(i*1.05)*13,Math.sin(i*1.05)*13,4,classes,38);
 for(const[a,b]of[[-45,-20],[-30,12],[-48,32],[-26,-34],[-60,4]])at('dilworth',a,-b,4,always,30,'park');for(let i=-2;i<=2;i++)at('harbor',-6,i*21,4,always,30,'park');for(const[a,b]of[[30,-8],[36,10],[14,0],[44,-20]])at('museum',a,b,4,always,26,'park');
 /* counters with their own staff, and the people around them */
 for(const p of PLACES3)if(p.staff){const c=Math.cos(p.ry),s=Math.sin(p.ry),W=(a,b)=>[p.x+a*c+b*s,p.z-a*s+b*c],open=()=>true;for(const[a,b,sells]of p.staff){const q=W(a,b),f=W(a,b+3);spots.push({x:q[0],z:q[1],r:.1,when:open,crowd:30,kind:'vendor',sells,face:Math.atan2(f[1]-q[1],f[0]-q[0])})}for(const[a,b,r]of p.crowd){const q=W(a,b);spots.push({x:q[0],z:q[1],r,when:h=>h>8||h<2,crowd:34,kind:'park'})}}
 /* the market: people working every stall, shoppers in the aisles and at the tables */
 if(BIGP){const m=BIGP.market,open=h=>h>7&&h<20;for(const s of m.stalls){for(const e of[-1,1]){const p=marketAt(s[0]+e*1.15,s[1]+(s[3]%3-1)*1.6),f=marketAt(s[0]+e*4,s[1]);spots.push({x:p[0],z:p[1],r:.1,when:open,crowd:44,kind:'vendor',face:Math.atan2(f[1]-p[1],f[0]-p[0])})}const q=marketAt(s[0]+3.9,s[1]);spots.push({x:q[0],z:q[1],r:.6,when:open,crowd:44,kind:'park'})}
  /* warm grates in the street tunnels and downtown, where people sleep */
  for(const[a,b]of[[10333.5,20330],[10328,20362],[10321.5,20402],[10198,20310],[10191,20350],[10183.5,20395]])grates.push([a,b,-1.40,R()<.6?1:0]);}
 /* walks on campus: lamps with banners in school colours, and the blue-light phones */
 const lamps=[],tint=[],phones=[];for(const[n,d,col]of[['hall_green',8,'#6d1f2b'],['hall_brick',8,'#24407a'],['hall_orange',17,'#e0a42a'],['hall_mint',13,'#2f5fa8'],['hall_gothic',8,'#8e1f33']]){const p=PLACES3.find(p=>p.n===n),c=Math.cos(p.ry),s=Math.sin(p.ry);for(const e of[-24,-12,12,24]){lamps.push([p.x+e*c+(d+5)*s,p.z-e*s+(d+5)*c,p.ry]);tint.push(col)}phones.push([p.x+30*c+(d+4)*s,p.z-30*s+(d+4)*c,p.ry])}
 {const p=PLACES3.find(p=>p.n==='belltower');for(let i=0;i<8;i++){const a=i*Math.PI/4+.2;lamps.push([p.x+Math.cos(a)*17,p.z+Math.sin(a)*17,-a]);tint.push('#5a2740')}phones.push([p.x+20,p.z+6,0])}
 const g=new THREE.Group();for(const[geo,m]of KIT.campuslamp.parts){const im=inst('campuslamp',lamps).children[KIT.campuslamp.parts.findIndex(q=>q[0]===geo)];if(m.name==='banner'){const c=new THREE.Color();lamps.forEach((_,i)=>im.setColorAt(i,c.set(tint[i])))}g.add(im)}g.add(inst('bluephone',phones));for(const o of g.children)o.frustumCulled=false;x.scene.add(g);for(const l of[...lamps,...phones])x.posts.push([l[0],l[1],.18])}
export const roofPeople=[];
let gr;function sleepTick(P){if(!grates.length)return;if(!gr){gr=new THREE.Group();gr.add(inst('b_grate',grates.map(g=>[g[0],g[1],g[2],.04])));const bl=grates.filter(g=>g[3]);if(bl.length)gr.add(inst('b_blanket',bl.map(g=>[g[0],g[1],g[2],.06])));for(const o of gr.children)o.frustumCulled=false;X.scene.add(gr)}
 grates.forEach((g,i)=>{if(g[3])return;const d=Math.hypot(g[0]-P.x,g[1]-P.z),s=sleepers[i];if(!s&&d<60){const h=X.makeHuman({});h.root.position.set(g[0],.05,g[1]);h.root.rotation.y=g[2];h.pose=sleeper;X.scene.add(h.root);sleepers[i]={h,x:g[0],z:g[1],work:'grate',t:0}}else if(s&&d>75){X.release(s.h);sleepers[i]=null}})}
export function tickSleepers(dt,P,animate,say){for(const s of sleepers)if(s){animate(s.h,s.t<4?.05:dt*.02,'death');s.t+=.05;if(R()<dt*.12&&Math.hypot(s.x-P.x,s.z-P.z)<4)say(s,'hey',{high:.7})}}
export function sceneTick(P,hour){sleepTick(P);if(!tail)return;const on=game(hour,week.day)&&Math.hypot(P.x-tail.x,P.z-tail.z)<330;if(on&&!tail.g){const g=tail.g=new THREE.Group(),L=tail.L;for(const n of['tailtable','cooler','grill','cornhole'])if(L[n].length)g.add(inst(n,L[n]));if(L.tent.length)g.add(inst('tent',L.tent));g.add(X.parking(L.cars));const b=X.vehicle('bus');b.position.set(tail.bus[0],0,tail.bus[1]);b.rotation.y=tail.ry+Math.PI/2;g.add(b);X.scene.add(g)}
 if(tail.g)tail.g.visible=on;if(!on&&roofPeople.length){for(const h of roofPeople)X.release(h.h);roofPeople.length=0}
 if(on&&roofPeople.length<4&&R()<.1){const i=roofPeople.length,h=X.makeHuman({});jersey(h);const a=tail.ry+Math.PI/2;h.root.position.set(tail.bus[0]+Math.cos(a)*(i*1.6-2.4),3.08,tail.bus[1]-Math.sin(a)*(i*1.6-2.4));h.root.rotation.y=a+Math.PI/2+R()-.5;h.root.position.y=3.08;X.scene.add(h.root);roofPeople.push({h,mode:['flex','talk','flex','idle'][i]})}}
export const tailgate=()=>tail;
export const jersey=h=>{const d=h.model.userData.dye;if(d)d.value.set(0,3,1)};
/* a cluster: up to five people in a ring who take turns talking, laughing, pointing, filming */
const ROLE={tail:['talk','laugh','sip','point','film','sip','talk','lie'],campus:['talk','phone','laugh','listen','talk','point'],park:['talk','film','listen','laugh','sip','point'],street:['talk','listen','laugh','talk']};
export function joinGroup(n,x,z,kind){n.grp={x,z,kind};n.role=ROLE[kind][R()*ROLE[kind].length|0];if(n.role==='lie'&&R()<.8)n.role='sip';n.ph=R();n.stay=true;n.mode='idle';if(kind==='tail'&&R()<.8)jersey(n.h)}
export function groupMode(n,t){const g=n.grp;if(n.role==='lie')return'lie';if(n.role==='phone')return'phone';const turn=Math.floor(t/5+n.ph*3)%3===0;return n.role==='talk'||turn&&n.role!=='film'?'phone':'idle'}
export function groupPose(n,npcs,t){const h=n.h,g=n.grp;h.pose=null;if(n.fear>0||n.dead)return;const f=Math.atan2(g.z-n.z,g.x-n.x),peers=npcs.filter(o=>o!==n&&o.grp&&!o.dead&&Math.hypot(o.grp.x-g.x,o.grp.z-g.z)<.1),sp=peers.length?peers[Math.floor(t/5+g.x)%peers.length]:null,look=sp?Math.atan2(sp.z-n.z,sp.x-n.x):f;
 h.pose=()=>{if(n.role==='lie')return;lookYaw(h,look,.8);const c=(t*.1+n.ph)%1;if(n.role==='laugh'&&c<.45)laugh(h,t+n.ph*9);else if(n.role==='sip')sip(h,t,n.ph);else if(n.role==='film')film(h,1);else if(n.role==='point'&&c<.35){const k=Math.min(1,Math.sin(c/.35*Math.PI)*2.5);pointAt(h,look+.5,.12,k)}}}
