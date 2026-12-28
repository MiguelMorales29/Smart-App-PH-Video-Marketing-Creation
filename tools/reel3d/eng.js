// Frame-exact reel engine: three.js scenes + DOM layers, driven by seek(t).
const QS=new URLSearchParams(location.search);
import * as THREE from './lib/three.module.js';
export {THREE};
export const W=1080,H=1920,FPS=30;
export const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const pr=(t,a,d)=>clamp((t-a)/d);
export const io=k=>k*k*(3-2*k);
export const ou=k=>1-Math.pow(1-k,3);
export const back=(k,s=1.9)=>{k=k-1;return 1+k*k*((s+1)*k+s)};
export const lerp=(a,b,k)=>a+(b-a)*k;
export const spr=(t,a,f=2.4,d=5)=>{const x=t-a;if(x<=0)return 0;return 1-Math.exp(-d*x)*Math.cos(f*Math.PI*2*x)};
export const hash=(i)=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const wob=(t,s=0,f=1)=>Math.sin(t*f*2.1+s)*.6+Math.sin(t*f*3.7+s*1.7)*.4;

// ---------- renderer ----------
let R=null;
export function renderer(){
  if(R)return R;
  R=new THREE.WebGLRenderer({antialias:QS.get('aa')!=='0',alpha:true,preserveDrawingBuffer:true});
  const sc3=+(QS.get('s3')||1);R.setPixelRatio(sc3);R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=QS.get('sh')==='pcf'?THREE.PCFShadowMap:THREE.PCFSoftShadowMap;
  R.outputColorSpace=THREE.SRGBColorSpace;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
  R.domElement.id='gl';document.getElementById('stage').prepend(R.domElement);return R;
}
export const MATS={};
export const M=(c,o={})=>{const k=c+'|'+JSON.stringify(o);if(MATS[k])return MATS[k];
  const m=new THREE.MeshStandardMaterial({color:c,roughness:o.r??0.8,metalness:o.m??0,flatShading:o.flat??true,emissive:o.e??0x000000,emissiveIntensity:o.ei??1,transparent:o.op!=null,opacity:o.op??1,side:o.ds?THREE.DoubleSide:THREE.FrontSide});
  MATS[k]=m;return m};
export function mesh(g,geo,mat,x=0,y=0,z=0,cast=true){const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=cast;m.receiveShadow=true;g.add(m);return m}
export const box=(g,w,h,d,mat,x,y,z,cast=true)=>mesh(g,new THREE.BoxGeometry(w,h,d),mat,x,y,z,cast);
export const cyl=(g,rt,rb,h,mat,x,y,z,seg=10)=>mesh(g,new THREE.CylinderGeometry(rt,rb,h,seg),mat,x,y,z);
export const sph=(g,r,mat,x,y,z,d=1)=>mesh(g,new THREE.IcosahedronGeometry(r,d),mat,x,y,z);
export function grp(parent,x=0,y=0,z=0,ry=0){const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=ry;parent.add(g);return g}

export function canvasTex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.userData.canvas=c;return t}
export function label(g,tex,w,h,x,y,z,ry=0,emi=0.6,ds=false){const mat=new THREE.MeshStandardMaterial({map:tex,emissive:0xffffff,emissiveMap:tex,emissiveIntensity:emi,roughness:.7,transparent:true,side:ds?THREE.DoubleSide:THREE.FrontSide});
  const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat);m.position.set(x,y,z);m.rotation.y=ry;g.add(m);return m}
export function signTex(text,{w=1024,h=256,bg='#0047FF',fg='#fff',font='AX',size=110,sub=null,subSize=50,round=40,stroke=null}={}){
  return canvasTex(w,h,(g)=>{g.fillStyle=bg;g.beginPath();g.roundRect(0,0,w,h,round);g.fill();
    if(stroke){g.lineWidth=14;g.strokeStyle=stroke;g.beginPath();g.roundRect(7,7,w-14,h-14,round-6);g.stroke()}
    g.fillStyle=fg;g.textAlign='center';g.textBaseline='middle';let sz=size;g.font=`${sz}px ${font}`;while(g.measureText(text).width>w*.9){sz-=4;g.font=`${sz}px ${font}`}
    g.fillText(text,w/2,sub?h*.4:h*.53);if(sub){g.font=`${subSize}px MB`;g.globalAlpha=.85;g.fillText(sub,w/2,h*.78)}})}
const TL=new THREE.TextureLoader();const TEX={};
export function img(url){if(TEX[url])return TEX[url];const t=TL.load(url);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;TEX[url]=t;return t}
export function billboard(g,url,w,h,x,y,z,emi=.85){const t=img(url);const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:t,transparent:true,alphaTest:.05,emissive:0xffffff,emissiveMap:t,emissiveIntensity:emi,roughness:.8,side:THREE.DoubleSide}));
  m.position.set(x,y,z);m.castShadow=true;g.add(m);return m}

