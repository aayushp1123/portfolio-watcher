// Neighborhoods: where each one is, what its buildings look like, and who is out on the street.
import * as THREE from 'three';
let H=[];
export async function loadHoods(){H=(await(await fetch('hoods.json')).json()).map(([name,style,p])=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(let i=0;i<p.length;i+=2){a=Math.min(a,p[i]);c=Math.max(c,p[i]);b=Math.min(b,p[i+1]);d=Math.max(d,p[i+1])}return{name,style,p,b:[a,b,c,d],s:STYLE[style]}})}
export const hoodList=()=>H;
const inside=(p,x,z)=>{let c=false;for(let i=0,j=p.length-2;i<p.length;j=i,i+=2)if((p[i+1]>z)!==(p[j+1]>z)&&x<(p[j]-p[i])*(z-p[i+1])/(p[j+1]-p[i+1])+p[i])c=!c;return c};
const cache=new Map();
export function hoodAt(x,z){const k=Math.floor(x/25)+','+Math.floor(z/25);let h=cache.get(k);if(h===undefined){h=H.find(h=>x>=h.b[0]&&x<=h.b[2]&&z>=h.b[1]&&z<=h.b[3]&&inside(h.p,x,z))||{name:'Philadelphia',style:'rownorth',s:STYLE.rownorth};if(cache.size>4000)cache.clear();cache.set(k,h)}return h}
/* people, by model */
const M=n=>'Male_Adult_'+n,F=n=>'Female_Adult_'+n;
const EVERY=[M('01'),M('08'),M('09'),F('01'),F('05'),F('08'),F('13'),M('12'),F('11'),'Female_Party_02',M('17'),M('10'),F('12'),'Business_Female_01',M('05'),'Wood_Male_01'];
const OFFICE=['Business_Male_02','Business_Male_05','Business_Male_07','Business_Female_01','Business_Female_02',M('03'),F('05')];
const BLACK=['ynb','ync','ynd',M('04'),M('12'),M('18'),'Business_Male_05','Business_Female_01','Female_Party_02','Construction_Male_03',F('11')];
const ASIAN=[M('10'),M('09'),'Business_Male_02',F('03'),F('12'),'Chef_Female_01'];
const LATIN=[M('17'),'Wood_Male_01','Construction_Male_08',F('11'),'Medical_Female_01',M('08')];
const MUSLIM=[M('15'),F('06')];
const STUDENT=[M('01'),M('04'),M('09'),M('10'),M('17'),M('20'),F('01'),F('03'),F('08'),F('12'),'Female_Party_02',M('12')];
export const ROUGH=[M('18'),M('20'),M('17'),'Delivery_Male_01',M('09'),M('04')];           // hoodies and work clothes, every background
export const COPS=['Police_Male_03','Police_Male_06'],WORKERS=['Construction_Male_03','Construction_Male_08'];
/* wall: [material, weight]; up/low: window kinds; roof, porch, mural, tree, litter: how common */
const st=o=>({up:['window','pediwindow'],low:['window','archwindow'],roof:.12,porch:.05,mural:.06,tree:1,litter:1,lots:.05,crowd:[[EVERY,1]],busy:1,...o});
export const STYLE={
 downtown:st({walls:[['limestone',4],['tan',2],['concrete',2],['red',1.4]],up:['pediwindow','window'],low:['archwindow'],roof:.05,porch:0,mural:.02,litter:.5,lots:0,crowd:[[OFFICE,3],[EVERY,2]],busy:1.35,trucks:.5,signs:1}),
 rittenhouse:st({walls:[['red',4],['brownstone',3],['limestone',2],['painted',.6]],up:['pediwindow','window'],low:['pediwindow','archwindow'],roof:.35,porch:0,tree:1.5,litter:.4,lots:0,crowd:[[EVERY,3],[OFFICE,1.5]],stoop:1}),
 colonial:st({walls:[['red',7],['painted',1],['limestone',.6]],up:['window'],low:['window'],shutters:1,roof:.3,dormer:1,porch:0,tree:1.3,litter:.3,lots:0,crowd:[[EVERY,3],[OFFICE,.6]],stoop:1,flags:1}),
 chinatown:st({walls:[['red',4],['tan',2],['painted',1.2],['concrete',1]],up:['window'],low:['window'],roof:0,porch:0,mural:.08,tree:.4,litter:.9,lots:0,crowd:[[ASIAN,8],[EVERY,1.2]],busy:1.5,china:1}),
 tech:st({walls:[['orange',9],['concrete',1.6]],modern:1,up:['window'],low:['window'],roof:0,porch:0,mural:0,tree:1.4,litter:.2,lots:0,crowd:[[STUDENT,6],[EVERY,.6]],busy:1.6,pack:.75,banner:['#0e4a4f','#f2a541','TECH'],trucks:1}),
 college:st({walls:[['darkred',6],['limestone',1.6],['schist',.8]],up:['archwindow','pediwindow'],low:['archwindow'],roof:.75,dormer:1,porch:0,mural:0,tree:1.8,litter:.2,lots:0,crowd:[[STUDENT,6],[EVERY,.7]],busy:1.5,pack:.7,banner:['#3a2a5c','#e5b94e','QCC'],trucks:1}),
 phillyu:st({walls:[['red',5],['concrete',2],['limestone',1.4]],modern:.6,up:['window'],low:['window'],roof:.05,porch:0,mural:.05,tree:1.2,litter:.6,lots:0,crowd:[[STUDENT,5],[BLACK,2]],busy:1.6,pack:.7,banner:['#5a2740','#f3e6c8','PHILLY U'],trucks:1}),
 mantua:st({walls:[['red',5],['darkred',2],['painted',2],['stucco',1.6]],up:['window'],low:['window'],roof:.3,porch:.62,mural:.3,tree:1,litter:1.3,lots:.16,crowd:[[BLACK,6],[STUDENT,1],[MUSLIM,.8]]}),
 victorian:st({walls:[['darkred',3],['painted',3],['schist',2],['red',2]],up:['pediwindow','window'],low:['pediwindow'],roof:.75,dormer:1,porch:.72,mural:.08,tree:1.9,litter:.4,lots:.02,crowd:[[STUDENT,3],[EVERY,2],[BLACK,1]],pack:.3}),
 rowwest:st({walls:[['red',4],['darkred',2],['tan',2],['stucco',1]],up:['window'],low:['window'],roof:.25,porch:.7,mural:.16,tree:1.2,litter:1,lots:.06,crowd:[[BLACK,7],[MUSLIM,1.6],[EVERY,.7]]}),
 rownorth:st({walls:[['red',5],['darkred',3],['stucco',1.4],['painted',1]],up:['window'],low:['window'],roof:.2,porch:.22,mural:.22,tree:.7,litter:1.6,lots:.14,crowd:[[BLACK,7],[EVERY,1],[MUSLIM,.8]]}),
 centro:st({walls:[['red',4],['painted',4],['stucco',2]],up:['window'],low:['window'],roof:.12,porch:.2,mural:.26,tree:.6,litter:1.5,lots:.1,crowd:[[LATIN,6],[BLACK,2],[EVERY,.6]],flagset:['pr','us','PHL','do']}),
 olney:st({walls:[['red',4],['tan',2],['stucco',1]],up:['window'],low:['window'],roof:.15,porch:.55,mural:.08,tree:.9,litter:1,lots:.03,crowd:[[BLACK,3],[ASIAN,2.4],[LATIN,2],[EVERY,1]]}),
 southphilly:st({walls:[['red',5],['stucco',2.4],['tan',1.6],['formstone',1.8]],up:['window'],low:['window'],awnings:.4,roof:.04,porch:0,mural:.12,tree:.45,litter:1,lots:.01,crowd:[[EVERY,4],[ASIAN,1],[LATIN,1.4],[[M('05'),M('03'),F('13')],1.6]],stoop:1,flagset:['it','us','PHL']}),
 kensington:st({walls:[['red',5],['stucco',2],['siding',2.4],['darkred',1.4]],up:['window'],low:['window'],roof:.06,porch:.06,mural:.16,tree:.35,litter:2.2,lots:.13,crowd:[[ROUGH,2.6],[LATIN,2.4],[EVERY,2],[BLACK,1]]}),
 fishtown:st({walls:[['red',5],['siding',2.4],['painted',1.8],['metal',1]],up:['window'],low:['window'],roof:.08,porch:0,mural:.16,tree:.7,litter:.8,lots:.04,crowd:[[EVERY,5],[STUDENT,1]],stoop:1}),
 loft:st({walls:[['red',4],['darkred',3],['concrete',3]],up:['window'],low:['window'],roof:0,porch:0,mural:.3,tree:.4,litter:1.1,lots:.02}),
 stone:st({walls:[['schist',8],['stucco',1.4],['painted',.8]],up:['window','pediwindow'],low:['window'],roof:.82,dormer:1,porch:.45,mural:.01,tree:2.2,litter:.12,lots:0,crowd:[[EVERY,4],[BLACK,2],[OFFICE,1]],busy:.7}),
 germantown:st({walls:[['schist',5],['red',3],['stucco',2]],up:['window'],low:['window'],roof:.5,dormer:1,porch:.5,mural:.12,tree:1.6,litter:.8,lots:.05,crowd:[[BLACK,6],[EVERY,1.6],[MUSLIM,.6]]}),
 manayunk:st({walls:[['schist',3],['siding',3],['red',3],['painted',1.6]],up:['window'],low:['window'],roof:.3,porch:.25,mural:.04,tree:1,litter:.4,lots:.01,crowd:[[EVERY,5],[STUDENT,2]]}),
 twins:st({walls:[['red',4],['tan',3],['siding',2],['stucco',1.4]],up:['window'],low:['window'],roof:.35,porch:.4,mural:.01,tree:1.4,litter:.3,lots:0,crowd:[[EVERY,4],[BLACK,1.6],[ASIAN,1.2],[LATIN,1.2]],busy:.75}),
 industrial:st({walls:[['metal',4],['concrete',3],['tan',2]],up:['window'],low:['window'],roof:0,porch:0,mural:.02,tree:.3,litter:1.1,lots:0,crowd:[[WORKERS,3],[EVERY,2]],busy:.6})};
export const pick=(w,r)=>{let t=0;for(const[,k]of w)t+=k;r*=t;for(const[v,k]of w)if((r-=k)<0)return v;return w[0][0]};
export const LISTS={BLACK,LATIN,ASIAN};
export function castFor(x,z,spot){const s=hoodAt(x,z).s,r=Math.random();if(spot==='alley')return ROUGH[Math.random()*ROUGH.length|0];if(r<.035)return COPS[Math.random()*2|0];if(r<.06)return WORKERS[Math.random()*2|0];const l=pick(s.crowd,Math.random());return l[Math.random()*l.length|0]}
