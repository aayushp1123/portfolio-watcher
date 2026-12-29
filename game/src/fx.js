// The graphics engine: shader upgrades, sky, water, volumetrics, reflections, motion blur, bloom and flare.
import * as THREE from 'three';
export const coarse=matchMedia('(pointer:coarse)').matches;
// every effect can be switched on its own
export const FX={ao:true,shafts:true,fog:true,clouds:true,air:true,planar:!coarse,ssr:!coarse,blur:!coarse,bloom:true,flare:true,rooms:true,particles:true,displace:!coarse,birds:true,occlude:true,near:!coarse,depth:!coarse,mirror:true,blood:true};
export const LABEL={ao:'Ambient occlusion',shafts:'Light shafts',fog:'Volumetric fog and lamp glow',clouds:'Volumetric clouds',air:'Atmosphere haze',planar:'River reflections',ssr:'Wet street reflections',blur:'Motion blur (moving things only)',bloom:'HDR bloom',flare:'Lens flare',rooms:'Rooms behind windows',particles:'Particles',displace:'Raised cobblestones',birds:'Bird flocks',occlude:'Skip blocks hidden behind buildings (faster)',near:'Full stonework further away',depth:'Deep surfaces (bricks, roads, stone)',mirror:'Street reflections in paint and glass',blood:'Blood'};
const v2=(a=0,b=0)=>new THREE.Vector2(a,b),v3=(a=0,b=0,c=0)=>new THREE.Vector3(a,b,c);
export const U={uGrade:{value:new THREE.Vector4(.74,1.12,.26,.75)},uTime:{value:0},uNight:{value:0},uWet:{value:.18},uRain:{value:0},uSun:{value:v3(0,1,0)},uSunCol:{value:new THREE.Color(1,1,1)},uCam:{value:v3()},tPrev:{value:null},uRes:{value:v2(1,1)},tDome:{value:null},tDome2:{value:null},uFade:{value:0},tRipple:{value:null},tNoise:{value:null},uRooms:{value:1},uCube:{value:null},uMir:{value:0},uRm:{value:Array.from({length:4},()=>new THREE.Vector4())},uRr:{value:Array.from({length:4},()=>new THREE.Vector2(1,0))}};
U.trueSun=v3(0,1,0);
/* ================= shader library patches: soft shadows, skin, leaves ================= */
const IGN='float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}\n';
export function patchShaders(){
 const C=THREE.ShaderChunk;const s=C.shadowmap_pars_fragment,a=s.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )'),b=s.indexOf('#elif defined( SHADOWMAP_TYPE_VSM )');
 // contact-hardening shadows: sharp at the feet, softer further from whatever casts them
 if(a>0&&b>a)C.shadowmap_pars_fragment=s.slice(0,a)+`#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
   vec2 ts=vec2(1.)/shadowMapSize;float rn=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831853,zb=0.,nb=0.;
   for(int i=0;i<7;i++){float r=sqrt((float(i)+.5)/7.)*7.,t=float(i)*2.3999632+rn;float d=unpackRGBAToDepth(texture2D(shadowMap,shadowCoord.xy+vec2(cos(t),sin(t))*r*ts));if(d<shadowCoord.z-.0004){zb+=d;nb+=1.;}}
   if(nb>.5){float pen=clamp((shadowCoord.z-zb/nb)*150.,1.1,8.),l=0.;for(int i=0;i<14;i++){float r=sqrt((float(i)+.5)/14.)*pen,t=float(i)*2.3999632+rn;l+=texture2DCompare(shadowMap,shadowCoord.xy+vec2(cos(t),sin(t))*r*ts,shadowCoord.z);}shadow=l/14.;}
  `+s.slice(b);
 // sky fill kept well under the sun, so shade reads as shade
 C.envmap_physical_pars_fragment=C.envmap_physical_pars_fragment.replace('return PI * envMapColor.rgb * envMapIntensity;','return PI * envMapColor.rgb * envMapIntensity * .95;');
 // light passing through skin and leaves
 C.lights_physical_pars_fragment=C.lights_physical_pars_fragment.replace('reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );',`
  #if defined(SKIN)
   float nl_=dot(geometryNormal,directLight.direction);vec3 wr=vec3(.42,.16,.09);vec3 sss=max((nl_+wr)/(1.+wr),0.);sss*=sss*.35+.65;
   float thru=pow(saturate(dot(geometryViewDir,-directLight.direction)),5.)*.35;
   reflectedLight.directDiffuse+=(sss+thru*vec3(1.,.22,.1))*directLight.color*BRDF_Lambert(material.diffuseColor);
  #elif defined(LEAF)
   float back_=saturate(-dot(geometryNormal,directLight.direction));float glow_=pow(saturate(dot(geometryViewDir,-directLight.direction)),3.);
   reflectedLight.directDiffuse+=(irradiance+directLight.color*vec3(1.05,1.15,.35)*(back_*.75+glow_*.8))*BRDF_Lambert(material.diffuseColor);
  #else
   reflectedLight.directDiffuse+=irradiance*BRDF_Lambert(material.diffuseColor);
  #endif`)}
const hook=(m,key,fn)=>{const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old?.call(m,s,r);fn(s)};const k=(m.userData.key||'')+key;m.userData.key=k;m.customProgramCacheKey=()=>k;m.needsUpdate=true;return m};
export const skin=m=>{m.defines={...m.defines,SKIN:''};m.needsUpdate=true;return m};
export function leafy(m){m.defines={...m.defines,LEAF:''};return hook(m,'leaf',s=>{s.uniforms.uTime=U.uTime;s.vertexShader='uniform float uTime;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
 #ifdef USE_INSTANCING
 float ph=instanceMatrix[3].x*.31+instanceMatrix[3].z*.27;
 #else
 float ph=0.;
 #endif
 float g=sin(uTime*.9+ph)*.5+sin(uTime*2.3+ph*1.7+position.x*2.)*.25;transformed+=vec3(g*.05+sin(uTime*5.+position.y*9.+ph)*.015,0.,g*.035+cos(uTime*4.3+position.x*8.)*.015)*max(0.,position.y-2.)*.4;`)})}
export function flakes(m){return hook(m,'flake',s=>{s.vertexShader='varying vec3 vFl;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvFl=position;');
 s.fragmentShader='varying vec3 vFl;\nvec3 fh(vec3 p){p=fract(p*vec3(.1031,.103,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx)-.5;}\n'+s.fragmentShader.replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nfloat fd=1.-smoothstep(1.5,7.,length(vViewPosition));normal=normalize(normal+fh(floor(vFl*420.))*.07*fd);')})}
/* real surface depth: each pixel walks into a height map, so joints and stones sink and slide correctly as you move */
export const DEPTH={value:1};
export function deep(m,height,cm,range=26){return hook(m,'deep',s=>{s.uniforms.tH={value:height};s.uniforms.uDeep=DEPTH;const C=THREE.ShaderChunk,sw=k=>C[k].replace(/v(Map|NormalMap|EmissiveMap|RoughnessMap|BumpMap)Uv/g,'pUv');
 s.fragmentShader='uniform sampler2D tH;uniform float uDeep;vec2 pUv;float pH;\n'+s.fragmentShader.replace('#include <map_fragment>',`{vec3 P=-vViewPosition,V=normalize(vViewPosition),dp1=dFdx(P),dp2=dFdy(P),N=normalize(cross(dp1,dp2));if(dot(N,V)<0.)N=-N;vec2 d1=dFdx(vMapUv),d2=dFdy(vMapUv);vec3 r1=cross(dp2,N),r2=cross(N,dp1);float det=dot(dp1,r1),L=length(vViewPosition),fade=(1.-smoothstep(${(range*.5).toFixed(1)},${range.toFixed(1)},L))*uDeep;pUv=vMapUv;pH=1.;
  if(fade>.01&&abs(det)>1e-9){vec3 gu=(r1*d1.x+r2*d2.x)/det,gv=(r1*d1.y+r2*d2.y)/det;float nv=max(dot(N,V),.16);vec2 stp=-vec2(dot(V,gu),dot(V,gv))/nv*${(cm/100).toFixed(4)}*fade;int n=int(mix(18.,8.,nv));float dl=1./float(n),h=0.,z=0.,pz=0.,ph=1.;vec2 u=vMapUv;for(int i=0;i<18;i++){if(i>=n)break;h=1.-textureGrad(tH,u,d1,d2).r;if(z>=h)break;pz=z;ph=h;z+=dl;u+=stp*dl;}float k=(ph-pz)/max(1e-4,(ph-pz)+(z-h));pUv=mix(u-stp*dl,u,clamp(k,0.,1.));if(z==0.)pUv=vMapUv;pH=textureGrad(tH,pUv,d1,d2).r;}}
 `+sw('map_fragment')+`\ndiffuseColor.rgb*=mix(1.,.52+.55*pH,clamp(uDeep*(1.-smoothstep(${(range*.5).toFixed(1)},${range.toFixed(1)},length(vViewPosition))),0.,1.));`).replace('#include <normal_fragment_maps>',sw('normal_fragment_maps')).replace('#include <emissivemap_fragment>',sw('emissivemap_fragment'))})}
const PUDDLE=`float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+1.),f.x),f.y);}
float puddle(vec2 w,float wet){float n=vn(w*.23)*.65+vn(w*.9)*.27+vn(w*3.1)*.08;return smoothstep(.80-wet*.36,.86-wet*.30,n);}\n`;
/* the ground is never one even colour: broad fading, darker trodden patches and small stains, laid out in world space */
export function worn(m,tint='#8f7a5a',amt=.3,stain=.2){const c=new THREE.Color(tint);return hook(m,'worn'+tint+amt+stain,s=>{s.vertexShader='varying vec3 vWn;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvWn=(modelMatrix*vec4(position,1.)).xyz;');
 s.fragmentShader='varying vec3 vWn;\nfloat wh_(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}\nfloat wn_(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(wh_(i),wh_(i+vec2(1,0)),f.x),mix(wh_(i+vec2(0,1)),wh_(i+1.),f.x),f.y);}\n'+s.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
 {vec2 w=vWn.xz;float a=wn_(w*.031)*.6+wn_(w*.11+7.)*.4,b=wn_(w*.42+3.)*.6+wn_(w*1.3)*.4,k=smoothstep(.70,.86,wn_(w*.55+19.)*.7+wn_(w*2.1)*.3);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(${c.r.toFixed(3)},${c.g.toFixed(3)},${c.b.toFixed(3)})*dot(diffuseColor.rgb,vec3(.4,.5,.1))*3.2,smoothstep(.35,.75,a)*${amt.toFixed(2)});diffuseColor.rgb*=.80+.40*b;diffuseColor.rgb*=1.-k*${stain.toFixed(2)};}`)})}
