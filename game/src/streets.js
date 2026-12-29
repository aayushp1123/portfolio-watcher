// Street layout: kerbs and paint that stop at crossings, corner signs, street lights and working traffic lights.
import * as THREE from 'three';
import {SPEC,stand} from './loose.js';
import {KIT,hash} from './kit.js';
import {U} from './fx.js';
import {hoodAt} from './hoods.js';
let X;export const sigs=new Map();export const CYCLE=30;
/* real positions of signs, signals and street furniture, from open map data, sorted by block */
const REAL={},HUND=100;export const stops=new Set();
export const real=(kind,cx,cz)=>REAL[kind]?.get(cx+','+cz)||[];
export async function loadStreet(){for(const[k,l]of Object.entries(await(await fetch('street.json')).json())){const m=REAL[k]=new Map();for(let i=0;i<l.length;i+=2){const c=Math.floor(l[i]/HUND)+','+Math.floor(l[i+1]/HUND);(m.get(c)||m.set(c,[]).get(c)).push([l[i],l[i+1]])}}}
export function initStreets(o){X=o;const near=new Map();for(const[k,l]of X.nodes){if(l.length<3||l.some(q=>q.r.c===0))continue;const[x,z]=k.split(',').map(Number),c=Math.floor(x/HUND)+','+Math.floor(z/HUND);(near.get(c)||near.set(c,[]).get(c)).push([x,z,k,l])}
 const find=(x,z,far)=>{let b=null,bd=far;const cx=Math.floor(x/HUND),cz=Math.floor(z/HUND);for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(const n of near.get((cx+i)+','+(cz+j))||[]){const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=n}}return b&&[b,bd]};
 for(const m of REAL.sig?.values()||[])for(const[x,z]of m){const f=find(x,z,30);if(!f)continue;const[nx,nz,k,l]=f[0];if(sigs.has(k))continue;const wide=[...l].sort((a,b)=>a.r.c-b.r.c)[0];sigs.set(k,{x:nx,z:nz,main:dirOf(wide),ph:Math.floor(hash(Math.round(nx/160),Math.round(nz/160))*30)})}
 // a stop sign belongs to the arm it stands on; one mapped on the crossing itself is an all-way stop
 for(const m of REAL.stop?.values()||[])for(const[x,z]of m){const f=find(x,z,34);if(!f)continue;const[nx,nz,k,l]=f[0];if(sigs.has(k))continue;if(f[1]<4){l.forEach((q,i)=>stops.add(k+'|'+i));continue}let bi=-1,bv=.75;l.forEach((q,i)=>{const d=dirOf(q),v=((x-nx)*d[0]+(z-nz)*d[1])/f[1];if(v>bv){bv=v;bi=i}});if(bi>=0)stops.add(k+'|'+bi)}}
export const dirOf=q=>{const p=q.r.p,n=p.length,i=q.dir>0?0:n-2,j=q.dir>0?2:n-4,dx=p[j]-p[i],dz=p[j+1]-p[i+1],L=Math.hypot(dx,dz)||1;return[dx/L,dz/L]};
export const groupOf=(s,d)=>Math.abs(d[0]*s.main[0]+d[1]*s.main[1])>.7?0:1;
/* 0 green, 1 yellow, 2 red */
export function light(s,g,t){const c=(t+s.ph+g*CYCLE/2)%CYCLE;return c<11?0:c<13.6?1:2}
export const arms=k=>X.nodes.get(k)||[];
const dist=(x,z,s)=>{const dx=s.c-s.a,dz=s.d-s.b,t=Math.max(0,Math.min(1,((x-s.a)*dx+(z-s.b)*dz)/(dx*dx+dz*dz||1)));return Math.hypot(x-s.a-dx*t,z-s.b-dz*t)};
export function others(s,same=true){const set=new Set(),{grid,key,CELL}=X,x0=Math.floor((Math.min(s.a,s.c)-13)/CELL),x1=Math.floor((Math.max(s.a,s.c)+13)/CELL),z0=Math.floor((Math.min(s.b,s.d)-13)/CELL),z1=Math.floor((Math.max(s.b,s.d)+13)/CELL);
 for(let i=x0;i<=x1;i++)for(let j=z0;j<=z1;j++)for(const o of grid.get(key(i,j))||[])if(o!==s&&(same||o.r!==s.r)&&Math.max(o.a,o.c)>Math.min(s.a,s.c)-22&&Math.min(o.a,o.c)<Math.max(s.a,s.c)+22&&Math.max(o.b,o.d)>Math.min(s.b,s.d)-22&&Math.min(o.b,o.d)<Math.max(s.b,s.d)+22)set.add(o);return[...set]}
