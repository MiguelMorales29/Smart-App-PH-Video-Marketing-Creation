// node cover.js r t out.jpg title sub clip frame [mask]
const {chromium}=require('/home/user/work/node_modules/playwright-core');
(async()=>{const[,,r,t,o,title,sub,clip,frame,mask,fs]=process.argv;const FS=+(fs||118);
const br=await chromium.launch({executablePath:'/home/user/work/chrome/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://127.0.0.1:8780/reel.html?r=${r}`);await p.waitForFunction(()=>window.__ready,null,{timeout:120000});await p.waitForTimeout(1500);
await p.evaluate(t=>window.seek(t),+t);await p.evaluate(t=>window.seek(t),+t);
await p.evaluate(({title,sub,clip,frame,mask,FS})=>{document.querySelectorAll('.layer').forEach(l=>l.style.display='none');document.getElementById('capwrap').style.display='none';
 const st=document.getElementById('stage');const d=document.createElement('div');d.className='layer';d.style.display='block';d.style.zIndex=50;
 const m=mask?JSON.parse(mask).map(m=>`<i class="msk" style="left:${m[0]}%;top:${m[1]}%;width:${m[2]}%;height:${m[3]}%"></i>`).join(''):'';
 d.innerHTML=`<div style="position:absolute;left:0;right:0;top:0;height:1050px;background:linear-gradient(rgba(11,22,51,.92),rgba(11,22,51,.55) 60%,rgba(11,22,51,0))"></div>
 <div class="title" style="top:300px;font-size:${FS}px;line-height:1.02">${title}</div>
 <div class="chip b" style="left:50%;top:${300+FS*1.02*(title.split('<br>').length)+50}px;transform:translateX(-50%) rotate(-2deg);font-size:56px">${sub}</div>
 <div class="iph" style="width:430px;left:40px;top:1110px;transform:rotate(-7deg);z-index:6"><div class="iscr"><img src="${clip.startsWith('img/')?clip:`clips/${clip}/${String(frame).padStart(4,'0')}.jpg`}">${m}</div><b class="isl"></b></div>
 <div class="tag" style="left:420px;top:1130px;z-index:9;transform:rotate(3deg);font-size:40px">Smart App PH</div>`;
 st.appendChild(d)},{title,sub,clip,frame,mask:mask&&mask!=='-'?mask:'',FS});
await p.waitForTimeout(800);await p.screenshot({path:o,type:'jpeg',quality:92});await br.close()})()
