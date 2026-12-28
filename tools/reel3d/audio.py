# python audio.py r1 stud1 house SEED  -> /home/user/top5/out/rN_mix.wav
import sys,json,subprocess,numpy as np,re,os
r,stud,style=sys.argv[1:4];seed=int(sys.argv[4]) if len(sys.argv)>4 else 3
SR=48000;O='/home/user/top5/out';SFX='/home/user/top5/assets/sfx'
info=json.loads(subprocess.run(['node','/home/user/top5/web/collect.js',r],capture_output=True,text=True).stdout.strip().splitlines()[-1])
dur=info['dur']
def load(p):
    a=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(a,np.float32).reshape(-1,2).copy()
N=int(dur*SR);fx=np.zeros((N,2),np.float32)
def put(name,t,g=1.0):
    a=load(f'{SFX}/{name}.mp3');i=int(t*SR);j=min(N,i+len(a))
    if i<N:fx[i:j]+=a[:j-i]*g
wh=['air-whoosh','swipe-ui-transition','fast-cloth-whoosh','plastic-swipe-whoosh','light-rope-whoosh','bamboo-swoosh-3']
pp=['short-pop','bubble-pop-ui-tap','crisp-mouth-pop','low-bubble-pop','mouth-bubble-pop-2']
for i,t in enumerate(info['cuts'][1:]):put(wh[i%len(wh)],max(0,t-.12),.55)
for i,(t,k) in enumerate(info['marks']):put(pp[i%len(pp)],t,.45)
put('deep-bass-thump',0.0,.6)
# extra per-reel accents
acc=json.loads(sys.argv[5]) if len(sys.argv)>5 else []
for t,n,g in acc:put(n,t,g)
fx=np.clip(fx,-1,1)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-',f'{O}/{r}_sfx.wav'],input=fx.tobytes())
subprocess.run(['python3','/home/user/top5/music.py',style,str(dur+1),f'{O}/{r}_music.wav','--seed',str(seed)],check=True)
V=f'/mnt/project-files/videos/top5/voices/{stud}.mp3'
rr0=lambda a:subprocess.run(['ffmpeg','-y','-hide_banner']+a,capture_output=True,text=True).stderr
def lu(p):e=rr0(['-i',p,'-af','ebur128','-f','null','-']);return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
mg=10**(((lu(V)-15)-lu(f'{O}/{r}_music.wav'))/20)
f=f"""[0]highpass=f=70,equalizer=f=3400:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=2.4:attack=6:release=120:makeup=1.6,aresample=48000,apad=whole_dur={dur},asplit=3[v][sc][sc2];
[1]volume=.9[fx];[2]volume={mg:.4f},afade=t=out:st={dur-1.5}:d=1.5[m];
[m][sc]sidechaincompress=threshold=.03:ratio=5:attack=15:release=260[md];[fx][sc2]sidechaincompress=threshold=.08:ratio=2:attack=5:release=120[fd];
[v][md][fd]amix=inputs=3:normalize=0:duration=longest,atrim=0:{dur}[o]"""
rr=lambda a:subprocess.run(['ffmpeg','-y','-hide_banner']+a,capture_output=True,text=True).stderr
rr(['-i',V,'-i',f'{O}/{r}_sfx.wav','-i',f'{O}/{r}_music.wav','-filter_complex',f,'-map','[o]','-c:a','pcm_s16le',f'{O}/{r}_raw.wav'])
def lufs(p):e=rr(['-i',p,'-af','ebur128=peak=true','-f','null','-']);return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
I=lufs(f'{O}/{r}_raw.wav');rr(['-i',f'{O}/{r}_raw.wav','-af',f'volume={-14-I}dB,alimiter=limit=0.89:attack=4:release=60:level=false','-c:a','pcm_s16le',f'{O}/{r}_mix.wav'])
print('cuts',len(info['cuts']),'marks',len(info['marks']),'lufs',lufs(f'{O}/{r}_mix.wav'),'voice',lufs(V),'music',lufs(f'{O}/{r}_music.wav'))
