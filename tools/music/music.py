"""Original background music, written note by note from code. No samples from songs, no paid library.
Melodic parts play through a free General MIDI soundfont (FluidR3, MIT licence); drums, bass and synths are made with numpy.
use: python music.py house 30 out.wav --seed 4"""
import numpy as np,mido,subprocess,os,sys,random,tempfile,wave
SR=48000;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
def T(d):return np.arange(int(d*SR))/SR
RN=np.random.default_rng(5)
def filt(x,lo=0,hi=1e9,o=4):
    f=np.fft.rfft(x,axis=-1);fr=np.fft.rfftfreq(x.shape[-1],1/SR);g=1/np.sqrt(1+(fr/hi)**(2*o))
    if lo:g=g/np.sqrt(1+(lo/np.maximum(fr,1e-3))**(2*o))
    return np.fft.irfft(f*g,x.shape[-1])
def kick(f=48,p=130,d=.13,ck=.25):t=T(.42);return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f+p*np.exp(-t/.022)+60*np.exp(-t/.004))/SR)*np.exp(-t/d))+ck*filt(RN.normal(size=len(t)),2000)*np.exp(-t/.004)
def snare(d=.09,tone=190,br=.8):t=T(.32);return br*filt(RN.normal(size=len(t)),900,9000)*np.exp(-t/d)+.6*np.sin(2*np.pi*np.cumsum(tone*(1+.4*np.exp(-t/.01)))/SR)*np.exp(-t/.055)
def clap():
    t=T(.3);n=filt(RN.normal(size=len(t)),900,7000);e=np.exp(-np.maximum(0,t-.024)/.07)*(t>.024)
    for a in(0,.009,.018):e+=np.exp(-np.maximum(0,t-a)/.004)*(t>=a)*.7
    return n*e
def hat(d=.022):t=T(.2);return filt(RN.normal(size=len(t)),7500)*np.exp(-t/d)
def rim():t=T(.08);return (np.sin(2*np.pi*1700*t)+.6*np.sin(2*np.pi*2430*t))*np.exp(-t/.008)+.3*filt(RN.normal(size=len(t)),2000)*np.exp(-t/.004)
def shaker():t=T(.12);return filt(RN.normal(size=len(t)),5000,12000)*np.sin(np.pi*np.minimum(1,t/.1))**2
def tom(f=90):t=T(.5);return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.exp(-t/.04)))/SR)*np.exp(-t/.16)
def crash():t=T(2.2);return filt(RN.normal(size=len(t)),3500)*np.exp(-t/.6)
def bass(f,d,k='sub'):
    t=T(d+.05);ph=2*np.pi*f*t;e=np.minimum(1,t/.006)*np.minimum(1,np.maximum(0,d+.05-t)/.05)
    if k=='sub':x=np.sin(ph)+.28*np.sin(2*ph)+.1*np.sin(3*ph)
    elif k=='saw':x=sum(np.sin(n*ph)/n*np.exp(-n*(.12+t*2.2)) for n in range(1,14))*1.3
    else:x=np.tanh(2.2*(np.sin(ph)+.5*np.sin(2*ph+.6)*np.exp(-t/.12)))*np.exp(-t/(d*.9+.1))
    return x*e
def saws(fs,d,cut=3800,det=.006,rel=.12):
    n=int((d+rel)*SR);t=np.arange(n)/SR;L=np.zeros(n);R_=np.zeros(n);r=np.random.default_rng(int(sum(fs)))
    for f in fs:
        for j in range(5):
            g=f*(1+det*(j-2)/2);ph=(t*g+r.random())%1;s=2*ph-1;L+=s*(1-.18*j);R_+=s*(.28+.18*j)
    e=np.minimum(1,t/.012)*np.minimum(1,np.maximum(0,d+rel-t)/rel);return np.stack([filt(L*e,140,cut,2),filt(R_*e,140,cut,2)])/len(fs)/2.2
def pluck(f,d=.3,b=1.):t=T(d);return sum(np.sin(2*np.pi*f*n*t)/n**1.2*np.exp(-t*(6+7*n*b)) for n in range(1,9))
def lead(f,d):
    t=T(d+.04);v=1+.006*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.15);ph=2*np.pi*np.cumsum(f*v*(1+.5*np.exp(-t/.012)))/SR;x=np.tanh(3*np.sin(ph))+.3*np.sin(2*ph);return x*np.minimum(1,t/.005)*np.minimum(1,np.maximum(0,d+.04-t)/.04)
