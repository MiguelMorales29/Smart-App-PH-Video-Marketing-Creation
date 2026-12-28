"""Final video of a paper Reel, timed to the voice. Cloud only (needs ffmpeg and fluidsynth).
    python videos/<name>/render.py voice.wav out.mp4 [--from 0 --to 10] [--jobs 4]     voice, music and videos stay out of git"""
import os,sys,subprocess,random,wave,math,json
HERE_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE_)
import numpy as np
import scenes as M
from voice import *
from voice import _say
import voice as V
sys.path.insert(0,os.path.join(HERE_,'..','..','tools','music'))
TOT=TM['total'];FPS=30;N=len(M.SCENES);ST=[q['start'] for q in TM['scenes']]
CFG=json.load(open(os.path.join(HERE_,'sound.json')))
WA,WB=.10,.13                                   # the tear starts this long before a cut and ends this long after
def one(c,i,T,push=True):
    fn,D,_=M.SCENES[i];T=clamp(T,0,D+.3);V.HOLD[0]=[];c.save()
    if push:z=1+.022*io(clamp(T/D));c.translate(540,900);c.scale(z,z);c.translate(-540,-900)
    fn(c,T,D);c.restore();V.HOLD[0]=None;_say(c,T,i+1)
def tear(k,seed):
    """torn edge that travels over the frame: 0 = nothing of the new scene, 1 = all of it"""
    d=seed%3;J=jag(0,0,2200,0,900+seed,26,16);e=-140+(W+280)*k if d<2 else -140+(H+280)*k
    if d==0:P_=[(W-e+60*math.sin(x*.002)+y,x-100) for x,y in J];return P_,[(W+300,2100),(W+300,-100)],(-1,0)
    if d==1:P_=[(e+60*math.sin(x*.002)+y,x-100) for x,y in J];return P_,[(-300,2100),(-300,-100)],(1,0)
    P_=[(x-300,H-e+40*math.sin(x*.003)+y) for x,y in J];return P_,[(1900,H+300),(-300,H+300)],(0,-1)
def frame(c,t):
    i=max(j for j in range(N) if t>=ST[j]-1e-6)
    a=next((j for j in range(1,N) if ST[j]-WA<=t<ST[j]+WB),None)
    if a is None:return one(c,i,t-ST[i])
    k=ou(clamp((on(t-ST[a]+WA,30))/(WA+WB)));one(c,a-1,min(t-ST[a-1],M.SCENES[a-1][1]-.001))
    P_,C_,(dx,dy)=tear(k,a);e=poly([(x+dx*26,y+dy*26) for x,y in P_]+C_);c.drawPath(e,skia.Paint(Color=skia.Color(20,10,5,110),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,22)));c.drawPath(poly([(x+dx*22,y+dy*22) for x,y in P_]+C_),P(PAPER))
    c.save();c.clipPath(poly(P_+C_),True);one(c,a,max(0,t-ST[a]));c.restore()
def still(t,out=None):
    s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);frame(c,t);m=s.makeImageSnapshot()
    if out:m.save(out,skia.kJPEG if out.endswith('jpg') else skia.kPNG,93)
    return m
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf','17','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-threads','1',out],stdin=subprocess.PIPE)
    s=skia.Surface(W,H);c=s.getCanvas();b_=np.zeros((H,W,4),np.uint8)
    for n in range(a,b):c.clear(0xFF000000);frame(c,n/FPS);s.readPixels(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kOpaque_AlphaType),b_,W*4);p.stdin.write(b_.tobytes())
    p.stdin.close();sys.exit(p.wait())
def cues():
    o=[];mk.EV.clear();mk.ON[0]=True;z=skia.Surface(8,8).getCanvas();z.scale(.007,.007)
    for i,(fn,D,_) in enumerate(M.SCENES):
        mk.ON[1]=ST[i];V.HOLD[0]=[]
        for k in np.arange(.02,1.0,.045):fn(z,D*k,D)             # many moments, because some pieces only exist for a part of the scene
        for t,n,v in list(mk.EV):
            if t<ST[i]+D-.02:o.append((t,n,v))
        mk.EV.clear()
        if i:o.append((ST[i]-.06,'swish' if i%2 else 'paper',.30))
    mk.ON[0]=False;V.HOLD[0]=None;return sorted(set(o))
