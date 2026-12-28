// node snap.js r2 out_prefix t1 t2 ...
const {chromium}=require('/home/user/work/node_modules/playwright-core');
(async()=>{const[,,r,o,...ts]=process.argv;
const br=await chromium.launch({executablePath:'/home/user/work/chrome/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.log('LOG',m.text())});
await p.goto(`http://127.0.0.1:8780/reel.html?r=${r}`);await p.waitForFunction(()=>window.__ready,null,{timeout:120000});await p.waitForTimeout(1500);
for(const t of ts){const t0=Date.now();await p.evaluate(t=>window.seek(t),+t);await p.evaluate(t=>window.seek(t),+t);await p.screenshot({path:`${o}_${t}.jpg`,type:'jpeg',quality:88});console.log(t,Date.now()-t0,'ms')}
await br.close()})()
