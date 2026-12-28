// Flag atlas: 8x4 cells of 256x192. Country art: flag-icons (MIT). PHL and PA drawn here.
const {chromium}=require('playwright'),fs=require('fs'),S=__dirname;
const L=['us','PHL','PA','it','ie','pl','pr','fr','de','gb','gr','ua','cn','vn','jm','ng','in','kr','mx','br','il','se','jp','ca','cu','do','ht','lr','ph','za','es','pt'];
const svg=b=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480">${b}</svg>`;
// square-rigged ship about 80 wide, 70 tall, centred on 0,0
const ship=(hull,sail)=>`<g stroke-linejoin="round"><path fill="none" stroke="${hull}" stroke-width="3.5" d="M-20 18v-48M2 18v-56M24 18v-46M34 16l16-10"/><g fill="${sail}" stroke="${hull}" stroke-width="1.2"><path d="M-30-8q10-4 20 0l2 20q-12-4-24 0zM-28-26q8-3 16 0l2 15q-10-3-20 0zM-9-10q11-4 22 0l2 22q-13-4-26 0zM-7-32q9-3 18 0l2 19q-11-3-22 0zM15-8q9-4 18 0l2 20q-11-4-22 0zM17-25q7-3 14 0l2 14q-9-3-18 0z"/></g><path fill="${hull}" d="M-42 12l12 5h54l18-6-10 20h-62z"/><path fill="#d8342c" d="M2-38l13 4-13 5z"/></g>`;
// plough facing left
const plough=c=>`<g fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M-40-2q22-10 44 4L40-16M4 2l26 6 14-10"/><path fill="${c}" stroke-width="2" d="M-18 18L8-4 16 14z"/><path stroke-width="3" d="M-34-3v10"/></g>`;
const sheaf=(x,y)=>`<g transform="translate(${x} ${y})" fill="#f6c52c" stroke="#8a5a10" stroke-width="1.4"><path d="M-6 2L-16-20q4-10 8-2 2-14 8-4 6-10 8 4 4-8 8 2L6 2l7 18H-13z"/><path fill="#b3261e" d="M-8-1H8v6H-8z"/></g>`;