// ---------- world ----------
export function world({sky=['#7fb8ff','#ffe3c2'],fog=null,sun=[8,14,6],sunCol=0xfff1dc,sunI=2.4,hemi=[0xcfe6ff,0x6b5a48,1.1],ground=0x9aa3ad,groundSize=120,shadow=22}={}){
  const s=new THREE.Scene();
  s.background=canvasTex(8,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);sky.forEach((c,i)=>gr.addColorStop(i/(sky.length-1),c));g.fillStyle=gr;g.fillRect(0,0,w,h)});
  if(fog)s.fog=new THREE.Fog(fog[0],fog[1],fog[2]);
  s.add(new THREE.HemisphereLight(hemi[0],hemi[1],hemi[2]));
  const d=new THREE.DirectionalLight(sunCol,sunI);d.position.set(...sun);d.castShadow=true;d.shadow.mapSize.set(2048,2048);
  const sc=d.shadow.camera;sc.left=-shadow;sc.right=shadow;sc.top=shadow;sc.bottom=-shadow;sc.near=.5;sc.far=80;d.shadow.bias=-.0004;d.shadow.normalBias=.02;s.add(d);s.add(d.target);s.userData.sun=d;
  if(ground!=null){const p=mesh(s,new THREE.PlaneGeometry(groundSize,groundSize),M(ground,{r:1}),0,0,0,false);p.rotation.x=-Math.PI/2}
  return s;
}
export function cam(fov=36){const c=new THREE.PerspectiveCamera(fov,W/H,.05,300);return c}
// camera path: keys [[t,[px,py,pz],[tx,ty,tz],fov?]], smooth between
export function camPath(c,keys,lt,{shake=.0,seed=1}={}){
  let i=0;while(i<keys.length-2&&lt>keys[i+1][0])i++;
  const a=keys[i],b=keys[Math.min(i+1,keys.length-1)];const k=b[0]>a[0]?io(clamp((lt-a[0])/(b[0]-a[0]))):1;
  const P=a[1].map((v,j)=>lerp(v,b[1][j],k)),T=a[2].map((v,j)=>lerp(v,b[2][j],k));
  if(shake){P[0]+=wob(lt,seed,1.3)*shake;P[1]+=wob(lt,seed+4,1.1)*shake*.7;}
  c.position.set(...P);c.lookAt(...T);const f=lerp(a[3]||c.userData.fov0||c.fov,b[3]||a[3]||c.userData.fov0||c.fov,k);if(f!==c.fov){c.fov=f;c.updateProjectionMatrix()}
}

// ---------- characters (round head, stick limbs, drawn face) ----------
const SKIN={a:0x8d5524,b:0xa86b3c,c:0xc68642,d:0x6e4322,e:0xb97b4e};
export function faceTex(mood='smile',talk=0,blink=0){
  return canvasTex(256,256,(g)=>{g.clearRect(0,0,256,256);g.lineCap='round';g.lineJoin='round';
    const ink='#1a1210';
    const ey=110,ex=52;const big=mood==='shock';
    // brows
    g.strokeStyle=ink;g.lineWidth=11;
    const B={smile:[0,0],happy:[-8,-4],shock:[-22,-18],sad:[-14,6],angry:[14,-10],worry:[-14,6],smug:[4,-8]}[mood]||[0,0];
    for(const s of[-1,1]){g.beginPath();g.moveTo(128+s*(ex-18),ey-44+B[0]);g.lineTo(128+s*(ex+22),ey-44+B[1]);g.stroke()}
    // eyes
    for(const s of[-1,1]){const x=128+s*ex;
      if(blink||mood==='happy'){g.lineWidth=10;g.beginPath();g.arc(x,ey+8,18,Math.PI*1.1,Math.PI*1.9);g.stroke();continue}
      g.fillStyle='#fff';g.beginPath();g.ellipse(x,ey,big?30:24,big?32:27,0,0,Math.PI*2);g.fill();g.lineWidth=5;g.stroke();
      g.fillStyle=ink;g.beginPath();g.arc(x+(mood==='smug'?6:0),ey+3,big?10:13,0,Math.PI*2);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+4,ey-4,4,0,Math.PI*2);g.fill()}
    // cheeks
    g.fillStyle='rgba(255,110,110,.35)';for(const s of[-1,1]){g.beginPath();g.ellipse(128+s*80,ey+40,20,12,0,0,Math.PI*2);g.fill()}
    // mouth
    g.lineWidth=9;g.strokeStyle=ink;g.fillStyle='#5a1414';const my=190;
    if(talk>0.05||mood==='shock'){const o=mood==='shock'?Math.max(talk,.8):talk;g.beginPath();g.ellipse(128,my,26+o*8,6+o*26,0,0,Math.PI*2);g.fill();g.stroke();
      g.fillStyle='#ff7a7a';g.beginPath();g.ellipse(128,my+o*14,14,o*10,0,0,Math.PI*2);g.fill()}
    else if(mood==='sad'||mood==='worry'){g.beginPath();g.arc(128,my+22,28,Math.PI*1.2,Math.PI*1.8);g.stroke()}
    else if(mood==='angry'){g.beginPath();g.moveTo(98,my+4);g.lineTo(158,my-2);g.stroke()}
    else{g.beginPath();g.arc(128,my-22,34,Math.PI*.18,Math.PI*.82);g.stroke()}
  })}