_ir={}
def verb(x,s=1.2,mix=.18):
    if s not in _ir:
        t=T(s*1.6);r=np.random.default_rng(9);_ir[s]=np.stack([filt(r.normal(size=len(t))*np.exp(-t/(s/3.5)),250,6500,2) for _ in(0,1)]);_ir[s]/=np.sqrt((_ir[s]**2).sum(1,keepdims=True))
    ir=_ir[s];n=x.shape[1]+ir.shape[1];w=np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(ir,n),n)[:,:x.shape[1]];return x+w*mix
hz=lambda m:440*2**((m-69)/12)
SC={'maj':[0,2,4,5,7,9,11],'min':[0,2,3,5,7,8,10],'dor':[0,2,3,5,7,9,10],'mix':[0,2,4,5,7,9,10]}
G={ # bpm, scale, key centres, chord progressions (scale degrees), extension, swing
'lofi':(84,'dor',[57,60,62],[[0,3,4,2],[3,4,0,0],[5,1,4,0]],4,.14),
'house':(122,'min',[57,60,55],[[0,5,2,6],[5,6,0,0],[0,2,5,6]],4,0),
'funk':(106,'mix',[55,57,52],[[0,3,0,4],[0,0,3,6],[0,6,3,0]],4,.06),
'pop':(100,'maj',[60,62,57],[[0,4,5,3],[3,0,4,5],[5,3,0,4]],3,0),
'happy':(114,'maj',[60,62,65],[[0,3,4,3],[0,5,3,4],[0,4,5,3]],3,.05),
'synthwave':(104,'min',[57,52,55],[[0,5,2,6],[0,3,5,6],[5,6,0,2]],3,0),
'bossa':(126,'maj',[60,65,62],[[0,5,1,4],[1,4,0,5],[0,1,2,1]],4,0),
'marimba':(112,'maj',[60,57,62],[[0,3,5,4],[0,0,3,4],[5,3,0,4]],3,0),
'cine':(92,'min',[50,52,48],[[0,5,2,6],[0,6,5,6],[0,3,5,4]],3,0),
'boombap':(90,'dor',[57,53,55],[[0,3,0,2],[0,5,3,4],[0,1,3,4]],4,.12),
'budots':(140,'min',[57,60,55],[[0,0,5,6],[0,2,5,6],[0,6,5,6]],3,0),
'tropical':(103,'maj',[60,62,57],[[5,3,0,4],[0,4,5,3],[3,4,5,0]],3,0)}
def bpm(g):return G[g][0]
def make(g,dur,seed=1,drop=None,level=1.0):
    """drop: second where the full groove starts (a scene cut). The last bar lands on a held chord so the end is not chopped."""
    B,sc,keys,progs,ext,sw=G[g];r=random.Random(seed*101+len(g));key=r.choice(keys);prog=r.choice(progs);S=SC[sc];b=60/B;N=int((dur+4)*SR);bars=int(np.ceil(dur/(4*b)));out={k:np.zeros((2,N)) for k in('dr','bs','sy','fx')}
    if drop is None:drop=min(dur*.25,8*b)
    db=int(round(drop/(4*b)));brk=set(range(int(bars*.62),int(bars*.62)+2)) if bars>14 else set()
    if bars>40:
        for q in range(16,bars-8,16):brk|={q,q+1}
    end=dur-min(1.6,dur*.12)                     # drums stop here, last chord rings
    def deg(d,o=0):return key+S[d%7]+12*(d//7)+12*o
    def chord(d,n=ext):return [deg(d+2*i) for i in range(n)]
    def voice(ch,c=62):return sorted([m-12*round((m-c)/12) for m in ch])
    def add(k,at,x,v=1,pan=0):
        i=int(at*SR)
        if i<0 or i>=N or at>dur+1:return
        x=np.atleast_2d(x)
        if x.shape[0]==1:x=np.vstack([x*(1-max(0,pan)),x*(1+min(0,pan))])
        n=min(x.shape[1],N-i);out[k][:,i:i+n]+=x[:,:n]*v
    ev=[]                                         # (time,dur,note,vel,channel)
    PR={}
    def nt(at,d,m,v,ch,p):
        PR[ch]=p
        if at<end+.05:ev.append((at,d,int(m),int(max(1,min(127,v))),ch))
    step=lambda bar,s:(bar*16+s)*b/4+(sw*b/2 if s%2 else 0)+(sw*b*.55 if (s%4==2 and sw>.1) else 0)
    # a two bar hook that repeats, with an answer every fourth time
    RH={'lofi':[0,3,6,10],'house':[0,3,6,8,11,14],'funk':[0,2,3,6,10,11,14],'pop':[0,4,6,8,12,14],'happy':[0,2,4,6,8,11,12],'synthwave':[0,6,8,12],'bossa':[0,3,6,10,13],'marimba':[0,3,6,8,10,12,14],'cine':[0,8,12],'boombap':[0,3,8,11],'budots':[0,2,3,5,6,8,10,11,13,14],'tropical':[0,3,6,8,11,14]}[g]
    def mot():
        p=r.choice([0,2,4]);o=[]
        for s in RH:o.append((s,p));p=max(-2,min(8,p+r.choice([-2,-1,-1,1,1,2,0])))
        return o
    A,A2,Z=mot(),mot(),mot();mel=lambda bar:(A if bar%2==0 else A2) if bar%8<6 else Z
    D={'k':kick(),'k8':kick(42,110,.2),'s':snare(),'s2':snare(.14,170,1),'c':clap(),'h':hat(),'o':hat(.09),'r':rim(),'sh':shaker(),'cr':crash(),'t':tom()}
    kt=[]
    def dr(bar,pat,v=1):
        for ch,ss,vol,pan in pat:
            for s in ss:
                at=step(bar,s)
                if at<end:
                    add('dr',at,D[ch],vol*v*(1 if ch in'k k8 s c s2'.split() else .8+.2*((s*7)%5)/4),pan)
                    if ch[0]=='k':kt.append(at)
    al=range(16);DP={
    'lofi':[('k',[0,7,10],.8,0),('s',[4,12],.38,0),('h',[0,2,4,6,8,10,12,14],.12,.3)],
    'house':[('k',[0,4,8,12],1,0),('c',[4,12],.5,0),('o',[2,6,10,14],.22,.2),('h',al,.09,-.3)],
    'funk':[('k',[0,3,8,10],.95,0),('s',[4,12],.6,0),('h',al,.15,.25),('s',[7,15],.12,0)],
    'pop':[('k',[0,6,10],1,0),('c',[4,12],.6,0),('h',[0,2,3,4,6,8,10,11,12,14],.14,.25)],
    'happy':[('k',[0,8],.8,0),('c',[4,12],.55,0),('sh',al,.12,.3),('k',[6],.4,0)],
    'synthwave':[('k',[0,8,10],1,0),('s2',[4,12],.7,0),('h',[0,2,4,6,8,10,12,14],.16,.2)],
    'bossa':[('k',[0,6,8,14],.5,0),('r',[0,3,6,10,13],.28,.25),('sh',al,.13,-.3)],
    'marimba':[('k',[0,6,8,14],.85,0),('r',[3,6,10,12],.3,.3),('sh',al,.15,-.25),('c',[4,12],.35,0)],
    'cine':[('k8',[0],1.1,0),('t',[0,6,10,12],.6,.2),('t',[3,14],.4,-.3)],
    'boombap':[('k',[0,5,10],1.05,0),('s',[4,12],.75,0),('h',[0,2,4,6,8,10,12,14],.17,.2)],
    'budots':[('k',[0,4,8,12],1.1,0),('c',[4,12],.45,0),('o',[2,6,10,14],.3,.1),('t',[11,14,15],.35,.3)],
    'tropical':[('k',[0,8],1,0),('s',[3,6,11,14],.42,0),('sh',al,.14,-.3),('c',[4,12],.2,0)]}[g]
    for bar in range(bars+1):
        ch=prog[bar%4] if g not in('cine','lofi','boombap') else prog[(bar//1)%4];full=bar>=db and bar not in brk;t0=bar*4*b;v=voice(chord(ch));L=4*b;last=t0+L>end
        if last and t0<end:pass
        if t0>=end:break
        root=deg(ch)-24
        while root>45:root-=12
        while root<30:root+=12
        # keys and chords
        if g in('lofi','boombap'):
            P=4 if g=='lofi' else 5
            for m in v:nt(t0+r.random()*.012,L*.95,m,58+r.randint(-6,6),0,P);
            if full:
                for m in v[1:]:nt(step(bar,10),b*.8,m,44,0,P)
        elif g=='house':
            for s in([3,6,11,14] if full else [0]):
                for m in v+[v[0]+12]:nt(step(bar,s),b*.35 if full else L,m,82 if full else 60,0,2)
            add('sy',t0,saws([hz(m) for m in v],L,2600 if full else 900),.34)
        elif g=='funk':
            for s in [2,6,7,11,14]:
                for m in v:nt(step(bar,s),b*.14,m+0,74,0,28)
            if full and bar%4==3:
                for s in(0,3):
                    for m in v:nt(step(bar,s),b*.3,m,88,1,61)
        elif g=='pop':
            for s,d in((0,1.4),(6,.9),(10,1.4)):add('sy',step(bar,s),saws([hz(m) for m in v]+[hz(v[0]-12)],d*b,4200 if full else 1100),.6 if full else .42)
            for m in v:nt(t0,L,m,56,0,0)
        elif g=='happy':
            for i,s in enumerate([0,2,3,6,8,10,11,14]):
                for j,m in enumerate(v+[v[0]+12]):nt(step(bar,s)+(j if i%2==0 else 3-j)*.012,b*.4,m,80-(i%2)*14,0,24)
            if full:
                for m in v:nt(t0,L*.9,m-12,46,2,0)
        elif g=='synthwave':
            add('sy',t0,saws([hz(m) for m in v],L,1500 if not full else 2400),.42)
            ar=[v[0],v[1],v[2],v[1]+12,v[2],v[0]+12,v[2],v[1]]
            for s in range(16):add('sy',step(bar,s),pluck(hz(ar[s%8]+12),.28,.6),.2 if full else .13,.35*(-1)**s)
        elif g=='bossa':
            for s in [0,3,6,10,13]:
                for m in v[1:]:nt(step(bar,s),b*.4,m,70,0,24)
            nt(t0,b*1.5,v[0]-12,64,0,24)
        elif g=='marimba':
            for s,i in zip([0,2,3,5,6,8,10,11,13,14],[0,2,1,3,2,0,2,1,3,2]):nt(step(bar,s),b*.4,(v+[v[0]+12])[i],78,0,12)
            for m in v:nt(t0,L,m,40,2,89)
        elif g=='cine':
            for m in v+[v[0]-12]:nt(t0,L*1.02,m,58 if not full else 80,0,48)
            for s in range(0,16,2):nt(step(bar,s),b*.4,(v+[v[0]+12])[[0,1,2,3,2,1,2,1][s//2]]+12,56,2,0)
        elif g=='budots':
            for s in(2,6,10,14):add('sy',step(bar,s),saws([hz(m) for m in v],b*.22,3000),.5)
        elif g=='tropical':
            for s in(0,3,6,8,11,14):
                for m in v:nt(step(bar,s),b*.3,m+12,66,0,11)
            add('sy',t0,saws([hz(m) for m in v],L,1200),.25)
        # bass
        if bar>=db-2 or g in('bossa','happy'):
            f=hz(root);bp={'lofi':[(0,1.6),(7,.4),(10,1.2)],'house':[(2,.4),(6,.4),(10,.4),(14,.4)],'funk':[(0,.35),(3,.2),(6,.25),(8,.3),(11,.2),(14,.25)],'pop':[(0,1.4),(6,.9),(10,1.4)],'happy':[(0,.9),(8,.9)],'synthwave':[(s,.22) for s in range(0,16,2)],'bossa':[(0,1.3),(6,.4),(8,1.3),(14,.4)],'marimba':[(0,.5),(3,.4),(6,.5),(10,.5),(12,.6)],'cine':[(0,3.6)],'boombap':[(0,.8),(5,.6),(10,1)],'budots':[(2,.3),(6,.3),(10,.3),(14,.3)],'tropical':[(0,.9),(6,.4),(8,.9),(14,.4)]}[g]
            kd={'funk':'pick','synthwave':'saw','house':'saw','budots':'saw','cine':'saw'}.get(g,'sub')
            for i,(s,d) in enumerate(bp):
                q=f*(1.5 if (i%2 and g in('bossa','happy')) else 2 if (g in('funk',) and i%3==1) else 1);at=step(bar,s)
                if at<end:add('bs',at,bass(q,d*b,kd),.62 if g!='bossa' else .5)
        # hook
        if bar>=max(1,db-2) and (bar not in brk or bar%2==0):
            HP={'lofi':(11,62),'house':(80,0),'funk':(16,72),'pop':(10,70),'happy':(9,74),'synthwave':None,'bossa':(73,62),'marimba':(108,84),'cine':(60,64),'boombap':(11,60),'budots':None,'tropical':(114,80)}[g]
            for s,p in mel(bar):
                m=deg(ch+p,1 if g not in('cine','bossa') else 0)
                while m>86:m-=12
                at=step(bar,s)
                if at>end:continue
                if g=='budots':add('sy',at,lead(hz(m),b*.2),.17,.15)
                elif g=='synthwave':add('sy',at,lead(hz(m),b*.9)*.5+0,.13)
                elif g=='house':add('sy',at,pluck(hz(m),.35,.5),.3,.2)
                else:nt(at,b*.7,m,HP[1]+r.randint(-7,7),3,HP[0])
        if full:dr(bar,DP)
        elif bar>=1:dr(bar,[x for x in DP if x[0] in('h','sh','r','o')],.7)
        if full and (bar==db or (bar-1) in brk):add('fx',t0,D['cr'],.22)
        if bar+1==db or (bar in brk and bar+1 not in brk):       # short build
            for s in range(8,16):add('dr',step(bar,s),D['s'],.1+.035*(s-8))
            t=T(L);add('fx',t0,filt(RN.normal(size=len(t)),1500,9000)*(t/L)**2.5,.12)
    lt=min(bars-1,int(end/(4*b)));v=voice(chord(prog[0]));PC={'lofi':4,'boombap':5,'happy':24,'bossa':24,'marimba':12,'funk':28,'tropical':11}.get(g,0)
    for m in v+[v[0]-12,v[0]+12]:ev.append((end,dur-end+1,m,84,0));PR.setdefault(0,PC)
    add('bs',end,bass(hz(deg(0)-24 if deg(0)-24>30 else deg(0)-12),1.2,'sub'),.6);add('dr',end,D['k'],.9);add('fx',end,D['cr'],.16);kt.append(end)
    mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(B)));Q=[]
    for c,p in PR.items():tr.append(mido.Message('program_change',channel=c,program=p,time=0))
    for a,d,m,ve,c in ev:Q+=[(a,1,m,ve,c),(a+d,0,m,0,c)]
    now=0
    for a,o,m,ve,c in sorted(Q,key=lambda q:(q[0],q[1])):
        k=int(max(0,a)*B/60*480);tr.append(mido.Message('note_on' if o else 'note_off',note=max(0,min(127,m)),velocity=ve,channel=c,time=max(0,k-now)));now=max(now,k)
    d_=tempfile.mkdtemp();mf.save(d_+'/a.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-T','wav','-F',d_+'/a.wav',SF,d_+'/a.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    w=wave.open(d_+'/a.wav');K=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).T/32768;k=np.zeros((2,N));n=min(N,K.shape[1]);k[:,:n]=K[:,:n]
    def nrm(x,t):return x*(t/max(1e-4,np.sqrt((x[:,:int(dur*SR)]**2).mean())))
    sc_=np.ones(N);du=T(.26);e=1-(.72 if g in('house','pop','budots','synthwave') else .28)*np.exp(-du/.09)
    for a in kt:
        i=int(a*SR);n=min(len(e),N-i);sc_[i:i+n]=np.minimum(sc_[i:i+n],e[:n])
    if g in('lofi','boombap'):k=np.stack([filt(q,60,4200,1) for q in k]);t=np.arange(N)/SR;out['fx']+=filt(RN.normal(size=N),800,6000)*.004+(RN.random(N)>.99993)*RN.normal(size=N)*.09
    sy=out['sy'];m=nrm(k,.085)*sc_+(nrm(sy,.07 if g not in('synthwave','budots') else .1)*sc_ if np.abs(sy).max()>0 else 0);m=verb(m,1.6 if g in('cine','synthwave','pop') else 1.1,.16);x=m+nrm(out['bs'],.06)*sc_+nrm(out['dr'],.1)+out['fx']
    x=x[:,:int(dur*SR)];n=int(.35*SR);x[:,-n:]*=np.linspace(1,0,n)**1.2;f=int(.02*SR);x[:,:f]*=np.linspace(0,1,f);x=x+.5*np.stack([filt(q,2200,1e9,1) for q in x])-.3*np.stack([filt(q,0,75,1) for q in x]);x=np.tanh(x*1.5);return x/np.abs(x).max()*.8*level
def save(p,x):
    w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1).T*32767).astype(np.int16).tobytes());w.close()
if __name__=='__main__':
    a=sys.argv;save(a[3],make(a[1],float(a[2]),int(a[a.index('--seed')+1]) if '--seed' in a else 1))
