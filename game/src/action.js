// What happens when things kick off: blood, shouting, police, and traffic that obeys the lights.
import * as THREE from 'three';
import {U} from './fx.js';
import {sound} from './sfx.js';
import {lineFor,spoken,voiceFor} from './talk.js';
import {sigs,light,groupOf,arms,stops} from './streets.js';
const R=Math.random,V=()=>new THREE.Vector3(),pick=l=>l[R()*l.length|0];
/* ---- blood: droplets are particles, stains stay on the ground and spread ---- */
const NS=48;let stains,sHead=0;
export function initAction(scene){const g=new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),a=new THREE.InstancedBufferAttribute(new Float32Array(NS*4),4);g.setAttribute('aD',a);
 stains=new THREE.InstancedMesh(g,new THREE.ShaderMaterial({uniforms:{uTime:U.uTime,uSunCol:U.uSunCol,uNight:U.uNight},transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-10,
  vertexShader:'attribute vec4 aD;uniform float uTime;varying vec2 vP;varying vec4 vD;varying float vT;void main(){vP=position.xz*2.;vD=aD;vT=clamp((uTime-aD.x)/aD.z,0.,1.);gl_Position=projectionMatrix*viewMatrix*instanceMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec2 vP;varying vec4 vD;varying float vT;uniform vec3 uSunCol;uniform float uNight;float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1))+vD.y*7.)*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){float a=atan(vP.y,vP.x),r=length(vP)/(.35+.65*sqrt(vT)),e;if(vD.w<.5)e=.62+.24*n(vec2(cos(a),sin(a))*2.2+vD.y)+.1*n(vec2(cos(a),sin(a))*7.);else e=.22+.75*pow(n(vec2(cos(a),sin(a))*5.+vD.y),3.);float k=1.-smoothstep(e-.05,e,r);if(vD.w>.5){vec2 q=floor(vP*7.);vec2 c=fract(vP*7.)-.5;k=max(k,step(.86,h(q))*(1.-smoothstep(.12,.3*h(q+3.),length(c)))*step(length(vP),.95));}if(k<.02)discard;
  float rim=smoothstep(e-.22,e,r);vec3 c=mix(vec3(.16,.004,.004),vec3(.075,.002,.002),rim);gl_FragColor=vec4(c*(.10+length(uSunCol)*.24+uNight*.12)+vec3(.02)*pow(max(0.,1.-abs(r-.4)*3.),2.)*length(uSunCol)*.3,k*.93);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  }`}),NS);stains.count=0;stains.frustumCulled=false;stains.renderOrder=3;scene.add(stains);
 veil=document.createElement('div');veil.id='hurt';document.body.append(veil);hp=document.createElement('div');hp.id='hp';hp.className='p';hp.innerHTML='<i></i>';document.body.append(hp);msg=document.createElement('div');msg.id='bigmsg';msg.className='p';document.body.append(msg)}
let veil,hp,msg;const M4=new THREE.Matrix4(),Q4=new THREE.Quaternion(),UP=V().set(0,1,0);
export function stain(x,y,z,size,splat,grow=splat?.05:5){const i=sHead++%NS;stains.setMatrixAt(i,M4.compose(V().set(x,y+.07,z),Q4.setFromAxisAngle(UP,R()*6.3),V().set(size,1,size)));stains.geometry.attributes.aD.setXYZW(i,U.uTime.value,R()*40,grow,splat?1:0);stains.count=Math.min(NS,sHead);stains.instanceMatrix.needsUpdate=stains.geometry.attributes.aD.needsUpdate=true}
/* ---- voices: words float over the speaker, and the device's own voice says some of them ---- */
const pool=[];let lastSpoken=0;
export function say(who,kind,{high=1.95,loud=false}={}){const now=performance.now();if(who.hush>now)return;who.hush=now+(loud?2200:6000);let b=pool.find(p=>p.end<now);if(!b){if(pool.length>=9)return;const e=document.createElement('div');e.className='say p';document.body.append(e);pool.push(b={e,end:0})}
 const[text,ge]=lineFor(who,kind);who.gest=ge==='none'||ge==='aim'?null:{k:ge,t:0,T:loud?1.5:2.3};b.e.textContent=text;b.e.classList.toggle('loud',loud);b.who=who;b.high=high;b.end=now+(loud?1900:2600);b.kind=kind;if(!sound.on)return b;
 if(loud&&kind!=='cop'&&kind!=='bark')sound.scream(who.pitch||=.7+R()*.9,b.vol=1);
 const S=window.speechSynthesis;if(S&&kind!=='bark'&&now-lastSpoken>(loud?900:4000)&&!/^A+[GH]/.test(text)){try{if(loud)S.cancel();const u=new SpeechSynthesisUtterance(spoken(text));u.lang=/[¡¿]/.test(text)?'es-US':'en-US';if(u.lang==='en-US'){const v=voiceFor(who,S);if(v)u.voice=v}u.pitch=(who.pitch||=/Female|Medical_F/.test(who.h?.base?.name||'')?1.1+R()*.4:.65+R()*.4);u.rate=loud?1.3:1.05;u.volume=loud?1:.55;S.speak(u);lastSpoken=now}catch{}}return b}
const PV=V();export function tickSay(camera,P,hAt){const now=performance.now();for(const b of pool){const on=b.end>now&&b.who;if(!on){if(!b.e.hidden)b.e.hidden=true;continue}PV.set(b.who.x,(b.who.y||0)+hAt(b.who.x,b.who.z)+b.high,b.who.z);const d=PV.distanceTo(camera.position);PV.project(camera);b.e.hidden=PV.z>1||d>38;if(!b.e.hidden){b.e.style.transform=`translate(-50%,-100%) translate(${((PV.x+1)/2*innerWidth).toFixed(1)}px,${((1-PV.y)/2*innerHeight).toFixed(1)}px) scale(${Math.max(.6,Math.min(1.15,9/d)).toFixed(2)})`;b.e.style.opacity=Math.min(1,(b.end-now)/350)}}}
/* ---- health and the wanted level ---- */
export const stars=P=>P.heat<8?0:Math.min(5,1+(P.heat/22|0));
export function hurt(P,n){if(P.down)return;if(P.armor>0){const k=Math.min(P.armor,n*.7);P.armor-=k;n-=k}P.hp=Math.max(0,P.hp-n);P.hurtT=5;veil.style.opacity=.75;setTimeout(()=>veil.style.opacity=0,120);sound.thud(.5);if(P.hp<=0)P.down={why:'KNOCKED OUT',t:4}}
export function tickHealth(P,dt){P.hurtT=(P.hurtT||0)-dt;if(P.hurtT<0&&P.hp<100)P.hp=Math.min(100,P.hp+dt*9);hp.hidden=P.hp>=99.5;hp.firstChild.style.width=P.hp+'%';msg.hidden=!P.down;if(P.down)msg.textContent=P.down.why}
/* ---- traffic: each car keeps a gap, slows for bends and stops for red lights and people ---- */
export const laneOf=(c,WID)=>c>=3?0:c===2?1.7:c===1?2.35:WID[c]*.25;
export function drive(c,all,people,P,dt,ctx){const{WID,aiStep,time}=ctx,A=c.ai,p=A.r.p,i=A.i,u=Math.cos(c.a),v=Math.sin(c.a),cruise=c.cop?19:(c.pace||=.85+R()*.35)*[14,11,9.5,7.5,4.5][A.r.c];let want=cruise,why=0;
 const nx=p[i*2],nz=p[i*2+1],d=Math.hypot(nx-c.x,nz-c.z),k=nx+','+nz,s=sigs.get(k),ar=arms(k);
 {const j=i+A.dir;if(j>=0&&j<p.length/2){const t=Math.atan2(p[j*2+1]-nz,p[j*2]-nx)-c.a,b=Math.abs(Math.atan2(Math.sin(t),Math.cos(t)));if(b>.35)want=Math.min(want,3.2+d*.45)}else want=Math.min(want,3.6+d*.4)}
 if(ar.length>2&&!c.cop){const back=Math.max(...ar.map(q=>WID[q.r.c]))/2+4.9+c.half,gap=d-back;if(s){const L=light(s,groupOf(s,[u,v]),time);if(L&&gap>-1.5&&(L===2||gap>c.v*c.v/9)){want=Math.min(want,Math.max(0,gap*.75));if(gap<1)why=1}}
  else if(stops.has(k+'|'+ar.findIndex(q=>q.r===A.r&&q.dir===-A.dir))){if(c.stopAt!==k){want=Math.min(want,Math.max(.6,gap*.6));if(gap<1.6)c.hold=(c.hold||0)+dt;if(c.hold>1||gap<-2){c.stopAt=k;c.hold=0}}else want=Math.min(want,5)}}
 const near=(x,z,half,wide,vel,o)=>{const dx=x-c.x,dz=z-c.z,f=dx*u+dz*v,l=Math.abs(dz*u-dx*v);if(f<=0||f>34||l>c.wide+wide+.12)return;const gap=f-c.half-half-1.7;if(o&&gap<2.5&&c.stuck>2.5&&o.ai&&o.stuck>1&&c.id<o.id)return;const w=Math.max(0,vel+gap*.8);if(w<want){want=w;why=2}};
 for(const o of all)if(o!==c&&Math.abs(o.x-c.x)<40&&Math.abs(o.z-c.z)<40){const h=Math.cos(o.a-c.a);near(o.x,o.z,Math.abs(h)*o.half+(1-Math.abs(h))*o.wide,Math.abs(h)*o.wide+(1-Math.abs(h))*o.half,Math.max(0,o.v*h),o)}
 if(!P.car)near(P.x,P.z,.3,.35,0);if(!c.cop)for(const n of people)if(!n.dead&&Math.abs(n.x-c.x)<16&&Math.abs(n.z-c.z)<16)near(n.x,n.z,.3,.2,0);
 const acc=want>c.v?3.2:-9;c.v=acc>0?Math.min(want,c.v+acc*dt):Math.max(want,c.v+acc*dt);c.stuck=c.v<.15?(c.stuck||0)+dt:0;if(c.stuck>5&&why===2&&!P.car&&Math.hypot(P.x-c.x,P.z-c.z)<9&&R()<dt*.3)sound.beep();
 const st=c.g.userData.vstate;st.brake=want<c.v-.4||c.v<.2?1:0;st.on=1;
 if(c.v>.02){const a0=c.a;aiStep(c,c,c.v,dt,cl=>laneOf(cl,WID),null,Math.min(6,1.2+c.v*.55));c.spin=c.v*dt/.34;const y=Math.atan2(Math.sin(c.a-a0),Math.cos(c.a-a0))/dt/Math.max(1.5,c.v)*2.7;st.steer+=(-Math.max(-.6,Math.min(.6,y))-st.steer)*Math.min(1,dt*6)}}
/* vehicles as chains of circles: enough to stop them from sinking into each other */
export function vsVehicle(a,b){let hit=0;const na=Math.max(2,Math.round(a.half/a.wide)),nb=Math.max(2,Math.round(b.half/b.wide)),ra=a.wide*1.04,rb=b.wide*1.04,ua=Math.cos(a.a),va=Math.sin(a.a),ub=Math.cos(b.a),vb=Math.sin(b.a);if(Math.hypot(a.x-b.x,a.z-b.z)>a.half+b.half+1)return 0;
 for(let i=0;i<na;i++)for(let j=0;j<nb;j++){const fa=(i/(na-1)*2-1)*(a.half-a.wide),fb=(j/(nb-1)*2-1)*(b.half-b.wide),dx=a.x+ua*fa-b.x-ub*fb,dz=a.z+va*fa-b.z-vb*fb,d=Math.hypot(dx,dz),o=ra+rb-d;if(o>0&&d>1e-4){a.x+=dx/d*o;a.z+=dz/d*o;hit=Math.max(hit,o)}}return hit}
/* ---- police ---- */
const COPS=['Police_Male_03','Police_Male_06'];
export function makePolice(ctx){const{P,npcs,traffic,special,near,makeHuman,person,scene,wallHit,WID,aiStart,seedOn,drop,hold,parts,respawn,collide,aiStep,hAt}=ctx;let spawnT=0,lost=0,sirenOn=false;const units=[];
 const clear=(ax,az,bx,bz)=>{const d=Math.hypot(bx-ax,bz-az),n=Math.ceil(d/.8);for(let i=1;i<n;i++){const k=i/n;if(wallHit({x:ax+(bx-ax)*k,z:az+(bz-az)*k},.1))return false}return true};
 function officer(x,z,unit){const name=pick(COPS);if(!person(name))return null;const h=makeHuman({name}),n={h,x,z,a:0,side:1,mode:'idle',cop:true,unit,t:R(),aim:0,life:3};h.root.position.set(x,hAt(x,z),z);scene.add(h.root);npcs.push(n);return n}
 function unit(){for(let t=0;t<12;t++){const a=R()*6.3,d=65+R()*45,q=near(P.x+Math.cos(a)*d,P.z+Math.sin(a)*d);if(!q||q.s.r.c===4||q.s.r.c===0)continue;if(Math.hypot(q.x-P.x,q.z-P.z)<48)continue;const s=q.s,dir=((P.x-q.x)*(s.c-s.a)+(P.z-q.z)*(s.d-s.b))>0?1:-1,ang=Math.atan2((s.d-s.b)*dir,(s.c-s.a)*dir),o=laneOf(s.r.c,WID),x=q.x-Math.sin(ang)*o,z=q.z+Math.cos(ang)*o;if(traffic.some(c=>Math.hypot(c.x-x,c.z-z)<9))continue;const c=special(x,z,ang,R()<.6?'police':'policesuv');c.cop=true;c.v=10;c.g.userData.vstate.siren=1;c.g.userData.vstate.on=1;aiStart(c,...seedOn(q,dir));c.crew=2;traffic.push(c);units.push(c);return}}
 return{units,officer,get lost(){return lost},update(dt){const st=stars(P);for(let i=units.length-1;i>=0;i--)if(!traffic.includes(units[i]))units.splice(i,1);
   const cops=npcs.filter(n=>n.cop&&!n.dead),sees=st>0&&(cops.some(n=>Math.hypot(n.x-P.x,n.z-P.z)<45)||units.some(c=>Math.hypot(c.x-P.x,c.z-P.z)<55));lost=sees?0:lost+dt;
   if(st){if(!sees&&lost>10)P.heat=Math.max(0,P.heat-dt*5.5)}else P.heat=Math.max(0,P.heat-dt*2);for(const n of COPS)if(st)person(n);
   if(st&&!P.down&&(spawnT-=dt)<0&&units.length<[0,1,2,3,4,5][st]){spawnT=3.5;unit()}
   let nearD=1e9;for(const c of units){const d=Math.hypot(c.x-P.x,c.z-P.z);nearD=Math.min(nearD,d);c.g.userData.vstate.siren=st?1:0;if(!st){if(c.crew<2&&!cops.length)c.crew=2;c.cop=false;c.ai=c.ai||null;if(d>80){c.gone=true}continue}c.cop=true;
     if(!P.car&&d<22||c.parked){c.parked=d<45&&!P.car;c.v=Math.max(0,c.v-14*dt);if(c.v<1&&c.crew>0&&c.parked){c.crew--;officer(c.x+Math.sin(c.a)*(c.crew?1.7:-1.7),c.z-Math.cos(c.a)*(c.crew?1.7:-1.7),c)}}}
   if(st&&nearD<170!==sirenOn){sirenOn=nearD<170;}sound.police(st&&nearD<170?Math.min(1,18/Math.max(18,nearD)):0);
   if(P.down){P.down.t-=dt;if(P.down.t<0){P.down=null;P.heat=0;P.hp=100;for(const c of units.splice(0)){const i=traffic.indexOf(c);if(i>=0){drop(c);traffic.splice(i,1)}}for(let i=npcs.length-1;i>=0;i--)if(npcs[i].cop)npcs[i].leave=true;respawn()}}},
  chase(c,dt){ // on the road network until close, then straight at the target
   const d=Math.hypot(c.x-P.x,c.z-P.z);if(c.parked)return true;if(d<34&&P.car&&clear(c.x,c.z,P.x,P.z)){const t=Math.atan2(P.z-c.z,P.x-c.x);c.a+=Math.max(-1.9*dt,Math.min(1.9*dt,Math.atan2(Math.sin(t-c.a),Math.cos(t-c.a))));c.v+=((d>7?Math.min(26,P.speed+6):P.speed*.9)-c.v)*Math.min(1,dt*1.4);c.x+=Math.cos(c.a)*c.v*dt;c.z+=Math.sin(c.a)*c.v*dt;collide(c,1);c.spin=c.v*dt/.34;c.free=true;return true}
   if(c.free){c.free=false;const q=near(c.x,c.z);if(q){const s=q.s,dir=((P.x-q.x)*(s.c-s.a)+(P.z-q.z)*(s.d-s.b))>0?1:-1;aiStart(c,...seedOn(q,dir))}}return false},
  act(n,dt){ // one officer on foot; returns the animation, speed and upper-body action
   const st=stars(P),d=Math.hypot(n.x-P.x,n.z-P.z);if(n.leave||!st){n.t2=(n.t2||0)+dt;if(n.t2>12||n.leave)n.gone=true;return['idle',0,null]}
   n.a=Math.atan2(P.z-n.z,P.x-n.x);n.t-=dt;if((n.look=(n.look||0)-dt)<0){n.look=.35;n.sees=d<30&&clear(n.x,n.z,P.x,P.z);if(!n.armed){n.armed=true;hold(n.h,'pistol')}if(R()<.12)say(n,'cop',{loud:true})}
   if(P.down)return['idle',0,null];
   if(st===1&&!P.car&&d<1.7){n.grab=(n.grab||0)+dt;if(n.grab>1.1&&P.speed<2.5)P.down={why:'BUSTED',t:4};return['idle',0,'reach']}n.grab=0;
   if(st>1&&n.sees&&d<24){if(n.t<0){n.t=.9+R()*1.1;n.flash=.12;sound.shot(.45);parts.burst('spark',n.x+Math.cos(n.a)*.75,1.42+hAt(n.x,n.z),n.z+Math.sin(n.a)*.75,5,[Math.cos(n.a),0,Math.sin(n.a)],3);if(R()<(P.speed>5?.22:.5)*(P.car?.35:1)*(d<10?1.2:.8)){hurt(P,7+R()*5);if(!P.car)parts.burst('blood',P.x,1.2+hAt(P.x,P.z),P.z,8,[Math.cos(n.a),.1,Math.sin(n.a)],2)}}if(d<13)return['idle',0,n.flash>0?'shoot':'aim']}
   n.flash=(n.flash||0)-dt;const sp=d>1.4?5.4:0,k=n.sees?0:Math.sin(performance.now()/900+n.x)*.5;n.a+=k;n.x+=Math.cos(n.a)*sp*dt;n.z+=Math.sin(n.a)*sp*dt;return[sp?'sprint':'idle',sp,null]}}}
