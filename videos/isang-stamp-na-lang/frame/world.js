import * as THREE from '../../../remotion/node_modules/three/build/three.module.js';
export {THREE};
export function setup(opts={}){
  const r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
  r.setPixelRatio(1);r.setSize(1080,1920);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
  r.outputColorSpace=THREE.SRGBColorSpace;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=opts.exposure||1.0;
  document.getElementById('stage').prepend(r.domElement);
  const scene=new THREE.Scene();
  if(opts.fog)scene.fog=new THREE.Fog(opts.fog[0],opts.fog[1],opts.fog[2]);
  const cam=new THREE.PerspectiveCamera(opts.fov||34,1080/1920,0.1,400);
  return {r,scene,cam};
}
export const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:o.r??0.85,metalness:0,flatShading:true,emissive:o.e||0x000000,emissiveIntensity:o.ei??1});
export function box(s,w,h,d,mat,x,y,z,cast=true){const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat);m.position.set(x,y,z);m.castShadow=cast;m.receiveShadow=true;s.add(m);return m}
export function cyl(s,rt,rb,h,mat,x,y,z,seg=7){const m=new THREE.Mesh(new THREE.CylinderGeometry(rt,rb,h,seg),mat);m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;s.add(m);return m}
export function textTex(lines,{w=1024,h=256,bg='#c8102e',fg='#fff',font='AX',size=120,align='center',border=null,radius=0}={}){
  const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');
  if(bg){g.fillStyle=bg;if(radius){g.beginPath();g.roundRect(0,0,w,h,radius);g.fill()}else g.fillRect(0,0,w,h)}
  if(border){g.strokeStyle=border;g.lineWidth=16;g.strokeRect(8,8,w-16,h-16)}
  g.fillStyle=fg;g.textAlign=align;g.textBaseline='middle';
  const L=Array.isArray(lines)?lines:[lines];
  L.forEach((t,i)=>{const sz=(typeof t==='object')?t.size:size;const tx=(typeof t==='object')?t.text:t;const f=(typeof t==='object'&&t.font)||font;if(typeof t==='object'&&t.color)g.fillStyle=t.color;g.font=`${sz}px ${f}`;g.fillText(tx,align==='center'?w/2:40,h*(i+0.5)/L.length)});
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t;
}
export function plane(s,tex,w,h,x,y,z,ry=0,emi=0.0){const mat=new THREE.MeshStandardMaterial({map:tex,roughness:.7,emissive:0xffffff,emissiveMap:emi?tex:null,emissiveIntensity:emi,transparent:true});const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat);m.position.set(x,y,z);m.rotation.y=ry;s.add(m);return m}
export function imgPlane(s,url,w,h,x,y,z,ry=0,emi=0.9){const tex=new THREE.TextureLoader().load(url,()=>window.__loaded=(window.__loaded||0)+1);tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;
  const mat=new THREE.MeshStandardMaterial({map:tex,emissive:0xffffff,emissiveMap:tex,emissiveIntensity:emi,roughness:.6});const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat);m.position.set(x,y,z);m.rotation.y=ry;s.add(m);return m}
const skin=[0x8d5524,0xa0673a,0xc68642,0x7a4a26,0xb5774a];
export function person(s,x,z,shirt,{ry=0,h=1,hair=0x1b1410,face=true,arm=false}={}){
  const g=new THREE.Group();const sk=M(skin[Math.floor(Math.abs(x*7+z*3))%skin.length]);
  const legs=new THREE.Mesh(new THREE.CylinderGeometry(.16*h,.14*h,.55*h,6),M(0x23293a));legs.position.y=.28*h;g.add(legs);
  const body=new THREE.Mesh(new THREE.CylinderGeometry(.2*h,.24*h,.62*h,7),M(shirt));body.position.y=.84*h;g.add(body);
  const head=new THREE.Mesh(new THREE.IcosahedronGeometry(.2*h,1),sk);head.position.y=1.36*h;g.add(head);
  const hr=new THREE.Mesh(new THREE.IcosahedronGeometry(.205*h,1),M(hair));hr.scale.set(1,.62,1);hr.position.set(0,1.44*h,-.02*h);g.add(hr);
  if(face){for(const sx of[-.07,.07]){const e=new THREE.Mesh(new THREE.SphereGeometry(.028*h,6,6),M(0x111111,{r:.3}));e.position.set(sx*h,1.37*h,.185*h);g.add(e)}}
  if(arm){const a=new THREE.Mesh(new THREE.CylinderGeometry(.06*h,.06*h,.5*h,5),M(shirt));a.position.set(.26*h,1.05*h,.12*h);a.rotation.x=-1.0;g.add(a);
    const ph=new THREE.Mesh(new THREE.BoxGeometry(.14*h,.24*h,.02*h),M(0x0b0b0f,{e:0x5f8bff,ei:1.6}));ph.position.set(.28*h,1.18*h,.36*h);ph.rotation.x=-.5;g.add(ph)}
  g.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
  g.position.set(x,0,z);g.rotation.y=ry;s.add(g);return g;
}
export function stall(s,x,{w=4.2,d=3,h=3.2,wall=0xe9e2d0,awn=[0xc8102e,0xffffff],sign,signTex,lit=true,inner=0xffb35c}){
  const g=new THREE.Group();s.add(g);g.position.x=x;
  box(g,w,h,d,M(wall),0,h/2,-d/2);
  // window opening (glow)
  box(g,w*0.8,h*0.42,0.05,M(lit?0xfff1d6:0x3a3f4f,{e:lit?inner:0x000000,ei:lit?1.3:0}),0,h*0.42,0.02,false);
  // counter
  box(g,w*0.9,0.9,0.6,M(0x6b3f22),0,0.45,0.35);
  // awning stripes
  const n=7,sw=w*1.05/n;for(let i=0;i<n;i++){const m=box(g,sw,0.08,1.4,M(awn[i%2]),-w*1.05/2+sw*(i+.5),h*0.78,0.7);m.rotation.x=0.32}
  // sign
  if(signTex){const p=plane(g,signTex,w*0.92,w*0.92/4,0,h+0.62,0.05,0,lit?0.9:0.25)}
  box(g,w*0.96,w*0.96/4+.1,0.1,M(0x222222),0,h+0.62,-0.02);
  return g;
}
export function ground(s,c1=0x2b3142,c2=0x8a8f99){
  const road=new THREE.Mesh(new THREE.PlaneGeometry(200,14),M(c1,{r:1}));road.rotation.x=-Math.PI/2;road.position.set(0,0,8);road.receiveShadow=true;s.add(road);
  const walk=new THREE.Mesh(new THREE.BoxGeometry(200,0.15,5),M(c2,{r:1}));walk.position.set(0,0.075,1.2);walk.receiveShadow=true;s.add(walk);
  for(let i=-30;i<30;i++){box(s,1.4,0.02,0.18,M(0xf2d27a,{e:0x403000,ei:.3}),i*3,0.01,8.5,false)}
}
