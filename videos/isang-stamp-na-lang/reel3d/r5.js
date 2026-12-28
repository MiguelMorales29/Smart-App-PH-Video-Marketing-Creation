// Reel: Isang Stamp na Lang (Kuya Jun, Kapé Juan coffee cart)
import * as K from './kit.js';
export default async function(E){
const {THREE,world,cam,camPath,person,canvasTex,signTex,label,box,cyl,sph,grp,M,mesh,layer,$,phoneDom,deviceDom,zoomDom,io,ou,back,clamp,lerp,wob,hash,house,tree,cloud,chair,dog,bench,banderitas}=E;
const V=await (await fetch('/voices/stud5.json')).json();
await E.preload(['rest/table_round_A','rest/chair_A','rest/chair_B','city/bench','city/bush','city/streetlight','city/car_taxi','city/trash_A','furn/couch_pillows','furn/shelf_B_small_decorated','furn/pictureframe_medium','furn/lamp_standing','furn/rug_rectangle_A','furn/cactus_medium_B','city/box_A','rest/jar_D_medium','rest/jar_B_medium','q/Animal_Pack_Vol2/Dog.fbx','furn/shelf_A_big','furn/book_set']);
const md=E.model;
const words=V.flatMap(s=>s.w).map(w=>[w[0],w[1],w[2].trim().replace(/^to\.$/,"’to.").replace(/^to\?$/,"’to?").replace(/^suki$/,'Suki')]);

const S=world({sky:['#7ab8ff','#cfe6ff','#ffe9c9'],sun:[8,14,10],sunI:2.3,ground:0xb9a98a,shadow:20});
// plaza: tiles, trees, banderitas
for(let i=-6;i<=6;i++)for(let j=-3;j<=6;j++)if((i+j)%2===0)box(S,1,.01,1,M(0xcdbf9f,{r:1}),i,.005,j,false);
const cart=K.coffeeCart(S,0,0,{name:'Kapé Juan'});
K.stringLights(S,new THREE.Vector3(-1.4,2.6,-.4),new THREE.Vector3(1.4,2.6,-.4),10,.15);
{const l=new THREE.PointLight(0xfff0dd,6,4,1.4);l.position.set(0,2.3,.6);S.add(l)}
const JUN=person(S,{x:0,z:-.95,shirt:0x0B1633,apron:0x8a5a32,skin:'b',hairStyle:'short',hair:0x1a120c});
house(S,-6,-3,{col:0xe8c1a0,win:2,second:true});house(S,6,-3,{col:0xbfe3c5,win:3,sari:true});
tree(S,-3.6,-1.8,1.3);tree(S,3.8,-1.6,1.1);
md(S,'rest/table_round_A',{x:-2.4,z:1.9,h:.8});md(S,'rest/chair_A',{x:-2.4,z:2.7,ry:Math.PI,h:.9});md(S,'rest/chair_B',{x:-3.2,z:1.9,ry:Math.PI/2,h:.9});
md(S,'rest/table_round_A',{x:2.7,z:2.1,h:.8});md(S,'rest/chair_A',{x:3.5,z:2.1,ry:-Math.PI/2,h:.9});md(S,'city/bench',{x:-4.4,z:-.4,w:1.6,ry:.4});
for(const [bx,bz] of[[-1.9,-1.6],[2.1,-1.7],[-5,1],[5.2,.8]])md(S,'city/bush',{x:bx,z:bz,h:.9});md(S,'city/streetlight',{x:-5.6,z:-1.2,h:4.2,ry:Math.PI/2});md(S,'city/trash_A',{x:1.6,z:-1.4,h:.5});
md(S,'city/car_taxi',{x:8,z:4.5,ry:-Math.PI/2,w:3.8});md(S,'q/Animal_Pack_Vol2/Dog.fbx',{x:2.6,z:.8,h:.5,ry:2.4});
for(let i=-2;i<3;i++)banderitas(S,new THREE.Vector3(i*3-1.5,3.6,-2.5),new THREE.Vector3(i*3+1.5,3.4,3),.6,12);
for(let i=0;i<5;i++)cloud(S,-12+i*6,10+hash(i)*3,-18,1.6);
// 14 paper stamp cards on the counter (hook)
const cards=[];const ctex=[K.stampCard('KAPÉ JUAN',9,{ink:'#6b3f22',bg:'#fff4e0'}),K.stampCard('KAPÉ JUAN',9,{ink:'#6b3f22',bg:'#f6ead2'})];
for(let i=0;i<14;i++){const m=K.cardMesh(S,ctex[i%2],0,0,0,.75);m.rotation.x=-Math.PI/2;cards.push(m)}
const layCards=(k)=>cards.forEach((m,i)=>{const a=(i-6.5)*.11;m.position.set(Math.sin(a)*1.1*k,1.17+i*.002,.3-Math.abs(i-6.5)*.025*k);m.rotation.z=-a*1.2*k})
// laundry corner (vignette 1) at x=20
const L=grp(S,20,0,0);box(L,6,.02,4,M(0xdfe7ef),0,.01,0,false);box(L,6,3,.1,M(0xb8d8ff),0,1.5,-1.5);
md(L,'furn/shelf_A_big',{x:1.6,z:-1.2,h:1.9});md(L,'city/box_A',{x:2.2,z:-.6,w:.5});md(L,'rest/jar_D_medium',{x:1.3,y:1.0,z:-1.2,h:.25});md(L,'rest/jar_B_medium',{x:1.7,y:1.0,z:-1.2,h:.25});
laundryLine:{E.laundry(L,new THREE.Vector3(-2.6,2.3,-1.0),new THREE.Vector3(.8,2.4,-1.0),6)}const wsh=K.washer(L,-.8,-1.0);K.washer(L,.3,-1.0);
const soggy=K.cardMesh(L,K.stampCard('KAPÉ JUAN',9,{ink:'#7a6a5a',bg:'#e8e2d4',soggy:true}),-.2,1.25,.1,.6);
const C1=person(S,{x:19.6,z:-.1,ry:-.3,shirt:0xff9a5a,skin:'c',hairStyle:'long'});
// bag vignette (2) at x=30
const B=grp(S,30,0,0);box(B,6,3,.1,M(0xffe0b0),0,1.5,-1.5);box(B,6,.02,4,M(0xc8a07a),0,.01,0,false);
md(B,'furn/couch_pillows',{x:-1.8,z:-1.0,w:2});md(B,'furn/pictureframe_medium',{x:.8,y:1.8,z:-1.43,h:.6});md(B,'furn/lamp_standing',{x:2,z:-1.1,h:1.7});md(B,'furn/rug_rectangle_A',{x:0,z:.3,w:2.4});md(B,'furn/cactus_medium_B',{x:1.4,z:-1.1,h:.7});const bg1=K.bag(B,-.5,-.6,0x8a5aff);
const C2=person(S,{x:30,z:-.2,shirt:0x2DE8B3,skin:'e',hairStyle:'bob'});
// pockets vignette (3) at x=40
const P3=grp(S,40,0,0);box(P3,6,3,.1,M(0xd7c6f2),0,1.5,-1.5);box(P3,6,.02,4,M(0xb8b0c8),0,.01,0,false);
md(P3,'furn/shelf_B_small_decorated',{x:-1.8,z:-1.2,h:1.3});md(P3,'furn/book_set',{x:1.5,y:1.0,z:-1.2,w:.5});md(P3,'furn/shelf_A_big',{x:1.7,z:-1.2,h:1.6});md(P3,'city/bush',{x:-2.6,z:-.9,h:.8});
const C3=person(S,{x:40,z:-.2,shirt:0xffd23f,skin:'a',hairStyle:'short',cap:0x0047FF});
// customer who comes back
const CB=person(S,{x:1.6,z:2.6,ry:-2.6,shirt:0xff6b8a,skin:'c',hairStyle:'bun'});const cbPh=E.handPhone(CB,'R');
const tumb=grp(S,0,0,0);cyl(tumb,.11,.1,.4,M(0x0047FF,{flat:false,r:.3}),0,.2,0,16);cyl(tumb,.115,.115,.07,M(0x222222,{flat:false}),0,.43,0,16);label(tumb,signTex('SUKI',{w:256,h:96,size:56,bg:'#ffffff',fg:'#0047FF',round:10}),.16,.06,0,.22,.112,0,.4);
const Ca=cam(36),Cb=cam(30);

// DOM
const LA=layer();LA.innerHTML=`<div class="title" style="top:300px;font-size:84px">14 STAMP CARDS<br><span class="r">KULANG NG ISA</span></div>`;
const ex=(t,l,tp)=>{const e=$(`<div class="chip" style="left:${l}px;top:${tp}px;font-size:54px">${t}</div>`);return e};
const LB=layer();const e1=ex('NABASA',560,310);LB.append(e1);
const LC=layer();const e2=ex('NAIWAN',560,310);LC.append(e2);
const LD=layer();const e3=ex('SAAN NA?',520,310);LD.append(e3);
const LE=layer();const qm=$(`<div class="title" style="top:430px;font-size:200px;left:560px;right:40px;color:#ffd23f">?</div>`);LE.append(qm);
const LF=layer();LF.style.background='linear-gradient(160deg,#6b3f22,#2a160b)';LF.innerHTML=`<div class="title" style="top:290px;font-size:76px">SA DASHBOARD<br>NI <span class="k">KUYA JUN</span></div>`;
const zF=zoomDom(LF,{clip:null,w:940,x:70,y:560,y0:.47,y1:.91,rot:-2});zF.set=()=>{};E.setImg(zF.el.querySelector('img'),'img/kj_owner_almost.png');
const almost=$(`<div class="chip m" style="left:560px;top:600px;z-index:9;font-size:58px">4 NA SUKI</div>`);const nine=$(`<div class="tag" style="left:110px;top:1240px;z-index:9">9 of 10 lahat</div>`);LF.append(almost,nine);
const LG=layer();LG.style.background='#0047FF';LG.innerHTML=`<div class="title" style="top:290px;font-size:78px">ISANG NEWS<br><span class="k">PARA SA KANILA</span></div>
<div class="toast" id="ts" style="top:600px;z-index:9"><div class="ic" style="background-image:url(img/c-kape-juan_prize.webp)"></div><div><b>Kapé Juan Coffee</b><span>Isang stamp na lang! Libre na ang Suki Tumbler mo ☕</span></div><em>now</em></div>`;
const pG=phoneDom(LG,{still:'img/kj_member_9of10.png',w:600,x:240,y:840,rot:3});
const LH=layer();const isa=$(`<div class="bub" style="left:100px;top:300px">Isa na lang pala ako! 😮</div>`);LH.append(isa);
const LI=layer();LI.style.background='#2DE8B3';LI.innerHTML=`<div class="title" style="top:290px;font-size:80px;color:#fff">PANG-10 STAMP<br><span style="color:#0047FF">LIBRE ANG TUMBLER</span></div><img id="pz" src="img/c-kape-juan_prize.webp" style="position:absolute;left:610px;top:900px;width:380px;border-radius:40px;border:6px solid #0B1633;box-shadow:0 14px 0 #0B1633;z-index:7">`;
const pI=phoneDom(LI,{clip:'kj_give-stamp',w:680,x:-10,y:450,rot:-4});const back1=$(`<div class="tag" style="left:620px;top:1330px;z-index:9">babalik bukas ☕</div>`);LI.append(back1);
const LM=layer();LM.style.background='radial-gradient(circle at 50% 40%,#8a5a32,#2a160b 80%)';
LM.innerHTML=`<div class="title" id="t1" style="top:290px;font-size:62px">ILAN ANG <span class="k">ISANG STAMP</span><br>NA LANG SA SHOP MO?</div>
<div class="title" id="t2" style="top:290px;font-size:70px;opacity:0">COMMENT<br><span class="k">“SMART APP”</span></div>
<div class="tag" style="left:70px;top:1240px;z-index:9;transform:rotate(-4deg)">kita ng customer</div><div class="tag" style="left:700px;top:420px;z-index:9;transform:rotate(3deg)">hawak mo</div>
<div style="position:absolute;left:520px;top:1300px;font-family:AX;font-size:52px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:32px"> / month</span></div>`;
const pM2=phoneDom(LM,{still:'img/kj_owner_almost.png',w:370,x:670,y:400,rot:4,z:5});const pM=phoneDom(LM,{clip:'kj_stamp-full',w:520,x:0,y:540,rot:-4,z:6});

LF.querySelectorAll('.title').forEach(e=>e.style.display='none');LG.querySelectorAll('.title').forEach(e=>e.style.display='none');LI.querySelectorAll('.title').forEach(e=>e.style.display='none');LM.querySelectorAll('.title').forEach(e=>e.style.display='none');
if(typeof LM!=='undefined'){LM.querySelectorAll('.tag').forEach(e=>e.remove());LM.querySelectorAll('div[style*="font-family:AX"]').forEach(e=>e.remove());LM.insertAdjacentHTML('beforeend',`<div class="tag" style="left:30px;top:465px;z-index:9;transform:rotate(-3deg)">kita ng customer ↓</div><div class="tag" style="left:650px;top:1275px;z-index:9;transform:rotate(3deg)">↑ hawak mo</div><div style="position:absolute;left:530px;top:1335px;font-family:AX;font-size:64px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:36px"> / month</span></div><div id="cta" class="chip b" style="left:525px;top:1415px;font-size:40px;line-height:1.15;text-align:center;z-index:9">COMMENT<br>“SMART APP”</div>`)}
const st=(t,a,d)=>back(clamp((t-a)/d),2.2);
const pop=(el,t,a,d=.25,r=0)=>{E.mark(a);const k=st(t,a,d);el.style.transform=`scale(${k}) rotate(${r}deg)`;el.style.opacity=k>0?1:0};
const reset=()=>{cards.forEach(c=>c.visible=false);tumb.visible=false;JUN.pose({});JUN.mood('smile');CB.g.position.set(1.6,0,2.6);CB.g.rotation.y=-2.6;CB.pose({})};
const shots=[
 {t0:0,t1:3.3,scene:S,cam:Ca,dom:LA,update(lt){reset();cards.forEach(c=>c.visible=true);layCards(ou(clamp(lt/.8)));JUN.pose({alx:-.6,arx:-.6,flx:-.6,frx:-.6,hx:.4});JUN.mood(lt<1.6?'smile':'worry');
   camPath(Ca,[[0,[0,2.3,2.6],[0,1.25,-.2],42],[3.3,[0,2.15,2.1],[0,1.25,-.2],40]],lt);LA.firstChild.style.transform=`scale(${st(lt,0,.3)})`;}},
 {t0:3.3,t1:6.75,scene:S,cam:Cb,dom:LB,update(lt){reset();wsh.userData.door.rotation.y=lt*6;C1.pose({alx:-.9,flx:-1.0,arz:.6,hx:.1});C1.talk(lt,lt<1?'shock':'sad',lt<2.6);soggy.rotation.z=Math.sin(lt*5)*.2;
   camPath(Cb,[[0,[20.4,1.6,3.9],[19.7,.95,-.5],40],[3.4,[20.2,1.55,3.4],[19.7,.95,-.5],38]],lt,{shake:.015});pop(e1,lt,.6,.3,5);}},
 {t0:6.75,t1:9.2,scene:S,cam:Cb,dom:LC,update(lt){reset();C2.pose({arx:-1.1,frx:-1.2,alx:-1.0,flx:-1.0,hx:.35,tx:.2});C2.talk(lt,'worry',lt<1.8);bg1.rotation.z=Math.sin(lt*9)*.1;
   camPath(Cb,[[0,[30.6,1.6,3.8],[30,.95,-.4],40],[2.4,[30.4,1.55,3.3],[30,.95,-.4],38]],lt,{shake:.015});pop(e2,lt,.5,.3,-5);}},
 {t0:9.2,t1:12.9,scene:S,cam:Cb,dom:LD,update(lt){reset();const s=Math.sin(lt*7);C3.pose({alx:-.1,arx:-.1,alz:-.85+s*.1,arz:.85-s*.1,flx:-1.2,frx:-1.2,hy:Math.sin(lt*3)*.5});C3.talk(lt,'worry',lt<2.8);
   camPath(Cb,[[0,[40.6,1.6,3.8],[40,1.0,-.3],40],[3.7,[40.4,1.55,3.3],[40,1.0,-.3],38]],lt,{shake:.015});pop(e3,lt,1.2,.3,4);}},
 {t0:12.9,t1:16.85,scene:S,cam:Ca,dom:LE,update(lt){reset();JUN.pose({arx:-2.4,frx:-1.8,arz:.2,hz:.15});JUN.talk(lt,lt<1.9?'sad':'smug',lt<3.6);cards.forEach(c=>c.visible=true);layCards(1);
   camPath(Ca,[[0,[1.2,1.7,2.8],[0,1.4,-.9],38],[3.95,[.8,1.65,2.2],[0,1.45,-.9],34]],lt,{shake:.01});qm.style.transform=`scale(${st(lt,1.9,.3)}) rotate(${wob(lt)*6}deg)`;qm.style.opacity=lt>1.9?1:0;}},
 {t0:16.85,t1:21.8,capY:300,dom:LF,update(lt){zF.xf(0,(1-st(lt,0,.4))*900,1+lt*.01,-2);pop(almost,lt,2.7,.3,5);pop(nine,lt,3.4,.25,-3)}},
 {t0:21.8,t1:27.5,capY:300,dom:LG,update(lt){const ts=LG.querySelector('#ts');const k=st(lt,1.7,.35);ts.style.transform=`translateY(${(1-k)*-500}px)`;pG.xf(0,(1-st(lt,.1,.4))*900,1,3);LG.querySelector('.title').style.transform=`scale(${st(lt,0,.3)})`}},
 {t0:27.5,t1:29.9,scene:S,cam:Cb,dom:LH,update(lt){reset();const k=io(clamp(lt/2.2));CB.g.position.set(lerp(2.6,.9,k),0,lerp(3.6,1.4,k));CB.g.rotation.y=-2.6;if(lt<2.2)CB.walk(lt,1);CB.pose(lt<2.2?{arx:-1.3,frx:-1.1,ll:Math.sin(lt*9)*.5,lr:-Math.sin(lt*9)*.5}:{arx:-1.3,frx:-1.1});CB.talk(lt,'shock',lt<1.8);
   camPath(Cb,[[0,[.2,1.5,5.4],[1.6,1.2,2.4],38],[2.4,[.1,1.5,4.8],[1.0,1.2,1.6],36]],lt,{shake:.01});pop(isa,lt,.2,.3,-3);}},
 {t0:29.9,t1:34.5,capY:300,dom:LI,update(lt){pI.set(.3+lt*.5);pI.xf(0,(1-st(lt,0,.4))*900,1,-5);const pz=LI.querySelector('#pz');pz.style.transform=`scale(${st(lt,1.4,.35)}) rotate(${6+wob(lt)*3}deg)`;pop(back1,lt,2.6,.3,-3)}},
 {t0:34.5,t1:42,capY:300,dom:LM,update(lt){pop(LM.querySelector('#cta'),lt,.2,.3,-2);pM.set(lt*.6);pM.xf((1-st(lt,0,.4))*-500,0,1,-4);pM2.xf((1-st(lt,.2,.4))*600,0,1,4);LM.querySelector('#t1').style.opacity=lt<2.5?1:0;const t2=LM.querySelector('#t2');t2.style.opacity=lt>=2.5?1:0;t2.style.transform=`scale(${st(lt,2.5,.3)})`}},
];
E.reel({shots,dur:41.8,words,cap:{hl:['stamp','card','dashboard','suki','tumbler','news','smart','app','isa'],blue:['jun','labahan','bag','kanila','libre'],y:1350}});
}
