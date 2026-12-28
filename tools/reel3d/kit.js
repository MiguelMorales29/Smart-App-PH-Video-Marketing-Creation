// shared scene builders for the 5 reels
import * as E from './eng.js';
const {THREE,box,cyl,sph,grp,M,mesh,label,signTex,canvasTex,billboard,gallon,hash,smoke}=E;

export function stringLights(parent,a,b,n=14,sag=.35){const mid=a.clone().lerp(b,.5);mid.y-=sag;const cv=new THREE.QuadraticBezierCurve3(a,mid,b);
  mesh(parent,new THREE.TubeGeometry(cv,20,.01,3,false),M(0x222222),0,0,0,false);
  for(let i=1;i<n;i++){const p=cv.getPoint(i/n);const b=sph(parent,.06,M(0xfff1b0,{e:0xffd36a,ei:2.2,flat:false}),p.x,p.y-.07,p.z,2);b.castShadow=false}}
export function burgerStall(parent,x,z,{name='KANTO',col=0xd62f2f,col2=0xffd23f,lit=true,ry=0,qr=false,board=false,s=.82}={}){
  const g=E.grp(parent,x,0,z,ry);g.scale.set(s,1,1);
  box(g,3.4,1.0,1.2,M(col,{r:.6}),0,.5,0);box(g,3.5,.08,1.3,M(0x9a6a3a),0,1.04,0);
  // posts + roof
  for(const px of[-1.6,1.6])for(const pz of[-.55,.55])cyl(g,.05,.05,2.6,M(0x5a3a22),px,1.3,pz,6);
  for(let i=0;i<8;i++){const b=box(g,3.8/8,.06,1.9,M(i%2?col2:0xffffff),-1.9+(i+.5)*3.8/8,2.65,.15);b.rotation.x=-.18}
  label(g,signTex(name,{w:1024,h:220,size:120,bg:'#'+col.toString(16).padStart(6,'0'),fg:'#fff',stroke:'#fff'}),3.0,.65,0,3.1,.6,0,.8);
  box(g,3.1,.7,.08,M(0x222222),0,3.1,.55);
  // griddle with patties
  const sm=smoke(g,-.8,1.3,-.1,6);
  // burgers on counter
  g.userData.burgers=[];for(let i=0;i<3;i++){g.userData.burgers.push([.35+i*.32,1.08,.3])}
  // menu board
  const mb=canvasTex(512,640,(c)=>{c.fillStyle='#1d2a24';c.fillRect(0,0,512,640);c.fillStyle='#fff';c.font='64px AX';c.textAlign='center';c.fillText('MENU',256,90);
    c.font='38px MB';['CLASSIC SMASH','DOUBLE','FRIES','ICED TEA'].forEach((t,i)=>{c.textAlign='left';c.fillText(t,40,190+i*100);c.fillStyle='#ffd23f';c.fillRect(40,210+i*100,430,4);c.fillStyle='#fff'})});
  label(g,mb,.9,1.12,1.35,1.85,-.5,0,.5);
  if(qr){const q=canvasTex(256,360,(c)=>{c.fillStyle='#fff';c.fillRect(0,0,256,360);c.fillStyle='#0047FF';c.fillRect(0,0,256,70);c.fillStyle='#fff';c.font='34px AX';c.textAlign='center';c.fillText('SCAN',128,48);
      c.fillStyle='#111';for(let i=0;i<14;i++)for(let j=0;j<14;j++){if(hash(i*31+j*7)>.5)c.fillRect(30+i*14,90+j*14,13,13)}[[30,90],[184,90],[30,244]].forEach(([a,b])=>{c.fillStyle='#111';c.fillRect(a,b,42,42);c.fillStyle='#fff';c.fillRect(a+7,b+7,28,28);c.fillStyle='#111';c.fillRect(a+13,b+13,16,16)});
      c.fillStyle='#0047FF';c.font='26px MB';c.fillText('ORDER HERE',128,345)});
    const st=E.grp(g,.0,1.08,.42);box(st,.34,.48,.03,M(0xffffff),0,.24,0);label(st,q,.32,.45,0,.24,.017,0,.7);box(st,.22,.03,.12,M(0x333333),0,.0,-.04);g.userData.qr=st}
  if(board){const tb=E.grp(g,1.0,1.08,-.2);box(tb,.6,.4,.03,M(0x111111),0,.25,0).rotation.x=-.3;g.userData.tablet=tb}
  return g;
}
export function table(parent,x,z,col=0xffffff){const g=E.grp(parent,x,0,z);cyl(g,.45,.45,.05,M(col,{flat:false}),0,.75,0,18);cyl(g,.05,.05,.75,M(0x777777),0,.37,0,6);cyl(g,.25,.25,.03,M(0x777777),0,.015,0,10);
  for(let i=0;i<4;i++){const a=i*Math.PI/2;E.chair(g,Math.cos(a)*.75,Math.sin(a)*.75,[0xe8423c,0x2a6fd6,0x2DE8B3,0xffd23f][i],-a-Math.PI/2)}return g}