export function wettable(m){return hook(m,'wet',s=>{for(const k of['uWet','uRain','uTime','tRipple'])s.uniforms[k]=U[k];
 s.vertexShader='varying vec3 vWet;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvWet=(modelMatrix*vec4(position,1.)).xyz;');
 s.fragmentShader='varying vec3 vWet;uniform float uWet,uRain,uTime;uniform sampler2D tRipple;\n'+PUDDLE+s.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
 float pud=puddle(vWet.xz,uWet),damp=max(pud,uRain*.75);roughnessFactor=mix(roughnessFactor,mix(.38,.05,pud),damp);diffuseColor.rgb*=1.-.5*damp;`).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 {vec3 up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);vec3 rp=texture2D(tRipple,vWet.xz*.35+uTime*.03).xyz*2.-1.;vec2 rg=vec2(0.);
 if(uRain>.05)for(int i=0;i<2;i++){vec2 q=vWet.xz*(2.2+float(i))+float(i)*7.3,c=floor(q);float t=fract(uTime*1.3+h21(c));vec2 d=fract(q)-.5-(vec2(h21(c+3.),h21(c+9.))-.5)*.5;float r=length(d);rg+=normalize(d+1e-4)*sin((r-t*.5)*48.)*smoothstep(.09,.0,abs(r-t*.5))*(1.-t);}
 vec3 wn=normalize(up+(viewMatrix*vec4(rp.x*.02+rg.x*.3*uRain,0.,rp.y*.02+rg.y*.3*uRain,0.)).xyz);normal=normalize(mix(normal,wn,pud*.96));}`)})}
/* ================= interior mapping: rooms behind flat glass ================= */
const ROOM=`float rh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 room(vec3 p,vec3 d,vec2 id,float night,float px){ id=mod(id,71.)+.5;d+=vec3(lessThan(abs(d),vec3(1e-4)))*1e-4;float fine=1.-smoothstep(.02,.07,px); // p on the glass; the room is 2.6 wide, 3 high, 3.8 deep behind it
 vec3 lo=vec3(-1.3,-1.45,-3.8),hi=vec3(1.3,1.5,0.);vec3 t3=(mix(lo,hi,step(0.,d))-p)/d;float t=min(t3.x,min(t3.y,t3.z));vec3 q=p+d*t;
 float s1=rh(id),s2=rh(id+17.),s3=rh(id+31.);vec3 wall=mix(vec3(.62,.55,.45),mix(vec3(.42,.5,.52),vec3(.6,.42,.36),s2),step(.35,s1)),c;
 if(t3.y<=t3.x&&t3.y<=t3.z){c=d.y>0.?vec3(.78,.76,.72):mix(vec3(.3,.19,.11),vec3(.35,.33,.31),step(.6,s3))*(.98-fine*.13+fine*.15*step(.12,fract(q.x*5.)));if(d.y>0.)c+=vec3(1.,.85,.6)*smoothstep(.5,.2,length(q.xz-vec2(0.,-1.9)))*2.*night;}
 else{c=wall;if(t3.z<=t3.x&&fine>.3){vec2 f=abs(q.xy-vec2(s2-.5,.25))-vec2(.45,.32);if(max(f.x,f.y)<0.)c=max(f.x,f.y)>-.05?vec3(.12,.08,.05):mix(vec3(.25,.35,.45),vec3(.7,.5,.3),rh(id+floor(q.xy*9.)));vec2 dr=abs(q.xy-vec2((s3-.5)*1.8,-.45))-vec2(.42,1.);if(s1>.6&&max(dr.x,dr.y)<0.)c=vec3(.28,.2,.14);}}
 float zp=-1.6-s2,tf=(zp-p.z)/d.z;if(tf>0.&&tf<t){vec3 f=p+d*tf;float x=f.x-(s3-.5)*1.1,lx=f.x+1.05*sign(s3-.5);float sofa=step(abs(x),.85)*step(f.y,-.75)+step(abs(abs(x)-.78),.12)*step(f.y,-.55);float lampS=step(abs(lx),.03)*step(f.y,-.1)+step(abs(lx),.2)*step(abs(f.y-.08),.17);
  if(sofa>0.){c=mix(vec3(.25,.13,.12),vec3(.15,.2,.28),s1);q=f;}else if(lampS>0.){c=vec3(1.,.8,.5)*(.5+2.*night);q=f;}}
 float on=step(.5,s3),tv=step(.9,s2),fall=exp(q.z*.35);vec3 day=c*(.12+.34*fall),lit=c*(tv>.5?vec3(.35,.5,1.):vec3(1.,.68,.36))*(1.25-.12*length(q-vec3(0.,1.2,-1.9)));
 vec3 r=day*(1.-night*.97)+lit*on*(night*1.5+.10);vec3 cloth=mix(vec3(.75,.7,.6),vec3(.5,.2,.18),step(.75,s2));
 if(s1>.25&&abs(p.x)>.36+.2*s2)r=cloth*(.75+.25*fine*sin(p.x*70.))*(.16*(1.-night*.95)+on*night*.7);
 if(s1<.5&&p.y>.9-s2*1.1)r=vec3(.8,.77,.7)*(.9-fine*.2+.3*fine*step(.3,fract(p.y*14.)))*(.18*(1.-night*.95)+on*night*.8);
 vec3 avg=mix(vec3(.10,.09,.07)*(1.-night),mix(vec3(.55,.38,.2),vec3(.3,.4,.6),step(.9,s2))*on*night,night);
 return min(mix(r,avg,smoothstep(.06,.3,px)),vec3(2.6));}\n`;