export function person(parent,{x=0,z=0,ry=0,shirt=0x0047FF,pants=0x23293a,skin='c',hair=0x1b1410,hairStyle='short',h=1,cap=null,apron=null,helmet=null,tag=null}={}){
  const g=grp(parent,x,0,z,ry);const sk=M(SKIN[skin]||skin);
  const P={g,parts:{}};
  const hip=grp(g,0,.62*h,0);
  for(const sx of[-1,1]){const lg=grp(hip,sx*.11*h,0,0);sph(lg,.072*h,M(pants,{flat:false}),0,0,0,1);cyl(lg,.072*h,.064*h,.31*h,M(pants,{flat:false}),0,-.155*h,0,10);
    const kn=grp(lg,0,-.31*h,0);sph(kn,.064*h,M(pants,{flat:false}),0,0,0,1);cyl(kn,.064*h,.056*h,.29*h,M(pants,{flat:false}),0,-.145*h,0,10);const ft=box(kn,.13*h,.08*h,.25*h,M(0x22201e,{flat:false}),0,-.3*h,.05*h);
    P.parts[sx<0?'legL':'legR']=lg;P.parts[sx<0?'kneeL':'kneeR']=kn}
  const torso=grp(hip,0,0,0);
  const body=mesh(torso,new THREE.CapsuleGeometry(.23*h,.36*h,4,12),M(shirt,{flat:false}),0,.36*h,0);body.scale.set(1,1,.78);
  if(apron)box(torso,.36*h,.42*h,.02,M(apron),0,.28*h,.19*h);
  if(tag)label(torso,signTex(tag,{w:256,h:96,size:46,round:20,bg:'#ffffff',fg:'#0B1633'}),.22*h,.08*h,.1*h,.5*h,.2*h,0,.4);
  for(const sx of[-1,1]){const sh=grp(torso,sx*.235*h,.6*h,0);sph(sh,.082*h,M(shirt,{flat:false}),0,0,0,2);const up=cyl(sh,.066*h,.058*h,.34*h,M(shirt,{flat:false}),0,-.17*h,0,10);
    const el=grp(sh,0,-.34*h,0);sph(el,.056*h,M(shirt,{flat:false}),0,0,0,1);cyl(el,.05*h,.044*h,.3*h,sk,0,-.15*h,0,10);sph(el,.058*h,M(SKIN[skin]||skin,{flat:false}),0,-.32*h,0,2);sh.rotation.z=sx*.12;P.parts[sx<0?'armL':'armR']=sh;P.parts[sx<0?'foreL':'foreR']=el}
  const neck=grp(torso,0,.66*h,0);
  const head=grp(neck,0,.25*h,0);P.parts.head=head;
  const hs=mesh(head,new THREE.SphereGeometry(.25*h,24,18),M(SKIN[skin]||skin,{flat:false,r:.65}),0,0,0);hs.scale.set(1,1.02,.96);
  for(const sx of[-1,1])sph(head,.05*h,sk,sx*.245*h,-.01*h,0,1);
  if(hairStyle!=='none'&&!helmet){const hm=M(hair,{flat:false,r:.9});
    const top=mesh(head,new THREE.SphereGeometry(.262*h,24,14,0,Math.PI*2,0,Math.PI*.4),hm,0,.02*h,-.02*h);
    if(hairStyle==='long'){const b=mesh(head,new THREE.CylinderGeometry(.25*h,.27*h,.42*h,16,1,true,Math.PI*.32,Math.PI*1.36),hm,0,-.12*h,-.02*h);b.material=M(hair,{flat:false,r:.9,ds:true})}
    if(hairStyle==='bun')sph(head,.11*h,hm,0,.2*h,-.18*h,2);
    if(hairStyle==='bob'){const b=mesh(head,new THREE.CylinderGeometry(.265*h,.275*h,.22*h,16,1,true,Math.PI*.36,Math.PI*1.28),M(hair,{flat:false,r:.9,ds:true}),0,-.04*h,-.01*h)}
  }
  if(cap){const cm=M(cap,{flat:false});mesh(head,new THREE.SphereGeometry(.265*h,20,10,0,Math.PI*2,0,Math.PI*.4),cm,0,.03*h,0);const bill=box(head,.3*h,.025*h,.2*h,cm,0,.12*h,.28*h);bill.rotation.x=.12}
  if(helmet){const hm=M(helmet,{flat:false,r:.3});const hl=mesh(head,new THREE.SphereGeometry(.3*h,22,14,0,Math.PI*2,0,Math.PI*.36),hm,0,.04*h,-.02*h);const bk=mesh(head,new THREE.SphereGeometry(.3*h,22,14,Math.PI*.75,Math.PI*1.5,0,Math.PI*.62),hm,0,.04*h,-.02*h);bk.material=M(helmet,{flat:false,r:.3,ds:true});}
  const ft=faceTex('smile');const face=new THREE.Mesh(new THREE.PlaneGeometry(.36*h,.36*h),new THREE.MeshStandardMaterial({map:ft,transparent:true,roughness:.8,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}));
  face.position.set(0,-.01*h,.238*h);head.add(face);P.face=face;P._mood='';
  P.mood=(m,talk=0,blink=0)=>{const key=m+'|'+Math.round(talk*4)+'|'+blink;if(key===P._mood)return;P._mood=key;const old=face.material.map;face.material.map=faceTex(m,Math.round(talk*4)/4,blink);face.material.needsUpdate=true;old.dispose()};
  P.mood('smile');
  g.traverse(o=>{if(o.isMesh&&o!==face){o.castShadow=true;o.receiveShadow=true}});
  // pose helper: angles in radians
  P.pose=(p={})=>{const A=P.parts;
    A.armL.rotation.set(p.alx||0,p.aly||0,(p.alz??-.12)*-1);A.armR.rotation.set(p.arx||0,p.ary||0,p.arz??.12);
    A.foreL.rotation.set(p.flx||0,0,0);A.foreR.rotation.set(p.frx||0,0,0);
    A.legL.rotation.set(p.ll||0,0,p.llz||0);A.legR.rotation.set(p.lr||0,0,p.lrz||0);A.kneeL.rotation.x=p.kl??Math.max(0,-(p.ll||0))*.0;A.kneeR.rotation.x=p.kr??0;A.head.rotation.set(p.hx||0,p.hy||0,p.hz||0);torso.rotation.set(p.tx||0,p.ty||0,p.tz||0);hip.position.y=.62*h+(p.bob||0)};
  P.walk=(t,sp=1,ex={})=>{const s=Math.sin(t*sp*9);P.pose({ll:s*.5,lr:-s*.5,kl:Math.max(0,-Math.cos(t*sp*9))*.7,kr:Math.max(0,Math.cos(t*sp*9))*.7,alx:-s*.45,arx:s*.45,flx:-.25,frx:-.25,bob:Math.abs(Math.cos(t*sp*9))*.03,...ex})};
  P.talk=(t,mood='smile',on=true)=>{const blink=(t%3.1)<.12?1:0;P.mood(mood,on?Math.abs(Math.sin(t*13))*(.5+.5*Math.abs(Math.sin(t*5.3))):0,blink)};
  P.sit=()=>{};
  return P;
}
// a phone the character holds (screen texture can change)
export function handPhone(P,side='R',tex=null){const el=P.parts['fore'+side];const g=grp(el,0,-.36,.05);const b=box(g,.12,.22,.018,M(0x111216,{r:.3}),0,0,0);
  const scr=label(g,tex||canvasTex(64,128,(c)=>{c.fillStyle='#3a7bff';c.fillRect(0,0,64,128)}),.106,.2,0,0,.0105,0,1.2);return {g,scr}}

