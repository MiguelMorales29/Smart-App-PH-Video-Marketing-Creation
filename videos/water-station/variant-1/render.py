"""preview video with the recorded voice and the sound effects, no music.
python render.py voice.mp3 out.mp4 [--from 0 --to 10]     1080x1920, 30 pictures a second. The voice and the videos stay out of git"""
import os,sys,subprocess,wave,math,random,re,time
import numpy as np
import film as M
from film import *
FPS=30;TOT=TM['total'];WA,WB=.10,.14
def one(c,i,T):
    t0,t1,fn,_=M.SH[i];D=t1-t0;T=clamp(T,0,D+.3);c.save();z=1+.022*io(clamp(T/D));c.translate(540,900);c.scale(z,z);c.translate(-540,-900);fn(c,T,D);c.restore()
def tear(k,seed):
    d=seed%3;J=jag(0,0,2200,0,900+seed,26,16);e=-140+(W+280)*k if d<2 else -140+(H+280)*k
    if d==0:return [(W-e+60*math.sin(x*.002)+y,x-100) for x,y in J],[(W+300,2100),(W+300,-100)],(-1,0)
    if d==1:return [(e+60*math.sin(x*.002)+y,x-100) for x,y in J],[(-300,2100),(-300,-100)],(1,0)
    return [(x-300,H-e+40*math.sin(x*.003)+y) for x,y in J],[(1900,H+300),(-300,H+300)],(0,-1)
def frame(c,t):
    N=len(M.SH);i=max(j for j in range(N) if t>=M.SH[j][0]-1e-6);a=next((j for j in range(1,N) if M.SH[j][0]-WA<=t<M.SH[j][0]+WB),None)
    if a is None:one(c,i,t-M.SH[i][0])
    else:
        k=ou(clamp((t-M.SH[a][0]+WA)/(WA+WB)));A=lambda:one(c,a-1,min(t-M.SH[a-1][0],M.SH[a-1][1]-M.SH[a-1][0]));B=lambda:one(c,a,max(0,t-M.SH[a][0]));cut=M.SH[a][3]
        if cut=='push':
            c.save();c.translate(-W*k,0);A();c.restore();c.save();c.translate(W*(1-k),0);c.clipRect(RC(0,0,W,H));B();c.restore()
        elif cut=='up':
            c.save();c.translate(0,-H*k);A();c.restore();c.save();c.translate(0,H*(1-k));c.clipRect(RC(0,0,W,H));B();c.restore()
        else:
            A();P_,C_,(dx,dy)=tear(k,a);e=poly([(x+dx*26,y+dy*26) for x,y in P_]+C_);c.drawPath(e,skia.Paint(Color=skia.Color(20,10,5,110),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,22)));c.drawPath(poly([(x+dx*22,y+dy*22) for x,y in P_]+C_),P(PAPER));c.save();c.clipPath(poly(P_+C_),True);B();c.restore()
    subs(c,t)
def still(t,out=None,zones=False):
    s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);frame(c,t)
    if zones:[c.drawRect(RC(*r),P('#FF0000',.28)) for r in((0,0,W,230),(0,1460,W,460),(0,0,51,H),(1029,0,51,H),(915,1060,165,860))]
    m=s.makeImageSnapshot()
    if out:m.save(out,skia.kJPEG,92)
    return m
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-threads','1',out],stdin=subprocess.PIPE)
    s=skia.Surface(W,H);c=s.getCanvas();b_=np.zeros((H,W,4),np.uint8)
    for n in range(a,b):c.clear(0xFF000000);frame(c,n/FPS);s.readPixels(skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kOpaque_AlphaType),b_,W*4);p.stdin.write(b_.tobytes())
    p.stdin.close();sys.exit(p.wait())
# --------------------------------------------------------- sound
SR=48000
def cues():
    o=[];mk.EV.clear();mk.ON[0]=True;z=skia.Surface(8,8).getCanvas();z.scale(.007,.007)
    for i,(t0,t1,fn,cut) in enumerate(M.SH):
        mk.ON[1]=t0;D=t1-t0
        for k in np.arange(.02,1.0,.09):fn(z,D*k,D)
        o+=[q for q in mk.EV if q[1] and t0-.3<=q[0]<t1-.02];mk.EV.clear()
        if i:o.append((t0-.08,'swish' if cut!='tear' else 'paper',.45))
    mk.ON[0]=False;return sorted(set(o))