export function stampCard(text='KANTO',stamps=9,{bg='#fff8e8',ink='#c0392b',soggy=false}={}){return canvasTex(640,400,(c)=>{c.fillStyle=bg;c.fillRect(0,0,640,400);
  if(soggy){for(let i=0;i<30;i++){c.fillStyle=`rgba(120,110,90,${.05+hash(i)*.08})`;c.beginPath();c.ellipse(hash(i+1)*640,hash(i+2)*400,40+hash(i+3)*90,30+hash(i+4)*60,hash(i)*3,0,7);c.fill()}}
  c.fillStyle=ink;c.font='56px AX';c.textAlign='center';c.fillText(text,320,80);c.font='26px MB';c.fillText('LOYALTY CARD',320,118);
  for(let i=0;i<10;i++){const x=110+(i%5)*105,y=200+Math.floor(i/5)*110;c.strokeStyle=ink;c.lineWidth=5;c.beginPath();c.arc(x,y,40,0,7);c.stroke();
    if(i<stamps){c.fillStyle=ink;c.globalAlpha=.85;c.beginPath();c.arc(x,y,30,0,7);c.fill();c.globalAlpha=1;c.fillStyle='#fff';c.font='30px AX';c.fillText('★',x,y+11);c.fillStyle=ink}
    else{c.font='22px MB';c.fillText('FREE',x,y+8)}}})}
export function cardMesh(parent,tex,x,y,z,s=1){const m=label(parent,tex,.64*s,.4*s,x,y,z,0,.35,true);m.castShadow=true;return m}
export function ringLight(parent,x,y,z){const g=E.grp(parent,x,0,z);cyl(g,.02,.02,y,M(0x222222),0,y/2,0,6);for(let i=0;i<3;i++){const l=cyl(g,.015,.015,.8,M(0x222222),0,.2,0,5);l.rotation.z=.5;l.rotation.y=i*2.1;l.position.set(Math.sin(i*2.1)*.18,.18,Math.cos(i*2.1)*.18)}
  const r=mesh(g,new THREE.TorusGeometry(.36,.05,10,32),M(0xffffff,{e:0xfff6e0,ei:2.5,flat:false}),0,y+.36,0);const pl=new THREE.PointLight(0xfff3dd,5,6,1.6);pl.position.set(0,y+.36,.2);g.add(pl);
  const ph=box(g,.1,.19,.015,M(0x111111),0,y+.36,.02);return g}