export function roomGlass(){const m=new THREE.MeshStandardMaterial({color:'#05070a',roughness:.05,metalness:0,envMapIntensity:1.15});m.userData.keep=true;
 return hook(m,'room',s=>{for(const k of['uNight','uRooms'])s.uniforms[k]=U[k];
  s.vertexShader='varying vec3 vRp,vRc;flat varying vec2 vRs;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  mat4 wm_=modelMatrix;
  #ifdef USE_INSTANCING
  wm_=modelMatrix*instanceMatrix;
  #endif
  vRp=position;vRc=(inverse(wm_)*vec4(cameraPosition,1.)).xyz;vRs=mod(floor(wm_[3].xz*3.+.5),61.)+floor(wm_[3].y*2.);`);
  s.fragmentShader='varying vec3 vRp,vRc;flat varying vec2 vRs;uniform float uNight,uRooms;\n'+ROOM+s.fragmentShader.replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\nif(uRooms>.5&&vRc.z>0.)totalEmissiveRadiance+=room(vec3(vRp.xy,0.),normalize(vec3(vRp.xy,0.)-vRc),vRs,uNight,length(fwidth(vRp.xy)));')})}
/* things that sit behind the wall line: drawn only where the eye passes through the opening, at true depth */
export function behind(m,kind){m.userData.keep=true;return hook(m,'behind'+kind,s=>{for(const k of['uNight','uRooms','uSun','uSunCol'])s.uniforms[k]=U[k];
 s.vertexShader='varying vec3 vBp,vBv,vBs;flat varying vec3 vBc;flat varying vec2 vBz;flat varying float vBi;varying vec2 vBl;uniform vec3 uSun;\n'+(kind==='room'?'attribute vec2 uv;\n':'').replace('attribute vec2 uv;\n','')+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
 mat4 bw_=modelMatrix;
 #ifdef USE_INSTANCING
 bw_=modelMatrix*instanceMatrix;
 #endif
 {mat3 bm_=mat3(bw_);vec3 bs_=vec3(dot(bm_[0],bm_[0]),dot(bm_[1],bm_[1]),dot(bm_[2],bm_[2]));vBc=((cameraPosition-bw_[3].xyz)*bm_)/bs_;vBs=(uSun*bm_)/bs_;vBz=vec2(projectionMatrix[2][2],projectionMatrix[3][2]);vec3 q_=fract(bw_[3].xyz*vec3(.1931,.3717,.2473));q_+=dot(q_,q_.yzx+19.19);vBi=fract((q_.x+q_.y)*q_.z);vBp=position;}
 ${kind==='room'?'float va_=floor(uv.x/2.+.0005);vBl=vec2(uv.x-2.*va_,uv.y);':'vBl=vec2(1.);'}`).replace('#include <project_vertex>','#include <project_vertex>\nvBv=mvPosition.xyz;')
  .replace('#include <shadowmap_vertex>','#if defined(USE_SHADOWMAP)||defined(USE_ENVMAP)\nworldPosition=bw_*vec4(position.xy,.03,1.);\n#endif\n#include <shadowmap_vertex>');
 s.fragmentShader='varying vec3 vBp,vBv,vBs;flat varying vec3 vBc;flat varying vec2 vBz;flat varying float vBi;varying vec2 vBl;uniform float uNight,uRooms;uniform vec3 uSunCol;\n'+s.fragmentShader.replace('void main() {',`void main() {
 if(vBc.z<=.02)discard;float bt_=vBc.z/(vBc.z-vBp.z);vec3 bh_=mix(vBc,vBp,bt_);if(vBp.z<-.0005&&(abs(bh_.x)>.585||abs(bh_.y)>.875))discard;
 {float d_=length(vBp-bh_),far_=d_<.35?d_*1.6:.56+.44*min(1.,(d_-.35)/6.),z_=vBv.z*min(bt_,1.)+(.045+.002*length(vBv))*(1.-far_)+.006;z_=min(z_,-.06);gl_FragDepth=.5-.5*(vBz.x*z_+vBz.y)/z_;}`)
  .replace('#include <lights_fragment_end>',`#include <lights_fragment_end>\n{float k_=-vBp.z/max(vBs.z,.02);vec2 l_=vBp.xy+vBs.xy*k_;float s_=vBs.z>0.?smoothstep(.60,.57,abs(l_.x))*smoothstep(.89,.85,abs(l_.y)):0.;reflectedLight.directDiffuse*=s_;reflectedLight.directSpecular*=s_;}`)
  .replace('#include <opaque_fragment>',kind==='room'?`{float on_=step(.42,fract(vBi*37.7));vec3 sky_=vec3(.55,.62,.74)*.55+uSunCol*.16;outgoingLight=diffuseColor.rgb*(sky_*(.16+.95*vBl.x)*(1.-uNight*.985)+vec3(1.,.66,.34)*vBl.y*on_*(1.7*uNight+.16));}\n#include <opaque_fragment>`:kind==='glass'?`{vec3 v_=normalize(vBv);float f_=pow(1.-abs(dot(v_,normal)),4.);diffuseColor.a=clamp(.07+.75*f_,0.,.85);}\n#include <opaque_fragment>`:'#include <opaque_fragment>')})}
export function roomTower(m){return hook(m,'tower',s=>{for(const k of['uNight','uRooms'])s.uniforms[k]=U[k];
 s.vertexShader='varying vec3 vTw,vTn;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvTw=(modelMatrix*vec4(position,1.)).xyz-cameraPosition;vTn=inverseTransformDirection(normalMatrix*objectNormal,viewMatrix);');
 s.fragmentShader='varying vec3 vTw,vTn;uniform float uNight,uRooms;\n'+ROOM+s.fragmentShader.replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
 {vec2 cu=vMapUv,f=fract(cu);vec3 dir=normalize(vTw),N=normalize(vTn);if(dot(N,dir)>0.)N=-N;vec3 T=normalize(cross(vec3(0.,1.,0.),N));float sg=sign(dFdx(cu.x)*dot(dFdx(vTw),T)+dFdy(cu.x)*dot(dFdy(vTw),T));
 vec2 w_=fwidth(cu)*.75+1e-4,e_=smoothstep(vec2(.05)-w_,vec2(.05)+w_,f)*smoothstep(vec2(.05)-w_,vec2(.05)+w_,1.-f);float pane_=e_.x*e_.y,fade=(1.-smoothstep(120.,260.,length(vTw)))*pane_;
 if(uRooms>.5&&fade>.01&&abs(N.y)<.5){vec3 p=vec3((f.x-.5)*2.6*sg,(f.y-.5)*2.95,0.),d=vec3(dot(dir,T),dir.y,dot(dir,N));vec3 r=room(p,d,floor(cu),uNight,length(w_)*4.);diffuseColor.rgb*=1.-.75*fade;totalEmissiveRadiance=mix(totalEmissiveRadiance,r,fade);}}`)})}
/* clear glass that bends whatever is behind it, using the previous frame */
export function refractive(tint='#dff2f2',bend=.06){const m=new THREE.MeshStandardMaterial({color:'#000',roughness:.03,metalness:0,envMapIntensity:1.4});m.userData.keep=m.userData.glass=true;m.depthWrite=false;m.side=THREE.DoubleSide;const tc={value:new THREE.Color(tint)},amt={value:bend};
 return hook(m,'refr',s=>{s.uniforms.tPrev=U.tPrev;s.uniforms.uRes=U.uRes;s.uniforms.uTint=tc;s.uniforms.uAmt=amt;s.fragmentShader='uniform sampler2D tPrev;uniform vec2 uRes;uniform vec3 uTint;uniform float uAmt;\n'+s.fragmentShader.replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
 {vec3 n=normalize(vNormal)*(gl_FrontFacing?1.:-1.);vec2 uv=gl_FragCoord.xy/uRes,o=n.xy*uAmt;vec3 c=vec3(texture2D(tPrev,uv-o*.94).r,texture2D(tPrev,uv-o).g,texture2D(tPrev,uv-o*1.06).b);totalEmissiveRadiance+=min(c,vec3(8.))*uTint;}`)})}