def made(name):
    """sounds we make ourselves: pencil on paper, water going down, old phone bell, buzz, printer, motorcycle, horn"""
    r=np.random.RandomState(5);t=lambda d:np.arange(int(d*SR))/SR
    def band(x,a,b):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F[(f<a)|(f>b)]=0;return np.fft.irfft(F,len(x))
    if name=='pencil':x=t(.34);y=band(r.randn(len(x)),1800,7000)*(.5+.5*np.sin(2*np.pi*13*x))**2*np.minimum(1,(.34-x)*12)
    elif name=='glug':
        x=t(1.0);y=np.zeros(len(x))
        for i in range(7):a=.04+i*.13;u=np.clip(x-a,0,None);f=260+40*(i%3)+900*u;y+=np.where((x>=a)&(x<a+.11),np.sin(2*np.pi*f*u)*np.sin(np.pi*u/.11),0)
    elif name=='ring':x=t(.30);y=(np.sin(2*np.pi*1180*x)+.7*np.sin(2*np.pi*1480*x)+.4*np.sin(2*np.pi*2950*x))*(.55+.45*np.sign(np.sin(2*np.pi*22*x)))*np.minimum(1,(.30-x)*14)
    elif name=='buzz':x=t(.42);y=np.tanh(3*np.sin(2*np.pi*150*x))*(.6+.4*np.sin(2*np.pi*25*x))*np.minimum(1,(.42-x)*20)*np.minimum(1,x*60)
    elif name=='printer':x=t(.95);y=band(r.randn(len(x)),500,3800)*(.35+.65*(np.sin(2*np.pi*9*x)>0))+.25*np.sin(2*np.pi*(310+60*np.sign(np.sin(2*np.pi*4.5*x)))*x);y*=np.minimum(1,(.95-x)*14)*np.minimum(1,x*30)
    elif name=='motor':
        x=t(3.7);f=62+20*np.minimum(1,x/.6);p=2*np.pi*np.cumsum(f)/SR;y=np.tanh(1.6*(np.sin(p)+.6*np.sin(2*p+.4)+.35*np.sin(3*p)))*(.8+.2*np.sin(p/2))+.15*band(r.randn(len(x)),200,1500);y*=np.minimum(1,x*4)*np.where(x<1.5,1,np.maximum(.25,1-(x-1.5)*1.0))*np.minimum(1,(3.7-x)*3)
    elif name=='beep':x=t(.30);y=(np.sin(2*np.pi*520*x)+.7*np.sin(2*np.pi*655*x))*((x<.11)|(x>.17))*np.minimum(1,(.30-x)*30)
    else:return None
    return y/np.abs(y).max()*.5
def db(x):return 20*math.log10(max(1e-9,np.sqrt((x**2).mean())))
def sound(voice,out):
    n=int(TOT*SR);v=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',voice,'-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=1.4','-ar','48000','-ac','1','-f','f32le','-'],stdout=-1).stdout,'f4').astype('f8');v=np.concatenate([v,np.zeros(n)])[:n]
    v*=10**((-17-db(v[np.abs(v)>.02]))/20);e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');spk=np.clip(e/.03,0,1)
    fx=np.zeros((2,n+SR*5));r=random.Random(7);last={};C_=cues()
    for t,name,vol in C_:
        t=max(0,t)
        if t>=TOT-.05 or (name in last and t-last[name]<.07):continue
        last[name]=t;y=made(name)
        if y is not None:x,lead=np.vstack([y,y]),0
        else:L=mk.BANK[name];x,lead=mk.sfx(L[r.randrange(99)%len(L)])
        i=int(max(0,t-lead)*SR);k=min(x.shape[1],fx.shape[1]-i);fx[:,i:i+k]+=x[:,:k]*vol
    fx=fx[:,:n];y=np.tanh((v+fx*.42*(1-.22*spk))*1.05);tail=int(.3*SR);y[:,-tail:]*=np.linspace(1,0,tail);t_=out+'.raw.wav'
    with wave.open(t_,'wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip((y/max(1,np.abs(y).max()/.98)).T,-1,1)*32767).astype('<i2').tobytes())
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',t_,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',t_,'-af',f'volume={-15-I}dB,alimiter=limit=0.84:attack=3:release=50:level=false','-ar','48000',out]);os.remove(t_);print('sound: voice',round(db(v[np.abs(v)>.02]),1),'dB, effects',round(db(fx[np.abs(fx)>.005]*.42),1),'dB,',len(C_),'effects, was',I,'LUFS')
if __name__=='__main__':
    a=sys.argv
    if a[1]=='part':part(int(a[2]),int(a[3]),a[4])
    elif a[1]=='sound':sound(a[2],a[3])
    elif a[1]=='join':
        voice,out,F=a[2],a[3],a[4:];open(out+'.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in F));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',out+'.txt','-i',voice,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',out],check=True);os.remove(out+'.txt')
    else:
        voice,out=a[1:3];g=lambda k,d:float(a[a.index(k)+1]) if k in a else d;A,B=int(g('--from',0)*FPS),int(g('--to',TOT)*FPS);J=16;cut=[A+round((B-A)*i/J) for i in range(J+1)];run=[];F=[]
        sound(voice,out+'.wav')
        for i in range(J):
            while len([p for p in run if p.poll() is None])>=4:time.sleep(.3)
            f=f'{out}.{i:02d}.mp4';F.append(f);run.append(subprocess.Popen([sys.executable,__file__,'part',str(cut[i]),str(cut[i+1]),f]))
        if any(p.wait() for p in run):sys.exit('a part failed')
        w=out+'.wav'
        if A or B<int(TOT*FPS):subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(A/FPS),'-t',str((B-A)/FPS),'-i',w,w+'.c.wav']);w=w+'.c.wav'
        subprocess.run([sys.executable,__file__,'join',w,out]+F,check=True);[os.remove(f) for f in F];print('done',out)
