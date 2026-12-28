// node render.js r1 out.mp4 [fps] [t0] [t1]  -> silent mp4 (video only)
const {chromium}=require('/home/user/work/node_modules/playwright-core');const {spawn}=require('child_process');
(async()=>{const[,,r,out,fps0,a0,b0]=process.argv;const fps=+(fps0||30);
const br=await chromium.launch({executablePath:'/home/user/work/chrome/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://127.0.0.1:8780/reel.html?r=${r}`);await p.waitForFunction(()=>window.__ready,null,{timeout:180000});await p.waitForTimeout(1500);
const dur=await p.evaluate(()=>window.DUR);const t0=+(a0||0),t1=+(b0||dur);const N=Math.round((t1-t0)*fps);
const ff=spawn('ffmpeg',['-y','-hide_banner','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
const T=Date.now();for(let i=0;i<N;i++){const t=t0+i/fps;await p.evaluate(t=>window.seek(t),t);const b=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));
 if(i%60===0)console.log(r,i,'/',N,((Date.now()-T)/1000/(i+1)).toFixed(2),'s/f')}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();console.log('done',out,(Date.now()-T)/1000)})()