/* ---- Philadelphia ---- */
const woman=(robe,over,hair)=>`<g stroke="#3a2614" stroke-width="2.2" stroke-linejoin="round">
<path fill="${robe}" d="M-17 48Q-20 84-26 112-34 170-32 214H26Q30 160 18 108L17 48Q0 38-17 48z"/>
<path fill="${over}" d="M-17 50Q4 74 17 104L24 140Q-4 128-26 158L-30 190Q-46 130-22 92z"/>
<path fill="none" d="M-12 160l-4 50M4 150l2 60M16 146l4 60"/>
<path fill="#efc6a0" d="M12 48q18 4 34 22l-7 8Q24 68 12 66zM-5 30H6V46H-5z"/>
<ellipse cx="1" cy="21" rx="11" ry="14" fill="#efc6a0"/><path fill="${hair}" d="M9 12Q2 0-9 7-18 16-12 34-4 28-4 16 4 16 9 12z"/></g>`;
const phl=svg(`<path fill="#1f86d0" d="M0 0h640v480H0z"/><path fill="#fcc917" d="M213.3 0h213.4v480H213.3z"/>
<g transform="translate(320 246) scale(1.0)">
<g transform="translate(-72 -78)">${woman('#fff','#7d3c98','#6b3d1a')}<path fill="#f7f1dc" stroke="#3a2614" stroke-width="2" d="M-30 92l18-6 8 28-18 6z"/></g>
<g transform="translate(72 -78) scale(-1 1)">${woman('#fff','#2e8b45','#9a5b1f')}
 <path fill="#d98a1e" stroke="#3a2614" stroke-width="2" d="M-32 74Q-14 104 8 116-14 122-34 98z"/><g stroke="#3a2614"><circle cx="-34" cy="74" r="6.5" fill="#d8342c"/><circle cx="-25" cy="70" r="6.5" fill="#7bb23a"/><circle cx="-36" cy="85" r="6" fill="#8e3fa8"/></g></g>
<path fill="#1f86d0" stroke="#3a2614" stroke-width="3.5" d="M-45-52H45V38Q45 84 0 112-45 84-45 38z"/>
<path fill="#fcc917" stroke="#3a2614" stroke-width="2.5" d="M-45 2H45V24H-45z"/>
<g transform="translate(0 -26) scale(.86)">${plough('#fff3cf')}</g>
<g transform="translate(-1 62) scale(.74 .8)">${ship('#40230e','#fff')}</g>
<path fill="#fcc917" stroke="#3a2614" stroke-width="2" d="M-34-64H34V-54H-34z"/><path stroke="#1f86d0" stroke-width="5" stroke-dasharray="9 9" d="M-31-59H33"/>
<path fill="none" stroke="#3a2614" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" d="M-16-70L22-88 4-122"/><path fill="none" stroke="#efc6a0" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" d="M-16-70L22-88 4-122"/>
<g fill="none" stroke="#3a2614" stroke-width="3"><path stroke-width="4.5" d="M-34-137H38M2-146V-122"/><path d="M-34-137l-12 28M-34-137l12 28M38-137l-12 28M38-137l12 28"/><path fill="#c98a12" d="M-49-109h30q-15 16-30 0zM23-109h30q-15 16-30 0z"/></g>
<path fill="#e8dcb4" stroke="#3a2614" stroke-width="2.5" d="M-100 138l-6 34 18-6V148zM100 138l6 34-18-6V148z"/>
<path fill="#fffbe9" stroke="#3a2614" stroke-width="2.5" d="M-94 128Q0 172 94 128V156Q0 200-94 156z"/>
<path id="m" fill="none" d="M-90 151Q0 193 90 151"/><text font-family="Liberation Sans,Arial,sans-serif" font-weight="700" font-size="16.5" fill="#2a1a0c" text-anchor="middle"><textPath href="#m" startOffset="50%" textLength="176" lengthAdjust="spacingAndGlyphs">PHILADELPHIA MANETO</textPath></text>
</g>`);