let CLEAR;export const clearGlass=()=>CLEAR||=refractive('#eef7f5',.010);
export const brushed=(c,r=.32)=>{const m=new THREE.MeshPhysicalMaterial({color:c,metalness:.95,roughness:r,anisotropy:.85,anisotropyRotation:Math.PI/2});m.userData.keep=m.userData.uv=true;return m};
/* the real street, mirrored: every surface that asks for it looks up a picture of its surroundings */
export function mirrored(m,f0=.05,rough=false){return hook(m,'mir'+f0+rough,s=>{s.uniforms.uCube=U.uCube;s.uniforms.uMir=U.uMir;s.fragmentShader='uniform samplerCube uCube;uniform float uMir;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`if(uMir>.5){vec3 vN=normalize(vNormal);
  #ifdef DOUBLE_SIDED
  if(!gl_FrontFacing)vN=-vN;
  #endif
  vec3 eV=normalize(vViewPosition);float nv_=clamp(dot(vN,eV),0.,1.);vec3 rw=inverseTransformDirection(reflect(-eV,vN),viewMatrix);${rough?'float gz_=1.-smoothstep(.12,.5,roughnessFactor),fr=(mix('+f0.toFixed(3)+',.75,metalnessFactor)+.6*pow(1.-nv_,5.))*gz_,lod_=roughnessFactor*9.;vec3 tint_=mix(vec3(1.),diffuseColor.rgb*1.3,metalnessFactor);':'float fr='+f0.toFixed(3)+'+(1.-'+f0.toFixed(3)+')*pow(1.-nv_,5.),lod_=0.;vec3 tint_=vec3(1.);'}
  vec3 rc=min(textureLod(uCube,rw,lod_).rgb,vec3(12.))*tint_;outgoingLight=outgoingLight*(1.-fr*.8)+rc*fr;
  #ifdef OPAQUE
  #else
  diffuseColor.a=max(diffuseColor.a,min(1.,fr+dot(rc*fr,vec3(.33))));
  #endif
 }
 #include <opaque_fragment>`)})}
export const coat=c=>{const m=mirrored(flakes(new THREE.MeshPhysicalMaterial({color:c,metalness:.45,roughness:.32,clearcoat:1,clearcoatRoughness:.05})),.06);m.userData.keep=true;return m};
export const boxUV=g=>{const p=g.attributes.position,n=g.attributes.normal,u=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i));u[i*2]=ax>.6?p.getZ(i):p.getX(i);u[i*2+1]=ay>.6?p.getZ(i):p.getY(i)}g.setAttribute('uv',new THREE.BufferAttribute(u,2));return g};
/* ================= sky: scattering plus ray-marched clouds, painted into a dome a slice at a time ================= */
const DOME=`vec2 domeUV(vec3 d){return vec2(atan(d.z,d.x)/6.2831853+.5,sqrt(clamp(d.y,0.,1.)));}\n`;
const FSV='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
const SKYF=`precision highp sampler3D;varying vec2 vUv;uniform vec3 uSun;uniform float uNight,uT,uCover;uniform sampler3D tNoise;
const vec3 BR=vec3(5.8e-6,13.5e-6,33.1e-6);const float BM=9e-6;
float ray(vec3 o,vec3 d,float r){float b=dot(o,d),c=dot(o,o)-r*r,h=b*b-c;return h<0.?-1.:-b+sqrt(h);}
vec3 air(vec3 d,vec3 s,out vec3 T){vec3 o=vec3(0.,6360200.,0.);float L=ray(o,d,6420000.)/12.;float mu=dot(d,s),pr=.0596831*(1.+mu*mu),g=.78,pm=.1193662*((1.-g*g)*(1.+mu*mu))/((2.+g*g)*pow(1.+g*g-2.*g*mu,1.5));vec3 R=vec3(0.),M=vec3(0.);float oR=0.,oM=0.;
 for(int i=0;i<12;i++){vec3 p=o+d*L*(float(i)+.5);float h=length(p)-6360000.;float hr=exp(-h/7994.)*L,hm=exp(-h/1200.)*L;oR+=hr;oM+=hm;float l=ray(p,s,6420000.)/6.,lr=0.,lm=0.;bool ok=true;for(int j=0;j<6;j++){vec3 q=p+s*l*(float(j)+.5);float hh=length(q)-6360000.;if(hh<0.){ok=false;break;}lr+=exp(-hh/7994.)*l;lm+=exp(-hh/1200.)*l;}
  if(ok){vec3 a=exp(-(BR*(oR+lr)+BM*1.1*(oM+lm)));R+=a*hr;M+=a*hm;}}
 T=exp(-(BR*oR+BM*1.1*oM));return 17.*(R*BR*pr+M*BM*pm);}
float dens(vec3 p,bool fine){float h=(p.y-1400.)/1500.;if(h<0.||h>1.)return 0.;vec3 q=p*vec3(1.,1.3,1.)/7600.+vec3(uT*.004,0.,uT*.0015);float b=texture(tNoise,q).r;float big=texture(tNoise,q*.23+.4).r;float d=b-(1.-uCover*(.55+big*.9));d*=smoothstep(0.,.12,h)*smoothstep(1.,.45,h);if(fine&&d>0.)d-=texture(tNoise,q*4.1).g*.13*(1.-d);return clamp(d*3.4,0.,1.);}
void main(){float az=(vUv.x-.5)*6.2831853,y=vUv.y*vUv.y;vec3 d=normalize(vec3(cos(az)*sqrt(1.-y*y),max(y,.0015),sin(az)*sqrt(1.-y*y)));vec3 s=normalize(uSun),T,sunT;vec3 col=air(d,s,T);air(normalize(vec3(s.x,max(s.y,.02),s.z)),s,sunT);
 vec3 nightC=mix(vec3(.020,.028,.055),vec3(.004,.007,.020),sqrt(y))+vec3(.055,.034,.018)*exp(-y*9.);col=mix(col,dot(col,vec3(.3,.5,.2))*vec3(.80,.98,1.24),(.30+.55*exp(-y*5.))*smoothstep(.12,.45,s.y));col+=nightC*uNight;
 vec3 sunC=sunT*9.*smoothstep(-.06,.08,s.y)+vec3(.035,.045,.07)*uNight;vec3 amb=air(vec3(0.,1.,0.),s,T)*1.5+vec3(.03,.028,.035)*uNight+vec3(.03);
 if(y>.035){float t0=1400./d.y,t1=2900./d.y,st=min((t1-t0)/34.,240.),tr=1.,j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);vec3 acc=vec3(0.);float mu=dot(d,s),ph=mix(.0796*(1.-.49)/pow(1.49-1.4*mu,1.5),.0796*(1.-.09)/pow(1.09+.6*mu,1.5),.35)*12.566,t=t0+st*j;
  for(int i=0;i<34;i++){vec3 p=d*t;float de=dens(p,true);if(de>.01){float od=0.;for(int k=1;k<=4;k++)od+=dens(p+s*float(k*k)*42.,k<3)*float(2*k-1)*42.;od*=.012;float bl=exp(-od)*.75+exp(-od*.25)*.25,pw=1.-exp(-od*2.-de*2.),hh=(p.y-1400.)/1500.;vec3 l=sunC*bl*ph*(.55+.45*pw)*.5+amb*(.75+.9*hh);float a=1.-exp(-de*st*.014);acc+=tr*a*l;tr*=1.-a;if(tr<.02)break;}t+=st;}
  col=mix(col,col*tr+acc,smoothstep(.035,.13,y));}
 gl_FragColor=vec4(col,1.);}`;
/* ================= post passes ================= */
const COMMON=`varying vec2 vUv;uniform sampler2D tDepth,tColor;uniform mat4 uIP,uCW,uVP;uniform vec3 uCam,uSun,uSunCol;uniform vec2 uPx;uniform float uTime,uNight,uWet,uRain;
vec3 wpos(vec2 uv,float d){vec4 p=uIP*vec4(vec3(uv,d)*2.-1.,1.);p.xyz/=p.w;return (uCW*vec4(p.xyz,1.)).xyz;}
vec3 vpos(vec2 uv){vec4 p=uIP*vec4(vec3(uv,texture2D(tDepth,uv).r)*2.-1.,1.);return p.xyz/p.w;}\n`+IGN+DOME+`uniform sampler2D tDome,tDome2;uniform float uFade;vec3 dome(vec3 d){d.y=max(d.y,.004);vec2 u=domeUV(normalize(d));return mix(textureLod(tDome,u,0.).rgb,textureLod(tDome2,u,0.).rgb,uFade);}\n`;
const AO=COMMON+`void main(){float d0=texture2D(tDepth,vUv).r;if(d0>=.99999){gl_FragColor=vec4(1.);return;}vec3 p=vpos(vUv);vec3 r=vpos(vUv+vec2(uPx.x,0.)),l=vpos(vUv-vec2(uPx.x,0.)),u=vpos(vUv+vec2(0.,uPx.y)),b=vpos(vUv-vec2(0.,uPx.y));vec3 dx=abs(r.z-p.z)<abs(l.z-p.z)?r-p:p-l,dy=abs(u.z-p.z)<abs(b.z-p.z)?u-p:p-b;vec3 n=normalize(cross(dx,dy));
 float R=.85,sc=min(R/max(-p.z,.4)*1.1,.2),rn=ign(gl_FragCoord.xy)*6.2831,o=0.,asp=uPx.x/uPx.y;
 for(int i=0;i<12;i++){float k=(float(i)+.5)/12.,t=float(i)*2.39996+rn;vec3 v=vpos(vUv+vec2(cos(t)*asp,sin(t))*k*sc)-p;float L=length(v);o+=max(0.,dot(n,v)/(L+1e-4)-.09)*smoothstep(R*1.6,0.,L);}
 gl_FragColor=vec4(1.-clamp(o/12.*2.1,0.,.9),min(-p.z/200.,1.),0.,1.);}`;
