// Reel: Parehong Resipe (two siblings, two burger stalls, Kanto Smash screens)
import * as K from './kit.js';
export default async function(E){
const {THREE,world,cam,camPath,person,canvasTex,signTex,label,box,cyl,sph,grp,M,mesh,layer,$,phoneDom,deviceDom,zoomDom,pr,io,ou,back,clamp,lerp,wob,hash,house,pole,wires,tree,cloud,chair,dog,tricycle,bench,drum,banderitas}=E;
const V=await (await fetch('/voices/stud1.json')).json();
await E.preload(['rest/food_burger','rest/stove_single_countertop','rest/crate_buns','rest/crate_lettuce','rest/crate_tomatoes','rest/crate_cheese','rest/ketchup','rest/mustard','rest/menu','rest/table_round_A_decorated','rest/table_round_A','rest/chair_A','rest/chair_B','rest/fridge_A','rest/jar_A_medium','rest/pan_A','rest/papertowel','city/building_E_withoutBase','city/building_A_withoutBase','city/building_F_withoutBase','city/building_G_withoutBase','city/streetlight','city/car_hatchback','city/car_taxi','city/bush','city/trash_A','city/dumpster','city/bench','q/Farm_Animals_Animated_/Pug.fbx','rest/food_ingredient_burger_cooked']);
const words=V.flatMap(s=>s.w).map(w=>[w[0],w[1],w[2].trim().replace(/^recipes$/i,'resipe').replace(/^nanay\.$/,'Nanay.').replace(/^to\.$/,"’to.")]);

// ---------- food park kanto at night ----------
const S=world({sky:['#3a4fb8','#c86aa8','#ffb36a'],sun:[-6,10,9],sunCol:0xffd2a0,sunI:2.0,hemi:[0xc8d4ff,0x5a4a3a,1.15],ground:0x5a5f68,shadow:16});
const amb=new THREE.PointLight(0xffd9a0,14,14,1.3);amb.position.set(0,3.5,2);S.add(amb);
const rina=K.burgerStall(S,-1.5,0,{name:"RINA'S",col:0x8a8f99,col2:0xdddddd});
const pao=K.burgerStall(S,1.5,0,{name:"PAOLO'S",col:0xd62f2f,col2:0xffd23f,qr:true,board:true});
for(const st of[rina,pao])st.userData.burgers.forEach(b=>E.model(st,'rest/food_burger',{x:b[0],y:b[1],z:b[2],w:.26}));
for(let i=0;i<3;i++)K.stringLights(S,new THREE.Vector3(-4.5,3.6,.8+i*1.4),new THREE.Vector3(4.5,3.6,.8+i*1.4),18,.4);

const md=E.model;
md(S,'rest/table_round_A_decorated',{x:-3.4,z:3.2,h:.95});md(S,'rest/chair_A',{x:-3.4,z:4.1,ry:Math.PI,h:.95});md(S,'rest/chair_B',{x:-4.3,z:3.2,ry:Math.PI/2,h:.95});
md(S,'rest/table_round_A_decorated',{x:3.9,z:3.6,h:.95});md(S,'rest/chair_A',{x:4.8,z:3.6,ry:-Math.PI/2,h:.95});md(S,'rest/chair_B',{x:3.9,z:4.5,ry:Math.PI,h:.95});
// counters: stoves, crates, sauces
for(const sx of[-1.5,1.5]){md(S,'rest/stove_single_countertop',{x:sx-.75,y:1.04,z:-.15,w:.62});md(S,'rest/ketchup',{x:sx+.95,y:1.08,z:.25,h:.26});md(S,'rest/mustard',{x:sx+1.1,y:1.08,z:.25,h:.26});
  md(S,'rest/crate_buns',{x:sx-.9,z:-1.5,w:.7});md(S,'rest/crate_lettuce',{x:sx+.2,z:-1.55,w:.6});md(S,'rest/papertowel',{x:sx+.6,y:1.08,z:-.25,h:.3});md(S,'rest/jar_A_medium',{x:sx+.85,y:1.08,z:-.25,h:.2})}
md(S,'rest/fridge_A',{x:3.0,z:-1.6,h:1.6,ry:-.3});md(S,'rest/crate_tomatoes',{x:-3.0,z:-.9,w:.6});md(S,'rest/crate_cheese',{x:-3.1,y:.38,z:-.9,w:.55});
// patties on the griddles
for(const sx of[-1.5,1.5])for(let i=0;i<2;i++)md(S,'rest/food_ingredient_burger_cooked',{x:sx-.86+i*.2,y:1.2,z:-.1,w:.16});
// background street
md(S,'city/building_E_withoutBase',{x:-6.5,z:-5,h:6.5});md(S,'city/building_A_withoutBase',{x:0,z:-6,h:5.5});md(S,'city/building_F_withoutBase',{x:6.8,z:-5,h:6.8});md(S,'city/building_G_withoutBase',{x:-12,z:-4,h:7});
md(S,'city/streetlight',{x:-4.6,z:1.2,h:4.2,ry:Math.PI/2});md(S,'city/streetlight',{x:5,z:1.2,h:4.2,ry:-Math.PI/2});
md(S,'city/car_hatchback',{x:-7.2,z:6.5,ry:Math.PI/2,w:3.6});md(S,'city/car_taxi',{x:7.5,z:7,ry:-Math.PI/2,w:3.8});
for(const [bx,bz] of[[-4.9,-.2],[4.9,-.3],[-5.4,2.6],[5.6,2.4]])md(S,'city/bush',{x:bx,z:bz,h:1.1});md(S,'city/trash_A',{x:-3.4,z:-1.6,h:.5});md(S,'city/dumpster',{x:-8,z:-1.5,h:1.2,ry:.3});md(S,'city/bench',{x:6,z:4.6,w:1.6,ry:-Math.PI/2});
md(S,'q/Farm_Animals_Animated_/Pug.fbx',{x:.6,z:2.4,h:.45,ry:2.4});

const poles=[E.pole(S,-6,1.4,6).top,E.pole(S,6,1.4,6).top];E.wires(S,poles[0],poles[1],.8);
tricycle(S,-5.6,5.4,0.6);
for(let i=0;i<5;i++)cloud(S,-12+i*6,10+hash(i)*3,-20,1.6);
// cast
const RINA=person(S,{x:-1.5,z:-.9,shirt:0xff7a9a,skin:'c',hairStyle:'long',hair:0x24160f});
const PAO=person(S,{x:1.5,z:-.9,shirt:0x0047FF,skin:'b',cap:0xd62f2f});
const rPh=E.handPhone(RINA,'R');const pPh=E.handPhone(PAO,'R');
// queue at Paolo's
const Q=[];const qc=[0xffd23f,0x2DE8B3,0x7ab8ff,0xff9a5a,0xc9a6ff,0xffffff,0x9be3b0];
for(let i=0;i<7;i++)Q.push(person(S,{x:1.6+(i%2?.25:-.2)+i*.12,z:1.1+i*.75,ry:Math.PI,shirt:qc[i],skin:'abcde'[i%5],hairStyle:['short','long','bob','short','bun','short','long'][i],h:.95+hash(i)*.1}));
E.handPhone(Q[0],'R');
const CUST=person(S,{x:-1.5,z:.9,ry:Math.PI,shirt:0xffd23f,skin:'e',hairStyle:'bob',hair:0x3a2416});
const cPh=E.handPhone(CUST,'R');
// recipe card
const recipe=canvasTex(512,640,(c)=>{c.fillStyle='#fff4d8';c.fillRect(0,0,512,640);c.strokeStyle='#c0392b';c.lineWidth=10;c.strokeRect(14,14,484,612);c.fillStyle='#8a2a1a';c.font='56px CB';c.textAlign='center';c.fillText("Resipe ni Nanay",256,100);
  c.font='34px CB';c.textAlign='left';['1/4 beef, smash!','asin + paminta','keso sa ibabaw','toasted bun','secret sauce ❤'].forEach((t,i)=>{c.fillText('• '+t,50,190+i*80)})});
const rc=label(S,recipe,.72,.9,0,2.0,1.6,0,.6,true);
const C1=cam(36),C2=cam(30);

// ---------- DOM ----------
const LA=layer();LA.innerHTML=`<div class="title" style="top:300px">IISANG<br><span class="k">RESIPE</span></div>`;
const LB=layer();LB.innerHTML=`<div class="tag" style="left:150px;top:620px;transform:rotate(-5deg)">Rina</div><div class="tag" style="left:720px;top:600px;transform:rotate(4deg)">Paolo</div>`;
const LC=layer();const pila=$(`<div class="chip m" style="left:560px;top:430px">MAY PILA</div>`);const wala=$(`<div class="chip" style="left:80px;top:560px;font-size:54px;background:#8a8f99">WALA</div>`);LC.append(pila,wala);
const LD=layer();const bubs=[];['2 burger po','Ate available pa?','HM po?','Pick up 6pm','Seen ✓','Ate?? 😭','1 classic, 1 double','Asan na po order ko'].forEach((t,i)=>{const b=$(`<div class="bub" style="font-family:PJ;font-size:36px;left:${[80,560,140,600,70,520,160,560][i]}px;top:${[380,440,560,640,760,820,940,1000][i]}px;${i%2?'background:#0084ff;color:#fff':''}">${t}</div>`);LD.appendChild(b);bubs.push(b)});
const LE=layer();const lost=$(`<div class="chip" style="left:520px;top:440px;font-size:56px">NAWALA</div>`);LE.appendChild(lost);
const LF=layer();LF.style.background='#f4efe4';LF.innerHTML=`<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(11,22,51,.16) 2px,transparent 2.2px);background-size:22px 22px"></div>
<div style="position:absolute;left:0;top:0;width:540px;height:1920px;background:#8a8f99;opacity:.25"></div><div style="position:absolute;left:540px;top:0;width:540px;height:1920px;background:#0047FF;opacity:.18"></div>
<img src="img/c-kanto-smash_classic-smash.webp" style="position:absolute;left:40px;top:640px;width:470px;filter:grayscale(.6) drop-shadow(0 30px 30px rgba(0,0,0,.3))"><img src="img/c-kanto-smash_classic-smash.webp" style="position:absolute;left:570px;top:640px;width:470px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.3))">
<div class="title" id="f1" style="top:300px;color:#fff">SAME BURGER<br><span class="k">SAME PRICE</span></div><div class="title" id="f2" style="top:300px;opacity:0">IBA LANG ANG<br><span class="k">SISTEMA</span></div>
<div class="tag" style="left:150px;top:1180px">papel + chat</div><div class="tag" style="left:650px;top:1180px;background:#2DE8B3">sariling app</div>`;
const LG=layer();const scan=$(`<div class="chip b" style="left:540px;top:430px;font-size:60px">SCAN LANG</div>`);LG.appendChild(scan);
const LH=layer();LH.style.background='linear-gradient(160deg,#d62f2f,#7a1010)';
const pH=phoneDom(LH,{clip:'ks_stamp-card-qr',w:720,x:180,y:455,rot:-2});
const LI=layer();LI.style.background='radial-gradient(circle at 50% 45%,#2f66ff,#0B1633 80%)';
const dI=deviceDom(LI,{clip:'ks_new-orders-laptop',kind:'laptop',w:1040,x:20,y:560,z:4});const chips=['NEW','PREPARING','READY'].map((t,i)=>{const c=$(`<div class="chip b" style="left:${[95,390,720][i]}px;top:520px;font-size:44px;z-index:9">${t}</div>`);LI.appendChild(c);return c});
const LJ=layer();LJ.style.background='#2DE8B3';
const pJ1=phoneDom(LJ,{clip:'ks_give-stamp',w:600,x:-10,y:480,rot:-4,mask:[[17,11.2,44,2.8]]});const pJ2=phoneDom(LJ,{clip:'ks_stamp-card-qr',w:600,x:490,y:570,rot:4,z:6});
const tg1=$(`<div class="tag" style="left:60px;top:405px;z-index:9">hawak mo</div>`),tg2=$(`<div class="tag" style="left:640px;top:490px;z-index:9">kita ng suki</div>`);LJ.append(tg1,tg2);
const LK=layer();const wow=$(`<div class="bub" style="left:120px;top:460px">Ganito lang pala?! 😳</div>`);LK.appendChild(wow);
const LL=layer();LL.innerHTML=`<div style="position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(rgba(11,22,51,.85),rgba(11,22,51,0))"></div><div class="title" style="top:290px;font-size:88px">IKAW,<br>SI PAOLO<br>O SI RINA?</div><div class="tag" style="left:230px;top:900px;transform:rotate(-4deg)">RINA</div><div class="tag" style="left:690px;top:900px;transform:rotate(4deg)">PAOLO</div>`;
const LM=layer();LM.style.background='radial-gradient(circle at 50% 40%,#d62f2f,#3a0808 80%)';
LM.innerHTML=`<div class="tag" style="left:530px;top:1140px;z-index:9;transform:rotate(-3deg)">← kita ng customer</div><div class="tag" style="left:700px;top:1060px;z-index:9;transform:rotate(3deg)">↑ hawak mo</div>
<div style="position:absolute;left:530px;top:1225px;font-family:AX;font-size:66px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:34px"> / month</span></div>
<div id="cta" class="chip b" style="left:525px;top:1320px;font-size:44px;line-height:1.15;text-align:center;z-index:9">COMMENT<br>“SMART APP”</div>`;
const dM=deviceDom(LM,{clip:'ks_new-orders-laptop',kind:'laptop',w:1000,x:40,y:420,z:4});const pM=phoneDom(LM,{clip:'ks_stamp-card-qr',w:470,x:25,y:760,rot:-4,z:6});

const st=(t,a,d)=>back(clamp((t-a)/d),2.2);
const pop=(el,t,a,d=.25,r=0)=>{E.mark(a);const k=st(t,a,d);el.style.transform=`scale(${k}) rotate(${r}deg)`;el.style.opacity=k>0?1:0};
const reset=()=>{rc.visible=false;RINA.pose({});PAO.pose({});PAO.g.position.set(1.5,0,-.9);PAO.g.rotation.y=0;RINA.mood('smile');PAO.mood('smile');RINA.g.position.set(-1.5,0,-.9);RINA.g.rotation.y=0;CUST.g.visible=false;Q.forEach(q=>{q.g.visible=true;q.pose({});})};
const idle=(P,t,s)=>P.parts.head.rotation.y=Math.sin(t*1.3+s)*.15;

const shots=[
 {t0:0,t1:1.75,scene:S,cam:C1,dom:LA,update(lt){reset();rc.visible=true;rc.rotation.y=Math.sin(lt*2)*.25;rc.position.y=2.3+Math.sin(lt*3)*.05;Q.forEach(q=>q.g.visible=false);
   camPath(C1,[[0,[0,2.3,6.6],[0,2.2,1.2],42],[1.75,[0,2.25,5.8],[0,2.2,1.2],42]],lt);LA.firstChild.style.transform=`scale(${st(lt,0,.3)})`;}},
 {t0:1.75,t1:3.05,scene:S,cam:C1,dom:LB,update(lt){reset();Q.forEach(q=>q.g.visible=false);RINA.pose({arz:2.6,frx:-.4});PAO.pose({alz:-2.6,flx:-.4});RINA.talk(lt,'happy',false);PAO.talk(lt,'happy',false);
   camPath(C1,[[0,[0,2.2,7.6],[0,1.5,-.4],46],[1.3,[0,2.1,7.0],[0,1.5,-.4],46]],lt);LB.querySelectorAll('.tag').forEach((e,i)=>pop(e,lt,.1+i*.15,.25,i?4:-5));}},
 {t0:3.05,t1:4.7,scene:S,cam:C1,dom:LC,update(lt,t){reset();Q.forEach((q,i)=>{q.g.visible=true;q.parts.head.rotation.y=Math.sin(t*2+i)*.3});RINA.mood('sad');
   camPath(C1,[[0,[-2.6,3.6,9.6],[.6,1.0,1.6],46],[1.65,[-1.8,3.4,9.0],[.8,1.0,1.6],46]],lt);pop(pila,lt,.35,.3,4);pop(wala,lt,.7,.3,-5);}},
 {t0:4.7,t1:7.85,scene:S,cam:C2,dom:LD,update(lt){reset();Q.forEach(q=>q.g.visible=false);RINA.pose({arx:-1.3,frx:-1.1,alx:-.9,flx:-1.2,hx:.3});RINA.talk(lt,lt<1.6?'worry':'shock',false);
   const sh=Math.sin(lt*30)*.006;camPath(C2,[[0,[-.6,1.75,2.4],[-1.5,1.4,-.9],38],[3.1,[-.9,1.65,1.9],[-1.5,1.45,-.9],34]],lt,{shake:.02});bubs.forEach((b,i)=>pop(b,lt,.15+i*.33,.2,i%2?3:-3));}},
 {t0:7.85,t1:13.2,scene:S,cam:C2,dom:LE,update(lt){reset();Q.forEach(q=>q.g.visible=false);CUST.g.visible=true;const leave=clamp((lt-4.2)/1.2);CUST.g.position.set(lerp(-2.25,-4.4,io(leave)),0,lerp(.95,3.0,io(leave)));
   CUST.g.rotation.y=leave>0?-2.3:2.55;if(leave>0)CUST.walk(lt,1);else CUST.pose({arx:-.4,arz:.4,frx:-1.3,hz:.12,hy:.3});CUST.talk(lt,lt<3?'worry':'sad',lt<4.9);RINA.mood('sad');RINA.pose({hx:.2});
   camPath(C2,[[0,[-.9,1.7,4.4],[-2.0,1.2,.1],44],[5.3,[-1.1,1.65,4.0],[-2.0,1.2,.1],42]],lt,{shake:.012});pop(lost,lt,1.3,.3,6);}},
 {t0:13.2,t1:16.45,dom:LF,update(lt){const f1=LF.querySelector('#f1'),f2=LF.querySelector('#f2');f1.style.opacity=lt<2.05?1:0;f2.style.opacity=lt>=2.05?1:0;f1.style.transform=`scale(${st(lt,0,.3)})`;f2.style.transform=`scale(${st(lt,2.05,.3)})`;
   LF.querySelectorAll('img').forEach((im,i)=>im.style.transform=`translateY(${(1-st(lt,.1+i*.15,.35))*900}px) rotate(${(i?4:-4)+wob(lt,i)*2}deg)`);LF.querySelectorAll('.tag').forEach((e,i)=>pop(e,lt,2.3+i*.2,.25,i?3:-3));}},
 {t0:16.45,t1:19.5,scene:S,cam:C2,dom:LG,update(lt){reset();Q.forEach(q=>q.g.visible=false);const P=Q[0];P.g.visible=true;P.g.position.set(1.55,0,1.28);P.g.rotation.y=2.68;P.pose({arx:-1.45,frx:-.7,hx:.3});PAO.talk(lt,'happy',false);
   camPath(C2,[[0,[3.5,1.6,1.7],[1.4,1.2,.5],40],[3,[3.3,1.55,1.5],[1.4,1.2,.5],38]],lt,{shake:.01});pop(scan,lt,.6,.3,-4);}},
 {t0:19.5,t1:21.75,capY:300,dom:LH,update(lt){pH.set(lt*1.2);pH.xf(0,(1-st(lt,0,.4))*900,1+lt*.02,-2+wob(lt)*.6)}},
 {t0:21.75,t1:25.45,capY:300,dom:LI,update(lt){dI.set(1+lt*2.6);dI.xf(0,(1-st(lt,0,.4))*700,1);const z=1+.7*io(clamp((lt-.6)/.8));dI.zoom(z,.45,.2);chips.forEach((c,i)=>pop(c,lt,[1.35,2.05,2.95][i],.25,i%2?3:-3))}},
 {t0:25.45,t1:30.25,capY:300,dom:LJ,update(lt){pJ1.set(5.5+lt*1.3);pJ2.set(lt*.6);pJ1.xf(0,(1-st(lt,0,.4))*900,1,-4);pJ2.xf(0,(1-st(lt,2.3,.4))*900,1,4);pop(tg1,lt,.4,.25,-4);pop(tg2,lt,2.6,.25,4)}},
 {t0:30.25,t1:34.4,scene:S,cam:C2,dom:LK,update(lt){reset();Q.forEach(q=>q.g.visible=false);RINA.g.position.set(.2,0,.8);RINA.g.rotation.y=1.0;PAO.g.position.set(1.3,0,.8);PAO.g.rotation.y=-1.0;PAO.pose({arx:-1.4,frx:-.6});RINA.talk(lt,lt<1.8?'smile':'shock',lt>1.8);PAO.talk(lt,'happy',lt<1.4);
   camPath(C2,[[0,[.75,1.6,4.2],[.75,1.3,.8],40],[4.1,[.75,1.55,3.7],[.75,1.3,.8],38]],lt,{shake:.01});pop(wow,lt,1.9,.3,-3);}},
 {t0:34.4,t1:37.05,scene:S,cam:C1,nocap:true,dom:LL,update(lt,t){reset();Q.forEach((q,i)=>{q.g.visible=true;q.parts.head.rotation.y=Math.sin(t*2+i)*.3});RINA.mood('sad');PAO.talk(lt,'happy',false);camPath(C1,[[0,[-.4,3.9,9.6],[.2,1.0,0],46],[2.65,[.3,3.7,9.0],[.2,1.0,0],46]],lt);LL.querySelector('.title').style.transform=`scale(${st(lt,0,.3)})`;LL.querySelectorAll('.tag').forEach((e,i)=>pop(e,lt,.3+i*.2,.25,i?4:-4))}},
 {t0:37.05,t1:45,capY:300,dom:LM,update(lt){dM.set(.5+lt*1.6);E.setImg(pM.im,'img/ks_menu.webp');dM.xf(0,(1-st(lt,0,.4))*-500,1);pM.xf((1-st(lt,.2,.4))*-500,0,1,-4);pop(LM.querySelector('#cta'),lt,.2,.3,-2)}},
];
E.reel({shots,dur:44.6,words,cap:{hl:['resipe','pila','stamp','qr','board','ready','tap','phone','smart','app'],blue:['rina','paolo','sistema','order','bayad'],y:1350}});
}