// ---------- props ----------
export function gallon(parent,x,y,z,{col=0x2f7de1,s=1,ry=0,cap=0x0047FF,label:lb=true}={}){
  const g=grp(parent,x,y,z,ry);g.scale.setScalar(s);
  const pts=[];for(let i=0;i<=12;i++){const k=i/12;const yy=k*.5;const r=.165+.012*Math.sin(k*Math.PI)-(k>.86?(k-.86)*.6:0);pts.push(new THREE.Vector2(r,yy))}
  pts.push(new THREE.Vector2(.06,.53),new THREE.Vector2(.05,.6));
  const body=mesh(g,new THREE.LatheGeometry(pts,22),new THREE.MeshStandardMaterial({color:col,roughness:.15,metalness:0,transparent:true,opacity:.82,emissive:col,emissiveIntensity:.22}),0,0,0);
  for(const yy of[.14,.3])mesh(g,new THREE.TorusGeometry(.172,.008,6,24),M(col,{r:.3}),0,yy,0).rotation.x=Math.PI/2;
  cyl(g,.055,.055,.05,M(cap,{r:.4}),0,.62,0,14);
  // water level
  cyl(g,.15,.15,.42,new THREE.MeshStandardMaterial({color:0x8fd4ff,transparent:true,opacity:.35,emissive:0x2a7fd6,emissiveIntensity:.25}),0,.22,0,18);
  if(lb)label(g,signTex('AquaLinis',{w:256,h:96,size:44,round:16,bg:'#ffffff',fg:'#0047FF'}),.18,.07,0,.25,.175,0,.4);
  return g;
}
export function wheel(parent,x,y,z,r=.28,ry=Math.PI/2){const g=grp(parent,x,y,z,ry);const t=mesh(g,new THREE.TorusGeometry(r*.82,r*.2,10,26),M(0x1b1c20,{flat:false,r:.9}),0,0,0);
  cyl(g,r*.42,r*.42,.07,M(0xc9ccd2,{m:.6,r:.35}),0,0,0,16).rotation.x=Math.PI/2;for(let i=0;i<6;i++){const sp=box(g,.02,r*1.2,.02,M(0xaab0b8,{m:.6,r:.4}),0,0,0);sp.rotation.z=i*Math.PI/6}
  return g}