/* the stretches of a line beside this street that no other street's asphalt covers */
export function runs(s,off,list,pad=0){const L=Math.hypot(s.c-s.a,s.d-s.b),ux=(s.c-s.a)/L,uz=(s.d-s.b)/L,
 /* how far this point is from changing between free and covered: no need to look again any closer than that */
 gap=t=>{const x=s.a+ux*t-uz*off,z=s.b+uz*t+ux*off;let g=1e9;for(const o of list){const d=dist(x,z,o)-(X.WID[o.r.c]/2+pad);if(d<g)g=d}return g},out=[];let g=gap(0),on=g>=0,st=0,step=Math.min(.8,L/6);
 for(let k=1;;){k=Math.max(k,Math.ceil(Math.min(Math.abs(g),L)/step+(k-1)-1e-6));const e=Math.min(k*step,L);g=gap(e);const f=g>=0;if(f!==on){let a=e-step,b=e;for(let i=0;i<5;i++){const m=(a+b)/2;gap(m)>=0===on?a=m:b=m}if(on)out.push([st,a]);else st=b;on=f}if(e>=L){if(on)out.push([st,L]);break}k++}return out.filter(r=>r[1]-r[0]>.15)}
/* round outside corners, where a bend or a dead end leaves the kerb open */
export function cornerArc(k,x,z,w,kerb){const l=X.nodes.get(k);if(l&&l.length>2)return;const near=[];const cx=Math.floor(x/X.CELL),cz=Math.floor(z/X.CELL);for(const o of X.grid.get(X.key(cx,cz))||[])if(dist(x,z,o)<w+10)near.push(o);const N=24;for(let i=0;i<N;i++){const a=(i+.5)/N*6.2832,px=x+Math.cos(a)*(w+.06),pz=z+Math.sin(a)*(w+.06);if(!near.some(o=>dist(px,pz,o)<X.WID[o.r.c]/2+.02))kerb(px,pz,-a-Math.PI/2,w*6.2832/N+.05)}}
/* ---- signs: a printed face, a bare metal back, and a post that stays behind both ---- */
const mats={},PL=new THREE.PlaneGeometry(1,1),oct=(()=>{const s=new THREE.Shape(),r=.5/Math.cos(Math.PI/8);for(let i=0;i<8;i++){const a=Math.PI/8+i*Math.PI/4;s[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}const g=new THREE.ShapeGeometry(s),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)+.5,p.getY(i)+.5);return g})();
const face=(k,w,h,draw)=>mats[k]||=(()=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const m=new THREE.MeshStandardMaterial({map:t,roughness:.32,metalness:.05,emissive:'#fff',emissiveMap:t,emissiveIntensity:.07});m.userData.keep=true;return m})();
const lines=(k,l,w,y,s,font)=>l.forEach((t,i)=>{k.font=`${font||'700'} ${s[i]||s[0]}px "Inter","Helvetica Neue",Arial,sans-serif`;k.fillText(t,w/2,y[i],w*.9)});
const plate=(k,w,h,bg,fg,r=18,b=7)=>{k.fillStyle=bg;k.fillRect(0,0,w,h);k.strokeStyle=fg;k.lineWidth=b;k.beginPath();k.roundRect(b*1.4,b*1.4,w-b*2.8,h-b*2.8,r);k.stroke();k.fillStyle=fg;k.textAlign='center';k.textBaseline='middle'};
const F={stop:()=>face('stop',256,256,(k,w,h)=>{k.fillStyle='#fff';k.fillRect(0,0,w,h);k.fillStyle='#b01218';const r=122/Math.cos(Math.PI/8);k.beginPath();for(let i=0;i<8;i++){const a=Math.PI/8+i*Math.PI/4;k[i?'lineTo':'moveTo'](128+Math.cos(a)*r*.955,128+Math.sin(a)*r*.955)}k.fill();k.fillStyle='#fff';k.textAlign='center';k.textBaseline='middle';k.font='800 88px "Inter",Arial,sans-serif';k.fillText('STOP',128,134,216)}),
 all:()=>face('all',256,96,(k,w,h)=>{plate(k,w,h,'#b01218','#fff',12,5);lines(k,['ALL WAY'],w,[50],[46])}),
 speed:()=>face('speed',192,240,(k,w,h)=>{plate(k,w,h,'#f6f6f2','#111');lines(k,['SPEED','LIMIT','25'],w,[50,92,168],[42,42,104])}),
 park:()=>face('park',192,288,(k,w,h)=>{plate(k,w,h,'#f6f6f2','#b01218');lines(k,['NO','PARKING','ANY','TIME'],w,[62,122,182,232],[72,37,44,44])}),
 permit:()=>face('permit',192,288,(k,w,h)=>{plate(k,w,h,'#f6f6f2','#17663a');lines(k,['2 HOUR','PARKING','8 AM - 6 PM','PERMIT 9 EXEMPT'],w,[58,108,168,222],[46,38,30,22])}),
 one:()=>face('one',384,128,(k,w,h)=>{k.fillStyle='#111';k.fillRect(0,0,w,h);k.fillStyle='#f6f6f2';k.beginPath();for(const[x,y]of[[16,42],[270,42],[270,14],[370,64],[270,114],[270,86],[16,86]])k.lineTo(x,y);k.fill();k.fillStyle='#111';k.textAlign='center';k.textBaseline='middle';k.font='800 36px "Inter",Arial,sans-serif';k.fillText('ONE WAY',158,66)}),
 bus:()=>face('bus',192,320,(k,w,h)=>{plate(k,w,h,'#f6f6f2','#1d3f94',18,7);k.fillStyle='#c4202c';k.fillRect(14,14,w-28,92);k.fillStyle='#fff';lines(k,['PHLY'],w,[62],[60]);k.fillStyle='#1d3f94';lines(k,['BUS STOP','23 · 42 · 47'],w,[170,232],[36,30]);k.fillRect(30,268,w-60,14)})};
