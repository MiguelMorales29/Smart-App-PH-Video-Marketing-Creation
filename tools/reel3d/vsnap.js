const {chromium}=require('/home/user/work/node_modules/playwright-core');
(async()=>{const[,,list,out,cols]=process.argv;const n=list.split(',').length;const c=+(cols||6);
const br=await chromium.launch({executablePath:'/home/user/work/chrome/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:c*220,height:Math.ceil(n/c)*220}});p.on('console',m=>console.log(m.text()));
await p.goto(`http://127.0.0.1:8780/viewer.html?c=${c}&m=${encodeURIComponent(list)}`);await p.waitForFunction(()=>window.__done,null,{timeout:120000});await p.waitForTimeout(500);await p.screenshot({path:out,type:'jpeg',quality:80});await br.close()})()