// motorcycle with a sidecar cart full of gallons (Filipino water delivery)
export function deliveryBike(parent,x,z,ry=0,{gallons=6,sign='AquaLinis',body=0x0047FF}={}){
  const g=grp(parent,x,0,z,ry);const W1=[];const dark=M(0x202328,{r:.5}),chrome=M(0xd5d8de,{m:.7,r:.25,flat:false});
  const moto=model(g,'kr/vehicle-motorcycle',{s:.85});moto.traverse(o=>{if(o.isMesh&&/wheel/.test(o.name))W1.push(o)});
  // sidecar (local +x side), frame bar to the bike
  const sc=grp(g,1.0,0,-.15);const sw=wheel(sc,.5,.25,-.05,.25);W1.push(sw);
  const bar=cyl(g,.03,.03,.9,chrome,.5,.32,-.15,8);bar.rotation.z=Math.PI/2;const bar2=cyl(g,.03,.03,.9,chrome,.5,.32,.45,8);bar2.rotation.z=Math.PI/2;
  box(sc,1.0,.08,1.5,dark,0,.42,0);
  const wm=M(0xf4f1ea,{r:.7});box(sc,1.0,.42,.05,wm,0,.66,.74);box(sc,1.0,.42,.05,wm,0,.66,-.74);box(sc,.05,.42,1.5,wm,.5,.66,0);box(sc,.05,.42,1.5,wm,-.5,.66,0);
  box(sc,1.02,.1,1.52,M(body,{r:.5}),0,.9,0);
  for(const [px,pz] of[[.47,.7],[-.47,.7],[.47,-.7],[-.47,-.7]])cyl(sc,.025,.025,.95,chrome,px,1.38,pz,6);
  box(sc,1.15,.06,1.65,M(body,{r:.5}),0,1.86,0);label(sc,signTex(sign,{w:1024,h:200,size:110,round:12,bg:'#ffffff',fg:'#0047FF'}),1.0,.2,0,1.72,.83,0,.5);
  label(sc,signTex(sign,{w:1024,h:200,size:110,round:12,bg:'#0047FF',fg:'#fff'}),.96,.22,.51,.68,0,Math.PI/2,.4);
  const gl=[];for(let i=0;i<gallons;i++){const cx=-.25+(i%2)*.5,cz=-.5+Math.floor(i/2)%3*.5,cy=.46+Math.floor(i/6)*.62;gl.push(gallon(sc,cx,cy,cz,{s:1.15,ry:i}))}
  g.userData={wheels:W1,gallons:gl,sidecar:sc};
  return g;
}
export function rider(parent,bike,opts={}){const P=person(bike,{x:0,z:-.25,shirt:0x2DE8B3,helmet:0x0047FF,h:.9,...opts});P.g.position.set(0,.3,-.18);P.pose(RIDE);return P}
export const RIDE={alx:-1.25,arx:-1.25,alz:-.22,arz:.22,aly:.0,flx:-.25,frx:-.25,ll:-1.35,lr:-1.35,llz:-.16,lrz:.16,kl:1.5,kr:1.5,tx:.28,hx:-.2};
export function house(parent,x,z,{w=3.2,h=2.8,d=2.6,col=0xf0c987,roof=0x9aa4ad,door=0x7a4b2a,lit=false,win=2,ry=0,second=false,sari=false,sign=null}={}){
  const g=grp(parent,x,0,z,ry);const wall=M(col);box(g,w,h,d,wall,0,h/2,-d/2);
  if(second){box(g,w*.9,h*.75,d*.9,M(col),0,h+h*.375,-d/2);}
  const top=second?h*1.75:h;
  // corrugated roof
  const rf=grp(g,0,top+.12,-d/2);rf.rotation.x=.18;const n=Math.round(w*6);for(let i=0;i<n;i++){const b=box(rf,w*1.12/n*.92,.06,d*1.25,M(i%2?roof:roof-0x0a0a0a,{m:.4,r:.5}),-w*.56+(i+.5)*w*1.12/n,0,0);}
  const wl=lit?M(0xffe6a8,{e:0xffc35a,ei:1.4}):M(0x34405a,{r:.3});
  for(let i=0;i<win;i++){const wx=-w/2+(i+.5)*w/win+(i===0&&!sari?.0:0);if(i===Math.floor(win/2)&&!sari){box(g,.7,1.5,.06,M(door),wx,.75,.02);continue}
    box(g,.8,.7,.05,wl,wx,1.55,.02);box(g,.92,.08,.12,M(0xffffff),wx,1.16,.05);for(let j=0;j<3;j++)box(g,.03,.7,.04,M(0x2b2b2b),wx-.27+j*.27,1.55,.05)}
  if(second)for(let i=0;i<win;i++){const wx=-w*.45+(i+.5)*w*.9/win;box(g,.7,.6,.05,wl,wx,h+h*.4,-d*.05+.02)}
  if(sari){box(g,w*.6,.9,.05,M(0x2d2318),0,1.35,.03);box(g,w*.62,.06,.3,M(0x6b4a2a),0,.88,.15);for(let i=0;i<6;i++)box(g,.18,.26,.12,M([0xff5a5a,0xffd34a,0x2DE8B3,0x5aa0ff][i%4]),-w*.25+i*.2,1.05,.1);
    for(let i=0;i<8;i++)box(g,.02,.9,.02,M(0x8a8f96,{m:.5}),-w*.3+i*w*.6/7,1.35,.07)}
  if(sign)label(g,sign,w*.8,w*.2,0,(second?top-.2:h-.25),.04,0,.6);
  // plants
  for(let i=0;i<2;i++){const px=(i?1:-1)*(w/2-.3);cyl(g,.18,.14,.3,M(0xb5532f),px,.15,.35,8);sph(g,.28,M(0x3f9a4a),px,.5,.35,1);sph(g,.2,M(0x52b85a),px+.12,.66,.3,1)}
  return g;
}
export function pole(parent,x,z,h=6){const g=grp(parent,x,0,z);cyl(g,.09,.12,h,M(0x8b8f94,{r:.9}),0,h/2,0,8);const cb=box(g,1.2,.08,.08,M(0x5b5e63),0,h-.4,0);
  box(g,.3,.4,.25,M(0x6e7378),.35,h-.9,.05);return {g,top:new THREE.Vector3(x,h-.4,z)}}
export function wires(parent,a,b,sag=.6,col=0x16181c,n=3){for(let k=0;k<n;k++){const A=a.clone().add(new THREE.Vector3((k-1)*.5,0,0)),B=b.clone().add(new THREE.Vector3((k-1)*.5,0,0));
  const mid=A.clone().lerp(B,.5);mid.y-=sag+k*.15;const curve=new THREE.QuadraticBezierCurve3(A,mid,B);mesh(parent,new THREE.TubeGeometry(curve,24,.015,4,false),M(col),0,0,0,false)}}
export function banderitas(parent,a,b,sag=.4,n=16){const mid=a.clone().lerp(b,.5);mid.y-=sag;const curve=new THREE.QuadraticBezierCurve3(a,mid,b);mesh(parent,new THREE.TubeGeometry(curve,20,.01,3,false),M(0x222222),0,0,0,false);
  const cols=[0xff4d4d,0xffd23f,0x2DE8B3,0x3a7bff,0xffffff,0xff8a3d];for(let i=1;i<n;i++){const p=curve.getPoint(i/n);const sh=new THREE.Shape();sh.moveTo(-.13,0);sh.lineTo(.13,0);sh.lineTo(0,-.3);
    const m=mesh(parent,new THREE.ShapeGeometry(sh),M(cols[i%cols.length],{ds:true}),p.x,p.y,p.z,false);const t=curve.getTangent(i/n);m.rotation.y=Math.atan2(-t.z,t.x)}}
