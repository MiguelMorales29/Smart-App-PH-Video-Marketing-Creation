const {chromium}=require('/home/user/work/node_modules/playwright-core');
(async()=>{const r=process.argv[2];const br=await chromium.launch({executablePath:'/home/user/work/chrome/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await br.newPage({viewport:{width:1080,height:1920}});await p.goto(`http://127.0.0.1:8780/reel.html?r=${r}`);await p.waitForFunction(()=>window.__ready,null,{timeout:180000});
console.log(JSON.stringify(await p.evaluate(()=>window.collect())));await br.close()})()