const VOL=COMMON+`#include <packing>
uniform sampler2D tShadow;uniform mat4 uSM;uniform float uShafts,uFog;uniform vec4 uLamp[8];
float lit(vec3 w){vec4 s=uSM*vec4(w,1.);s.xyz/=s.w;if(s.x<0.||s.x>1.||s.y<0.||s.y>1.)return 1.;return step(s.z-.002,unpackRGBAToDepth(texture2D(tShadow,s.xy)));}
void main(){float d=texture2D(tDepth,vUv).r;vec3 w=wpos(vUv,min(d,.99999)),v=w-uCam;float L=min(length(v),110.);v=normalize(v);float j=ign(gl_FragCoord.xy),st=L/18.,tr=1.;vec3 acc=vec3(0.);float mu=dot(v,uSun),g=.72,ph=.0796*(1.-g*g)/pow(1.+g*g-2.*g*mu,1.5)*12.566;vec3 amb=dome(vec3(.3,.35,.2))*.5+dome(vec3(-.5,.3,-.6))*.5;
 float base=.0006+.0013*uFog*(1.+uRain*3.+uNight*.8);
 for(int i=0;i<18;i++){vec3 p=uCam+v*st*(float(i)+j);float de=base*exp(-max(p.y,0.)*.055)*(1.+.7*sin(p.x*.07+uTime*.12)*sin(p.z*.06-uTime*.09)),a=1.-exp(-de*st);vec3 sc=amb*uFog+uSunCol*ph*(uShafts>.5?lit(p):.55)*.26;acc+=tr*a*sc;tr*=1.-a;}
 // glow around street lamps, solved exactly along the view ray
 if(uNight>.05)for(int i=0;i<8;i++){vec3 q=uCam-uLamp[i].xyz;float b=dot(v,q),c=dot(q,q)+.02,s=1./sqrt(max(c-b*b,.02));acc+=vec3(1.,.66,.32)*s*(atan((L+b)*s)-atan(b*s))*uLamp[i].w*.030*uNight*(1.+uRain*1.5);}
 gl_FragColor=vec4(acc,tr);}`;
const SSR=COMMON+PUDDLE+`uniform vec4 uRm[4];uniform vec2 uRr[4];float floorIn(vec2 p){for(int i=0;i<4;i++){vec2 d=p-uRm[i].xy;vec2 q=vec2(d.x*uRr[i].x-d.y*uRr[i].y,d.x*uRr[i].y+d.y*uRr[i].x);if(uRm[i].z>0.&&abs(q.x)<uRm[i].z&&abs(q.y)<uRm[i].w)return 1.;}return 0.;}
void main(){gl_FragColor=vec4(0.);float d=texture2D(tDepth,vUv).r;if(d>=.99999)return;vec3 w=wpos(vUv,d);if(w.y>.16||w.y<.022)return;float dist=distance(w,uCam);if(dist>90.)return;float rm=floorIn(w.xz),pu=puddle(w.xz,uWet),k=rm>.5?.42:max(pu,uRain*.45);if(k<.03)return;
 vec3 r=vpos(vUv+vec2(uPx.x*2.,0.)),u=vpos(vUv+vec2(0.,uPx.y*2.)),p0=vpos(vUv);if(abs((mat3(uCW)*normalize(cross(r-p0,u-p0))).y)<.8)return;
 vec3 v=normalize(w-uCam),n=normalize(vec3(sin(w.x*3.+uTime*1.3)*.006,1.,cos(w.z*3.4+uTime)*.006)),R=reflect(v,n);float F=.03+.97*pow(1.-max(dot(-v,n),0.),5.);
 vec3 c=rm>.5?vec3(.30,.27,.22):dome(R);float t=.15+ign(gl_FragCoord.xy)*.25,st=.35;for(int i=0;i<34;i++){vec3 p=w+R*t;vec4 h=uVP*vec4(p,1.);vec3 s=h.xyz/h.w*.5+.5;if(s.x<0.||s.x>1.||s.y<0.||s.y>1.||h.w<0.)break;float a=distance(p,uCam),b=distance(wpos(s.xy,texture2D(tDepth,s.xy).r),uCam);if(a>b+.03&&a-b<st*1.6+.4){float lo=t-st,hi=t;for(int k=0;k<4;k++){float m=(lo+hi)*.5;vec3 pm=w+R*m;vec4 hm=uVP*vec4(pm,1.);vec2 sm=hm.xy/hm.w*.5+.5;if(distance(pm,uCam)>distance(wpos(sm,texture2D(tDepth,sm).r),uCam))hi=m;else lo=m;}vec4 hf=uVP*vec4(w+R*hi,1.);vec2 sf=hf.xy/hf.w*.5+.5,e=smoothstep(vec2(0.),vec2(.1),sf)*smoothstep(vec2(1.),vec2(.9),sf);c=mix(c,min(texture2D(tColor,sf).rgb,vec3(12.)),e.x*e.y);break;}st*=1.13;t+=st;}
 gl_FragColor=vec4(c,clamp(k*F*1.25,0.,.92)*smoothstep(90.,60.,dist));}`;
const COMP=COMMON+`uniform sampler2D tAO,tVol,tSSR,tVel;uniform float uAO,uVol,uSSR,uBlur,uAir;uniform vec2 uHalf;
float aoUp(vec2 uv,float z){float s=0.,w=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 q=texture2D(tAO,uv+vec2(x,y)*uHalf).rg;float k=1./(.002+abs(q.g-z));s+=q.r*k;w+=k;}return s/w;}
vec4 volUp(vec2 uv){vec4 s=vec4(0.);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)s+=texture2D(tVol,uv+vec2(x,y)*uHalf*2.);return s/9.;}
void main(){float d=texture2D(tDepth,vUv).r;vec3 c=texture2D(tColor,vUv).rgb;
 bool sky=d>=.99999;vec3 w=wpos(vUv,d),v=w-uCam;float L=length(v);v/=L;
 if(!sky){if(uAO>.5)c*=mix(1.,aoUp(vUv,min(-vpos(vUv).z/200.,1.)),.9*(1.-smoothstep(60.,140.,L)));if(uSSR>.5){vec4 r=texture2D(tSSR,vUv);c=mix(c,r.rgb,r.a);}}
 if(uBlur>.5){vec2 v=texture2D(tVel,vUv).rg;for(int i=0;i<6;i++){float a=float(i)*1.0472;vec2 q=texture2D(tVel,vUv+vec2(cos(a),sin(a))*uPx*9.).rg;if(dot(q,q)>dot(v,v))v=q;}float m=length(v/uPx);if(m>1.2){v*=min(1.,26./m);float j=ign(gl_FragCoord.xy)-.5;vec3 s=c;for(int i=1;i<9;i++)s+=min(texture2D(tColor,vUv+v*((float(i)+j)/9.-.5)).rgb,vec3(20.));c=mix(c,s/9.,smoothstep(1.2,3.,m));}}
 if(!sky&&uAir>.5){vec3 hz=dome(normalize(vec3(v.x,.05,v.z)));vec3 T=exp(-L*vec3(.00004,.00006,.0001));c=c*T+hz*(1.-T);float low=(1.-exp(-max(0.,L-90.)*.00026))*exp(-max(w.y,0.)*.016);c=mix(c,hz,low*.85);}
 if(uVol>.5){vec4 f=volUp(vUv);c=c*f.a+f.rgb;}
 gl_FragColor=vec4(max(c,0.),1.);}`;