export function tree(parent,x,z,s=1){const g=grp(parent,x,0,z);cyl(g,.12*s,.16*s,1.6*s,M(0x7a5232),0,.8*s,0,7);for(let i=0;i<4;i++)sph(g,(.7-.1*i)*s,M([0x3f8f46,0x4fa556,0x36803d][i%3]),Math.sin(i*2)*.4*s,(1.9+i*.35)*s,Math.cos(i*2)*.3*s,1);return g}
export function cloud(parent,x,y,z,s=1){const g=grp(parent,x,y,z);const m=M(0xffffff,{e:0xffffff,ei:.35,flat:false});for(let i=0;i<5;i++)sph(g,(.9-Math.abs(i-2)*.18)*s,m,(i-2)*.75*s,Math.sin(i)*.15*s,0,2);g.traverse(o=>{o.castShadow=false});return g}
export function road(parent,{z=6,w=7,len=120,col=0x3a3f4a}={}){const r=mesh(parent,new THREE.PlaneGeometry(len,w),M(col,{r:1}),0,.01,z,false);r.rotation.x=-Math.PI/2;
  for(let i=-len/6;i<len/6;i++){const l=box(parent,1.4,.01,.14,M(0xffffff,{e:0x444444}),i*3,.02,z,false)}
  const curb=box(parent,len,.16,.25,M(0xd6d2c8),0,.08,z-w/2,false);const curb2=box(parent,len,.16,.25,M(0xd6d2c8),0,.08,z+w/2,false);return r}
// 3D phone with a changeable screen
export function phone3d(parent,x,y,z,{s=1,tex=null}={}){const g=grp(parent,x,y,z);g.scale.setScalar(s);const b=mesh(g,new THREE.BoxGeometry(.78,1.6,.08),M(0x14151a,{r:.25,m:.3,flat:false}),0,0,0);
  const scr=label(g,tex||canvasTex(390,800,(c)=>{c.fillStyle='#000';c.fillRect(0,0,390,800)}),.72,1.52,0,0,.041,0,1.1);return {g,scr}}
export function smoke(parent,x,y,z,n=6){const g=grp(parent,x,y,z);const ps=[];for(let i=0;i<n;i++){const m=sph(g,.12,new THREE.MeshStandardMaterial({color:0xffffff,transparent:true,opacity:.5,roughness:1,emissive:0xffffff,emissiveIntensity:.3}),0,0,0,1);m.castShadow=false;ps.push(m)}
  g.userData.tick=(t)=>ps.forEach((m,i)=>{const k=((t*.5+i/n)%1);m.position.set(Math.sin(i*3+t)*.15*k,k*1.4,Math.cos(i*2)*.1*k);m.scale.setScalar(.6+k*2.2);m.material.opacity=.55*(1-k)});return g}

// ---------- DOM helpers ----------
export const $=(h)=>{const d=document.createElement('div');d.innerHTML=h.trim();return d.firstChild};
export function layer(){const d=document.createElement('div');d.className='layer';document.getElementById('stage').appendChild(d);return d}
const PEND=[];
export function setImg(im,src){if(im.dataset.src===src)return;im.dataset.src=src;im.src=src;PEND.push(im.decode().catch(()=>{}))}
// iPhone frame playing a clip: clip frames at 30 fps in clips/<name>/NNNN.jpg
export const CLIPN={};
export function phoneDom(parent,{clip=null,still=null,w=420,x=330,y=600,rot=0,dark=false,mask=[],z=5}={}){
  const el=$(`<div class="iph" style="width:${w}px;left:${x}px;top:${y}px;transform:rotate(${rot}deg);z-index:${z}"><div class="iscr"><img/>${mask.map(m=>`<i class="msk" style="left:${m[0]}%;top:${m[1]}%;width:${m[2]}%;height:${m[3]}%"></i>`).join('')}</div><b class="isl"></b></div>`);
  parent.appendChild(el);const im=el.querySelector('img');
  const o={el,im,set(sec){if(clip){const n=CLIPN[clip]||9999;const f=Math.max(1,Math.min(n,Math.floor(sec*FPS)+1));setImg(im,`clips/${clip}/${String(f).padStart(4,'0')}.jpg`)}else if(still)setImg(im,still)},
    clip(c){clip=c},xf(tx,ty,s=1,r=rot){el.style.transform=`translate(${tx}px,${ty}px) rotate(${r}deg) scale(${s})`},zoom(k,fx=.5,fy=.5){im.style.transformOrigin=`${fx*100}% ${fy*100}%`;im.style.transform=`scale(${k})`}};
  if(still)setImg(im,still);return o}
export function deviceDom(parent,{clip,kind='laptop',w=900,x=90,y=500,z=4}={}){
  const el=$(`<div class="dev ${kind}" style="width:${w}px;left:${x}px;top:${y}px;z-index:${z}"><div class="dscr"><img/></div>${kind==='laptop'?'<i class="base"></i>':''}</div>`);parent.appendChild(el);const im=el.querySelector('img');
  return {el,im,set(sec){const n=CLIPN[clip]||9999;const f=Math.max(1,Math.min(n,Math.floor(sec*FPS)+1));setImg(im,`clips/${clip}/${String(f).padStart(4,'0')}.jpg`)},xf(tx,ty,s=1,r=0){el.style.transform=`translate(${tx}px,${ty}px) rotate(${r}deg) scale(${s})`},zoom(k,fx=.5,fy=.5){im.style.transformOrigin=`${fx*100}% ${fy*100}%`;im.style.transform=`scale(${k})`}}}

