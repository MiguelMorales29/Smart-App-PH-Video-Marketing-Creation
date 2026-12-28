// Reel: Alas-5:30 (Lola Remy's bakery, push to 41 suki)
import * as K from './kit.js';
export default async function(E){
const {THREE,world,cam,camPath,person,canvasTex,signTex,label,box,cyl,sph,grp,M,mesh,layer,$,phoneDom,deviceDom,zoomDom,io,ou,back,clamp,lerp,wob,hash,house,pole,wires,tree,cloud,dog,bench,tricycle,road}=E;
const V=await (await fetch('/voices/stud4.json')).json();
await E.preload(['rest/crate_buns','rest/oven','rest/kitchencounter_straight_A','rest/kitchencounter_straight_decorated','rest/jar_A_large','rest/jar_C_medium','rest/shelf_papertowel_decorated','rest/food_ingredient_bun','rest/crate','furn/bed_single_B','furn/lamp_table','furn/cabinet_small','furn/pictureframe_small_A','furn/rug_oval_B','furn/shelf_A_small','furn/book_set','furn/cactus_small_A','city/streetlight','city/bush','city/car_sedan','city/trash_A','q/Farm_Animals_Animated_/Pug.fbx']);
const md=E.model;
let words=V.flatMap(s=>s.w).map(w=>[w[0],w[1],w[2].trim()]).reduce((a,w)=>{if((w[2].startsWith('-')||w[2].startsWith('.'))&&a.length){a[a.length-1][2]+=w[2];a[a.length-1][1]=w[1]}else a.push(w);return a},[]);
words=words.map(w=>[w[0],w[1],w[2].replace(/^5\.30$/,'5:30')]);

// ---------- barangay at dawn ----------
const S=world({sky:['#0e1640','#3a3f8a','#ff9a6a'],sun:[-10,4,8],sunCol:0xffb28a,sunI:.9,hemi:[0x8a98e8,0x3a3040,1.15],ground:0x4a5060,shadow:24});
road(S,{z:5,w:5,col:0x2e323c});
const bak=K.bakeryShop(S,0,0,{lit:true});
md(bak,'rest/crate_buns',{x:1.2,z:.5,w:.7});md(bak,'rest/crate_buns',{x:1.95,z:.55,w:.7,ry:.3});md(bak,'rest/crate_buns',{x:1.55,y:.42,z:.5,w:.7,ry:-.2});
md(bak,'rest/kitchencounter_straight_decorated',{x:1.4,z:-2.5,w:1.1});md(bak,'rest/shelf_papertowel_decorated',{x:-.2,y:2.1,z:-2.85,w:.9});md(bak,'rest/jar_A_large',{x:-.9,y:1.02,z:-.2,h:.28});md(bak,'rest/jar_C_medium',{x:1.0,y:1.02,z:-.2,h:.22});
for(let i=0;i<6;i++)md(bak,'rest/food_ingredient_bun',{x:1.0+(i%3)*.35,y:1.2+Math.floor(i/3)*.45,z:-2.75,w:.2});
md(S,'city/streetlight',{x:-4,z:2.4,h:4.4,ry:Math.PI/2});md(S,'city/streetlight',{x:6,z:2.4,h:4.4,ry:Math.PI/2});md(S,'city/bush',{x:-3,z:.8,h:.9});md(S,'city/bush',{x:3.2,z:.9,h:.8});md(S,'city/trash_A',{x:-2.6,z:.9,h:.5});md(S,'city/car_sedan',{x:9,z:6.2,ry:-Math.PI/2,w:3.6});
const LOLA=person(S,{x:-.4,z:-1.1,shirt:0xffffff,apron:0xff9a5a,skin:'c',hairStyle:'bun',hair:0xd8d8d8});
const tray=K.trayPandesal(S);
const steam=E.smoke(S,0,0,0,7);
// houses with windows that light up
const H=[];const cols=[0x6a7ab8,0x7a6aa8,0x5a8aa8,0x8a7a9a];
const wins=[];
for(let i=0;i<10;i++){const x=-26+i*5.6;if(Math.abs(x)<4)continue;const g=house(S,x,-.6,{col:cols[i%4],win:2,second:i%2===0});}
for(let i=0;i<10;i++){const x=-28+i*5.8;const g=house(S,x,10.6,{ry:Math.PI,col:cols[(i+2)%4],win:2,second:i%3===0});}
// glowing windows (separate meshes we can switch on)
const wOn=M(0xffe6a8,{e:0xffc35a,ei:1.8}),wOff=M(0x1c2440,{r:.3});
for(let i=0;i<41;i++){const side=i%2;const x=-26+(i*2.7)%52;const y=side? 1.55:1.55+(i%3===0?2.1:0);const z=side?10.55:-.55;if(!side&&Math.abs(x)<3.2)continue;
  const w=box(S,.7,.55,.06,wOff,x+(hash(i)-.5)*.6,y,z,false);w.userData.on=hash(i+7)*1.3;wins.push(w)}
const poles=[];for(let i=-3;i<=3;i++)poles.push(E.pole(S,i*8+4,2.2,6).top);for(let i=0;i<poles.length-1;i++)wires(S,poles[i],poles[i+1],.7);
for(let i=0;i<4;i++)tree(S,-20+i*13,-4,1.2);md(S,'q/Farm_Animals_Animated_/Pug.fbx',{x:3,z:1.4,h:.4,ry:1.8});tricycle(S,-30,3.8,0);bench(S,3.4,.6,0);
const moon=sph(S,1.2,M(0xfff6d8,{e:0xfff0c0,ei:1.2,flat:false}),-12,16,-30,3);moon.castShadow=false;
for(let i=0;i<60;i++){const st=sph(S,.08,M(0xffffff,{e:0xffffff,ei:2}),-40+hash(i)*80,12+hash(i+3)*20,-40,0);st.castShadow=false}
// suki in bed (room at x=40)
const RM=grp(S,40,0,0);box(RM,6,.05,6,M(0x8a6a52),0,0,0,false);box(RM,6,4,.1,M(0x5a6aa8),0,2,-2);box(RM,.1,4,6,M(0x4a5a98),-3,2,1);K.bed(RM,0,-.6,0);
md(RM,'furn/cabinet_small',{x:-1.3,z:-1.5,h:.6});md(RM,'furn/lamp_table',{x:-1.3,y:.6,z:-1.5,h:.45});md(RM,'furn/pictureframe_small_A',{x:-.3,y:2.0,z:-1.93,h:.45});md(RM,'furn/rug_oval_B',{x:.2,z:.9,w:2});
md(RM,'furn/shelf_A_small',{x:-2.2,y:1.7,z:-1.85,w:.9});md(RM,'furn/book_set',{x:-2.2,y:1.78,z:-1.82,w:.45});md(RM,'furn/cactus_small_A',{x:2.4,z:-1.6,h:.45});
{const l=new THREE.PointLight(0xffd8a0,4,5,1.5);l.position.set(-1.2,1.3,-1.2);RM.add(l)}
const clock=label(RM,canvasTex(256,128,(c)=>{c.fillStyle='#111';c.fillRect(0,0,256,128);c.fillStyle='#ff4d4d';c.font='80px AX';c.textAlign='center';c.fillText('5:31',128,95)}),.32,.16,-1.05,.72,-1.4,0,1.4);
const winR=box(RM,1.2,1,.06,M(0xff9a6a,{e:0xff8a5a,ei:.8}),1.6,2.1,-1.94,false);
const SUKI=person(S,{x:40,z:-.8,shirt:0x7ab8ff,skin:'e',hairStyle:'short',hair:0x1a120c});const sPh=E.handPhone(SUKI,'R');
const Ca=cam(36),Cb=cam(30);

// ---------- DOM ----------
const LA=layer();LA.innerHTML=`<div class="title" style="top:290px;font-size:150px;color:#ffd23f">5:30<span style="font-size:70px"> AM</span></div><div class="tag" style="left:330px;top:500px;background:#0B1633;color:#fff;border-color:#fff">tulog pa ang barangay 💤</div>`;
const LB=layer();const luto=$(`<div class="chip m" style="left:540px;top:440px">LUTO NA!</div>`);LB.append(luto);
const LC=layer();LC.style.background='none';LC.insertAdjacentHTML('afterbegin','<div style="position:absolute;inset:0;backdrop-filter:blur(9px);background:rgba(28,16,8,.68)"></div>');LC.innerHTML=`<div class="title" style="top:290px;font-size:84px">ISANG <span class="k">TAP</span><br>NI LOLA REMY</div>
<div id="send" style="position:absolute;left:190px;top:820px;width:700px;padding:40px;border-radius:44px;background:#fff;border:6px solid #0B1633;box-shadow:0 16px 0 #0B1633;font-family:PJ;font-size:40px;color:#111">
<div style="font-size:30px;color:#888;font-family:PJ7">Write news</div><div style="margin:14px 0 26px">Mainit na ang pandesal! 🥖 Order na, pick up ng 6.</div>
<div style="display:flex;gap:18px;font-family:PJ7;font-size:30px;color:#555"><span style="background:#f1f1f4;padding:10px 20px;border-radius:20px">Everyone</span><span style="background:#f1f1f4;padding:10px 20px;border-radius:20px">41 phones</span></div>
<div id="btn" style="margin-top:30px;background:#8a4b2a;color:#fff;text-align:center;padding:24px;border-radius:30px">Send to 41 phones</div></div>
<div id="fing" style="position:absolute;left:560px;top:1180px;width:120px;height:120px;border-radius:50%;background:rgba(255,255,255,.35);border:6px solid #fff;z-index:9"></div>`;
const LD=layer();const n41=$(`<div class="chip m" style="left:300px;top:430px;font-size:86px">41 SUKI</div>`);LD.append(n41);
const toasts=[];for(let i=0;i<4;i++){const t=$(`<div class="toast" style="top:${600+i*40}px;transform:scale(.9)"><div class="ic" style="background-image:url(img/c-lola-remy_classic-pandesal.webp)"></div><div><b>Panaderya ni Lola Remy</b><span>Mainit na ang pandesal! 🥖</span></div><em>now</em></div>`);LD.append(t);toasts.push(t)}
const LE=layer();const uy=$(`<div class="bub" style="left:110px;top:300px">Uy! Mainit na daw 🥖</div>`);const ten=$(`<div class="chip b" style="left:600px;top:620px">10 PCS</div>`);LE.append(uy,ten);
const lock=$(`<div class="toast" style="top:820px;left:120px;width:840px"><div class="ic" style="background-image:url(img/c-lola-remy_classic-pandesal.webp)"></div><div><b>Panaderya ni Lola Remy</b><span>Mainit na ang pandesal! Order na, pick up ng 6.</span></div><em>5:31</em></div>`);LE.append(lock);
const LF=layer();LF.style.background='linear-gradient(160deg,#8a4b2a,#3a1a0a)';LF.innerHTML=`<div class="title" style="top:290px;font-size:80px">ORDER. <span class="k">6 AM</span><br>PICK UP</div>`;
const pF=phoneDom(LF,{clip:'lr_pickup-schedule',w:720,x:180,y:455,rot:-2});const six=$(`<div class="chip m" style="left:90px;top:1080px;z-index:9">6:00 AM</div>`);LF.append(six);
const LG=layer();LG.style.background='#f4efe4';LG.innerHTML=`<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(11,22,51,.14) 2px,transparent 2.2px);background-size:22px 22px"></div>
<div class="title" style="top:290px;font-size:78px;color:#0B1633;-webkit-text-stroke:0;text-shadow:none">WALANG POST<br>WALANG BOOST</div>
<div id="fb" style="position:absolute;left:80px;top:620px;width:420px;padding:28px;background:#fff;border-radius:30px;box-shadow:0 20px 40px rgba(0,0,0,.15);font-family:PJ7;font-size:28px;color:#444"><b style="font-family:PJ;color:#111">Page post</b><br>Reach: 37 people<div style="height:150px;background:#e8e2d4;border-radius:16px;margin-top:14px"></div><div style="margin-top:16px;background:#1877f2;color:#fff;text-align:center;padding:14px;border-radius:16px;font-family:PJ">Boost post</div><i style="position:absolute;left:-10px;right:-10px;top:48%;height:16px;background:#ff3b30;transform:rotate(-14deg);border-radius:8px"></i></div>`;
const pG=phoneDom(LG,{clip:'lr_get-app',w:600,x:470,y:560,rot:3});const dir=$(`<div class="chip b" style="left:300px;top:470px;z-index:9;font-size:48px">DIRETSO SA PHONE</div>`);LG.append(dir);
const LH=layer();const inst=$(`<div class="bub" style="left:110px;top:300px">Naka-install = una sila 😉</div>`);LH.append(inst);
const LI=layer();LI.innerHTML=`<div style="position:absolute;left:0;right:0;top:0;height:1000px;background:linear-gradient(rgba(42,22,11,.88),rgba(42,22,11,0))"></div><div class="title" style="top:330px;font-size:84px">GUSTO MO RIN<br>NG SARILING <span class="k">TAP</span><br>PARA SA SUKI MO?</div>`;
const LM=layer();LM.style.background='radial-gradient(circle at 50% 40%,#8a4b2a,#2a160b 80%)';
LM.innerHTML=`<div class="title" id="t2" style="top:290px;font-size:70px">COMMENT<br><span class="k">“SMART APP”</span></div>
<div class="tag" style="left:70px;top:1240px;z-index:9;transform:rotate(-4deg)">kita ng customer</div><div class="tag" style="left:600px;top:480px;z-index:9;transform:rotate(3deg)">hawak mo</div>
<div style="position:absolute;left:540px;top:1150px;font-family:AX;font-size:52px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:32px"> / month</span></div>`;
const dM=deviceDom(LM,{clip:'lr_orders-board-laptop',kind:'laptop',w:1000,x:40,y:420,z:4});const pM=phoneDom(LM,{clip:'lr_pickup-schedule',w:470,x:25,y:760,rot:-4,z:6});

LF.querySelectorAll('.title').forEach(e=>e.style.display='none');LG.querySelectorAll('.title').forEach(e=>e.style.display='none');LM.querySelectorAll('.title').forEach(e=>e.style.display='none');
if(typeof LM!=='undefined'){LM.querySelectorAll('.tag').forEach(e=>e.remove());LM.querySelectorAll('div[style*="font-family:AX"]').forEach(e=>e.remove());LM.insertAdjacentHTML('beforeend',`<div class="tag" style="left:700px;top:1060px;z-index:9;transform:rotate(3deg)">↑ hawak mo</div><div class="tag" style="left:530px;top:1140px;z-index:9;transform:rotate(-3deg)">← kita ng customer</div><div style="position:absolute;left:530px;top:1225px;font-family:AX;font-size:64px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:36px"> / month</span></div><div id="cta" class="chip b" style="left:525px;top:1320px;font-size:44px;line-height:1.15;text-align:center;z-index:9">COMMENT<br>“SMART APP”</div>`)}
const st=(t,a,d)=>back(clamp((t-a)/d),2.2);
const pop=(el,t,a,d=.25,r=0)=>{E.mark(a);const k=st(t,a,d);el.style.transform=`scale(${k}) rotate(${r}deg)`;el.style.opacity=k>0?1:0};
const winsAt=(k)=>wins.forEach(w=>w.material=(k>w.userData.on)?wOn:wOff);
const reset=()=>{tray.visible=false;steam.visible=false;winsAt(-1);LOLA.pose({});LOLA.g.position.set(-.4,0,-1.1);LOLA.g.rotation.y=0};
const shots=[
 {t0:0,t1:3.35,scene:S,cam:Ca,dom:LA,update(lt){reset();camPath(Ca,[[0,[5.5,3.2,8.0],[0,1.9,-.5],44],[3.35,[3.6,2.6,6.6],[0,1.8,-.5],42]],lt);LA.querySelector('.title').style.transform=`scale(${st(lt,0,.3)})`;pop(LA.querySelector('.tag'),lt,.8,.3,-2)}},
 {t0:3.35,t1:5.15,scene:S,cam:Cb,dom:LB,update(lt){reset();tray.visible=true;steam.visible=true;const k=ou(clamp(lt/.8));LOLA.g.position.set(-1.0,0,-1.4);LOLA.g.rotation.y=.5;
   tray.position.set(lerp(-1.5,-.7,k),lerp(.9,1.25,k),lerp(-1.95,-.9,k));steam.position.set(tray.position.x+.55,tray.position.y-.05,tray.position.z-.35);LOLA.pose({alx:-1.3,arx:-1.3,flx:-.4,frx:-.4});LOLA.talk(lt,'happy',lt<1.4);
   camPath(Cb,[[0,[.4,2.15,1.5],[-.9,1.45,-1.2],38],[1.8,[.25,2.05,1.15],[-.9,1.45,-1.2],34]],lt,{shake:.012});pop(luto,lt,.3,.3,5)}},
 {t0:5.15,t1:7.1,scene:S,cam:Cb,capY:1445,dom:LC,update(lt){reset();LOLA.pose({arx:-1.3,frx:-1.2});camPath(Cb,[[0,[1.8,2.0,3.6],[-.4,1.4,-1.1],42],[1.95,[1.5,1.95,3.2],[-.4,1.4,-1.1],40]],lt);const s=LC.querySelector('#send');s.style.transform=`translateY(${(1-st(lt,0,.35))*900}px)`;const f=LC.querySelector('#fing');const tap=clamp((lt-1.0)/.25);f.style.transform=`scale(${1-.3*Math.sin(tap*Math.PI)})`;f.style.opacity=lt>.7?1:0;
   LC.querySelector('#btn').style.background=lt>1.15?'#2DE8B3':'#8a4b2a';LC.querySelector('#btn').style.color=lt>1.15?'#0B1633':'#fff';LC.querySelector('#btn').textContent=lt>1.15?'Sent to 41 phones ✓':'Send to 41 phones'}},
 {t0:7.1,t1:9.3,scene:S,cam:Ca,dom:LD,update(lt){reset();winsAt(lt/1.6);camPath(Ca,[[0,[-16,4.5,5],[0,1.8,5],52],[2.2,[-13,4.0,5],[2,1.8,5],52]],lt);pop(n41,lt,.2,.3,-3);toasts.forEach((t,i)=>{const k=st(lt,.5+i*.25,.3);t.style.transform=`translateY(${(1-k)*-500+i*12}px) scale(${.92+i*.02})`;t.style.opacity=k>0?1:0})}},
 {t0:9.3,t1:14.1,scene:S,cam:Cb,dom:LE,update(lt){SUKI.g.position.set(40,.02,.45);SUKI.g.rotation.y=0;SUKI.pose({arx:-1.4,frx:-1.3,ll:-1.45,lr:-1.45,kl:1.45,kr:1.45,hx:.2,tx:-.05});SUKI.talk(lt,lt<.6?'shock':'happy',lt<4.4);
   camPath(Cb,[[0,[41.2,1.5,3.4],[39.9,1.05,-.8],42],[4.8,[41.0,1.45,3.0],[39.9,1.05,-.8],40]],lt,{shake:.01});pop(uy,lt,.1,.3,-3);pop(ten,lt,3.7,.3,4);const k=st(lt,0,.35);lock.style.transform=`translateY(${(1-k)*-700}px)`}},
 {t0:14.1,t1:17.35,capY:300,dom:LF,update(lt){if(lt<.9)E.setImg(pF.im,'img/lr_home.webp');else if(lt<1.8)E.setImg(pF.im,'img/lr_menu.jpg');else pF.set(7+(lt-1.8)*1.8);pF.xf(0,(1-st(lt,0,.4))*900,1,-3);pop(six,lt,2.6,.3,-4)}},
 {t0:17.35,t1:23.25,capY:300,dom:LG,update(lt){pG.set(lt*1.1);pG.xf(0,(1-st(lt,2.2,.4))*900,1,4);LG.querySelector('#fb').style.transform=`rotate(${-4+wob(lt)}deg) scale(${st(lt,0,.3)})`;pop(dir,lt,2.5,.3,3)}},
 {t0:23.25,t1:27.4,scene:S,cam:Cb,dom:LH,update(lt){reset();LOLA.g.position.set(.6,0,-.8);LOLA.pose({arx:-.6,frx:-1.4,arz:.4});LOLA.talk(lt,'smug',lt<3.4);
   camPath(Cb,[[0,[1.5,1.6,2.4],[.5,1.35,-.8],36],[4.1,[1.3,1.55,2.0],[.5,1.35,-.8],32]],lt,{shake:.01});pop(inst,lt,.6,.3,-3)}},
 {t0:27.4,t1:30.45,scene:S,cam:Ca,capY:1445,dom:LI,update(lt){reset();winsAt(2);camPath(Ca,[[0,[-6,2.6,9.5],[0,2.75,-.5],46],[3.05,[-4.6,2.5,8.5],[0,2.7,-.5],44]],lt);LI.querySelector('.title').style.transform=`scale(${st(lt,0,.3)})`}},
 {t0:30.45,t1:36,capY:300,dom:LM,update(lt){pop(LM.querySelector('#cta'),lt,.2,.3,-2);dM.set(.5+lt*1.6);E.setImg(pM.im,'img/lr_menu.jpg');dM.xf(0,(1-st(lt,0,.4))*-500,1);pM.xf((1-st(lt,.2,.4))*-500,0,1,-4);LM.querySelector('#t2').style.transform=`scale(${st(lt,.1,.3)})`}},
];
E.reel({shots,dur:35.6,words,cap:{hl:['tap','suki','pandesal','order','oras','post','boost','phone','app','smart'],blue:['remy','lola','barangay','bakery'],y:1350}});
}