def db(x):return 20*math.log10(max(1e-9,np.sqrt((x**2).mean())))
def sound(voice,out):
    import music;SR=48000;n=int(TOT*SR)
    v=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',voice,'-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:makeup=1.5','-ar','48000','-ac','1','-f','f32le','-'],stdout=subprocess.PIPE).stdout,'f4').astype('f8');v=np.concatenate([np.zeros(int(TM['lead']*SR)),v,np.zeros(n)])[:n]
    act=np.abs(v)>.02;vr=db(v[act]);v*=10**((-17-vr)/20)
    e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');spk=np.clip(e/.03,0,1);k=int(.18*SR);spk=np.convolve(spk,np.ones(k)/k,'same')
    m=np.zeros((2,n));g=lambda s:M.SCENES and ST[s-1]
    for q in CFG['music']:                                          # pieces of music: kind, scene from, scene to, level under the voice in dB
        a=int(g(q['from'])*SR);b=n if q['to']>=N else int((ST[q['to']])*SR);x=music.make(q['kind'],(b-a)/SR,q['seed'],q.get('drop',2))[:,:b-a];x=np.pad(x,((0,0),(0,max(0,b-a-x.shape[1]))));x=x*10**((-17+q['db']-db(x))/20);f=int(.06*SR);x[:,:f]*=np.linspace(0,1,f);x[:,-f:]*=np.linspace(1,0,f);m[:,a:b]+=x
    w=lambda s,word,k=1:ST[s-1]+at(s)(word,k,0);env=np.ones(n)
    for q in CFG.get('quiet',[]):                                   # short silences before a punch line
        a=int((w(*q['until'])-q['sec'])*SR);b=int(w(*q['until'])*SR);env[a:b]=q.get('level',0)
    env=np.convolve(env,np.ones(2400)/2400,'same');m=m*env*(1-.45*spk)
    fx=np.zeros((2,n+SR*3));r=random.Random(7);last={}
    for t,name,vol in cues():
        if t<0 or t>=TOT-.05 or (name in last and t-last[name]<.05):continue
        last[name]=t;L=mk.BANK[name];x,lead=mk.sfx(L[r.randrange(99)%len(L)]);i=int(max(0,t-lead)*SR);k=min(x.shape[1],fx.shape[1]-i);fx[:,i:i+k]+=x[:,:k]*vol
    fx=fx[:,:n];y=np.tanh((v+m+fx*.34*(1-.25*spk))*1.05);tail=int(.35*SR);y[:,-tail:]*=np.linspace(1,0,tail);t_=out+'.raw.wav'
    def save(p,y):
        with wave.open(p,'wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(y.T,-1,1)*32767).astype('<i2').tobytes())
    save(t_,y/max(1,np.abs(y).max()/.98))
    import re;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',t_,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',t_,'-af',f'volume={-14-I}dB,alimiter=limit=0.84:attack=3:release=50:level=false','-ar','48000',out]);os.remove(t_);print('sound',out,'voice',round(vr,1),'was',I,'LUFS')
if __name__=='__main__':
    a=sys.argv
    if a[1]=='part':part(int(a[2]),int(a[3]),a[4])
    elif a[1]=='still':[still(float(x.split('=')[0]),x.split('=')[1]) for x in a[2:]]
    elif a[1]=='sound':sound(a[2],a[3])
    else:
        voice,out=a[1:3];j=int(a[a.index('--jobs')+1]) if '--jobs' in a else 4;n=int(round(TOT*FPS));w=out+'.wav';ps=[]
        cut=[round(n*i/(j*3)) for i in range(j*3+1)];todo=[(cut[i],cut[i+1],f'{out}.{i:02d}.mp4') for i in range(j*3)];run=[]
        sound(voice,w)
        for q in todo:
            while len([p for p in run if p.poll() is None])>=j:__import__('time').sleep(.3)
            run.append(subprocess.Popen([sys.executable,__file__,'part',str(q[0]),str(q[1]),q[2]]))
        if any(p.wait() for p in run):sys.exit('a part failed')
        open(out+'.txt','w').write(''.join(f"file '{os.path.abspath(q[2])}'\n" for q in todo))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',out+'.txt','-i',w,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',out],check=True)
        for q in todo:os.remove(q[2])
        os.remove(out+'.txt');print('done',out,round(n/FPS,2),'s')