// ---------- captions from word timings ----------
export function captions(words0,{hl=[],blue=[],y=1330,max=3}={}){
  const el=$(`<div class="capw" style="top:${y}px"></div>`);document.getElementById('capwrap').appendChild(el);
  const words=words0.map(w=>[w[0],w[1],String(w[2]).trim()]).filter(w=>w[2]&&!/^(um+|uh+|uhm|hmm+|ah+|eh+)[.,!?]*$/i.test(w[2]));
  // chunk: break on punctuation or max words or gap
  const ch=[];let cur=[];
  words.forEach((w,i)=>{cur.push(w);const txt=w[2];const nx=words[i+1];const gap=nx?nx[0]-w[1]:9;
    const len=cur.reduce((a,w)=>a+w[2].length+1,0)+(nx?nx[2].length:0);if(/[.,!?]$/.test(txt)||cur.length>=max||gap>.25||!nx||len>17){ch.push(cur);cur=[]}});
  const norm=s=>s.toLowerCase().replace(/[^a-z0-9ñ₱]/g,'');
  let last=-1;
  return {el,y0:y,chunks:ch,set(t){let idx=-1;for(let i=0;i<ch.length;i++){const a=ch[i][0][0]-.05,b=(ch[i+1]?Math.min(ch[i+1][0][0]-.05,ch[i][ch[i].length-1][1]+.6):ch[i][ch[i].length-1][1]+.6);if(t>=a&&t<b){idx=i;break}}
    if(idx<0){el.style.opacity=0;return}el.style.opacity=1;
    if(idx!==last){last=idx;el.innerHTML=ch[idx].map(w=>{let s=w[2].replace(/[.,]$/,'');const n=norm(s);const cls=hl.includes(n)?'k':blue.includes(n)?'kb':'';return `<span class="wd ${cls}" data-s="${w[0]}">${s}</span>`}).join(' ')}
    const a=ch[idx][0][0];const k=clamp((t-a+.05)/.14);const fit=Math.min(1,900/Math.max(1,el.offsetWidth));el.style.transform=`translateX(-50%) scale(${fit*(.82+.18*back(k,2.4))})`;
    el.querySelectorAll('.wd').forEach(s=>{s.style.opacity=t>=+s.dataset.s-.06?1:.38})}}}

// ---------- the reel ----------
export const MARKS=[];export function mark(a,k='pop'){if(window.__t0!=null)MARKS.push([+(window.__t0+a).toFixed(3),k])}
export function reel({shots,dur,words,cap={}}){
  renderer();const C=captions(words,cap);
  let cur=null;
  window.seek=async(t)=>{let s=shots.find(s=>t>=s.t0&&t<s.t1)||shots[shots.length-1];
    if(s!==cur){if(cur&&cur.dom)cur.dom.style.display='none';cur=s;if(s.dom)s.dom.style.display='block'}
    const lt=t-s.t0;window.__t0=null;s.update&&s.update(lt,t,s);
    for(const sc of [s.scene].filter(Boolean)){sc.traverse(o=>{o.userData.tick&&o.userData.tick(t)})}
    if(s.scene){if(!s.scene.userData.fill){const f=new THREE.DirectionalLight(0xffffff,s.scene.userData.fillI??.9);f.castShadow=false;s.scene.add(f);s.scene.add(f.target);s.scene.userData.fill=f}
      const f=s.scene.userData.fill;f.position.copy(s.cam.position).add(new THREE.Vector3(0,1.2,0));const dir=new THREE.Vector3();s.cam.getWorldDirection(dir);f.target.position.copy(s.cam.position).add(dir.multiplyScalar(5));
      R.domElement.style.display='block';R.render(s.scene,s.cam)}else R.domElement.style.display='none';
    C.el.style.top=(s.capY||C.y0)+'px';C.el.classList.toggle('top',(s.capY||C.y0)<700);C.set(t);document.getElementById('capwrap').style.display=s.nocap?'none':'block';
    await Promise.all(PEND.splice(0));return true};
  window.collect=()=>{MARKS.length=0;for(const s of shots){window.__t0=s.t0;try{s.update&&s.update(.001,s.t0+.001,s)}catch(e){}}window.__t0=null;const m={};MARKS.forEach(([t,k])=>m[t+k]=[t,k]);return {cuts:shots.map(s=>s.t0),marks:Object.values(m).sort((a,b)=>a[0]-b[0]),dur}};
  window.DUR=dur;window.__ready=true;
}

// ---------- more barangay props ----------
export function laundry(parent,a,b,n=7){const mid=a.clone().lerp(b,.5);mid.y-=.25;const cv=new THREE.QuadraticBezierCurve3(a,mid,b);mesh(parent,new THREE.TubeGeometry(cv,16,.01,3,false),M(0xdddddd),0,0,0,false);
  const cols=[0xff7a7a,0x7ab8ff,0xffe37a,0xffffff,0x9be3b0,0xd7a6ff];for(let i=1;i<n;i++){const p=cv.getPoint(i/n);const c=box(parent,.34,.42+hash(i)*.2,.02,M(cols[i%6],{ds:true}),p.x,p.y-.24,p.z,true);const t=cv.getTangent(i/n);c.rotation.y=Math.atan2(-t.z,t.x)}}
export function chair(parent,x,z,col=0xe8423c,ry=0){const g=grp(parent,x,0,z,ry);const m=M(col,{r:.5});box(g,.46,.05,.44,m,0,.45,0);box(g,.46,.5,.05,m,0,.72,-.2);for(const[a,b]of[[-.2,-.18],[.2,-.18],[-.2,.18],[.2,.18]])cyl(g,.025,.03,.45,m,a,.22,b,6);return g}
export function dog(parent,x,z,ry=0,col=0xc89a5a){const g=grp(parent,x,0,z,ry);const m=M(col,{flat:false});const b=mesh(g,new THREE.CapsuleGeometry(.14,.36,4,8),m,0,.32,0);b.rotation.x=Math.PI/2;
  sph(g,.13,m,0,.48,.28,1);box(g,.08,.06,.1,M(0x222222),0,.46,.42);for(const s of[-1,1]){box(g,.05,.09,.04,m,s*.08,.6,.26)}for(const[a,c]of[[-.08,-.15],[.08,-.15],[-.08,.15],[.08,.15]])cyl(g,.035,.035,.24,m,a,.12,c,5);
  const tl=cyl(g,.02,.02,.24,m,0,.42,-.28,5);tl.rotation.x=-.8;return g}