const DOWN=`varying vec2 vUv;uniform sampler2D tA;uniform vec2 uT;uniform float uFirst;vec3 s(vec2 o){return min(texture2D(tA,vUv+o*uT).rgb,vec3(60.));}
void main(){vec3 r=s(vec2(0.))*.2+(s(vec2(-1,-1))+s(vec2(1,-1))+s(vec2(-1,1))+s(vec2(1,1)))*.125+(s(vec2(-2,0))+s(vec2(2,0))+s(vec2(0,2))+s(vec2(0,-2)))*.075;if(uFirst>.5){float l=max(r.r,max(r.g,r.b));r*=smoothstep(1.4,3.2,l);r/=1.+l*.02;}gl_FragColor=vec4(r,1.);}`;
const UPS=`varying vec2 vUv;uniform sampler2D tA,tB;uniform vec2 uT;uniform float uK;void main(){vec3 s=vec3(0.);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)s+=texture2D(tA,vUv+vec2(x,y)*uT).rgb*(x==0?2.:1.)*(y==0?2.:1.);gl_FragColor=vec4(texture2D(tB,vUv).rgb+s/16.*uK,1.);}`;
const STREAK=`varying vec2 vUv;uniform sampler2D tA;uniform float uS,uFirst;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-9;i<=9;i++){float k=exp(-float(i*i)*.035);vec3 c=texture2D(tA,vUv+vec2(float(i)*uS,0.)).rgb;if(uFirst>.5)c*=smoothstep(3.,9.,max(c.r,max(c.g,c.b)));s+=c*k;w+=k;}gl_FragColor=vec4(s/w,1.);}`;
const FINAL=`uniform float uNight;varying vec2 vUv;uniform sampler2D tColor,tBloom,tStreak,tDepth;uniform vec2 uPx;uniform float uBloom,uFlare,uAsp,uSunVis,uSharp;uniform vec2 uSunUV;uniform vec3 uSunCol;uniform vec4 uGrade;
#include <common>
void main(){vec3 c=texture2D(tColor,vUv).rgb;vec3 a=texture2D(tColor,vUv+vec2(uPx.x,0.)).rgb,b=texture2D(tColor,vUv-vec2(uPx.x,0.)).rgb,e=texture2D(tColor,vUv+vec2(0.,uPx.y)).rgb,f=texture2D(tColor,vUv-vec2(0.,uPx.y)).rgb;
 vec3 lo=min(c,min(min(a,b),min(e,f))),hi=max(c,max(max(a,b),max(e,f)));c=clamp(c+(c*4.-a-b-e-f)*uSharp,lo,hi); // crisp without halos
 if(uBloom>.5)c+=texture2D(tBloom,vUv).rgb*.10;
 if(uFlare>.5){c+=texture2D(tStreak,vUv).rgb*vec3(.35,.6,1.)*.16;if(uSunVis>.01){float open=0.;for(int i=0;i<8;i++){float t=float(i)*.785;open+=step(.99999,texture2D(tDepth,uSunUV+vec2(cos(t)/uAsp,sin(t))*.008).r);}open*=uSunVis/8.;vec2 p=(vUv-uSunUV)*vec2(uAsp,1.);vec3 g=vec3(.35,.6,1.)*exp(-abs(p.y)*190.)*exp(-abs(p.x)*1.7)*.7;vec2 ax=.5-uSunUV;for(int i=1;i<6;i++){float k=float(i)*.42;vec2 q=(vUv-uSunUV-ax*k*2.)*vec2(uAsp*.62,1.);float r=.018+.02*fract(float(i)*2.37),dd=length(q);g+=(smoothstep(r,r*.7,dd)*.05+smoothstep(.004,.0,abs(dd-r))*.05)*(.5+.5*cos(vec3(0.,2.1,4.2)+float(i)*1.7));}g+=vec3(1.,.8,.55)*exp(-length(p)*5.5)*.22;c+=g*uSunCol*open*.55;}}
 vec2 q=vUv-.5;c*=1.-dot(q,q)*.30;c*=uGrade.x;{float l_=dot(c,vec3(.2126,.7152,.0722));c=max(vec3(0.),mix(vec3(l_),c,uGrade.y));}gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 {vec3 g_=gl_FragColor.rgb;g_=mix(g_,g_*g_*(3.-2.*g_),uGrade.z);g_=mix(g_,pow(g_,vec3(.80)),1.-uNight*.7);g_=g_*(1.-.055*(1.-uNight))+.055*(1.-uNight);float l_=dot(g_,vec3(.2126,.7152,.0722));g_+=uGrade.w*(vec3(-.010,-.002,.022)*(1.-smoothstep(0.,.42,l_))+vec3(.030,.008,-.026)*smoothstep(.35,.8,l_)*(1.-smoothstep(.0,.25,g_.b-g_.r)));gl_FragColor.rgb=g_;}
 gl_FragColor.rgb+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.;}`;
const VELV=`#include <common>
#include <skinning_pars_vertex>
uniform mat4 uDelta,uPVP;varying vec4 vA,vB;void main(){
#include <skinbase_vertex>
#include <begin_vertex>
#include <skinning_vertex>
 vec4 w=modelMatrix*vec4(transformed,1.);vA=projectionMatrix*viewMatrix*w;vB=uPVP*(uDelta*w);gl_Position=vA;}`;