export function clothesRack(parent,x,z,ry=0,n=8){const g=E.grp(parent,x,0,z,ry);const m=M(0xb8bcc4,{m:.6,r:.35,flat:false});cyl(g,.025,.025,1.6,m,-1,.8,0,8);cyl(g,.025,.025,1.6,m,1,.8,0,8);const bar=cyl(g,.02,.02,2.1,m,0,1.6,0,8);bar.rotation.z=Math.PI/2;
  const cols=[0xff7a9a,0x7ab8ff,0xffe37a,0xffffff,0x9be3b0,0xd7a6ff,0xff9a5a,0x3a4a8a];for(let i=0;i<n;i++){const s=E.grp(g,-.9+i*1.8/(n-1),1.55,0);const sh=new THREE.Shape();sh.moveTo(-.18,0);sh.lineTo(.18,0);sh.lineTo(.22,-.12);sh.lineTo(.16,-.14);sh.lineTo(.16,-.62);sh.lineTo(-.16,-.62);sh.lineTo(-.16,-.14);sh.lineTo(-.22,-.12);sh.closePath();
    const c=mesh(s,new THREE.ExtrudeGeometry(sh,{depth:.04,bevelEnabled:false}),M(cols[i%8]),0,0,0);c.rotation.y=Math.PI/2+.08*Math.sin(i)}return g}
export function boxes(parent,x,z,n=4,text='UKAY'){const g=E.grp(parent,x,0,z);for(let i=0;i<n;i++){const b=box(g,.6,.45,.5,M(0xc8935a),(i%2)*.65,.22+Math.floor(i/2)*.46,0);}label(g,signTex(text,{w:256,h:128,size:60,bg:'#c8935a',fg:'#5a3a1a',round:4}),.5,.25,0,.22,.26,0,.2);return g}
export function bakeryShop(parent,x,z,{lit=true,ry=0}={}){const g=E.grp(parent,x,0,z,ry);
  box(g,5,3.2,.2,M(0xf4e2c4),0,1.6,-3);box(g,.2,3.2,3,M(0xf4e2c4),-2.5,1.6,-1.5);box(g,.2,3.2,3,M(0xf4e2c4),2.5,1.6,-1.5);box(g,5.2,.3,3.2,M(0x8a4b2a),0,3.3,-1.5);
  label(g,signTex('Panaderya ni Lola Remy',{w:1024,h:200,size:80,bg:'#8a4b2a',fg:'#ffe9b8',font:'AX'}),4.6,.9,0,2.85,.02,0,lit?1.1:.4);
  box(g,3.6,1,.9,M(0x6b3f22),0,.5,-.2);box(g,3.6,.6,.9,M(0xcfeaff,{op:.18}),0,1.3,-.2,false);
  // oven
  box(g,1.6,1.5,.9,M(0x4a3a32,{m:.3}),-1.5,.75,-2.4);const mouth=box(g,.9,.45,.05,M(0xff8a2a,{e:0xff6a1a,ei:lit?2.6:.4}),-1.5,.9,-1.93);
  const ol=new THREE.PointLight(0xff8a3a,lit?8:0,6,1.5);ol.position.set(-1.5,1,-1.4);g.add(ol);
  const il=new THREE.PointLight(0xffd9a0,lit?9:0,9,1.4);il.position.set(.5,2.8,-1);g.add(il);
  // baskets of pandesal
  for(let k=0;k<3;k++){const b=E.grp(g,-.9+k*.9,1.02,-.2);cyl(b,.36,.3,.12,M(0xc89a5a),0,0,0,14);for(let i=0;i<9;i++){const p=sph(b,.07,M(0xd9a05a,{flat:false}),Math.cos(i*2.4)*.2*(i%3?.9:.3),.1,Math.sin(i*2.4)*.2*(i%3?.9:.3),2);p.scale.set(1.2,.8,1)}}
  for(let i=0;i<4;i++)box(g,1.4,.05,.4,M(0xb08a5a),1.4,1.2+i*.45,-2.75);
  g.userData={mouth,ol,il};return g}