export function tricycle(parent,x,z,ry=0,col=0xd62f2f){const g=grp(parent,x,0,z,ry);wheel(g,0,.28,.8);wheel(g,0,.28,-.5);const m=M(col,{flat:false,r:.35});
  box(g,.2,.3,1.1,m,0,.5,.15);box(g,.28,.1,.5,M(0x111111),0,.78,-.2);const sc=grp(g,.85,0,0);wheel(sc,.42,.26,0);box(sc,1,1.1,1.5,m,0,.95,0);box(sc,1.08,.08,1.6,M(0xffffff),0,1.52,0);
  box(sc,.02,.5,.9,M(0x2a3346,{op:.7}),-.51,1.15,0);label(sc,signTex('TODA 12',{w:512,h:128,size:70,bg:'#ffd23f',fg:'#222'}),.8,.2,.51,.7,0,Math.PI/2,.3);return g}
export function bench(parent,x,z,ry=0){const g=grp(parent,x,0,z,ry);const m=M(0x8a5a32);box(g,1.6,.08,.4,m,0,.45,0);box(g,1.6,.3,.06,m,0,.75,-.18);for(const a of[-.7,.7]){box(g,.06,.45,.36,m,a,.22,0)}return g}
export function drum(parent,x,z,col=0x2a6fd6){const g=grp(parent,x,0,z);cyl(g,.3,.3,.9,M(col,{flat:false,r:.4}),0,.45,0,16);for(const y of[.2,.7])mesh(g,new THREE.TorusGeometry(.305,.02,5,20),M(col-0x111111),0,y,0).rotation.x=Math.PI/2;return g}
export function fence(parent,x,z,len=4,ry=0,col=0x2DE8B3){const g=grp(parent,x,0,z,ry);box(g,len,.05,.05,M(col),0,.9,0);box(g,len,.05,.05,M(col),0,.4,0);for(let i=0;i<=len*4;i++)box(g,.04,1,.04,M(col),-len/2+i*.25,.5,0);return g}
// zoomed crop of a clip: shows region [y0,y1] (fractions) of the screen, in a rounded card
export function zoomDom(parent,{clip,w=760,x=160,y=700,y0=.2,y1=.45,rot=0,z=7}={}){
  const ar=1390/640;const vis=(y1-y0)*ar*w; // visible height
  const el=$(`<div class="zoom" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${vis}px;overflow:hidden;border-radius:36px;border:6px solid #0B1633;box-shadow:0 16px 0 #0B1633,0 30px 60px rgba(0,0,0,.35);background:#fff;transform:rotate(${rot}deg);z-index:${z}"><img style="position:absolute;left:0;top:${-y0*ar*w}px;width:${w}px"/></div>`);
  parent.appendChild(el);const im=el.querySelector('img');
  return {el,set(sec){const n=CLIPN[clip]||9999;const f=Math.max(1,Math.min(n,Math.floor(sec*FPS)+1));setImg(im,`clips/${clip}/${String(f).padStart(4,'0')}.jpg`)},xf(tx,ty,s=1,r=rot){el.style.transform=`translate(${tx}px,${ty}px) rotate(${r}deg) scale(${s})`}}}

// ---------- CC0 model library (KayKit, Kenney, Quaternius) ----------
import {GLTFLoader} from './lib/jsm/loaders/GLTFLoader.js';
import {FBXLoader} from './lib/jsm/loaders/FBXLoader.js';
const GL=new GLTFLoader(),FL=new FBXLoader();const MOD={};
export const MODEL_BASE=(window.MODEL_BASE||'models/');
const ALIAS=[[/^city\//,'kaykit-city/'],[/^rest\//,'kaykit-restaurant/'],[/^furn\//,'kaykit-furniture/'],[/^kr\//,'kenney-racing/'],[/^kc\//,'kenney-city/'],[/^q\/(Animal_Pack_Vol2|Farm_Animals_Animated_)\//,'q-animals/'],[/^q\/Furniture_Pack\//,'q-furniture/']];
const murl=(n)=>{let p=n;for(const [a,b] of ALIAS)p=p.replace(a,b);if(!/\.(gltf|glb|fbx)$/.test(p))p+=/^kenney-/.test(p)?'.glb':/^q-/.test(p)?'.fbx':'.gltf';return MODEL_BASE+p};
export async function preload(names){await Promise.all([...new Set(names)].filter(n=>!MOD[n]).map(async n=>{const u=murl(n);try{const o=u.endsWith('.fbx')?await FL.loadAsync(u):(await GL.loadAsync(u)).scene;
  o.traverse(m=>{if(m.isMesh){m.castShadow=true;m.receiveShadow=true;const ms=Array.isArray(m.material)?m.material:[m.material];ms.forEach(x=>{if(x.map)x.map.colorSpace=THREE.SRGBColorSpace;x.side=THREE.FrontSide})}});
  const b=new THREE.Box3().setFromObject(o);o.userData.box=b;MOD[n]=o}catch(e){console.warn('model fail',n,e.message)}}))}
// place a model: h = target height (m) or s = scale; base sits on y
export function model(parent,n,{x=0,y=0,z=0,ry=0,rx=0,s=null,h=null,w=null,tint=null}={}){const src=MOD[n];if(!src){console.warn('missing model',n);return grp(parent,x,y,z,ry)}
  const o=src.clone(true);const b=src.userData.box;const size=b.getSize(new THREE.Vector3());let k=s??1;if(h)k=h/size.y;if(w)k=w/Math.max(size.x,size.z);
  const g=grp(parent,x,y,z,ry);g.rotation.x=rx;o.scale.setScalar(k);o.position.set(-(b.min.x+b.max.x)/2*k,-b.min.y*k,-(b.min.z+b.max.z)/2*k);
  if(tint)o.traverse(m=>{if(m.isMesh){m.material=m.material.clone();m.material.color.set(tint)}});g.add(o);return g}