/* ---- Pennsylvania ---- */
// rearing horse looking right, box about 130 x 260; first pass is a pale outline so black reads on blue
const hs=(c,g)=>`<g fill="${c}" stroke="${c}" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="${2+g}" d="M20 172Q18 132 44 112 58 96 62 72 64 34 88 18L92 4 99 17Q112 26 119 41L130 54Q132 64 121 65 106 60 98 53 102 76 108 92 112 122 88 140 78 158 78 176 70 200 46 200 24 196 20 172z"/>
<path fill="none" stroke-width="${15+g}" d="M94 104L124 92 M96 122L126 128M34 178L30 206M62 182L70 206"/><path fill="none" stroke-width="${10+g}" d="M124 92L132 112M126 128L128 148M30 206L46 226 36 250M70 206L84 226 76 250"/>
<path stroke-width="${3+g}" d="M36 250l12 5H30zM76 250l12 5H70zM132 112l5 9h-10zM128 148l5 9h-10z"/>
<path stroke-width="${2+g}" d="M24 160Q-4 168 2 204 6 228-6 246 22 236 18 206 16 188 28 178z"/></g>`;
const horse=hs('#e9edf5',5)+hs('#0b0b0d',0)+`<g fill="none" stroke-linecap="round"><path stroke="#4b5260" stroke-width="3" d="M84 22Q68 42 68 74M34 140Q46 122 58 116M86 130Q78 146 74 160"/><path stroke="#d9a520" stroke-width="6" d="M62 84Q78 108 104 92"/><path stroke="#c8202a" stroke-width="3.5" d="M119 43L108 59M113 50L90 41 95 20"/><circle cx="106" cy="32" r="2.4" fill="#fff" stroke="none"/></g>`;
const wing='<path d="M4 6Q-24-34-86-44L-74-32-92-28-74-19-88-12-66-6-76 4-52 4-58 15-36 10-34 22-6 26z"/>';
const eagle=`<g stroke="#4a2c08" stroke-width="2.4" stroke-linejoin="round" fill="#b9791f">${wing}<g transform="scale(-1 1)">${wing}</g><path fill="none" stroke="#f0c35a" stroke-width="3" d="M-14-2Q-34-22-66-30M-14 8Q-32-4-54-12M14-2Q34-22 66-30M14 8Q32-4 54-12"/>
<path fill="#8c5613" d="M-14 0Q0-14 14 0 18 24 8 38L14 52H-14L-8 38Q-18 24-14 0z"/><path fill="#fff" d="M-9-2Q-10-26 4-28 16-26 13-16L24-10 10-8 9 0z"/><path fill="#f6b81c" d="M13-18q12 0 12 11l-13-3z"/><circle cx="7" cy="-19" r="2" fill="#000" stroke="none"/></g>`;
const pa=svg(`<path fill="#0d3a8f" d="M0 0h640v480H0z"/>
<g transform="translate(320 248)">
<path fill="none" stroke="#d9a520" stroke-width="7" stroke-linecap="round" d="M-190 128Q-120 104-60 126 0 146 60 126 120 104 190 128M-190 128q-18-4-14-20M190 128q18-4 14-20"/>
<g transform="translate(-200 -136)">${horse}</g><g transform="translate(200 -136) scale(-1 1)">${horse}</g>
<path fill="#f4c430" stroke="#5a3a08" stroke-width="3" d="M-68-90Q-50-104 0-94 50-104 68-90L66 38Q60 92 0 122-60 92-66 38z"/>
<clipPath id="c"><path d="M-59-83Q-40-92 0-85 40-92 59-83L57 38Q50 84 0 111-50 84-57 38z"/></clipPath>
<g clip-path="url(#c)"><path fill="#8ecbf0" d="M-70-100H70V-14H-70z"/><path fill="#2a6fb8" d="M-70-32q12-7 24 0t24 0 24 0 24 0 24 0 24 0V-12H-70z"/><path fill="#f8c62a" d="M-70-14H70V34H-70z"/><path fill="#2f8f46" d="M-70 34H70V130H-70z"/><path fill="none" stroke="#5a3a08" stroke-width="3" d="M-70-14H70M-70 34H70"/></g>
<g transform="translate(-1 -50) scale(.9 .84)">${ship('#40230e','#fff')}</g><g transform="translate(0 10) scale(.95)">${plough('#8f2015')}</g>
${sheaf(-28,60)}${sheaf(28,60)}${sheaf(0,82)}
<g transform="translate(0 -144) scale(1.05)">${eagle}</g>
<path fill="#8e1420" stroke="#f2d9a0" stroke-width="2" d="M-184 128l-30 44 34-6 2-18zM184 128l30 44-34-6-2-18z"/>
<path fill="#d0202e" stroke="#f2d9a0" stroke-width="3" d="M-192 126Q-90 168 0 156 90 168 192 126V160Q90 204 0 192-90 204-192 160z"/>
<path id="r" fill="none" d="M-186 152Q-90 193 0 182 90 193 186 152"/><text font-family="Liberation Sans,Arial,sans-serif" font-weight="700" font-size="23" fill="#fff" text-anchor="middle"><textPath href="#r" startOffset="50%" textLength="364" lengthAdjust="spacingAndGlyphs">VIRTUE LIBERTY AND INDEPENDENCE</textPath></text>
</g>`);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2048,height:768}}),
 u=s=>'data:image/svg+xml;base64,'+Buffer.from(s).toString('base64'),src=k=>u(k==='PHL'?phl:k==='PA'?pa:fs.readFileSync(S+'/flg/package/flags/4x3/'+k+'.svg'));
 await p.setContent('<body style="margin:0;display:grid;grid-template-columns:repeat(8,256px);grid-auto-rows:192px">'+L.map(k=>`<img src="${src(k)}" style="width:256px;height:192px;display:block">`).join(''));
 await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));
 await p.screenshot({path:S+'/game3d/m/flags.png'});
 await p.setViewportSize({width:1600,height:600});await p.setContent(`<body style="margin:0;display:flex"><img src="${u(phl)}" width=800><img src="${u(pa)}" width=800>`);
 await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));await p.screenshot({path:S+'/flags_big.png'});await b.close()})();
