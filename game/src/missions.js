// The story line: one task at a time, the way there drawn on the small map, a banner and money at the end.
/* shortest way along real streets: search over junctions, straight-line distance as the guide */
export function makeRouter(nodes,near){let ends=null;const key=(p,e)=>p[e]+','+p[e+1];
 const build=()=>{ends=new Map();for(const[k,l]of nodes)for(const{r,dir}of l){if(r.c>3)continue;const p=r.p,o=dir>0?key(p,p.length-2):key(p,0);let L=0;for(let i=2;i<p.length;i+=2)L+=Math.hypot(p[i]-p[i-2],p[i+1]-p[i-1]);(ends.get(k)||ends.set(k,[]).get(k)).push([o,L*[.62,.8,.9,1][r.c],r,dir])}};
 return(x,z,tx,tz)=>{if(!ends)build();const A=near(x,z,6),B=near(tx,tz,8);if(!A||!B)return[[x,z],[tx,tz]];const pick=q=>{const p=q.s.r.p;let b=null;for(const e of[0,p.length-2]){const k=key(p,e);if(ends.has(k)){const d=Math.hypot(p[e]-q.x,p[e+1]-q.z);if(!b||d<b[1])b=[k,d]}}return b?.[0]};
  const s=pick(A),g=pick(B);if(!s||!g||s===g)return[[A.x,A.z],[B.x,B.z]];const G=g.split(',').map(Number),h=k=>{const c=k.indexOf(',');return Math.hypot(+k.slice(0,c)-G[0],+k.slice(c+1)-G[1])*.62};
  const cost=new Map([[s,0]]),from=new Map(),heap=[[h(s),s]],push=v=>{heap.push(v);let i=heap.length-1;while(i){const p=(i-1)>>1;if(heap[p][0]<=heap[i][0])break;[heap[p],heap[i]]=[heap[i],heap[p]];i=p}},pop=()=>{const t=heap[0],l=heap.pop();if(heap.length){heap[0]=l;let i=0;for(;;){let c=i*2+1;if(c>=heap.length)break;if(c+1<heap.length&&heap[c+1][0]<heap[c][0])c++;if(heap[i][0]<=heap[c][0])break;[heap[c],heap[i]]=[heap[i],heap[c]];i=c}}return t};
  const done=new Set();let n=0;while(heap.length&&n++<60000){const k=pop()[1];if(k===g)break;if(done.has(k))continue;done.add(k);for(const e of ends.get(k)||[]){const c=cost.get(k)+e[1];if(c<(cost.get(e[0])??1e12)){cost.set(e[0],c);from.set(e[0],[k,e[2],e[3]]);push([c+h(e[0]),e[0]])}}}
  if(!from.has(g))return[[A.x,A.z],[B.x,B.z]];const out=[[B.x,B.z]];for(let k=g;k!==s;){const[f,r,dir]=from.get(k),p=r.p;if(dir>0)for(let i=p.length-2;i>=0;i-=2)out.push([p[i],p[i+1]]);else for(let i=0;i<p.length;i+=2)out.push([p[i],p[i+1]]);k=f}out.push([A.x,A.z]);return out.reverse()}}
/* steps: {say, at:[x,z], r, until(P), start(), done()}; a list with a prize makes a mission */
export function makeStory({hud,route,P,list,pay}){
 let m=0,i=0,wait=1.5,way=null,wayT=0,cur=null;const on=()=>list[m]?.steps[i];
 const begin=()=>{cur=on();if(!cur){hud.task(null);way=null;return}cur.at=typeof cur.at==='function'?cur.at():cur.at;cur.start?.();hud.task(cur.say);way=null;wayT=0};
 return{get step(){return cur},get way(){return cur?.at?way:null},get at(){return cur?.at},get n(){return[m,i]},
  jump(a,b=0){m=a;i=b;wait=0;cur=null},
  frame(dt){if(wait>0){wait-=dt;if(wait>0)return}if(!cur){begin();if(!cur)return}
   const c=cur,d=c.at?Math.hypot(c.at[0]-P.x,c.at[1]-P.z):0;wayT-=dt;if(c.at&&wayT<=0){wayT=way?4:0;if(d>30){way=route(P.x,P.z,...c.at);if(!way.length)way=null}else way=null;wayT=4}
   if((!c.at||d<(c.r||6))&&(!c.until||c.until(P))){c.done?.();i++;if(i>=list[m].steps.length){hud.banner('MISSION COMPLETE',list[m].end);pay(list[m].prize);hud.task(null);m++;i=0;wait=7}else wait=.8;cur=null;way=null}}}}