export function trayPandesal(parent){const g=E.grp(parent,0,0,0);box(g,.6,.03,.4,M(0x9aa0a8,{m:.7,r:.3}),0,0,0);for(let i=0;i<12;i++){const p=sph(g,.06,M(0xd9a05a,{flat:false}),-.22+(i%4)*.15,.05,-.12+Math.floor(i/4)*.12,2);p.scale.set(1.2,.8,1)}return g}
export function coffeeCart(parent,x,z,{ry=0,name='Kapé Juan'}={}){const g=E.grp(parent,x,0,z,ry);
  box(g,2.6,1.0,1.1,M(0x7a4b2a),0,.6,0);for(const px of[-1.1,1.1])E.wheel(g,px,.32,.58,.32,0);box(g,2.7,.06,1.2,M(0xf4efe4),0,1.13,0);
  for(const px of[-1.25,1.25])cyl(g,.04,.04,1.6,M(0x5a3a22),px,1.9,-.45,6);const rf=box(g,3,.08,1.5,M(0x0B1633),0,2.72,-.1);
  label(g,signTex(name,{w:1024,h:220,size:110,bg:'#0B1633',fg:'#ffe9c9',font:'AX'}),2.4,.5,0,2.4,-.4,0,.8);
  box(g,.5,.55,.45,M(0xc9ccd2,{m:.7,r:.3}),-.7,1.42,-.15);box(g,.12,.12,.12,M(0x222222),-.7,1.25,.1);
  for(let i=0;i<5;i++)cyl(g,.06,.05,.14,M(0xffffff,{flat:false}),.2+i*.15,1.23,.25,10);
  for(let i=0;i<3;i++){const t=cyl(g,.07,.07,.28,M([0x0047FF,0x2DE8B3,0x0B1633][i],{flat:false,r:.3}),.6+i*.18,1.3,-.2,12);cyl(g,.072,.072,.05,M(0x222222),.6+i*.18,1.46,-.2,12)}
  E.stringLightsDummy;return g}
export function washer(parent,x,z){const g=E.grp(parent,x,0,z);box(g,.9,1.0,.8,M(0xf2f4f7,{flat:false,r:.4}),0,.5,0);const d=mesh(g,new THREE.CylinderGeometry(.3,.3,.05,24),M(0x7aa8d8,{op:.7,r:.1,e:0x2a5a90,ei:.3}),0,.55,.41);d.rotation.x=Math.PI/2;
  mesh(g,new THREE.TorusGeometry(.31,.04,8,24),M(0xb8bec8,{m:.6,flat:false}),0,.55,.42);box(g,.9,.12,.8,M(0xdfe3ea),0,.94,0);g.userData.door=d;return g}
export function bag(parent,x,z,col=0x8a5aff){const g=E.grp(parent,x,0,z);const b=mesh(g,new THREE.CapsuleGeometry(.25,.25,4,10),M(col,{flat:false}),0,.4,0);b.scale.set(1.2,1,.6);const h=mesh(g,new THREE.TorusGeometry(.18,.025,6,16,Math.PI),M(col-0x222222),0,.72,0);return g}
export function bed(parent,x,z,ry=0){const g=E.grp(parent,x,0,z,ry);box(g,1.6,.4,2.2,M(0x8a5a32),0,.2,0);box(g,1.5,.2,2.1,M(0xffffff,{flat:false}),0,.5,0);box(g,1.5,.12,1.2,M(0x7ab8ff),0,.62,.4);box(g,.6,.16,.35,M(0xffffff),0,.68,-.8);box(g,1.6,1,.1,M(0x8a5a32),0,.7,-1.1);return g}
export function room(parent,{col=0xd9e4ff,floor=0xc8a07a,dark=false}={}){const g=E.grp(parent,0,0,0);box(g,8,.05,8,M(floor),0,.0,0,false);box(g,8,4,.1,M(col),0,2,-4,false);box(g,.1,4,8,M(col),-4,2,0,false);box(g,.1,4,8,M(col),4,2,0,false);return g}