let back;const BACK=()=>back||=new THREE.MeshStandardMaterial({color:'#9aa0a6',metalness:.8,roughness:.42});
function sign(g,kind,w,h,x,y,z,ry,geo=PL){for(const[m,o,t]of[[F[kind](),.03,0],[BACK(),.022,1]]){const q=new THREE.Mesh(geo,m);q.scale.set(w,h,1);q.position.set(x+Math.sin(ry)*o,y,z+Math.cos(ry)*o);q.rotation.y=ry+(t?Math.PI:0);q.receiveShadow=true;g.add(q)}}
let flipped;const mirror=()=>flipped||=KIT.signal.parts.map(([g,m])=>{const q=(g.index?g.toNonIndexed():g.clone());const p=q.attributes.position,n=q.attributes.normal,P=new Float32Array(p.count*3),N=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const j=i-i%3+[0,2,1][i%3];P.set([p.getX(j),p.getY(j),-p.getZ(j)],i*3);N.set([n.getX(j),n.getY(j),-n.getZ(j)],i*3)}const o=new THREE.BufferGeometry();o.setAttribute('position',new THREE.BufferAttribute(P,3));o.setAttribute('normal',new THREE.BufferAttribute(N,3));for(const a of['color','uv'])if(q.attributes[a]){const c=q.attributes[a],s=c.itemSize,A=new Float32Array(c.count*s);for(let i=0;i<c.count;i++){const j=i-i%3+[0,2,1][i%3];A[i*s]=c.getX(j);A[i*s+1]=c.getY(j);if(s>2)A[i*s+2]=c.getZ(j);if(s>3)A[i*s+3]=c.getW(j)}o.setAttribute(a,new THREE.BufferAttribute(A,s))}return[o,m]});
const placed=(src,list,g,cast=true)=>{const d=new THREE.Object3D();for(const[geo,m]of src){const im=new THREE.InstancedMesh(geo,m,list.length);list.forEach(([x,y,z,r,s=1],i)=>{d.position.set(x,y,z);d.rotation.set(0,r,0);d.scale.setScalar(s);d.updateMatrix();im.setMatrixAt(i,d.matrix)});im.castShadow=cast;im.receiveShadow=true;im.computeBoundingSphere();g.add(im)}};
let bulbG,bulbM;function bulbs(list,g){bulbG||=new THREE.CircleGeometry(.112,16).rotateY(-Math.PI/2);bulbM||=new THREE.ShaderMaterial({uniforms:{uTime:U.uTime},vertexShader:`attribute vec3 aSig;uniform float uTime;varying vec3 vC;varying vec2 vP;void main(){vP=position.zy/.112;float c=mod(uTime+aSig.x+aSig.y*${(CYCLE/2).toFixed(1)},${CYCLE.toFixed(1)}),s=c<11.?0.:c<13.6?1.:2.;vec3 k=aSig.z<.5?vec3(.05,1.,.45):aSig.z<1.5?vec3(1.,.55,.02):vec3(1.,.03,.02);vC=k*(abs(s-aSig.z)<.5?6.5:.035);gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,fragmentShader:'varying vec3 vC;varying vec2 vP;void main(){vec2 q=fract(vP*7.)-.5;float led=.55+.6*smoothstep(.5,.2,length(q));gl_FragColor=vec4(vC*mix(led,1.,smoothstep(.1,.5,fwidth(vP.x)*7.))*(1.-.35*dot(vP,vP)),1.);}'});
 const im=new THREE.InstancedMesh(bulbG.clone(),bulbM,list.length),a=new Float32Array(list.length*3),d=new THREE.Object3D();list.forEach(([x,y,z,r,ph,gr,c],i)=>{d.position.set(x,y,z);d.rotation.set(0,r,0);d.updateMatrix();im.setMatrixAt(i,d.matrix);a.set([ph,gr,c],i*3)});im.geometry.setAttribute('aSig',new THREE.InstancedBufferAttribute(a,3));im.computeBoundingSphere();g.add(im)}
/* everything that belongs to a crossing, and the lights and signs along each block */
export function* furnish(ch,segs,inside,flat,M,names,onAsphalt,rand){
 const g=ch.group,W=X.WID,L={signal:[],signpost:[],namepost:[],cobra:[],hydrant:[],mailbox:[],bollard:[],bench2:[],streetbin:[],bikerack:[],treepit:[]},B=[],done=new Set(),free=(x,z,r=.25)=>!onAsphalt(x,z,.12)&&!ch.posts.some(p=>Math.hypot(p[0]-x,p[1]-z)<r+p[2]);
 const post=(k,x,z,ry,r=.12)=>{L[k].push([x,0,z,ry]);ch.posts.push([x,z,r])};let n=0;
 for(const s of segs)for(const[x,z]of[[s.a,s.b],[s.c,s.d]]){const k=x+','+z;if(done.has(k))continue;done.add(k);const l=X.nodes.get(k);if(!l||l.length<3||!inside(x,z))continue;if(++n%2===0)yield;
  const sg=sigs.get(k),A=l.map(q=>({q,d:dirOf(q),w:W[q.r.c]/2})),cross=a=>{let m=0;for(const b of A)if(b!==a&&Math.abs(b.d[0]*a.d[0]+b.d[1]*a.d[1])<.8)m=Math.max(m,b.w);return m||a.w};
  if(l.some(q=>q.r.c===0))continue;
  for(const a of A){const[dx,dz]=a.d,c=cross(a),t=[-dx,-dz],r=[-t[1],t[0]],head=-Math.atan2(t[1],t[0]),ry=Math.atan2(dx,dz),one=a.q.r.c>=3,incoming=!one||a.q.dir<0,at=(f,o)=>[x+dx*f+r[0]*o,z+dz*f+r[1]*o];
   if(a.q.r.c<=3){for(let o=-a.w+.45;o<a.w-.5;o+=1.15){const p=[at(c+.7,o),at(c+3.3,o),at(c+3.3,o+.55),at(c+.7,o+.55)];flat.flat(M.white,p[0],p[1],p[2],p[3],.063)}
    if(incoming){const o0=one?-a.w+.3:.15,p=[at(c+4.3,o0),at(c+4.75,o0),at(c+4.75,a.w-.3),at(c+4.3,a.w-.3)];flat.flat(M.white,...p,.063)}}
   if(!incoming)continue;
   if(sg){let p=null;for(const e of[1.1,1.8,2.6]){const q=at(-c-e,a.w+.75);if(free(...q)){p=q;break}}if(!p)for(const e of[.8,2,3.4]){const q=at(c+e,a.w+.6);if(free(...q)){p=q;break}}if(!p)continue;post('signal',p[0],p[1],head,.2);
     const gr=groupOf(sg,a.d),co=Math.cos(head),si=Math.sin(head);for(const lz of[-5,-2.9])for(let i=0;i<3;i++){const lx=-.135;B.push([p[0]+co*lx+si*lz,(lz<-4?5.45:5.42)+.34-i*.34,p[1]-si*lx+co*lz,head,sg.ph,gr,2-i])}}
   else if(stops.has(k+'|'+l.indexOf(a.q))){let p=null;for(const f of[1.2,2.2,3.4]){const q=at(c+f,a.w+.55);if(free(...q)){p=q;break}}if(!p)continue;post('signpost',p[0],p[1],ry,.08);sign(g,'stop',.76,.76,p[0],2.62,p[1],ry,oct);if(l.every((q,i)=>stops.has(k+'|'+i)||q.r.c>=3&&q.dir>0))sign(g,'all',.46,.17,p[0],2.12,p[1],ry)}}
  // the corner post with both street names, readable from both sides
  if(!sg&&!l.some((q,i)=>stops.has(k+'|'+i)))continue; // names hang only where a real signal or sign post stands
  const a=A.find(q=>X.MAP.names[q.q.r.n]),b=a&&A.find(q=>q.q.r.n!==a.q.r.n&&X.MAP.names[q.q.r.n]&&Math.abs(q.d[0]*a.d[0]+q.d[1]*a.d[1])<.8);
  if(a&&b){for(const s1 of[1,-1]){const p=[x+a.d[0]*(b.w+.8)+b.d[0]*s1*(a.w+.8),z+a.d[1]*(b.w+.8)+b.d[1]*s1*(a.w+.8)];if(!free(...p))continue;post('namepost',p[0],p[1],0,.08);
    [a,b].forEach((q,i)=>{const nm=X.MAP.names[q.q.r.n],w=Math.min(1.5,.42+nm.length*.062),geo=names.plane(w,.27,nm,(k,W_,H)=>{k.fillStyle='#0b5b38';k.fillRect(0,0,W_,H);k.strokeStyle='#fff';k.lineWidth=2;k.beginPath();k.roundRect(2.5,2.5,W_-5,H-5,6);k.stroke();k.fillStyle='#fff';k.font='600 28px "Inter","Helvetica Neue",Arial,sans-serif';k.textAlign='center';k.textBaseline='middle';k.fillText(nm,W_/2,H/2+1,W_-14)}),an=-Math.atan2(q.d[1],q.d[0]);
     for(const t of[0,Math.PI]){const o=new THREE.Mesh(geo,names.mat);o.position.set(p[0]+Math.sin(an+t)*.012,3.42-i*.33,p[1]+Math.cos(an+t)*.012);o.rotation.y=an+t;g.add(o)}});break}}}
 const lampAt=real('lamp',ch.x,ch.z);
 for(const s of segs){const len=Math.hypot(s.c-s.a,s.d-s.b);if(len<9||s.r.c===0||!inside((s.a+s.c)/2,(s.b+s.d)/2))continue;if(++n%4===0)yield;const ux=(s.c-s.a)/len,uz=(s.d-s.b)/len,w=W[s.r.c]/2,at=(t,o)=>[s.a+ux*t-uz*o,s.b+uz*t+ux*o],one=s.r.c>=3;
  // street lights: evenly spaced, both sides on wide streets
  if(lampAt.length>3)continue;const gap=s.r.c<=1?26:s.r.c===4?34:30,off=hash(s.a,s.b)*gap*.6+5;let i=0;for(let t=off;t<len-3;t+=gap,i++)for(const sd of s.r.c<=1?[1,-1]:[(i+Math.round(s.a))%2?1:-1]){const p=at(t+(sd<0&&s.r.c<=1?gap/2:0),sd*(w+.55));if(t+gap/2>len&&sd<0||!free(p[0],p[1],.5))continue;const r=Math.atan2(-uz*-sd,ux*-sd);post('cobra',p[0],p[1],r,.17);const h=at(t+(sd<0&&s.r.c<=1?gap/2:0),sd*(w-1.75));ch.lamps.push([h[0],8.3,h[1]])}
}
 // mapped things, pushed off the asphalt to the nearest kerb and turned to face the street
 const spots=kind=>{const o=[];for(const[x,z]of real(kind,ch.x,ch.z)){let b=null,bd=1e9;for(const s of segs){const dx=s.c-s.a,dz=s.d-s.b,q=dx*dx+dz*dz||1,t=Math.max(0,Math.min(1,((x-s.a)*dx+(z-s.b)*dz)/q)),px=s.a+dx*t,pz=s.b+dz*t,e=Math.hypot(x-px,z-pz)-W[s.r.c]/2;if(e<bd){bd=e;const n=Math.sqrt(q),ux=dx/n,uz=dz/n,sd=(x-px)*-uz+(z-pz)*ux<0?-1:1;b={px,pz,ux,uz,sd,w:W[s.r.c]/2,e}}}
  if(!b||bd>40){o.push([x,z,0,0,1]);continue}const nx=-b.uz*b.sd,nz=b.ux*b.sd,off=b.e<.55;o.push([off?b.px+nx*(b.w+.65):x,off?b.pz+nz*(b.w+.65):z,Math.atan2(-nx,-nz),b.ux,b.uz,b.sd])}return o.filter(p=>!onAsphalt(p[0],p[1],.1))};
 if(lampAt.length>3)for(const p of spots('lamp'))if(free(p[0],p[1],.3)){post('cobra',p[0],p[1],p[2],.17);ch.lamps.push([p[0]+Math.sin(p[2])*2.3,8.3,p[1]+Math.cos(p[2])*2.3])}
 for(const p of spots('hyd'))if(free(p[0],p[1],.3))post('hydrant',p[0],p[1],p[2],.24);
 for(const p of spots('post'))if(free(p[0],p[1],.3))post('mailbox',p[0],p[1],p[2],.32);
 for(const p of spots('bus'))if(free(p[0],p[1],.1)){const r=Math.atan2(-p[3],-p[4]);post('signpost',p[0],p[1],r,.08);for(const t of[0,Math.PI])sign(g,'bus',.34,.56,p[0]+Math.sin(r+t)*.02,2.6,p[1]+Math.cos(r+t)*.02,r+t)}
 for(const p of spots('boll')){L.bollard.push([p[0],0,p[1],0]);ch.posts.push([p[0],p[1],.14])}
 for(const p of spots('bench'))if(free(p[0],p[1],.5))L.bench2.push([p[0],0,p[1],p[2]]),ch.posts.push([p[0],p[1],.55]);
 for(const p of spots('bin'))if(free(p[0],p[1],.3))post('streetbin',p[0],p[1],p[2],.32);
 for(const p of spots('rack'))if(free(p[0],p[1],.4))post('bikerack',p[0],p[1],p[2]+Math.PI/2,.3);
 for(const p of spots('tree'))if(free(p[0],p[1],.4)){ch.trees.push([p[0],0,p[1],rand()*6,.75+rand()*.45]);ch.posts.push([p[0],p[1],.18]);if(p[3]||p[4]!==1)L.treepit.push([p[0],0,p[1],p[2]])}
 for(const[k,l]of Object.entries(L))if(l.length){if(SPEC[k]){stand(ch,g,k,l);if(k==='signpost'||k==='namepost')for(const p of ch.posts)if(p.k===k)p.tags=g.children.filter(o=>o.isMesh&&!o.isInstancedMesh&&Math.hypot(o.position.x-p[0],o.position.z-p[1])<.12&&o.position.y>1.5)}else placed(k==='signal'?mirror():KIT[k].parts,l,g);yield}if(B.length)bulbs(B,g)}
