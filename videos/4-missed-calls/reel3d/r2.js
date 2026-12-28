// Reel: 4 Missed Calls (AquaLinis water station, Kuya Nonoy delivery)
export default async function(E){
const {zoomDom,laundry,chair,dog,tricycle,bench,drum,fence,THREE,world,cam,camPath,person,deliveryBike,rider,gallon,house,pole,wires,banderitas,tree,cloud,road,phone3d,canvasTex,signTex,label,box,cyl,sph,grp,M,mesh,layer,$,phoneDom,deviceDom,pr,io,ou,back,spr,clamp,lerp,wob,hash}=E;
const V=await (await fetch('/voices/stud2.json')).json();
await E.preload(['kr/vehicle-motorcycle','city/streetlight','city/car_sedan','city/car_taxi','city/car_hatchback','city/watertower','city/trash_A','city/bench','city/bush','city/box_A','city/box_B','city/dumpster','furn/cactus_medium_A','rest/crate','q/Animal_Pack_Vol2/Dog.fbx','q/Farm_Animals_Animated_/Pug.fbx','furn/chair_A','furn/table_small','rest/menu','furn/lamp_standing']);
const words=V.flatMap(s=>s.w);

// ---------- shared barangay street ----------
const S=world({sky:['#5aa8ff','#a9d4ff','#ffe9c9'],sun:[10,16,12],ground:0x8f9a7a,shadow:28});
road(S,{z:6,w:6.5});
// our water station (north side, faces +z)
const shop=grp(S,0,0,0);
box(shop,6,3.4,.2,M(0xffffff),0,1.7,-3.9);box(shop,.2,3.4,4,M(0xffffff),-2.9,1.7,-2);box(shop,.2,3.4,4,M(0xffffff),2.9,1.7,-2);box(shop,6.2,.5,4.2,M(0x0047FF),0,3.55,-2);box(shop,6,.05,4,M(0xd9d4c8),0,.03,-2);
const lamp=new THREE.PointLight(0xfff0d8,6,9,1.6);lamp.position.set(0,3,-1.6);shop.add(lamp);
for(let i=0;i<3;i++)box(shop,1.6,.08,.4,M(0xb08a5a),-2+i*0,1.4+i*.6,-3.6);for(let i=0;i<8;i++)gallon(shop,-2.6+(i%4)*.4,1.44+Math.floor(i/4)*.6,-3.6,{s:.9,ry:i});
label(shop,signTex('AquaLinis',{w:1024,h:220,size:130,sub:'WATER REFILLING',bg:'#0047FF'}),4.6,1,0,3.0,.03,0,.7);
box(shop,1.2,1.9,.05,M(0x9fd6ff,{op:.45,r:.1,e:0x2a6fb0,ei:.25}),-2.3,1.3,.03,false);box(shop,1.2,1.9,.05,M(0x9fd6ff,{op:.45,r:.1,e:0x2a6fb0,ei:.25}),2.3,1.3,.03,false);
for(let i=0;i<7;i++){const b=box(shop,6.4/7*.98,.07,1.5,M(i%2?0x2DE8B3:0xffffff),-3.2+(i+.5)*6.4/7,2.55,.7);b.rotation.x=.35}
// stacked gallons out front
for(let i=0;i<10;i++){gallon(shop,-2.4+(i%5)*.42,.0+(i>4?.62:0),1.0+(i>4?.0:.0),{ry:i*.7})}
for(let i=0;i<4;i++)gallon(shop,1.6+(i%2)*.42,0,.9+Math.floor(i/2)*.42,{ry:i});
// refill machine inside
box(shop,1.4,1.8,.6,M(0xdfe7ef,{m:.3,r:.4}),-1.2,.9,-.8);for(let i=0;i<3;i++)cyl(shop,.18,.18,1.2,M(0x7fc4ff,{op:.7}),-1.6+i*.4,2.1,-.8,12);
// counter with phone (shot A)
const counter=box(shop,2.2,1,1,M(0x6b4a2a),1.3,.5,-1.2);
const PH=phone3d(shop,1.3,1.38,-1.0,{s:.48});PH.g.rotation.x=-.28;gallon(shop,1.3,1.0,-1.45,{s:.8});
const recentsTex=canvasTex(390,800,(g)=>{g.fillStyle='#0f1116';g.fillRect(0,0,390,800);g.fillStyle='#fff';g.font='34px PJ';g.fillText('Recents',26,90);
  const rows=[['Aling Bebs','2:14 PM'],['Aling Bebs','2:21 PM'],['Ate Mylene','2:33 PM'],['Tito Ruel','2:40 PM']];
  rows.forEach((r,i)=>{const y=150+i*120;g.fillStyle='#ff453a';g.font='30px PJ';g.fillText(r[0],26,y);g.fillStyle='#8a8f9a';g.font='22px PJ7';g.fillText('Missed call',26,y+36);g.fillText(r[1],270,y);g.fillStyle='#262a33';g.fillRect(26,y+62,340,2)});
  g.fillStyle='#ff453a';g.beginPath();g.roundRect(60,660,270,70,35);g.fill();g.fillStyle='#fff';g.font='30px PJ';g.textAlign='center';g.fillText('4 missed calls',195,706)});
PH.scr.material.map=recentsTex;PH.scr.material.emissiveMap=recentsTex;
const md=E.model;
md(shop,'city/watertower',{x:2,y:3.8,z:-3,h:2.4});md(shop,'city/box_A',{x:2.6,z:.9,w:.5});md(shop,'city/box_B',{x:2.6,y:.5,z:.9,w:.45});md(shop,'rest/crate',{x:-2.8,z:.4,w:.6});
// rival station across the road (south side, faces -z), to the west
const riv=grp(S,-1,0,12.6,Math.PI);
box(riv,5,3.2,.2,M(0xffe08a),0,1.6,-3.5);box(riv,.2,3.2,3.6,M(0xffe08a),-2.4,1.6,-1.8);box(riv,.2,3.2,3.6,M(0xffe08a),2.4,1.6,-1.8);box(riv,5.2,.3,3.8,M(0xe8572c),0,3.25,-1.8);box(riv,5,.05,3.6,M(0xd9d4c8),0,.03,-1.8);
{const l=new THREE.PointLight(0xfff0d8,5,8,1.6);l.position.set(0,2.8,-1.5);riv.add(l)}label(riv,signTex('TUBIG ni BEN',{w:1024,h:220,size:110,bg:'#e8572c'}),4,.9,0,2.8,.03,0,.6);
for(let i=0;i<12;i++)gallon(riv,-2+(i%6)*.42,(i>5?.62:0),.9,{col:0x6aa0c8,label:false});
box(riv,1.6,1,.8,M(0x8a5a32),1.3,.5,-.8);for(let i=0;i<3;i++)cyl(riv,.16,.16,1.0,M(0x9ad0ff,{op:.6}),-1.4+i*.4,2.0,-2.6,12);box(riv,1.4,1.6,.5,M(0xdfe7ef,{m:.3}),-1,.8,-2.6);
md(riv,'furn/chair_A',{x:2.1,z:.5,h:.9,ry:.6});md(riv,'rest/crate',{x:2.2,z:-.4,w:.6});md(riv,'city/trash_A',{x:-2.8,z:.4,h:.5});
const BEN=person(riv,{x:1.3,z:-1.4,shirt:0xe8572c,skin:'d',cap:0xffffff});
// Aling Bebs house (south side, east)
const bebsH=house(S,11,12.4,{ry:Math.PI,col:0xf6b8c6,win:3,second:true});
// more houses both sides
const hc=[0xf0c987,0xbfe3c5,0xc9d7f7,0xf7d9b0,0xe8c1a0,0xd7c6f2];
for(let i=0;i<9;i++){const x=-34+i*7.6;if(Math.abs(x)<5)continue;house(S,x,-.4,{col:hc[i%6],win:2+(i%2),second:i%3===0,sari:i===2})}
for(let i=0;i<9;i++){const x=-38+i*8.4;if(Math.abs(x+1)<4.5||Math.abs(x-11)<4)continue;house(S,x,12.6,{ry:Math.PI,col:hc[(i+3)%6],win:2,second:i%2===0,sari:i===5})}
// poles, wires, banderitas, trees
const P1=[];for(let i=-4;i<=4;i++){P1.push(pole(S,i*8+3,2.6,6.2).top)}for(let i=0;i<P1.length-1;i++)wires(S,P1[i],P1[i+1],.7);
for(let i=-3;i<4;i++)banderitas(S,new THREE.Vector3(i*8+1,5.2,2.8),new THREE.Vector3(i*8+5,5.0,9.6),.9,14);
for(let i=0;i<6;i++)tree(S,-30+i*12+5,-4.5,1.2+hash(i)*.4);
for(let i=0;i<6;i++)cloud(S,-30+i*13,14+hash(i+3)*4,-30,2.2);
// characters
const bike=deliveryBike(S,0,5.2,Math.PI/2,{gallons:6});
const NON=rider(S,bike,{shirt:0x2DE8B3,skin:'b'});
const BEBS=person(S,{x:11,z:11.6,ry:Math.PI,shirt:0xff6b8a,pants:0x4a3f6b,skin:'c',hairStyle:'bun',hair:0x2a1d16});
const bebsPhone=E.handPhone(BEBS,'R');
const buyer2=person(S,{x:-1.6,z:11,ry:0.3,shirt:0xffd23f,skin:'e'});
tricycle(S,18,9.9,0);tricycle(S,-7,2.1,Math.PI);md(S,'q/Animal_Pack_Vol2/Dog.fbx',{x:3.4,z:1.3,h:.55,ry:1.2});md(S,'q/Farm_Animals_Animated_/Pug.fbx',{x:7.5,z:10.6,h:.4,ry:-2});
for(const x of[-18,-6,6,18])md(S,'city/streetlight',{x,z:2.8,h:4.4,ry:Math.PI/2});md(S,'city/car_sedan',{x:-16,z:4.0,ry:Math.PI/2,w:3.6});md(S,'city/car_hatchback',{x:16,z:8.1,ry:-Math.PI/2,w:3.4});
for(const [bx,bz] of[[-5,1.6],[5,1.6],[-8,10.2],[8.6,10.0],[3.5,10.4]])md(S,'city/bush',{x:bx,z:bz,h:.9});md(S,'city/trash_A',{x:4.4,z:1.4,h:.5});md(S,'city/bench',{x:-9,z:10.6,ry:Math.PI,w:1.6});
bench(S,-3.8,1.0,0);bench(S,12.3,11.5,Math.PI);chair(S,3.2,.9,0xe8423c,-.5);chair(S,14.2,11.2,0x2a6fd6,2.8);drum(S,-4.6,.7);drum(S,9.2,11.2,0x2DE8B3);
fence(S,15.8,11.6,3,0,0xffffff);fence(S,-6.5,-.5,3,0,0x0047FF);
laundry(S,new THREE.Vector3(8.6,2.4,11.8),new THREE.Vector3(13.4,2.6,11.8));laundry(S,new THREE.Vector3(-10,2.4,-.6),new THREE.Vector3(-6,2.6,-.6));

// flying gallons for shot C
const fly=[];for(let i=0;i<8;i++){fly.push(gallon(S,0,0,0,{s:1.1}))}
const flyOff=()=>fly.forEach(g=>g.visible=false);flyOff();

const C1=cam(36),C2=cam(30);
// ---------- DOM layers ----------
const LA=layer();LA.innerHTML=`<div class="title" style="top:300px">4 MISSED<br><span class="r">CALLS.</span></div>`;
const LB=layer();const ring=$(`<div class="bub" style="left:560px;top:520px">📞 Riiing…</div>`);LB.appendChild(ring);
const LC=layer();const minus=$(`<div class="chip" style="left:420px;top:470px;font-size:64px">−8 GALON</div>`);LC.appendChild(minus);
const LD=layer();const call=$(`<div class="bub" style="left:120px;top:430px;font-size:40px">Calling Nonoy…<br><span style="color:#ff453a">No answer</span></div>`);LD.appendChild(call);
const LE=layer();const kab=$(`<div class="chip b" style="left:100px;top:440px;font-size:56px">SA KABILA NA LANG</div>`);LE.appendChild(kab);
const LF=layer();const buzz=$(`<div class="tag" style="left:620px;top:860px">bzzt bzzt</div>`);LF.appendChild(buzz);
const LG=layer();LG.innerHTML='';const blurG=$(`<div style="position:absolute;inset:0;backdrop-filter:blur(10px);background:rgba(0,71,255,.55)"></div>`);
LG.prepend(blurG);
const pG=phoneDom(LG,{clip:'aq_pickup-schedule',w:720,x:180,y:420,rot:-2});const stG=$(`<div class="tag" style="left:610px;top:405px;z-index:9;transform:rotate(4deg)">sariling app ng shop</div>`);LG.append(stG);
const LH=layer();const pH=phoneDom(LH,{clip:'aq_pickup-schedule',w:660,x:-20,y:440,rot:-3});const c2g=$(`<div class="chip m" style="left:660px;top:470px;font-size:60px">2 GALON</div>`);const c34=$(`<div class="chip b" style="left:690px;top:600px;font-size:60px">3–4 PM</div>`);LH.append(c2g,c34);
const LJ=layer();LJ.style.background='linear-gradient(#0B1633,#0047FF)';
const pJ=phoneDom(LJ,{clip:'aq_orders-board',w:600,x:10,y:470,rot:-3,z:6});const dJ=deviceDom(LJ,{clip:'aq_home-sales-ipad',kind:'ipad',w:640,x:430,y:620,z:5});const six=$(`<div class="chip m" style="left:520px;top:450px;z-index:9;font-size:56px">6 DELIVERY</div>`);LJ.append(six);
const LK=layer();const thumb=$(`<div class="bub" style="left:120px;top:440px">Ayos! 👍</div>`);LK.appendChild(thumb);
const LL=layer();LL.style.background='#2DE8B3';LL.innerHTML=`<img src="img/c-aqualinis_tube-ice.webp" style="position:absolute;left:600px;top:1060px;width:400px;transform:rotate(10deg);filter:drop-shadow(0 30px 30px rgba(0,0,0,.35))" id="ice"><div class="chip b" id="ice10" style="left:80px;top:1180px;font-size:50px;z-index:9">10th = LIBRENG ICE</div>`;
const pL=zoomDom(LL,{clip:'aq_stamp-full',w:960,x:60,y:560,y0:.33,y1:.56,rot:-2});
const LM=layer();LM.style.background='radial-gradient(circle at 50% 40%,#2f66ff,#0B1633 75%)';
LM.innerHTML=`<div class="tag" style="left:530px;top:1140px;z-index:9;transform:rotate(-3deg)">← kita ng customer</div><div class="tag" style="left:700px;top:1060px;z-index:9;transform:rotate(3deg)">↑ hawak mo</div>
<div style="position:absolute;left:530px;top:1225px;font-family:AX;font-size:66px;color:#fff;z-index:9;-webkit-text-stroke:3px #0B1633;paint-order:stroke fill">₱399<span style="font-family:MB;font-size:34px"> / month</span></div>
<div id="cta" class="chip b" style="left:525px;top:1320px;font-size:44px;line-height:1.15;text-align:center;z-index:9">COMMENT<br>“SMART APP”</div>`;
const dM=deviceDom(LM,{clip:'aq_home-sales-laptop',kind:'laptop',w:1000,x:40,y:420,z:4});const pM=phoneDom(LM,{clip:'aq_pickup-schedule',w:470,x:25,y:760,rot:-4,z:6});

const st=(t,a,d)=>back(clamp((t-a)/d),2.2);
const pop=(el,t,a,d=.25,r=0)=>{E.mark(a);const k=st(t,a,d);el.style.transform=`scale(${k}) rotate(${r}deg)`;el.style.opacity=k>0?1:0};
const bikeAt=(x,z=5.2)=>{bike.position.set(x,0,z);bike.userData.wheels.forEach(w=>w.rotation.x=x*3.4)};
const reset=()=>{flyOff();bike.rotation.set(0,Math.PI/2,0);NON.pose(E.RIDE);NON.mood('smile');BEBS.g.position.set(11,0,11.6);BEBS.g.rotation.y=Math.PI;BEBS.pose({});};

const shots=[
 {t0:0,t1:1.28,scene:S,cam:C1,nocap:true,dom:LA,update(lt){reset();bikeAt(30);PH.g.position.y=1.38+Math.abs(Math.sin(lt*40))*.008;PH.g.rotation.z=Math.sin(lt*45)*.04;
   camPath(C1,[[0,[1.45,1.72,.8],[1.3,1.62,-1.0],40],[1.28,[1.35,1.66,.4],[1.3,1.6,-1.0],40]],lt);
   LA.firstChild.style.transform=`scale(${st(lt,0,.3)})`;}},
 {t0:1.28,t1:3.3,scene:S,cam:C2,dom:LB,update(lt){reset();const x=-6+lt*3.2;bikeAt(x);NON.talk(lt,'smile',false);
   camPath(C2,[[0,[x+5.2,1.6,9.6],[x+.3,1.05,5.0],34],[2,[x+3.4,1.7,10.4],[x+.3,1.05,5.0],34]],lt,{shake:.04});pop(ring,lt,.35);}},
 {t0:3.3,t1:5.5,scene:S,cam:C1,dom:LC,update(lt){reset();bikeAt(30);
   fly.forEach((g,i)=>{const a=.15+i*.17;const k=clamp((lt-a)/.7);g.visible=lt>a;const p0=new THREE.Vector3(-1.6+(i%4)*.5,.2,1.2),p1=new THREE.Vector3(-2.2+(i%4)*.5,.1,11.2-(i>3?.5:0));
     g.position.lerpVectors(p0,p1,io(k));g.position.y+=Math.sin(k*Math.PI)*3.2;g.rotation.set(k*6,i,k*3);});
   camPath(C1,[[0,[1.4,1.6,3.4],[-1,1.6,12.6],50],[2.2,[.6,1.7,4.6],[-1,1.6,12.6],46]],lt);pop(minus,lt,.5,.3,-6);}},
 {t0:5.5,t1:7.6,scene:S,cam:C2,dom:LD,update(lt){reset();bikeAt(30);BEBS.pose({arx:-.7,arz:.55,frx:-2.5,hz:-.12});BEBS.talk(lt,lt<1.2?'worry':'angry');
   camPath(C2,[[0,[12.4,1.4,7.4],[11,1.25,11.6],32],[2.1,[12.0,1.3,7.9],[11,1.3,11.6],30]],lt,{shake:.02});pop(call,lt,.15);}},
 {t0:7.6,t1:10.4,scene:S,cam:C1,dom:LE,update(lt){reset();bikeAt(30);const k=io(clamp(lt/2.6));BEBS.g.position.set(lerp(11,.6,k),0,lerp(11.6,10.6,k));BEBS.g.rotation.y=-Math.PI/2-.1;BEBS.walk(lt,1);BEBS.talk(lt,'angry',lt<2.4);
   camPath(C1,[[0,[12.5,2.4,6.4],[10,1.1,11],38],[2.8,[3.6,2.6,6.2],[.6,1.3,11.4],38]],lt);pop(kab,lt,1.5,.3,4);}},
 {t0:10.4,t1:13.0,scene:S,cam:C2,dom:LF,update(lt){reset();bikeAt(24);NON.mood(lt<1.3?'worry':'smile');
   camPath(C2,[[0,[27.6,1.5,7.4],[24,1.3,5.0],34],[2.6,[27.0,1.4,7.6],[24,1.35,5.0],30]],lt,{shake:.015});const b=Math.sin(lt*50)*4;buzz.style.transform=`translate(${b}px,0) rotate(-6deg)`;buzz.style.opacity=lt%0.9<.6?1:0;}},
 {t0:13.0,t1:16.1,scene:S,cam:C1,capY:300,dom:LG,update(lt){reset();bikeAt(30);camPath(C1,[[0,[11.5,1.8,7.2],[11,1.3,11.6],40],[3,[11.3,1.7,7.8],[11,1.3,11.6],38]],lt);BEBS.pose({arx:-.7,arz:.55,frx:-2.5,hz:-.12});BEBS.mood('worry');pop(stG,lt,1.0,.3,5);pG.set(lt*.35);const k=st(lt,0,.45);pG.xf(0,(1-k)*900,1,-2+wob(lt)*1.2)}},
 {t0:16.1,t1:21.2,scene:S,cam:C2,capY:300,dom:LH,update(lt){reset();bikeAt(30);BEBS.g.position.set(12.3,-.17,11.35);BEBS.pose({arx:-1.2,alx:-1.2,frx:-1.0,flx:-1.0,arz:.15,alz:-.15,hx:.18,ll:-1.5,lr:-1.5,kl:1.5,kr:1.5});BEBS.talk(lt,'happy',lt<1.6);
   camPath(C2,[[0,[11.6,1.5,7.6],[12.95,1.0,11.3],40],[5,[11.8,1.45,8.0],[12.95,1.0,11.3],37]],lt,{shake:.01});
   pH.set(6.5+lt*1.5);pH.xf(0,(1-st(lt,0,.4))*900,1,-3);pop(c2g,lt,2.1);pop(c34,lt,3.3);}},
 {t0:21.2,t1:24.0,scene:S,cam:C1,dom:null,update(lt){reset();const x=lerp(-12,-3,ou(clamp(lt/2)));bikeAt(x);NON.mood('smile');
   camPath(C1,[[0,[x-6,2.2,10],[x,1,5.2],40],[2.8,[-6,2,9.6],[-3,1.1,5.2],34]],lt);}},
 {t0:24.0,t1:26.75,capY:300,dom:LJ,update(lt){pJ.set(10.7+lt*.35);dJ.set(1+lt*2);pJ.xf(0,(1-st(lt,0,.4))*900,1,-3);dJ.xf((1-st(lt,.15,.4))*700,0,1);pop(six,lt,.6,.3,5);}},
 {t0:26.75,t1:30.45,scene:S,cam:C2,dom:LK,update(lt){reset();const x=-4+lt*2.6;bikeAt(x);NON.pose({...E.RIDE,arx:-2.6,arz:.7,frx:-.6});NON.talk(lt,'happy',lt<2.8);
   const a=.5+lt*.3;camPath(C2,[[0,[x+Math.sin(a)*5.2,1.7,5.0+Math.cos(a)*5.2],[x,1.05,4.9],32],[3.7,[x+Math.sin(a+.5)*5.2,1.9,5.0+Math.cos(a+.5)*5.2],[x,1.1,4.9],32]],lt);pop(thumb,lt,.2);}},
 {t0:30.45,t1:35.1,capY:300,dom:LL,update(lt){pL.set(4.0+lt*.1);pL.xf(0,(1-st(lt,0,.4))*900,1,-2);const ic=LL.querySelector('#ice');const k=st(lt,2.3,.4);ic.style.transform=`translateY(${(1-k)*-600}px) rotate(${10+wob(lt)*3}deg)`;pop(LL.querySelector('#ice10'),lt,3.1,.3,-4)}},
 {t0:35.1,t1:42,nocap:false,capY:300,dom:LM,update(lt){dM.set(.5+lt*1.6);E.setImg(pM.im,'img/aq_home.webp');dM.xf(0,(1-st(lt,0,.4))*-500,1);pM.xf((1-st(lt,.2,.4))*-500,0,1,-4);pop(LM.querySelector('#cta'),lt,.2,.3,-2)}},
];
E.reel({shots,dur:41.5,words,cap:{hl:['missed','galon','iba','tumawag','board','stamp','ice','smart','app','tube','kanto'],blue:['nonoy','kabila','delivery','order'],y:1350}});
}