const VELF=`varying vec4 vA,vB;uniform sampler2D tDepth;uniform vec2 uVRes;uniform float uScale;void main(){if(gl_FragCoord.z>texture2D(tDepth,gl_FragCoord.xy/uVRes).r+.0004)discard;gl_FragColor=vec4((vA.xy/vA.w-vB.xy/vB.w)*.5*uScale,0.,1.);}`;
/* ================= water: refraction to a lit bed, caustics, ripples, mirror ================= */
export function waterMaterial(depth){return new THREE.ShaderMaterial({uniforms:{uTime:U.uTime,uRain:U.uRain,uSun:U.uSun,uNight:U.uNight,uSunCol:U.uSunCol,tRipple:U.tRipple,tDome:U.tDome,tDome2:U.tDome2,uFade:U.uFade,tBed:{value:null},tMirror:{value:null},uMirror:{value:0},uMVP:{value:new THREE.Matrix4()},uDepth:{value:depth}},
 vertexShader:'varying vec3 vW,vN;varying vec4 vM;uniform mat4 uMVP;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vN=mat3(modelMatrix)*normal;vM=uMVP*w;gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:`varying vec3 vW,vN;varying vec4 vM;uniform float uTime,uRain,uDepth,uMirror,uFade;uniform vec3 uSun,uSunCol;uniform sampler2D tRipple,tDome,tDome2,tBed,tMirror;\n`+DOME+PUDDLE+`
 vec3 dome(vec3 d){d.y=max(d.y,.004);vec2 u=domeUV(normalize(d));return mix(textureLod(tDome,u,0.).rgb,textureLod(tDome2,u,0.).rgb,uFade);}
 float caus(vec2 p){float t=uTime*.55,c=1.;vec2 i=p;for(int n=0;n<4;n++){float k=t*(1.-3.5/float(n+1));i=p+vec2(cos(k-i.x)+sin(k+i.y),sin(k-i.y)+cos(k+i.x));c+=1./length(vec2(p.x/(sin(i.x+k)/.005),p.y/(cos(i.y+k)/.005)));}c=1.17-pow(c/4.,1.4);return min(pow(abs(c),8.),4.);}
 void main(){vec3 V=normalize(cameraPosition-vW);float L=distance(cameraPosition,vW),f=1./(1.+L*.018);
  vec2 a=texture2D(tRipple,vW.xz*.045+uTime*vec2(.012,.007)).xy*2.-1.,b=texture2D(tRipple,vW.zx*.17-uTime*vec2(.021,.013)).xy*2.-1.,c=texture2D(tRipple,vW.xz*.011-uTime*.003).xy*2.-1.;vec2 n2=(a*.4+b*.5*f+c*.3)*.085;
  if(uRain>.05)for(int i=0;i<2;i++){vec2 q=vW.xz*(1.6+float(i))+float(i)*7.3;float t=fract(uTime*1.2+h21(floor(q)));vec2 d=fract(q)-.5;float r=length(d);n2+=normalize(d+1e-4)*sin((r-t*.5)*44.)*smoothstep(.09,0.,abs(r-t*.5))*(1.-t)*.3*f*uRain;}
  vec3 N=vN.y<.5?normalize(vN):normalize(vec3(n2.x,1.,n2.y));
  vec3 R=refract(-V,N,.752);float path=uDepth/max(-R.y,.25);vec3 bed=vW+R*path;float sunv=max(uSun.y,0.);vec3 ref=texture2D(tBed,bed.xz*.28).rgb*(dome(vec3(.2,.9,.1))*1.4+uSunCol*sunv*(.22+caus(mod(bed.xz*1.5,6.2831)-250.)*1.7*step(L,90.)));
  vec3 T=exp(-path*vec3(.62,.30,.26)*(1.6/uDepth+.15)),scat=vec3(.020,.050,.042)*(uSunCol*sunv*.55+dome(vec3(.2,.8,.1))*1.6),col=ref*T+scat*(1.-T);
  vec3 r=reflect(-V,N);r.y=abs(r.y);vec3 sky=dome(r);if(uMirror>.5){vec4 mc=texture2D(tMirror,clamp(vM.xy/vM.w*.5+.5+N.xz*vec2(.10,.16),.002,.998));sky=mix(sky,mc.rgb,mc.a);}
  col=mix(col,sky,.02+.98*pow(1.-max(dot(V,N),0.),5.));vec3 H=normalize(V+uSun);col+=uSunCol*pow(max(dot(N,H),0.),900.)*36.*step(0.,uSun.y);
  gl_FragColor=vec4(col,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
 }`})}
/* ================= the frame ================= */
export async function makeFX({renderer,scene,camera,sun,isWater,hide,movers,lamps,cull,focus}){
 const buf=new Uint8Array(await(await fetch('m/cloud64.bin')).arrayBuffer()),noise=new THREE.Data3DTexture(buf,64,64,64);noise.format=THREE.RGFormat;noise.type=THREE.UnsignedByteType;noise.minFilter=noise.magFilter=THREE.LinearFilter;noise.wrapS=noise.wrapT=noise.wrapR=THREE.RepeatWrapping;noise.unpackAlignment=1;noise.needsUpdate=true;U.tNoise.value=noise;
 const quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);quad.frustumCulled=false;qs.add(quad);
 const pass=(f,u,o={})=>new THREE.ShaderMaterial({vertexShader:FSV,fragmentShader:f,uniforms:u,depthTest:false,depthWrite:false,toneMapped:false,...o});
 const run=(m,t)=>{quad.material=m;renderer.setRenderTarget(t);renderer.render(qs,qc)};
 const rt=(w,h,o={})=>new THREE.WebGLRenderTarget(Math.max(1,w|0),Math.max(1,h|0),{type:THREE.HalfFloatType,depthBuffer:false,...o});
 // three domes: two being cross-faded, one being painted
 const DW=coarse?1024:2048,DH=DW/4,domes=[0,1,2].map(()=>rt(DW,DH,{wrapS:THREE.RepeatWrapping}));const slices=48;let col=0,first=true,domeT=0,A0=0,B0=1,W0=2;
 const skyM=pass(SKYF,{uSun:{value:v3(0,1,0)},uNight:{value:0},uT:{value:0},uCover:{value:.36},tNoise:U.tNoise});
 const show=()=>{U.tDome.value=domes[A0].texture;U.tDome2.value=domes[B0].texture;U.uFade.value=0;col=0};show();
 const sync=()=>{skyM.uniforms.uT.value=domeT;skyM.uniforms.uSun.value.copy(U.trueSun);skyM.uniforms.uNight.value=U.uNight.value};
 function redraw(){sync();for(const d of domes){d.scissorTest=false;run(skyM,d)}show()}
 function paint(){if(col===0)sync();const t=domes[W0],w=DW/slices;t.scissorTest=true;t.scissor.set(Math.floor(col*w),0,Math.ceil(w),DH);run(skyM,t);t.scissorTest=false;col++;U.uFade.value=col/slices;if(col>=slices){const o=A0;A0=B0;B0=W0;W0=o;show()}}
 const skyMesh=new THREE.Mesh(new THREE.SphereGeometry(3400,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{tDome:U.tDome,tDome2:U.tDome2,uFade:U.uFade,uS:{value:U.trueSun},uSunCol:U.uSunCol},
  vertexShader:'varying vec3 vD;void main(){vD=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',
  fragmentShader:'varying vec3 vD;uniform sampler2D tDome,tDome2;uniform float uFade;uniform vec3 uS,uSunCol;\n'+DOME+`void main(){vec3 d=normalize(vD);vec2 u=domeUV(vec3(d.x,max(d.y,.002),d.z));vec3 c=mix(textureLod(tDome,u,0.).rgb,textureLod(tDome2,u,0.).rgb,uFade);c+=uSunCol*smoothstep(.99990,.99996,dot(d,normalize(uS)))*70.*(1.-smoothstep(1.2,3.5,c.b))*step(0.,uS.y);gl_FragColor=vec4(c,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  }`}));skyMesh.frustumCulled=false;skyMesh.renderOrder=-10;scene.add(skyMesh);
 const size=v2();let main,half,vol,ssr,vel,comp,prev,mips=[],ups=[],sk=[];
 const cu={tDepth:{value:null},tColor:{value:null},uIP:{value:new THREE.Matrix4()},uCW:{value:new THREE.Matrix4()},uVP:{value:new THREE.Matrix4()},uCam:U.uCam,uSun:U.uSun,uSunCol:U.uSunCol,uPx:{value:v2()},uTime:U.uTime,uNight:U.uNight,uWet:U.uWet,uRain:U.uRain,tDome:U.tDome,tDome2:U.tDome2,uFade:U.uFade};
 const lampU={value:Array.from({length:8},()=>new THREE.Vector4(0,-99,0,0))},one=()=>({value:1}),none=()=>({value:null});
 const aoM=pass(AO,{...cu,uPx:{value:v2()}}),volM=pass(VOL,{...cu,tShadow:none(),uSM:{value:sun.shadow.matrix},uShafts:one(),uFog:one(),uLamp:lampU}),ssrM=pass(SSR,{...cu,uRm:U.uRm,uRr:U.uRr}),
  compM=pass(COMP,{...cu,tAO:none(),tVol:none(),tSSR:none(),tVel:none(),uAO:one(),uVol:one(),uSSR:one(),uBlur:one(),uAir:one(),uHalf:{value:v2()}}),
  downM=pass(DOWN,{tA:none(),uT:{value:v2()},uFirst:{value:0}}),upM=pass(UPS,{tA:none(),tB:none(),uT:{value:v2()},uK:{value:.9}}),stM=pass(STREAK,{tA:none(),uS:{value:0},uFirst:{value:0}}),
  finM=pass(FINAL,{tColor:none(),tBloom:none(),tStreak:none(),tDepth:cu.tDepth,uPx:{value:v2()},uBloom:one(),uFlare:one(),uAsp:one(),uSunVis:{value:0},uSunUV:{value:v2()},uSunCol:U.uSunCol,uSharp:{value:.11},uGrade:U.uGrade},{toneMapped:true});
 const velM=new THREE.ShaderMaterial({vertexShader:VELV,fragmentShader:VELF,side:THREE.DoubleSide,uniforms:{uDelta:{value:new THREE.Matrix4()},uPVP:{value:new THREE.Matrix4()},tDepth:cu.tDepth,uVRes:{value:v2()},uScale:one()}});
 function resize(){renderer.getDrawingBufferSize(size);const w=size.x,h=size.y;for(const t of[main,half,vol,ssr,vel,comp,prev,...mips,...ups,...sk])t?.dispose();
  main=rt(w,h,{depthBuffer:true,samples:coarse?2:4});main.depthTexture=new THREE.DepthTexture(w,h,THREE.UnsignedIntType);half=rt(w/2,h/2);vol=rt(w/4,h/4);ssr=rt(w/2,h/2);vel=rt(w/2,h/2,{depthBuffer:true});comp=rt(w,h);prev=rt(w,h);mips=[];ups=[];for(let i=1;i<=6;i++){mips.push(rt(w>>i,h>>i));if(i<6)ups.push(rt(w>>i,h>>i))}sk=[rt(w/16,h/4),rt(w/16,h/4)];
  U.uRes.value.copy(size);cu.uPx.value.set(1/w,1/h);aoM.uniforms.uPx.value.set(2/w,2/h);finM.uniforms.uPx.value.set(1/w,1/h);finM.uniforms.uAsp.value=w/h;compM.uniforms.uHalf.value.set(2/w,2/h);velM.uniforms.uVRes.value.set(vel.width,vel.height);U.tPrev.value=prev.texture}
 resize();addEventListener('resize',resize);
 scene.traverse(o=>{if(o.isLight){o.layers.enable(3);o.layers.enable(4)}});const copyM=pass('varying vec2 vUv;uniform sampler2D tA;void main(){gl_FragColor=texture2D(tA,vUv);}',{tA:none()}); // keeps the light setup identical in the velocity pass
 // river mirror, with the near plane laid along the water
 const mir=rt(coarse?512:1024,coarse?288:576,{depthBuffer:true}),mcam=new THREE.PerspectiveCamera(),plane=new THREE.Plane(),q4=new THREE.Vector4(),clip=new THREE.Vector4(),rivers=[],dir=v3(),up=v3();let nearWater=false;
 function mirror(){camera.getWorldDirection(dir);up.set(0,1,0).applyQuaternion(camera.quaternion);mcam.position.copy(camera.position);mcam.position.y*=-1;dir.y*=-1;up.y*=-1;mcam.up.copy(up).negate();mcam.lookAt(dir.add(mcam.position));mcam.updateMatrixWorld(true);mcam.projectionMatrix.copy(camera.projectionMatrix);
  const m=new THREE.Matrix4().multiplyMatrices(mcam.projectionMatrix,mcam.matrixWorldInverse);
  plane.set(v3(0,1,0),-.05).applyMatrix4(mcam.matrixWorldInverse);clip.set(plane.normal.x,plane.normal.y,plane.normal.z,plane.constant);const e=mcam.projectionMatrix.elements;q4.set((Math.sign(clip.x)+e[8])/e[0],(Math.sign(clip.y)+e[9])/e[5],-1,(1+e[10])/e[14]);clip.multiplyScalar(2/clip.dot(q4));e[2]=clip.x;e[6]=clip.y;e[10]=clip.z+1;e[14]=clip.w;mcam.projectionMatrixInverse.copy(mcam.projectionMatrix).invert();
  const off=[];for(const o of hide())if(o.visible){off.push(o);o.visible=false}const sm=renderer.shadowMap.autoUpdate,due=renderer.shadowMap.needsUpdate,bg=scene.background,sv=skyMesh.visible;renderer.shadowMap.autoUpdate=renderer.shadowMap.needsUpdate=false;skyMesh.visible=false;scene.background=null;for(const w of rivers)w.visible=false;renderer.setRenderTarget(mir);renderer.setClearColor(0,0);renderer.clear();renderer.render(scene,mcam);for(const w of rivers)w.visible=true;scene.background=bg;skyMesh.visible=sv;renderer.shadowMap.autoUpdate=sm;renderer.shadowMap.needsUpdate=due;for(const o of off)o.visible=true;
  for(const w of rivers){w.uniforms.tMirror.value=mir.texture;w.uniforms.uMVP.value.copy(m)}}
 // the picture of the street that paint and glass reflect: one side of the box is redrawn at a time
 const CN=coarse?128:256,cubes=[0,1].map(()=>new THREE.WebGLCubeRenderTarget(CN,{type:THREE.HalfFloatType,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,generateMipmaps:false})),eye=new THREE.CubeCamera(.4,420,cubes[0]);let cw=0,cf=0,cubeReady=false,every=1;eye.coordinateSystem=renderer.coordinateSystem;eye.updateCoordinateSystem();
 function probe(all){do{const f=focus();if(cf===0){eye.position.set(f.x,f.y,f.z);eye.updateMatrixWorld(true)}const t=cubes[cw],off=[];for(const o of f.hide)if(o&&o.visible){o.visible=false;off.push(o)}const sm=renderer.shadowMap.autoUpdate,due=renderer.shadowMap.needsUpdate,bg=scene.background;renderer.shadowMap.autoUpdate=renderer.shadowMap.needsUpdate=false;t.texture.generateMipmaps=cf===5;renderer.setRenderTarget(t,cf);renderer.setClearColor(0,1);renderer.clear();renderer.render(scene,eye.children[cf]);renderer.shadowMap.autoUpdate=sm;renderer.shadowMap.needsUpdate=due;for(const o of off)o.visible=true;if(++cf>5){cf=0;U.uCube.value=t.texture;U.uMir.value=1;cw^=1;cubeReady=true}}while(all&&cf)}
 const prevVP=new THREE.Matrix4(),VP=new THREE.Matrix4(),tmp=v3();let vis=0,started=false,frame=0,all0=false;
 // slow machines: shed the costliest effects first, resolution last
 // Real frame time decides, in short windows: cheap savings first, then sharpness, and sharpness comes back when there is room.
 let n=0,step=0,t0=0,good=0,scale=1;const full=renderer.getPixelRatio(),LADDER=[['planar','ssr'],['shafts','displace','near'],['ao'],['depth','blur']];
 function sharp(k){k=Math.max(.55,Math.min(1,k));if(k===scale)return false;scale=k;renderer.setPixelRatio(full*k);resize();return true}
 function adapt(){const now=performance.now();if(document.hidden||!t0||now-t0>4000){t0=now;n=0;return}n++;if(now-t0<900||n<12)return;const fps=n*1000/(now-t0);api.fps=fps;api.scale=scale;api.step=step;t0=now;n=0;if(!api.auto)return;
  if(fps<50){good=0;const hurry=fps<32?2:1;every=fps<40?3:2;for(let i=0;i<hurry;i++){if(step<LADDER.length&&(step<=(1-scale)*8||scale<=.55))for(const k of LADDER[step++])FX[k]=false;else if(sharp(+(scale-(fps<32?.15:.1)).toFixed(2))){}else if(step<LADDER.length)for(const k of LADDER[step++])FX[k]=false}api.onchange?.()}
  else if(fps>57&&++good>6&&scale<1){good=0;sharp(+(scale+.05).toFixed(2))}}
 const api={fps:0,auto:true,skyMesh,rivers,resize,redraw,cover:skyM.uniforms.uCover,set(k,v){api.auto=false;FX[k]=v},
  render(dt,now){
   U.uTime.value=now;domeT+=dt;frame++;U.uCam.value.copy(camera.position);U.uRooms.value=+FX.rooms;DEPTH.value=+FX.depth;
   if(first){first=false;redraw()}else if(frame%2)paint();
   skyMesh.visible=FX.clouds;
   camera.updateMatrixWorld();VP.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
   if(frame%12===1)nearWater=isWater(camera.position);const doM=FX.planar&&nearWater;for(const w of rivers)w.uniforms.uMirror.value=+doM;if(doM)mirror();
   if(FX.mirror){if(!cubeReady&&!all0)all0=true,probe(true);else if(frame%every===0)probe(false)}U.uMir.value=+(FX.mirror&&cubeReady);
   renderer.setRenderTarget(main);renderer.setClearColor(0,1);renderer.clear();renderer.render(scene,camera);{copyM.uniforms.tA.value=main.texture;run(copyM,comp);U.tPrev.value=comp.texture;const g=FX.occlude?cull.boxes():null;if(g)scene.add(g);const mask=camera.layers.mask,bg=scene.background,ac=renderer.autoClear,au=renderer.shadowMap.autoUpdate;camera.layers.set(4);scene.background=null;renderer.autoClear=false;renderer.shadowMap.autoUpdate=false;renderer.setRenderTarget(main);renderer.render(scene,camera);renderer.autoClear=ac;renderer.shadowMap.autoUpdate=au;scene.background=bg;camera.layers.mask=mask;if(g)scene.remove(g)}
   cu.tDepth.value=main.depthTexture;cu.tColor.value=main.texture;cu.uIP.value.copy(camera.projectionMatrixInverse);cu.uCW.value.copy(camera.matrixWorld);cu.uVP.value.copy(VP);
   if(FX.ao)run(aoM,half);
   const dv=FX.fog||FX.shafts;if(dv){const s=sun.shadow.map;volM.uniforms.tShadow.value=s?.texture||null;volM.uniforms.uShafts.value=FX.shafts&&s?1:0;volM.uniforms.uFog.value=+FX.fog;lamps(camera.position,lampU.value);run(volM,vol)}
   const wet=FX.ssr&&U.uWet.value>.02;if(wet)run(ssrM,ssr);
   let blur=false;if(FX.blur&&started){velM.uniforms.uPVP.value.copy(prevVP);velM.uniforms.uScale.value=Math.min(1.4,.5/60/Math.max(dt,.004));for(const m of movers()){const g=m.root,u=g.userData;if(!u.pm){u.pm=g.matrixWorld.clone();u.dm=new THREE.Matrix4();g.traverse(o=>{if(!o.isMesh)return;o.layers.enable(3);const ob=o.onBeforeRender;o.onBeforeRender=function(r,s,c,ge,ma,gr){ob?.call(this,r,s,c,ge,ma,gr);if(ma===velM){velM.uniforms.uDelta.value.copy(u.dm);velM.uniformsNeedUpdate=true}}})}
     else{u.dm.copy(g.matrixWorld).invert().premultiply(u.pm);u.pm.copy(g.matrixWorld);if(m.fast&&g.visible)blur=true}}
    if(blur){const mask=camera.layers.mask,bg=scene.background,au=renderer.shadowMap.autoUpdate;camera.layers.set(3);scene.overrideMaterial=velM;scene.background=null;renderer.shadowMap.autoUpdate=false;renderer.setRenderTarget(vel);renderer.setClearColor(0,0);renderer.clear();renderer.render(scene,camera);renderer.shadowMap.autoUpdate=au;scene.overrideMaterial=null;scene.background=bg;camera.layers.mask=mask}}
   const c=compM.uniforms;c.tAO.value=half.texture;c.tVol.value=vol.texture;c.tSSR.value=ssr.texture;c.tVel.value=vel.texture;c.uAO.value=+FX.ao;c.uVol.value=+dv;c.uSSR.value=+wet;c.uBlur.value=+blur;c.uAir.value=+FX.air;run(compM,comp);
   if(FX.bloom||FX.flare){let src=comp;for(let i=0;i<mips.length;i++){downM.uniforms.tA.value=src.texture;downM.uniforms.uT.value.set(1/src.width,1/src.height);downM.uniforms.uFirst.value=i?0:1;run(downM,mips[i]);src=mips[i]}
    let up=mips[5];for(let i=4;i>=0;i--){upM.uniforms.tA.value=up.texture;upM.uniforms.tB.value=mips[i].texture;upM.uniforms.uT.value.set(1/up.width,1/up.height);run(upM,ups[i]);up=ups[i]}
    if(FX.flare){stM.uniforms.tA.value=mips[1].texture;stM.uniforms.uFirst.value=1;stM.uniforms.uS.value=.006;run(stM,sk[0]);stM.uniforms.tA.value=sk[0].texture;stM.uniforms.uFirst.value=0;stM.uniforms.uS.value=.022;run(stM,sk[1])}}
   const f=finM.uniforms;f.tColor.value=comp.texture;f.tBloom.value=ups[0].texture;f.tStreak.value=sk[1].texture;f.uBloom.value=+FX.bloom;f.uFlare.value=+FX.flare;
   tmp.copy(camera.position).addScaledVector(U.trueSun,1000).project(camera);const on=tmp.z<1&&Math.abs(tmp.x)<1.05&&Math.abs(tmp.y)<1.05&&U.trueSun.y>0;vis+=((on?1:0)-vis)*Math.min(1,dt*8);f.uSunVis.value=vis;if(on)f.uSunUV.value.set(tmp.x*.5+.5,tmp.y*.5+.5);
   run(finM,null);prevVP.copy(VP);started=true;adapt()}};
 return api}
