// Reel: 47 na MINE (Ate May, ukay live selling, Tala Apparel screens)
import * as K from './kit.js';
export default async function(E){
const {THREE,world,cam,camPath,person,canvasTex,signTex,label,box,cyl,sph,grp,M,mesh,layer,$,phoneDom,deviceDom,zoomDom,io,ou,back,clamp,lerp,wob,hash,chair,dog}=E;const bed=K.bed;
const V=await (await fetch('/voices/stud3.json')).json();
await E.preload(['furn/bed_single_A','furn/bed_double_B','furn/lamp_standing','furn/lamp_table','furn/shelf_B_large_decorated','furn/shelf_A_small','furn/pictureframe_large_A','furn/pictureframe_medium','furn/rug_oval_A','furn/rug_rectangle_stripes_A','furn/cactus_medium_A','furn/cactus_small_B','furn/cabinet_small_decorated','furn/couch_pillows','furn/table_low','furn/pillow_A','furn/book_set','furn/armchair_pillows','city/box_A','city/box_B','furn/chair_stool']);
const md=E.model;
const words=V.flatMap(s=>s.w).map(w=>[w[0],w[1],w[2].trim()]).reduce((a,w)=>{if(w[2].startsWith('-')&&a.length){a[a.length-1][2]+=w[2];a[a.length-1][1]=w[1]}else a.push(w);return a},[]);

// ---------- Ate May's ukay room (live selling) ----------
const S=world({sky:['#2a1d4a','#5a3a7a'],sun:[3,8,6],sunCol:0xfff0e0,sunI:1.2,hemi:[0xffe0f0,0x5a4060,1.0],ground:null,shadow:10});
K.room(S,{col:0xf7c8d8,floor:0xb88a62});
const R=K.ringLight(S,1.3,1.5,1.0);
const MAY=person(S,{x:0,z:-.6,shirt:0xff4d8a,skin:'c',hairStyle:'long',hair:0x2a1810});
K.clothesRack(S,-1.9,-2.4,0,9);K.clothesRack(S,1.9,-2.4,0,9);K.boxes(S,-3,-.8,4);K.boxes(S,2.8,-1.2,3,'SALE');
// the blouse she holds up (real product photo)
const bl=E.billboard(S,'img/c-tala-apparel_terno-sleeve-blouse.webp',.75,.75,-.55,1.35,-.2,.95);
// banner
label(S,signTex('LIVE UKAY',{w:1024,h:220,size:120,bg:'#ff2d55'}),1.6,.34,1.9,2.35,-3.9,0,.8);
md(S,'furn/rug_oval_A',{x:0,z:.2,w:2.6});md(S,'furn/shelf_B_large_decorated',{x:-3.2,z:-3.6,h:2.0});md(S,'furn/pictureframe_large_A',{x:-1.2,y:2.1,z:-3.92,h:.7});md(S,'furn/cactus_medium_A',{x:3.3,z:-3.4,h:.9});
md(S,'city/box_A',{x:-3.3,z:-1.9,w:.6});md(S,'city/box_B',{x:-3.3,y:.55,z:-1.9,w:.5});md(S,'furn/chair_stool',{x:.6,z:-1.2,h:.7});md(S,'furn/lamp_standing',{x:3.4,z:-1.9,h:1.8});
for(let i=0;i<6;i++)E.cloud&&0;
// buyers in their rooms (x=20 and x=30)
const B1r=grp(S,20,0,0);box(B1r,6,.05,6,M(0xc8a07a),0,0,0,false);box(B1r,6,4,.1,M(0xbfe3ff),0,2,-2);box(B1r,.1,4,6,M(0xa8d0f0),-3,2,1);
md(B1r,'furn/bed_single_A',{x:1.3,z:-1.0,h:.9,ry:0});md(B1r,'furn/lamp_table',{x:-.1,y:.62,z:-1.6,h:.5});md(B1r,'furn/cabinet_small_decorated',{x:-.1,z:-1.6,h:.62});md(B1r,'furn/pictureframe_medium',{x:1.3,y:2.0,z:-1.93,h:.6});
md(B1r,'furn/shelf_A_small',{x:-1.6,y:1.6,z:-1.85,w:1});md(B1r,'furn/book_set',{x:-1.6,y:1.68,z:-1.82,w:.5});md(B1r,'furn/rug_rectangle_stripes_A',{x:.2,z:.2,w:2.4});md(B1r,'furn/cactus_small_B',{x:-2.5,z:-1.5,h:.5});
const BUY1=person(S,{x:19.6,z:0,shirt:0xffd23f,skin:'e',hairStyle:'bob',hair:0x3a2416});E.handPhone(BUY1,'R');
const B2r=grp(S,30,0,0);box(B2r,6,.05,6,M(0xa88a6a),0,0,0,false);box(B2r,6,4,.1,M(0xd7f2c6),0,2,-2);box(B2r,.1,4,6,M(0xc0e6b0),3,2,1);
md(B2r,'furn/couch_pillows',{x:-1.0,z:-1.4,w:2.2});md(B2r,'furn/table_low',{x:-1.0,z:-.4,w:1});md(B2r,'furn/lamp_standing',{x:-2.5,z:-1.5,h:1.8});md(B2r,'furn/pictureframe_large_A',{x:.6,y:2.1,z:-1.93,h:.7});
md(B2r,'furn/shelf_B_large_decorated',{x:2.2,z:-1.7,h:1.9});md(B2r,'furn/rug_oval_A',{x:-.4,z:.1,w:2.4});md(B2r,'furn/cactus_medium_A',{x:1.2,z:-1.6,h:.8});
const BUY2=person(S,{x:30.2,z:0,shirt:0x7ab8ff,skin:'b',hairStyle:'bun',hair:0x1a120c});E.handPhone(BUY2,'R');
const Ca=cam(36),Cb=cam(32);

// ---------- DOM ----------
// live comments feed
const LA=layer();LA.innerHTML=`<div class="title" style="top:290px;font-size:90px"><span class="r" id="n47">47</span> NA MINE<br><span class="k">1 BLOUSE</span></div><div class="tag" style="left:70px;top:520px;background:#ff2d55;color:#fff">● LIVE</div>`;
const names=['Joy','Liza','Mae','Bea','Nica','Kat','Rose','Tess','Ana','Grace','Lyn','Jen','Cha','Ivy','Dina','Mila'];
const feed=$(`<div style="position:absolute;left:60px;top:760px;width:560px;height:560px;overflow:hidden;-webkit-mask-image:linear-gradient(transparent,#000 22%)"></div>`);LA.append(feed);
const rows=[];for(let i=0;i<40;i++){const r=$(`<div style="display:flex;gap:14px;align-items:center;margin:10px 0;font-family:PJ7;font-size:40px;color:#fff;text-shadow:0 2px 6px #000"><i style="width:52px;height:52px;border-radius:50%;background:hsl(${i*47%360},70%,60%);flex:none"></i><span><b style="font-family:PJ">${names[i%16]}</b> MINE${i%5==2?' po!!':i%7==3?' ✋':''}</span></div>`);feed.append(r);rows.push(r)}
const LB=layer();const b1=$(`<div class="bub" style="left:400px;top:300px">Ate, ako po una! 🙋‍♀️</div>`);LB.append(b1);
const LC=layer();const b2=$(`<div class="bub" style="left:110px;top:300px">Hala, ako kaya! 😤</div>`);LC.append(b2);
const LD=layer();LD.insertAdjacentHTML('afterbegin','<div style="position:absolute;inset:0;backdrop-filter:blur(10px);background:rgba(26,18,48,.62)"></div>');LD.innerHTML=`<div class="title" style="top:290px;font-size:84px">PAREHO PA<br><span class="r">1 SECOND</span></div>`;
const cmt=(n,c)=>`<div style="display:flex;gap:18px;align-items:center;background:#fff;border-radius:30px;padding:22px 28px;margin:24px 0;border:5px solid #0B1633;box-shadow:0 10px 0 #0B1633"><i style="width:80px;height:80px;border-radius:50%;background:${c};flex:none"></i><div style="font-family:PJ7;font-size:36px;color:#111"><b style="font-family:PJ">${n}</b><br>MINE po</div><em style="margin-left:auto;font-style:normal;font-family:AX;font-size:40px;color:#ff2d55">8:42:07</em></div>`;
const cm=$(`<div style="position:absolute;left:90px;top:700px;width:900px">${cmt('Liza','#ffd23f')}${cmt('Mae','#7ab8ff')}</div>`);LD.append(cm);
const LE=layer();const blurE=$(`<div style="position:absolute;inset:0;backdrop-filter:blur(10px);background:rgba(11,22,51,.55)"></div>`);LE.append(blurE);LE.insertAdjacentHTML('beforeend',`<div class="title" style="top:330px;font-size:84px">PAANO KUNG<br>ANG <span class="k">NAUNA</span><br>MAY ORDER NA?</div>`);
const LF=layer();LF.style.background='linear-gradient(160deg,#2a2a7a,#0B1633)';LF.innerHTML=`<div class="title" style="top:290px;font-size:76px">SARILING APP<br>NI <span class="k">ATE MAY</span></div>`;
const pF=phoneDom(LF,{clip:'ta_send-payment',w:680,x:-10,y:450,rot:-3});const fChips=['PILI NG SIZE','ORDER','SEND PROOF'].map((t,i)=>{const c=$(`<div class="chip ${i==2?'m':'b'}" style="left:600px;top:${640+i*170}px;font-size:46px;z-index:9">${t}</div>`);LF.append(c);return c});
const LG=layer();LG.style.background='#2DE8B3';LG.innerHTML=`<div class="title" style="top:290px;font-size:80px;color:#fff">CHECK.<br><span style="color:#0047FF">APPROVE.</span></div>
<div id="blz" style="position:absolute;left:560px;top:760px;width:430px;z-index:7"><img src="img/c-tala-apparel_terno-sleeve-blouse.webp" style="width:100%;border-radius:36px;border:6px solid #0B1633;box-shadow:0 14px 0 #0B1633"><div id="so" class="chip" style="left:-30px;top:150px;font-size:66px;transform:rotate(-12deg)">SOLD OUT</div></div>`;
const pG=phoneDom(LG,{clip:'ta_check-payments',w:680,x:-10,y:450,rot:-3,mask:[[8,74.5,60,2.6]]});
const LH=layer();const ty=$(`<div class="bub" style="left:150px;top:300px">Na-order ko na po! 💕</div>`);LH.append(ty);
const LM=layer();LM.style.background='radial-gradient(circle at 50% 40%,#ff4d8a,#3a0a2a 80%)';
LM.innerHTML=`<div class="title" id="t1" style="top:290px;font-size:66px">MAY <span class="k">UKAY</span> KA?</div>
<div class="title" id="t2" style="top:290px;font-size:70px;opacity:0">COMMENT<br><span class="k">“SMART APP”</span></div>
<div class="tag" style="left:70px;top:1240px;z-index:9;transform:rotate(-4deg)">kita ng customer</div><div class="tag" style="left:640px;top:540px;z-index:9;transform:rotate(3deg)">hawak mo</div>
<div style="position:absolute;left:520px;top:1300px;font-family:AX;font-size:52px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:32px"> / month</span></div>`;
const dM=deviceDom(LM,{clip:'ta_orders-board-ipad',kind:'ipad',w:520,x:530,y:420,z:4});const pM=phoneDom(LM,{clip:'ta_send-payment',w:490,x:10,y:620,rot:-4,z:6});

LF.querySelectorAll('.title').forEach(e=>e.style.display='none');LG.querySelectorAll('.title').forEach(e=>e.style.display='none');LM.querySelectorAll('.title').forEach(e=>e.style.display='none');
if(typeof LM!=='undefined'){LM.querySelectorAll('.tag').forEach(e=>e.remove());LM.querySelectorAll('div[style*="font-family:AX"]').forEach(e=>e.remove());LM.insertAdjacentHTML('beforeend',`<div class="tag" style="left:640px;top:1165px;z-index:9;transform:rotate(3deg)">↑ hawak mo</div><div class="tag" style="left:530px;top:1240px;z-index:9;transform:rotate(-3deg)">← kita ng customer</div><div style="position:absolute;left:530px;top:1315px;font-family:AX;font-size:58px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:36px"> / month</span></div><div id="cta" class="chip b" style="left:530px;top:1395px;font-size:38px;line-height:1.15;text-align:center;z-index:9">COMMENT<br>“SMART APP”</div>`)}
const st=(t,a,d)=>back(clamp((t-a)/d),2.2);
const pop=(el,t,a,d=.25,r=0)=>{E.mark(a);const k=st(t,a,d);el.style.transform=`scale(${k}) rotate(${r}deg)`;el.style.opacity=k>0?1:0};
const hold=(P)=>P.pose({alx:-1.4,alz:-.5,flx:-.6,arz:.9,frx:-1.6,hz:.08});
const shots=[
 {t0:0,t1:3.75,scene:S,cam:Ca,dom:LA,update(lt){bl.visible=true;hold(MAY);MAY.talk(lt,lt<2.4?'happy':'shock',true);bl.position.y=1.35+Math.sin(lt*3)*.03;
   camPath(Ca,[[0,[-.9,1.75,3.7],[-.2,1.35,-.4],42],[3.75,[-.7,1.65,3.2],[-.2,1.4,-.4],40]],lt,{shake:.01});
   const n=Math.min(47,Math.floor(lt*16));LA.querySelector('#n47').textContent=n;rows.forEach((r,i)=>r.style.display=i<n?'flex':'none');feed.scrollTop=1e5;feed.style.transform=`translateY(${0}px)`;
   const shown=rows.filter(r=>r.style.display!=='none');shown.forEach((r,i)=>r.style.opacity=1);feed.firstChild&&0;LA.firstChild.style.transform=`scale(${st(lt,0,.3)})`;
   // keep latest 8 visible
   rows.forEach((r,i)=>{r.style.display=(i<n&&i>=n-8)?'flex':'none'})}},
 {t0:3.75,t1:6.7,scene:S,cam:Cb,dom:LB,update(lt){BUY1.pose({arx:-1.3,frx:-1.2,alz:-2.6,flx:-.3});BUY1.talk(lt,'happy',lt<2.4);
   camPath(Cb,[[0,[20.3,1.55,3.8],[19.6,1.1,0],40],[2.95,[20.2,1.5,3.4],[19.6,1.1,0],38]],lt,{shake:.015});pop(b1,lt,.1,.3,3);}},
 {t0:6.7,t1:9.4,scene:S,cam:Cb,dom:LC,update(lt){BUY2.pose({arx:-1.3,frx:-1.2,alx:-.15,alz:-.85,flx:-.9});BUY2.talk(lt,'angry',lt<2.4);
   camPath(Cb,[[0,[29.6,1.55,3.8],[30.3,1.1,0],40],[2.7,[29.7,1.5,3.4],[30.3,1.1,0],38]],lt,{shake:.015});pop(b2,lt,.1,.3,-3);}},
 {t0:9.4,t1:12.6,scene:S,cam:Ca,capY:1445,dom:LD,update(lt){bl.visible=true;hold(MAY);MAY.talk(lt,'shock',false);camPath(Ca,[[0,[-.9,1.75,3.9],[-.2,1.35,-.4],44],[3.2,[-.8,1.7,3.5],[-.2,1.4,-.4],42]],lt);LD.querySelector('.title').style.transform=`scale(${st(lt,.9,.3)})`;cm.querySelectorAll(':scope>div').forEach((d,i)=>{d.style.transform=`translateX(${(1-st(lt,.1+i*.25,.35))*(i?1100:-1100)}px)`})}},
 {t0:12.6,t1:15.55,scene:S,cam:Ca,dom:LE,update(lt){hold(MAY);MAY.mood('worry');bl.visible=true;camPath(Ca,[[0,[-.8,1.7,3.6],[-.2,1.4,-.4],42],[3,[-.7,1.65,3.2],[-.2,1.4,-.4],40]],lt);LE.querySelector('.title').style.transform=`scale(${st(lt,0,.3)})`}},
 {t0:15.55,t1:21.5,capY:300,dom:LF,update(lt){if(lt<1.0){E.setImg(pF.im,'img/ta_home.jpg');pF.zoom(1)}else if(lt<2.0){E.setImg(pF.im,'img/ta_menu.jpg');pF.zoom(1+.35*io(clamp((lt-1.2)/.6)),.75,.78)}else if(lt<3.6){E.setImg(pF.im,'img/ta_item.webp');pF.zoom(1)}else{pF.zoom(1);pF.set(9.5+(lt-3.6)*1.6)}pF.xf(0,(1-st(lt,0,.4))*900,1,-4);fChips.forEach((c,i)=>pop(c,lt,[2.1,3.4,4.3][i],.25,i%2?3:-3))}},
 {t0:21.5,t1:26.5,capY:300,dom:LG,update(lt){pG.set(2+lt*1.8);pG.xf(0,(1-st(lt,0,.4))*900,1,-4);const so=LG.querySelector('#so');pop(so,lt,2.1,.25,-12);LG.querySelector('#blz').style.transform=`translateX(${(1-st(lt,.2,.4))*700}px) rotate(${4+wob(lt)*2}deg)`}},
 {t0:26.5,t1:28.75,scene:S,cam:Cb,dom:LH,update(lt){BUY1.pose({arx:-1.3,frx:-1.2,alz:-.3});BUY1.talk(lt,'happy',lt<2.0);
   camPath(Cb,[[0,[20.4,1.55,3.6],[19.6,1.1,0],40],[2.25,[20.3,1.5,3.2],[19.6,1.1,0],38]],lt,{shake:.01});pop(ty,lt,.1,.3,-3);}},
 {t0:28.75,t1:36,capY:300,dom:LM,update(lt){pop(LM.querySelector('#cta'),lt,.2,.3,-2);dM.set(.5+lt*1.6);E.setImg(pM.im,'img/ta_menu.jpg');dM.xf((1-st(lt,0,.4))*600,0,1);pM.xf((1-st(lt,.2,.4))*-500,0,1,-4);LM.querySelector('#t1').style.opacity=lt<1.5?1:0;const t2=LM.querySelector('#t2');t2.style.opacity=lt>=1.5?1:0;t2.style.transform=`scale(${st(lt,1.5,.3)})`}},
];
E.reel({shots,dur:35.4,words,cap:{hl:['mine','blouse','nauna','order','approve','sold','smart','app','ukay'],blue:['may','size','proof','payment','second'],y:1350}});
}
