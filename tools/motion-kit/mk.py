"""mk: Smart App PH motion kit. Draws every frame with skia from the time alone, so any frame can be redrawn exactly.
Real screens in, vertical video out. Read README.md in this folder first.

Folders it reads (set MK_ASSETS, default ./assets-local, never committed):
  clips/  screen recordings (mp4)      shots/  full screenshots (png)
  cr/     cut-out dashboard cards      st/     still frames taken from the recordings
"""
import skia,numpy as np,math,os,subprocess,json,random,sys,wave,functools
W,H,FPS=1080,1920,30
NAVY,BLUE,MINT,YEL,WHITE,CREAM,RED='#0B1633','#0047FF','#2DE8B3','#FFD60A','#FFFFFF','#F6F1E6','#FF4B2B'
KIT=os.path.dirname(os.path.abspath(__file__));HERE=os.path.abspath(os.environ.get('MK_ASSETS',os.path.join(KIT,'assets-local')))
sys.path.insert(0,os.path.join(KIT,'..','music'))
# ---------- numbers
clamp=lambda x,a=0,b=1:max(a,min(b,x))
def pr(t,a,d):return clamp((t-a)/d) if d else float(t>=a)
def lerp(a,b,k):return a+(b-a)*k
def io(k):return k*k*(3-2*k)
def ioc(k):return 4*k**3 if k<.5 else 1-(-2*k+2)**3/2
def ou(k):return 1-(1-k)**3
def oux(k):return 1 if k>=1 else 1-2**(-10*k)
def spr(t,a=0,f=2.1,d=7.5):u=t-a;return 0 if u<=0 else 1-math.exp(-d*u)*math.cos(2*math.pi*f*u)
def h1(i,s=0):x=math.sin(i*127.1+s*311.7)*43758.5453;return (x-math.floor(x))*2-1
# ---------- colour and paint
def C(h,a=1):
    h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*clamp(a)))
def mixc(a,b,k):a,b=a.lstrip('#'),b.lstrip('#');return '#'+''.join('%02X'%int(lerp(int(a[i:i+2],16),int(b[i:i+2],16),k)) for i in(0,2,4))
def P(h,a=1,**k):return skia.Paint(Color=C(h,a),AntiAlias=True,**k)
def S(h,w,a=1,cap=True,**k):return skia.Paint(Color=C(h,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap,StrokeJoin=skia.Paint.kRound_Join,**k)
RC=skia.Rect.MakeXYWH
def rr(x,y,w,h,r):r=min(r,w/2,h/2);return skia.RRect.MakeRectXY(RC(x,y,w,h),r,r)
def drop(h=26,b=30,a=.32,col='#000000'):return skia.ImageFilters.DropShadow(0,h,b,b,C(col,a))
_SH={}
def shade_(c,x,y,w,h,r,sg,dy,a,col='#000000'):
    """soft shadow of a rounded box, blurred once at small size and reused"""
    if a<=0.003 or w<2 or h<2:return
    k=max(2,min(10,sg/3.5));key=(int(w/6),int(h/6),int(r/4),int(sg),col);m=sg*3
    if key not in _SH:
        if len(_SH)>400:_SH.clear()
        z=skia.Surface(max(2,int((w+2*m)/k)),max(2,int((h+2*m)/k)));q=z.getCanvas();q.scale(1/k,1/k);q.translate(m,m);q.drawRRect(rr(0,0,w,h,r),P(col,1,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,sg)));_SH[key]=z.makeImageSnapshot()
    p=skia.Paint();p.setAlphaf(clamp(a));c.drawImageRect(_SH[key],RC(x-m,y-m+dy,w+2*m,h+2*m),skia.SamplingOptions(skia.FilterMode.kLinear),p)
def box(c,x,y,w,h,r=30,col=WHITE,a=1,sh=0,sa=.28,line=None):
    if sh:shade_(c,x,y,w,h,r,sh,sh*.6,sa*a)
    c.drawRRect(rr(x,y,w,h,r),P(col,a))
    if line:c.drawRRect(rr(x,y,w,h,r),S(line[0],line[1]))
def lin(c,x,y,w,h,cols,vert=True,pos=None):c.drawRect(RC(x,y,w,h),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x,y),skia.Point(x if vert else x+w,y+h if vert else y)],[C(*q) if isinstance(q,tuple) else C(q) for q in cols],pos)))
CUB=skia.SamplingOptions(skia.CubicResampler.Mitchell());LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
# ---------- type
_T={};FN={'AC':'Archivo-CondBlack','AEB':'Archivo-ExpandedBlack','AN':'Anton-Regular','CB':'CaveatBrush-Regular','FR':'Fraunces-900','MB':'Montserrat-900','PJ':'Jakarta-800','SM':'SpaceMono-Bold','PX':'PressStart2P-Regular','IS':'InstrumentSerif-Italic'}
def F(n,s):
    if n not in _T:_T[n]=skia.Typeface.MakeFromFile(f'{KIT}/fonts/{FN.get(n,n)}.ttf')
    f=skia.Font(_T[n],s);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);return f
@functools.lru_cache(200000)
def _has(n,ch):F(n,10);return _T[n].unicharToGlyph(ord(ch))!=0
@functools.lru_cache(200000)
def _adv(n,ch):return F(n if _has(n,ch) else 'PJ',100).measureText(ch)/100+(.09 if n=='FR' and ch==' ' else 0)
def tw(s,n,z,tr=0):
    if all(_has(n,ch) for ch in s) and not tr:return F(n,z).measureText(s)
    return sum(_adv(n,ch) for ch in s)*z+tr*z*max(0,len(s)-1)
def text(c,s,x,y,n,z,col,al='l',tr=0,a=1,paint=None):
    """y = baseline. A letter the font lacks (mostly the peso sign) is drawn in Plus Jakarta Sans."""
    w=tw(s,n,z,tr);x-={'l':0,'c':w/2,'r':w}[al];p=paint or P(col,a);f=F(n,z)
    if not tr and all(_has(n,ch) for ch in s):c.drawString(s,x,y,f,p);return w
    g=F('PJ',z*.94)
    for ch in s:c.drawString(ch,x,y,f if _has(n,ch) else g,p);x+=_adv(n,ch)*z+tr*z
    return w
def fit(s,n,z,mx,tr=0):w=tw(s,n,z,tr);return z if w<=mx else z*mx/w
def segs(s):
    """'plain *accent* plain' -> [(text, is_accent)]"""
    o=[];on=False
    for q in s.split('*'):
        if q:o.append((q,on))
        on=not on
    return o
# ---------- images and clips
IM={}
def img(p):
    if p not in IM:
        q=p if os.path.exists(p) else f'{HERE}/{p}';i=skia.Image.open(q)
        if i is None:raise FileNotFoundError(p)
        IM[p]=i.withDefaultMipmaps() if hasattr(i,'withDefaultMipmaps') else i
    return IM[p]
LIVE={}
class Clip:
    """streams one screen recording in step with the timeline"""
    def __init__(s,name,ss,k,w):s.a=(name,ss,k);s.w=w;s.p=None;s.i=-1;s.im=None;s.n=-9
    def at(s,u):
        n=max(0,int(u*FPS+1e-6))
        if n==s.n:return s.im
        name,ss,k=s.a
        if s.p is None or n<s.i or n>s.i+90:
            if s.p:s.p.kill();s.p.wait()
            pa=f'{HERE}/clips/{name}.mp4';iw,ih=size(name);w=min(iw,s.w)//2*2;s.ow=w;s.oh=int(w*ih/iw/2)*2
            s.p=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','quiet','-ss',f'{ss+n/FPS*k:.3f}','-i',pa,'-vf',f'setpts=(PTS-STARTPTS)/{k},fps={FPS},scale={w}:{s.oh}:flags=bicubic','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE);s.i=n-1
        while s.i<n:
            b=s.p.stdout.read(s.ow*s.oh*4)
            if len(b)<s.ow*s.oh*4:
                s.i=n
                if not hasattr(s,'b'):s.b=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-sseof','-0.4','-i',f'{HERE}/clips/{name}.mp4','-frames:v','1','-vf',f'scale={s.ow}:{s.oh}','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE).stdout
                break
            s.b=b;s.i+=1
        s.im=skia.Image.fromarray(np.frombuffer(s.b,np.uint8).reshape(s.oh,s.ow,4).copy(),colorType=skia.kRGBA_8888_ColorType);s.n=n;return s.im
@functools.lru_cache(None)
def size(name):
    a=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f'{HERE}/clips/{name}.mp4'],capture_output=True,text=True).stdout.strip().split(',');return int(a[0]),int(a[1])
def src(sp,u=0,w=900):
    """'ks_home' a still from shots/, 'cr:sales' a cut-out card, 'ks_L_02@3' a recording from second 3, '@3x1.5' faster, a path for any picture"""
    if not isinstance(sp,str):return sp
    if sp[:3]=='cr:':return img(f'cr/{sp[3:]}.png')
    if '@' in sp:
        n,r=sp.split('@');ss,_,k=r.partition('x');key=(sp,SC_[0])
        if key not in LIVE:LIVE[key]=Clip(n,float(ss),float(k or 1),int(w))
        L=LIVE[key];return L.at(u)
    if '/' in sp or '.' in sp:return img(sp)
    return img(f'shots/{sp}.png')
SC_=[0]
def kill():
    for k in LIVE.values():
        if k.p:k.p.kill();k.p.wait()
    LIVE.clear()
def pic(c,p,x,y,w=None,h=None,r=0,rot=0,sh=0,a=1,sa=.3):
    im=src(p) if isinstance(p,str) else p;iw,ih=im.width(),im.height()
    if w is None:w=h*iw/ih
    if h is None:h=w*ih/iw
    c.save();c.translate(x,y);c.rotate(rot);q=skia.Paint(AntiAlias=True);q.setAlphaf(clamp(a))
    if sh:q.setImageFilter(drop(sh*.6,sh,sa))
    if r:
        q.setImageFilter(None)
        if sh:shade_(c,-w/2,-h/2,w,h,r,sh,sh*.6,sa*a)
        c.clipRRect(rr(-w/2,-h/2,w,h,r),True)
    c.drawImageRect(im,skia.Rect.MakeWH(iw,ih),RC(-w/2,-h/2,w,h),LIN if iw>w*1.6 and not isinstance(p,skia.Image) else CUB,q);c.restore();return h
def cover(c,p,x,y,w,h,cx=.5,cy=.5,r=0,dark=0,blur=0,z=1):
    im=src(p) if isinstance(p,str) else p;s=max(w/im.width(),h/im.height())*z;sw,sh=w/s,h/s;q=skia.Paint(AntiAlias=True)
    if blur:q.setImageFilter(skia.ImageFilters.Blur(blur,blur,skia.TileMode.kClamp))
    c.save();c.clipRRect(rr(x,y,w,h,r),True);c.drawImageRect(im,RC((im.width()-sw)*cx,(im.height()-sh)*cy,sw,sh),RC(x,y,w,h),LIN,q)
    if dark:c.drawRect(RC(x,y,w,h),P('#000000',dark))
    c.restore()
# ---------- sound: parts ask for a sound at the moment they land, the renderer collects them
EV=set();ON=[False,0.]
def ev(t,name,v=.5):
    if ON[0]:EV.add((round(ON[1]+t,3),name,v))
BANK={'pop':['short-pop','low-bubble-pop','mouth-bubble-pop-2','drop-1'],'pop2':['bubble-pop-ui-tap','crisp-mouth-pop','bubble-1'],'tap':['mouse-click','sharp-mouse-click','mouse-click-crisp'],'click':['ui-submit-click','short-ui-click','menu-selection-click'],'on':['ui-toggle-switch-on'],'off':['ui-toggle-switch-off'],'whoosh':['air-whoosh','compressed-air-whoosh','plastic-swipe-whoosh','fast-cloth-whoosh'],'swish':['fast-cloth-swish','punch-swish','light-rope-whoosh'],'slide':['swipe-ui-transition','bamboo-swoosh-3'],'ding':['bright-bell-synth-notification','bright-notification-chime','high-chime-notification'],'notif':['phone-notification-chime','chime-notification','pop-up-notification-chime'],'ok':['success-beep','affirmative-decision-chime','cute-ui-confirm'],'win':['glockenspiel-success-chime','sci-fi-success-chime','power-up-apply-chime'],'spark':['achievement-sparkle','sparkle-1','magic-shimmer-burst'],'boom':['deep-bass-thump','deep-sub-drop'],'hit':['hit-4','glitchy-synth-hit'],'glitch':['digital-glitch-transition','digital-glitch-hit'],'key':['clicky-keyboard-click','computer-keyboard-click','space-bar-keystroke','spacebar-keystroke'],'tick':['tick-1','rollover-2','switch-14'],'stamp':['crisp-block-click'],'cash':['cash-register-closing'],'shutter':['camera-shutter-snap'],'paper':['paper-3','paper-tear-8'],'riser':['fast-ascend-riser','reverse-bell-sweep','glassy-reverse-sweep'],'err':['error-notification-tone','clean-digital-error'],'party':['party-popper-pop-with-air-rush'],'coin':['money-bag-jingle'],'snap':['quick-finger-snap','finger-snap'],'page':['book-page-flip'],'zap':['digital-zap'],'switch':['light-switch-click']}
# ---------- backgrounds (each takes the running time)
def _small(fn,k=12):
    s=skia.Surface(W//k,H//k);d=s.getCanvas();d.scale(1/k,1/k);fn(d);return s.makeImageSnapshot()
def b_aurora(cols,base):
    def f(c,t):
        def d(q):
            q.clear(C(base))
            for i,col in enumerate(cols):
                x=W*(.5+.55*math.sin(t*.23*(1+i*.21)+i*2.1));y=H*(.5+.48*math.cos(t*.19*(1+i*.17)+i*1.3));R=760+160*math.sin(t*.3+i);q.drawCircle(x,y,R,skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),R,[C(col,.85),C(col,0)])))
        c.drawImageRect(_small(d),skia.Rect.MakeWH(W,H),CUB);dust(c,t,.05)
    return f
def b_flat(col,kind=None,ink='#000000',a=.07,cell=90):
    def f(c,t):
        c.clear(C(col))
        if kind=='grid':
            o=(t*14)%cell
            for i in range(-1,W//cell+2):c.drawLine(i*cell+o,0,i*cell+o,H,S(ink,1.6,a))
            for i in range(-1,H//cell+2):c.drawLine(0,i*cell+o,W,i*cell+o,S(ink,1.6,a))
        elif kind=='dots':
            for i in range(0,W//54+2):
                for j in range(0,H//54+2):
                    r=2+9*max(0,math.sin(i*.35+j*.22-t*1.1))**2*(j*54/H);c.drawCircle(i*54,j*54,r,P(ink,a))
        elif kind=='rays':
            c.save();c.translate(W/2,H*.46);c.rotate(t*5)
            for i in range(16):
                c.rotate(22.5);p=skia.Path();p.moveTo(0,0);p.lineTo(2200,-215);p.lineTo(2200,215);p.close();c.drawPath(p,P(ink,a))
            c.restore()
        elif kind=='rings':
            for i in range(9):c.drawCircle(W/2,H*.5,((i*150+t*60)%1350),S(ink,3,a*(1-((i*150+t*60)%1350)/1350)*2))
        elif kind=='slab':
            c.save();c.rotate(-9);
            for i in range(-2,14):c.drawRect(RC(-500,i*210+(t*22)%420-200,2400,105),P(ink,a)) if i%1==0 else 0
            c.restore()
        elif kind=='cross':
            for i in range(0,W//120+2):
                for j in range(0,H//120+2):
                    x,y=i*120,j*120+(t*10)%120;c.drawLine(x-9,y,x+9,y,S(ink,2.5,a));c.drawLine(x,y-9,x,y+9,S(ink,2.5,a))
    return f
def b_grad(cols,kind='sweep'):
    def f(c,t):
        a=t*.18;dx,dy=math.sin(a)*500,math.cos(a)*300;c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(W/2-dx,-80+dy*.3),skia.Point(W/2+dx,H+80)],[C(q) for q in cols])));dust(c,t,.05)
    return f
_LQ=None
def b_liquid(c1,c2,c3):
    """slow liquid gradient, drawn small with a shader and scaled up"""
    src_='''uniform float t;uniform float2 r;uniform float3 a;uniform float3 b;uniform float3 d;
    half4 main(float2 p){float2 u=p/r*float2(1.0,1.78);for(int i=1;i<5;i++){float k=float(i);u.x+=.42/k*sin(k*2.1*u.y+t*.35+.3*k);u.y+=.42/k*cos(k*1.9*u.x+t*.28);}
    float m=.5+.5*sin(u.x*2.2+u.y*1.6);float n=.5+.5*sin(u.y*2.6-t*.2);float3 q=mix(mix(a,b,m),d,n*n*.75);return half4(half3(q),1);}'''
    fx=skia.RuntimeEffect.MakeForShader(src_);v=lambda h:[int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)]
    def f(c,t):
        k=10;s=skia.Surface(W//k,H//k);B=skia.RuntimeEffectBuilder(fx);B.setUniform('t',float(t));B.setUniform('r',[W/k,H/k]);B.setUniform('a',v(c1));B.setUniform('b',v(c2));B.setUniform('d',v(c3));s.getCanvas().drawPaint(skia.Paint(Shader=B.makeShader()));c.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeWH(W,H),CUB);dust(c,t,.06)
    return f
def b_floor(sky,hor,line):
    """neon floor running to the horizon"""
    def f(c,t):
        lin(c,0,0,W,H,sky,True);y0=H*.56;c.drawCircle(W/2,y0-60,300,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y0-360),skia.Point(0,y0+140)],[C(hor[0]),C(hor[1])])))
        for i in range(7):c.drawRect(RC(0,y0-90+i*34,W,5+i*2.6),P(sky[1] if isinstance(sky[1],str) else sky[1][0]))
        lin(c,0,y0,W,H-y0,[sky[-1],mixc(sky[-1],'#000000',.5)])
        for i in range(-14,15):c.drawLine(W/2+i*40,y0,W/2+i*330,H,S(line,2.4,.55))
        for i in range(14):
            k=((i+t*.9)%14)/14;y=y0+(H-y0)*k**2.6;c.drawLine(0,y,W,y,S(line,1+3*k,.25+.5*k))
    return f
def b_photo(p,dark=.55,blur=26,tint=NAVY):
    def f(c,t):cover(c,p,0,0,W,H,.5+.1*math.sin(t*.2),.5,0,0,blur,1.12);c.drawPaint(P(tint,dark))
    return f
_GR=None
def grain(c,a=.5):
    global _GR
    if _GR is None:
        n=768;r=np.random.default_rng(3);from PIL import Image
        g=(r.random((n,n))-.5)*.34;q=np.asarray(Image.fromarray((r.random((96,96))*255).astype('u1')).resize((n,n),Image.BICUBIC),'f4')/255-.5;q=np.clip(.5+g+q*.22,0,1);_GR=skia.Image.fromarray((np.dstack([q,q,q,np.ones_like(q)])*255).astype('u1').copy(),colorType=skia.kRGBA_8888_ColorType)
    p=skia.Paint(Shader=_GR.makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror,LIN));p.setAlphaf(a);p.setBlendMode(skia.BlendMode.kSoftLight);c.drawPaint(p)
def b_paper(col,ink='#000000'):
    def f(c,t):
        c.clear(C(col))
        for i in range(0,H//70+1):c.drawLine(0,i*70+20,W,i*70+20,S(ink,1.4,.07))
        grain(c,.7)
    return f
def dust(c,t,a=.06,n=26,col=WHITE):
    for i in range(n):
        x=(h1(i,1)*.5+.5)*W+30*math.sin(t*.5+i);y=((h1(i,2)*.5+.5)*H-t*(10+16*(h1(i,3)*.5+.5)))%H;c.drawCircle(x,y,2+3*(h1(i,4)*.5+.5),P(col,a*2))
# ---------- styles
def st(**k):return k
ST={
'night':st(bg=b_aurora(['#0047FF','#123BD6','#0D8F78','#2A1E8C'],'#060B1C'),ink=WHITE,acc=MINT,sub='#C9D4F5',f='BG',tr=-.035,mode='rise',pb='#0F1C46',pi=WHITE,trs=['zoom','push','circle']),
'cream':st(bg=b_flat(CREAM,'grid',NAVY,.07),ink=NAVY,acc=BLUE,sub='#4A5472',f='BG',tr=-.035,mode='rise',mark='#FFD60A',pb=NAVY,pi=WHITE,trs=['push','slats','cut']),
'blue':st(bg=b_flat(BLUE,'rings','#FFFFFF',.16),ink=WHITE,acc=YEL,sub='#D6E2FF',f='AEB',tr=-.04,mode='pop',pb=NAVY,pi=WHITE,trs=['whip','circle','push']),
'mint':st(bg=b_grad(['#7CF5D2','#2DE8B3','#11C795']),ink=NAVY,acc='#0033CC',sub='#0C4A3C',f='UN',tr=-.05,mode='letters',pb=NAVY,pi=WHITE,trs=['circle','whip']),
'swiss':st(bg=b_flat('#F4F4F1',None),ink='#101010',acc='#FF3B1D',sub='#55534E',f='SO',tr=-.05,mode='slide',al='l',pb='#101010',pi=WHITE,trs=['push','cut']),
'brutal':st(bg=b_flat('#FFD60A','dots','#000000',.13),ink='#0A0A0A',acc='#0047FF',sub='#3B3300',f='BO',tr=-.02,mode='stamp',pb='#0A0A0A',pi='#FFFFFF',pa='#FFD60A',hard=1,trs=['slats','cut','pixel']),
'blueprint':st(bg=b_flat('#0A2FB8','grid','#FFFFFF',.17,72),ink=WHITE,acc='#8CF2D6',sub='#C5D3FF',f='SG',tr=-.03,mode='type',pb='#061E7D',pi=WHITE,trs=['push','grid']),
'sunset':st(bg=b_liquid('#FF6A3D','#FF2E7E','#FFC24B'),ink=WHITE,acc='#FFF27A',sub='#FFE8DE',f='SY',tr=-.03,mode='stretch',pb='#3A0826',pi=WHITE,trs=['ripple','zoom']),
'noir':st(bg=b_aurora(['#1A1A22','#2B2333','#14233A'],'#050506'),ink='#F7F2E8',acc='#F2B84B',sub='#B9B2A4',f='DM',tr=-.01,mode='blur',pb='#1C1A20',pi='#F7F2E8',trs=['fade','zoom']),
'paper':st(bg=b_paper('#EFE6D2','#3B2A17'),ink='#22180D',acc='#D6321B',sub='#5B4A35',f='AN',tr=0,mode='stamp',pb='#22180D',pi='#FFF6E2',trs=['tear','cut']),
'pixel':st(bg=b_flat('#0C0F1E','cross','#6BFFCF',.2),ink='#EAF6FF',acc='#6BFFCF',sub='#98A4C9',f='PX',tr=0,mode='type',pb='#1D2442',pi='#6BFFCF',trs=['pixel','glitch']),
'neon':st(bg=b_floor(['#12052E','#3A0B5E','#7A1E83'],['#FF5FA2','#8A1F8F'],'#3DE8FF'),ink=WHITE,acc='#3DE8FF',sub='#E9C9FF',f='RI',tr=-.02,mode='slide',pb='#16063A',pi='#3DE8FF',trs=['glitch','whip']),
'violet':st(bg=b_liquid('#2B1AA8','#6B2BE0','#0FB8D6'),ink=WHITE,acc='#B7FF5A',sub='#E3DBFF',f='GA',tr=-.02,mode='pop',pb='#190B5C',pi=WHITE,trs=['ripple','circle']),
'kanto':st(bg=b_liquid('#2A0503','#C4180E','#FF6A2B'),ink=WHITE,acc='#FFD60A',sub='#FFD9CF',f='BS',tr=-.01,mode='stretch',pb='#1C0302',pi=WHITE,trs=['whip','slats']),
'kape':st(bg=b_liquid('#2A160C','#7A4A28','#D9A86A'),ink='#FFF6E8',acc='#FFD98A',sub='#F0D9BC',f='FR',tr=-.005,mode='blur',pb='#22110A',pi='#FFF6E8',trs=['circle','fade']),
'aqua':st(bg=b_liquid('#0A4FB0','#1E9BE6','#9BE8FF'),ink=WHITE,acc='#FFF27A',sub='#E2F6FF',f='RU',tr=-.012,mode='letters',pb='#073A85',pi=WHITE,trs=['ripple','push']),
'tala':st(bg=b_liquid('#0B1238','#2D3FA0','#8A6A1C'),ink='#FFF9EA',acc='#F0C54A',sub='#D3D8F5',f='DM',tr=-.01,mode='rise',pb='#090E2B',pi='#FFF9EA',trs=['slats','fade']),
'lola':st(bg=b_flat('#FFE9B0','rays','#E8A33D',.28),ink='#4A1E06',acc='#C2410C',sub='#7A4A1C',f='FR',tr=-.005,mode='pop',pb='#4A1E06',pi='#FFE9B0',pa='#FFB52E',trs=['circle','push']),
'white':st(bg=b_aurora(['#CFE0FF','#D8FFF3','#FFF3D6','#E9E1FF'],'#FFFFFF'),ink=NAVY,acc=BLUE,sub='#48547A',f='BG',tr=-.04,mode='blur',pb=NAVY,pi=WHITE,trs=['zoom','push','fade']),
}
# ---------- titles
def title(c,u,s,L,y=250,z=120,a=.05,mode=None,al=None,mx=940,gap=.24,x=None,out=None,snd=True,f=None,lh=None):
    """lines that land one after another. *word* takes the accent colour, or a marker bar where the style has one. Returns the y under the last line."""
    n=f or s['f'];tr=s['tr'] if not f else -.02;mode=mode or s['mode'];al=al or s.get('al','c');x=x if x is not None else(540 if al=='c' else 70);cap=.72 if n not in('CB','IS') else .62;fo=1 if out is None else 1-pr(u,out,.18)
    if n=='PX':z*=.62
    for i,l in enumerate(L):
        G=segs(l);full=''.join(q for q,_ in G);k=fit(full,n,z,mx,tr);y+=k*(lh or cap+(gap if i else 0));t0=a+i*.13;w=tw(full,n,k,tr);x0=x-(w/2 if al=='c' else 0)
        if snd and ON[0]:ev(t0+.04,{'pop':'pop','stamp':'hit','type':'key','letters':'pop2','slide':'swish','stretch':'swish'}.get(mode,'swish'),.34 if i else .42)
        q=pr(u,t0,.42)
        if q<=0 or fo<=0:continue
        c.save();e=oux(q);al_=fo
        if mode=='rise':c.clipRect(RC(-60,y-k*1.02,W+120,k*1.36));c.translate(0,(1-e)*k*1.15)
        elif mode=='pop':g=.6+.4*spr(u,t0);c.translate(x,y-k*.36);c.scale(g,g);c.translate(-x,-y+k*.36);al_*=min(1,q*3)
        elif mode=='slide':c.clipRect(RC(-60,y-k*1.02,W+120,k*1.36));c.translate((1-e)*(-W if i%2==0 else W),0)
        elif mode=='stretch':c.translate(0,y);c.scale(1,lerp(2.6,1,min(1.0,spr(u,t0,1.7,8)) if q<1 else 1));c.translate(0,-y);al_*=min(1,q*4)
        elif mode=='stamp':g=lerp(1.7,1,ou(min(1,q*2.4)));c.translate(x,y-k*.36);c.scale(g,g);c.rotate((1-min(1,q*2.4))*-5);c.translate(-x,-y+k*.36);al_*=min(1,q*4)
        elif mode=='blur':
            al_*=min(1,q*1.6)
            if q<1:c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur((1-e)*22+.01,(1-e)*22+.01)))
        nch=len(full) if mode!='type' else int(len(full)*pr(u,t0,.03*len(full)+.05)+.999);xx=x0;cnt=0
        for g,on in G:
            gw=tw(g,n,k,tr)
            if on and s.get('mark'):
                m=ou(pr(u,t0+.18,.35));pad=k*.09;lead_=len(g)-len(g.lstrip());c.drawRRect(rr(xx+lead_*k*.25-pad,y-k*(cap+.12),(gw+2*pad-(lead_+len(g)-len(g.rstrip()))*k*.25)*m,k*(cap+.25),k*.1),P(s['mark'],al_))
            col=(s['ink'] if s.get('mark') else s['acc']) if on else s['ink']
            if mode=='letters':
                for ch in g:
                    e2=spr(u,t0+cnt*.022,2.2,8);c.save();c.translate(xx,y+(1-e2)*k*.8);c.rotate((1-e2)*h1(cnt)*30);text(c,ch,0,0,n,k,col,'l',0,al_*min(1,max(0,(u-t0-cnt*.022)*9)));c.restore();xx+=_adv(n,ch)*k+tr*k;cnt+=1
                continue
            sh=g if mode!='type' else g[:max(0,nch-cnt)];cnt+=len(g)
            if s.get('hard') and not on:text(c,sh,xx+k*.035,y+k*.045,n,k,WHITE,'l',tr,al_*.9)
            text(c,sh,xx,y,n,k,col,'l',tr,al_);xx+=gw+tr*k
        if mode=='type' and q<1 or (mode=='type' and i==len(L)-1 and (u*2)%1<.5):
            wv=tw(full[:nch],n,k,tr);c.drawRect(RC(x0+wv+k*.06,y-k*cap,k*.07 if n!='PX' else k*.5,k*cap),P(s['acc'],al_))
        if mode=='blur' and q<1:c.restore()
        c.restore()
    return y
def sub(c,u,s,tx,y,a=.3,z=42,col=None,f='PJ',al=None,x=None,mx=940,lh=1.32):
    """supporting lines, plain fade up"""
    al=al or s.get('al','c');x=x if x is not None else(540 if al=='c' else 72)
    for i,l in enumerate(tx.split('\n')):
        q=ou(pr(u,a+i*.08,.4))
        if q>0:k=fit(l,f,z,mx);text(c,l,x,y+i*z*lh+(1-q)*24,f,k,col or s['sub'],al,0,q)
def cap(c,u,s,items,y=1500,z=50):
    """caption bar, one line at a time: [(start, text)]"""
    cur=None
    for i,(t0,tx) in enumerate(items):
        ev(t0,'pop',.22)
        if u>=t0:cur=(t0,tx,items[i+1][0] if i+1<len(items) else 1e9)
    if not cur or not cur[1]:return
    t0,tx,t1=cur;q=min(1,.8+.2*spr(u,t0,2.4,10));al=min(1,(u-t0)*12)
    L=tx.split('\n');k=min(fit(l.replace('*',''),'MB',z,900) for l in L);w=max(tw(l.replace('*',''),'MB',k) for l in L)+k*1.3;h=k*1.18*len(L)+k*.72
    c.save();c.translate(540,y);c.scale(q,q);shade_(c,-w/2,-h/2,w,h,k*.5,14,8,.3*al);c.drawRRect(rr(-w/2,-h/2,w,h,k*.5),P(s['pb'],al*.96))
    for i,l in enumerate(L):
        G=segs(l);x=-tw(l.replace('*',''),'MB',k)/2;yy=-h/2+k*.36+k*1.18*(i+.5)+k*.36
        for g,on in G:text(c,g,x,yy,'MB',k,(s['pa'] if s.get('pa') else MINT if s['pb'] in(NAVY,'#0F1C46') else s['acc'] if s['pi']!=s['acc'] else WHITE) if on else s['pi'],'l',0,al);x+=tw(g,'MB',k)
    c.restore()
def pill(c,s,x,y,z,bg,co,f='MB',q=1,a=1,sh=0,al='c'):
    if q<=0:return 0
    w=tw(s,f,z)+z*1.25;c.save();c.translate(x+(w/2 if al=='l' else -w/2 if al=='r' else 0),y);c.scale(q,q);shade_(c,-w/2,-z*.92,w,z*1.84,z*.92,sh,sh*.6,.35*a) if sh else 0;c.drawRRect(rr(-w/2,-z*.92,w,z*1.84,z*.92),P(bg,a));text(c,s,0,z*.35,f,z,co,'c',0,a);c.restore();return w
# ---------- 3D plane: lay anything flat on a card and turn it
def plane(c,x,y,rx=0,ry=0,rz=0,s=1,z=0,f=1900):
    a,b,g=[math.radians(q) for q in(rx,ry,rz)];ca,sa,cb,sb,cg,sg=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(g),math.sin(g)
    R=np.array([[cb*cg,-cb*sg,sb],[ca*sg+sa*sb*cg,ca*cg-sa*sb*sg,-sa*cb],[sa*sg-ca*sb*cg,sa*cg+ca*sb*sg,ca*cb]]);M=np.zeros((3,3))
    M[0]=[f*R[0,0]*s,f*R[0,1]*s,f*R[0,2]*z];M[1]=[f*R[1,0]*s,f*R[1,1]*s,f*R[1,2]*z];M[2]=[R[2,0]*s,R[2,1]*s,f+R[2,2]*z];M[2,0]*=-1;M[2,1]*=-1;M[2,2]=f-R[2,2]*z
    M=np.array([[1,0,x],[0,1,y],[0,0,1]])@M;M/=M[2,2];c.concat(skia.Matrix.MakeAll(*[float(v) for v in M.flatten()]))
def dev(c,im,w,shadow=1,kind=None,glare=0,base=True,screen=None):
    """device centred on 0,0. w = screen width. Phone, tablet or laptop is picked from the picture's shape."""
    iw,ih=im.width(),im.height();a=ih/iw;kind=kind or('lap' if a<1 else 'pad' if a<1.6 else 'ph');h=w*a
    r,b={'ph':(w*.135,w*.026),'pad':(w*.035,w*.032),'lap':(w*.012,w*.014)}[kind];top=b if kind!='lap' else b*1.5
    if kind=='lap' and base:
        bw=w*1.2;by=h/2+b;p=skia.Path();p.moveTo(-w/2-b,by);p.lineTo(w/2+b,by);p.lineTo(bw/2,by+w*.035);p.lineTo(-bw/2,by+w*.035);p.close()
        if shadow:shade_(c,-bw/2,by,bw,w*.05,w*.02,w*.04,w*.03,.6*shadow)
        c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,by),skia.Point(0,by+w*.035)],[C('#8F949E'),C('#D9DCE2')])));c.drawRRect(rr(-bw/2,by+w*.033,bw,w*.017,w*.009),P('#A6ABB5'));c.drawRRect(rr(-w*.08,by+w*.033,w*.16,w*.009,w*.005),P('#7D828C'))
    o=rr(-w/2-b-3,-h/2-top-3,w+2*b+6,h+top+b+6,r+b+3);shade_(c,-w/2-b,-h/2-top,w+2*b,h+top+b,r+b,w*.07,w*.055,.5*shadow) if shadow else 0;c.drawRRect(o,P('#8D9097' if kind!='lap' else '#5D626C'));c.drawRRect(rr(-w/2-b,-h/2-top,w+2*b,h+top+b,r+b),P('#07080A'))
    c.save();c.clipRRect(rr(-w/2,-h/2,w,h,r),True);c.drawImageRect(im,skia.Rect.MakeWH(iw,ih),RC(-w/2,-h/2,w,h),CUB if iw<w*2 else LIN,skia.Paint(AntiAlias=True))
    if screen:screen(c,w,h)
    if glare:
        p=skia.Path();g=lerp(-1.3,1.3,glare);p.moveTo(w*g,-h/2);p.lineTo(w*(g+.35),-h/2);p.lineTo(w*(g-.25),h/2);p.lineTo(w*(g-.6),h/2);p.close();c.drawPath(p,P(WHITE,.13))
    c.restore()
    if kind=='ph':c.drawRRect(rr(-w*.142,-h/2+w*.032,w*.284,w*.083,w*.0415),P('#000000'))
    return h
def dev3(c,u,sp,x,y,w,rx=0,ry=0,rz=0,a=0,frm='b',fl=1,sh=1,glare=True,D=.75,uo=None,screen=None,z=0):
    """device that flies in on a tilted plane and keeps floating. frm: b bottom, l left, r right, t top, z from depth, 0 already there"""
    q=pr(u,a,D);
    if frm!='0':ev(a+.05,'whoosh',.3)
    if q<=0 and frm!='0':return
    e=1 if frm=='0' else oux(q);dx={'l':-1100,'r':1100}.get(frm,0)*(1-e);dy={'b':1300,'t':-1300}.get(frm,0)*(1-e);s=1 if frm!='z' else lerp(.3,1,e)
    c.save();plane(c,x+dx,y+dy+fl*10*math.sin(u*1.25+x),rx+(1-e)*(24 if frm in'bt' else 0)+fl*1.5*math.sin(u*.8+w),ry+(1-e)*(-30 if frm=='l' else 30 if frm=='r' else 0)+fl*2.4*math.sin(u*.7+x),rz,s,z)
    dev(c,src(sp,(uo if uo is not None else u),min(2880,w*1.25)),w,sh,None,pr(u,a+.55,.9) if glare and 0<pr(u,a+.55,.9)<1 else 0,True,screen);c.restore()
# ---------- one screen that moves: device to window to close-up
def region(im,cx,cy,rw,dw,dh):
    """source rect in pixels: centre in %, width in % of the screen, height follows the target box"""
    iw,ih=im.width(),im.height();w=iw*rw/100;h=w*dh/dw;x=clamp(iw*cx/100-w/2,0,max(0,iw-w));y=clamp(ih*cy/100-h/2,0,max(0,ih-h));
    return x,y,min(w,iw),h
def screen(c,u,sp,keys,s,frame=True,uo=None,taps=(),marks=(),a=0,q=None):
    """keys: [(time, (x,y,w,h) box on the video, (cx%,cy%,w%) part of the screen)]. The box and the part both glide, so the device becomes a window and then a close-up.
    marks: [(t0,t1,(x0,y0,x1,y1)%,label)] outline that draws itself round a part while the rest dims. taps: [(t,x%,y%)]"""
    im=src(sp,uo if uo is not None else u,q or 2200 if '_L_' in sp else (q or 1100));iw,ih=im.width(),im.height();K=keys[0]
    i=max([j for j,k in enumerate(keys) if u>=k[0]] or [0]);A=keys[max(0,i-1)] if i else keys[0];B=keys[i];e=ioc(pr(u,B[0],.75)) if i else 1
    for k in keys[1:]:ev(k[0]+.1,'slide',.28)
    bx=[lerp(p,q_,e) for p,q_ in zip(A[1],B[1])];rg=[lerp(p,q_,e) for p,q_ in zip(A[2],B[2])];x,y,w,h=bx;sx,sy,sw,sh=region(im,*rg,w,h);if_=ou(pr(u,a,.6));
    if if_<=0:return None
    c.save();c.translate(0,(1-if_)*900);r=30 if ih<iw else lerp(60,34,clamp((100-rg[2])/50));fullness=clamp((rg[2]-80)/20)
    if frame:
        b=12;shade_(c,x-b,y-b,w+2*b,h+2*b,r+b,44,30,.45);c.drawRRect(rr(x-b,y-b,w+2*b,h+2*b,r+b),P('#07080A'))
    c.save();c.clipRRect(rr(x,y,w,h,r),True);c.drawRect(RC(x,y,w,h),P('#F6F4EF'));c.drawImageRect(im,RC(sx,sy,sw,sh),RC(x,y,w,h),CUB,skia.Paint(AntiAlias=True))
    X=lambda p:x+(p/100*iw-sx)/sw*w;Y=lambda p:y+(p/100*ih-sy)/sh*h
    lab=[]
    for m in marks:
        t0,t1,(p0,p1,p2,p3)=m[:3];ev(t0,'click',.3)
        if t0<=u<t1:
            k=ou(pr(u,t0,.35))*(1-pr(u,t1-.2,.2));R=rr(X(p0)-6,Y(p1)-6,X(p2)-X(p0)+12,Y(p3)-Y(p1)+12,24);c.save();c.clipRRect(R,skia.ClipOp.kDifference,True);c.drawRect(RC(x,y,w,h),P('#050A1C',.5*k));c.restore()
            c.drawRRect(R,S(s['acc'] if s['acc'] not in(NAVY,) else BLUE,9,k,PathEffect=skia.TrimPathEffect.Make(0,max(.001,ou(pr(u,t0,.5))))));
            if len(m)>3 and m[3]:lab.append((m[3],X((p0+p2)/2),Y(p3),Y(p1),k,t0))
    for t0,px,py in taps:tap(c,u,X(px),Y(py),t0,s)
    c.restore();c.restore()
    for tx,lx,ly,lt,k,t0 in lab:
        z=44;wd=tw(tx,'MB',z)+60;lx=clamp(lx,wd/2+30,W-wd/2-30);yy=ly+70 if ly+110<min(1440,y+h+90) else lt-70;pill(c,tx,lx,yy,z,s['pb'],s['pi'],'MB',.7+.3*spr(u,t0+.1),k,16)
    return X,Y
def tap(c,u,x,y,t0,s=None,col='#0047FF'):
    """finger dot that presses, with a ring"""
    ev(t0,'tap',.6);d=u-t0
    if -.45<d<.5:
        k=clamp((d+.45)/.3);o=1-clamp((d-.25)/.25);g=1-.22*math.exp(-((d)/.07)**2);c.save();c.translate(x+(1-ou(k))*160,y+(1-ou(k))*220);c.scale(g,g);c.drawCircle(0,0,40,P(WHITE,.9*k*o,ImageFilter=drop(8,14,.35)));c.drawCircle(0,0,30,P(col,.85*k*o));c.restore()
    if 0<d<.5:q=d/.5;c.drawCircle(x,y,40+110*ou(q),S(col,10*(1-q)+1,1-q))
def cursor(c,u,pts,s=1.9):
    """mouse pointer that travels: [(t,x,y,click?)]"""
    i=max([j for j,p in enumerate(pts) if u>=p[0]] or [0]);A=pts[i];B=pts[min(i+1,len(pts)-1)];k=ioc(pr(u,A[0],max(.01,B[0]-A[0]))) if B is not A else 0;x,y=lerp(A[1],B[1],k)+40*math.sin(k*math.pi),lerp(A[2],B[2],k);g=1
    for p in pts:
        if len(p)>3:
            ev(p[0],'tap',.55);d=u-p[0]
            if 0<=d<.45:q=d/.45;c.drawCircle(p[1],p[2],12+90*ou(q),S(BLUE,9*(1-q)+1,1-q))
            g*=1-.18*math.exp(-((d-.02)/.06)**2)
    p=skia.Path()
    for j,(a,b) in enumerate(((0,0),(0,34),(8,27),(14,40),(20,37),(14,25),(25,25))):(p.moveTo if j==0 else p.lineTo)(a,b)
    p.close();c.save();c.translate(x,y);c.scale(s*g,s*g);c.drawPath(p,P('#0B0B0F',1,ImageFilter=drop(4,6,.4)));c.drawPath(p,S(WHITE,3));c.restore()
# ---------- cut-out cards
def card(c,u,sp,x,y,w,a=0,frm='b',rot=0,rx=0,ry=0,z=0,sh=34,fl=1,out=None,snd='pop',D=.6,al=1):
    """a real piece of the dashboard that lands on the scene"""
    ev(a+.06,snd,.32);q=pr(u,a,D)
    if q<=0:return
    e=spr(u,a,1.5,7) if frm!='0' else 1;o=1 if out is None else 1-pr(u,out,.22)
    if o<=0:return
    dx={'l':-900,'r':900}.get(frm,0)*(1-e);dy={'b':700,'t':-700}.get(frm,0)*(1-e);s=lerp(.4,1,e) if frm=='z' else 1
    c.save();plane(c,x+dx,y+dy+fl*7*math.sin(u*1.4+x*.01+y*.02),rx,ry,rot+(1-e)*(8 if frm in'lr' else 0),s*lerp(.85,1,o),z);im=src(sp,u,w*1.3);h=w*im.height()/im.width();al_=min(1,q*5)*o*al
    if sh:shade_(c,-w/2+4,-h/2+4,w-8,h-8,w*.03+14,sh*.8,sh*.7,.42*al_)
    p=skia.Paint(AntiAlias=True);p.setAlphaf(clamp(al_));c.drawImageRect(im,skia.Rect.MakeWH(im.width(),im.height()),RC(-w/2,-h/2,w,h),LIN if im.width()>w*1.5 else CUB,p);c.restore()
def count(c,u,a,d,v0,v1,fmt,x,y,n,z,col,al='c',tr=-.03,mx=960,snd=True):
    """number that rolls and settles"""
    q=1-(1-pr(u,a,d))**4
    if snd:
        for i in range(8):ev(a+d*(i/8)**1.6,'tick',.35)
        ev(a+d*.86,'ding',.4)
    s=fmt(lerp(v0,v1,q));k=fit(fmt(v1),n,z,mx,tr);text(c,s,x,y,n,k,col,al,tr,min(1,pr(u,a-.1,.15)*1.0));return k
peso=lambda v:f'₱{int(round(v)):,}'
def confetti(c,u,a,x=540,y=700,n=70,cols=(BLUE,MINT,YEL,'#FF5A7A',WHITE)):
    ev(a,'party',.5);d=u-a
    if not 0<d<3:return
    for i in range(n):
        g=h1(i,5)*math.pi;v=700+700*abs(h1(i,6));px=x+math.cos(g)*v*d*.8*math.exp(-d*.6);py=y+math.sin(g)*v*.55*d-560*d+760*d*d;c.save();c.translate(px,py);c.rotate(d*400*h1(i,7)+i*30);c.scale(1,math.cos(d*7+i));c.drawRect(RC(-11,-7,22,14),P(cols[i%len(cols)],1-pr(d,2.2,.7)));c.restore()
def arrow(c,u,a,p0,p1,p2,col,w=9,head=30,d=.5):
    """hand drawn curve that draws itself, with a head at the end"""
    q=ou(pr(u,a,d));ev(a,'swish',.25)
    if q<=0:return
    p=skia.Path();p.moveTo(*p0);p.quadTo(*p1,*p2);c.drawPath(p,S(col,w,1,PathEffect=skia.TrimPathEffect.Make(0,q)))
    if q>.9:g=math.atan2(p2[1]-p1[1],p2[0]-p1[0]);[c.drawLine(p2[0],p2[1],p2[0]-head*math.cos(g+o),p2[1]-head*math.sin(g+o),S(col,w)) for o in(.55,-.55)]
def pulse(c,u,a,p0,p1,col=YEL,lift=170,d=.6,r=26):
    """dot of light that carries a signal between two screens"""
    k=pr(u,a,d);ev(a,'pop2',.28);ev(a+d,'ding',.3)
    if 0<k<1:e=io(k);x=lerp(p0[0],p1[0],e);y=lerp(p0[1],p1[1],e)-math.sin(k*math.pi)*lift;c.drawCircle(x,y,r*1.7,P(col,.5,ImageFilter=skia.ImageFilters.Blur(14,14)));c.drawCircle(x,y,r,P(col));c.drawCircle(x,y,r,S(NAVY,5))
    g=pr(u,a+d,.45)
    if 0<g<1:c.drawCircle(p1[0],p1[1],30+150*ou(g),S(col,11*(1-g)+1,1-g))
def logo(c,x,y,z=44,col=WHITE,al='c',a=1):
    w=tw('Smart App PH','PJ',z)+z*1.45;x-={'c':w/2,'l':0,'r':w}[al];q=skia.Paint(AntiAlias=True);q.setAlphaf(a);c.drawImageRect(img(f'{KIT}/logo.png'),RC(x,y-z*.98,z*1.2,z*1.2),LIN,q);text(c,'Smart App PH',x+z*1.45,y,'PJ',z,col,'l',0,a)
# ---------- transitions: two finished frames in, one out
TX={}
def tx(n,body):TX[n]=skia.RuntimeEffect.MakeForShader('uniform shader A;uniform shader B;uniform float p;uniform float2 r;uniform float3 k;float h(float2 q){return fract(sin(dot(q,float2(12.9898,78.233)))*43758.5453);}float e(float x){return x*x*(3.-2.*x);}half4 a(float2 q){return A.eval(clamp(q,float2(0),r-1.));}half4 b(float2 q){return B.eval(clamp(q,float2(0),r-1.));}\nhalf4 main(float2 f){float2 u=f/r;'+body+'}')
tx('whip','float x=e(p);half4 s=half4(0);for(int i=0;i<9;i++){float o=x*r.x+(float(i)-4.)*r.x*.028*sin(p*3.1416);float q=f.x+o;s+=q<r.x?a(float2(q,f.y)):b(float2(q-r.x,f.y));}return s/9.;')
tx('push','float x=e(p);half4 s=half4(0);for(int i=0;i<7;i++){float q=f.y+x*r.y+(float(i)-3.)*r.y*.018*sin(p*3.1416);s+=q<r.y?a(float2(f.x,q)):b(float2(f.x,q-r.y));}return s/7.;')
tx('zoom','float2 m=r*.5;float2 d=f-m;half4 s=half4(0);for(int i=0;i<9;i++){float j=float(i)/9.*.13*sin(p*3.1416);s+=mix(a(m+d*(1.-p*.45-j)),b(m+d*(1.55-p*.55-j)),smoothstep(.35,.65,p));}return s/9.;')
tx('circle','float R=length(r)*.62*e(p);float d=length(f-r*float2(.5,.52));if(d<R)return b(f);if(d<R+70.*sin(p*3.1416))return half4(half3(k),1);return a(f);')
tx('slats','float n=7.;float i=floor(u.x*n);float q=clamp(p*1.9-i/n*.9,0.,1.);float w=fract(u.x*n);return w<e(q)?b(f):a(f);')
tx('grid','float2 g=floor(u*float2(9.,16.));float q=clamp(p*1.8-h(g)*.8,0.,1.);float2 w=abs(fract(u*float2(9.,16.))-.5)*2.;return max(w.x,w.y)<e(q)?b(f):a(f);')
tx('pixel','float z=max(1.,floor(70.*sin(p*3.1416)));float2 q=(floor(f/z)+.5)*z;return p<.5?a(q):b(q);')
tx('ripple','float2 m=f-r*.5;float d=length(m);float2 o=m/max(d,1.)*sin(d*.022-p*22.)*44.*sin(p*3.1416);return mix(a(f+o),b(f+o),e(p));')
tx('glitch','float y=floor(u.y*26.);float o=(h(float2(y,floor(p*9.)))-.5)*260.*sin(p*3.1416);float2 q=float2(f.x+o,f.y);float c=16.*sin(p*3.1416);bool z=h(float2(y,floor(p*9.)+3.))<p;half4 R=z?b(q+float2(c,0.)):a(q+float2(c,0.));half4 G=z?b(q):a(q);half4 L=z?b(q-float2(c,0.)):a(q-float2(c,0.));return half4(R.r,G.g,L.b,1);')
tx('fade','return mix(a(f),b(f),e(p));')
tx('tear','float n=(h(floor(float2(f.y/14.,1.)))-.5)*34.+26.*sin(f.y*.011)+14.*sin(f.y*.037);float x=e(p)*(r.x+160.)-80.+n;if(f.x<x-26.)return b(f);if(f.x<x)return half4(.98,.96,.9,1);half4 q=a(f);float s=smoothstep(x+70.,x,f.x)*.35;return half4(q.rgb*(1.-s),1);')
TS={'whip':'whoosh','push':'whoosh','zoom':'whoosh','circle':'slide','slats':'swish','grid':'glitch','pixel':'glitch','ripple':'riser','glitch':'glitch','fade':None,'tear':'paper','cut':None}
def smooth(x,a,b):return io(clamp((x-a)/(b-a)))
def blend(c,n,A,B,p,k):
    w,h=A.width(),A.height();e=io(p);b=math.sin(p*math.pi);N=7
    if n in('whip','push','fade','zoom'):
        def lay(im,x,y,a,s=1):
            q=skia.Paint();q.setAlphaf(clamp(a));q.setAntiAlias(False)
            if s==1:c.drawImage(im,x,y,skia.SamplingOptions(),q)
            else:c.save();c.translate(w/2,h/2);c.scale(s,s);c.drawImage(im,-w/2,-h/2,skia.SamplingOptions(skia.FilterMode.kLinear),q);c.restore()
        if n=='fade':lay(A,0,0,1);lay(B,0,0,e);return
        for i in range(N):
            a=1/(i+1);o=(i-N//2)
            if n=='whip':x=round(-e*w+o*w*.03*b);z=skia.Paint();c.saveLayerAlpha(None,int(255*a));lay(A,x,0,1);lay(B,x+w,0,1);c.restore()
            elif n=='push':y=round(-e*h+o*h*.02*b);c.saveLayerAlpha(None,int(255*a));lay(A,0,y,1);lay(B,0,y+h,1);c.restore()
            else:
                k=smooth(p,.35,.65);j=i/N*.17*b;c.saveLayerAlpha(None,int(255*a));lay(A,0,0,1,1+p*.8+j)
                if k>0:lay(B,0,0,k,1+(1-p)*.55+j)
                c.restore()
        return
    fx=TX[n];q=skia.RuntimeEffectBuilder(fx);q.setChild('A',A.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,skia.SamplingOptions(skia.FilterMode.kLinear)));q.setChild('B',B.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,skia.SamplingOptions(skia.FilterMode.kLinear)));q.setUniform('p',float(p));q.setUniform('r',[float(A.width()),float(A.height())]);q.setUniform('k',[int(k.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)]);c.drawPaint(skia.Paint(Shader=q.makeShader()))
# ---------- a video is a list of scenes
VID={}
class V:
    """V('id',style,music,[ (seconds, fn[, style[, transition]]) ]) ; scene lengths snap to the beat"""
    def __init__(s,id,sty,mus,scenes,seed=1,h=H,vol=.5,loop=False,snap=True):
        import music;s.id,s.sty,s.mus,s.seed,s.h,s.vol,s.loop=id,sty,mus,seed,h,vol,loop;b=60/music.bpm(mus) if mus else .5;s.sc=[];t=0
        for i,q in enumerate(scenes):
            d,fn=q[0],q[1];sy=ST[(q[2] if len(q)>2 and q[2] else sty)];tr=(q[3] if len(q)>3 else sy['trs'][i%len(sy['trs'])]);d=max(1,round(d/b))*b if snap else d;s.sc.append((t,d,fn,sy,tr if i else 'cut'));t+=d
        s.dur=t;VID[id]=s
    def scene(s,c,i,t):
        t0,d,fn,sy,_=s.sc[i];SC_[0]=i;ON[1]=t0;c.save();c.clipRect(RC(0,0,W,s.h));sy['bg'](c,t);fn(c,max(0,t-t0),d,sy);c.restore()
    TR=.2
    def draw(s,c,t):
        i=max(j for j,q in enumerate(s.sc) if t>=q[0]-1e-6);n=len(s.sc);TR=s.TR
        if s.loop and t>s.dur-.4:
            I=[]
            for q in(t,0):
                z=skia.Surface(W,s.h);s.scene(z.getCanvas(),i if q else 0,q);I.append(z.makeImageSnapshot())
            return blend(c,'fade',I[0],I[1],(t-s.dur+.4)/.4,'#000000')
        def pair(a,b,p,nm):
            I=[]
            for j in(a,b):
                z=skia.Surface(W,s.h);s.scene(z.getCanvas(),j,t);I.append(z.makeImageSnapshot())
            blend(c,nm,I[0],I[1],p,s.sc[b][3]['acc'])
        if i+1<n and s.sc[i+1][4]!='cut' and t>s.sc[i+1][0]-TR:return pair(i,i+1,(t-s.sc[i+1][0]+TR)/(2*TR),s.sc[i+1][4])
        if i and s.sc[i][4]!='cut' and t<s.sc[i][0]+TR:return pair(i-1,i,(t-s.sc[i][0]+TR)/(2*TR),s.sc[i][4])
        s.scene(c,i,t)
    def events(s):
        EV.clear();ON[0]=True;z=skia.Surface(8,8).getCanvas();z.scale(.007,.007)
        for i,(t0,d,fn,sy,tr) in enumerate(s.sc):
            for k in(.02,.35,.7,.97):SC_[0]=1000+i;ON[1]=t0;fn(z,d*k,d,sy)
            if tr!='cut' and TS.get(tr):EV.add((round(t0-.02,3),TS[tr],.42))
        ON[0]=False;kill();return sorted(EV)
    def still(s,t,out=None,k=1.):
        z=skia.Surface(int(W*k),int(s.h*k));c=z.getCanvas();c.scale(k,k);s.draw(c,t);m=z.makeImageSnapshot()
        if out:open(out,'wb').write(bytes(m.encodeToData(skia.EncodedImageFormat.kJPEG if out.endswith('jpg') else skia.EncodedImageFormat.kPNG,88)))
        return m
_SX={}
def sfx(n):
    if n not in _SX:
        b=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',f'{KIT}/../sfx/cc0/{n}.mp3','-ar','48000','-ac','2','-f','s16le','-'],stdout=subprocess.PIPE).stdout;x=np.frombuffer(b,np.int16).reshape(-1,2).T/32768.;e=np.abs(x).max(0);p=e.max() or 1;on=int(np.argmax(e>p*.12));soft=any(q in n for q in('whoosh','swish','swoosh','riser','sweep','transition'));pk=int(np.argmax(np.convolve(e,np.ones(480)/480,'same')));cut=max(0,on-96) if not soft else max(0,min(on,pk-int(.18*48000)));x=x[:,cut:cut+int(2.2*48000)]/p;f=min(4800,x.shape[1]);x=x.copy();x[:,-f:]*=np.linspace(1,0,f);_SX[n]=(x,(pk-cut)/48000 if soft else 0)
    return _SX[n]
def mixdown(v,out):
    import music;D=v.dur;N=int(D*48000);E_=v.events();dr=v.sc[1][0] if len(v.sc)>1 else 2;m=music.make(v.mus,D,v.seed,dr) if v.mus else np.zeros((2,N));fx=np.zeros((2,N+48000*3));r=random.Random(v.seed);last={}
    for t,n,vol in E_:
        if t<0 or t>=D or (n in last and t-last[n]<.045):continue
        last[n]=t;x,lead=sfx(BANK[n][(r.randrange(99))%len(BANK[n])]);i=int(max(0,t-lead)*48000);k=min(x.shape[1],fx.shape[1]-i);fx[:,i:i+k]+=x[:,:k]*vol
    fx=fx[:,:N];env=np.abs(fx).max(0);k=2400;env=np.convolve(env,np.ones(k)/k,'same');duck=1-.35*np.clip(env*3,0,1);y=m[:,:N]*v.vol*duck[:m.shape[1]]+fx*.8;y=np.tanh(y*1.25)/1.1;y*=min(1,.93/np.abs(y).max());music.save(out,y)
def render(id,out='out',crf=19):
    v=VID[id];os.makedirs(out,exist_ok=True);wv=f'/tmp/{id}.wav';mixdown(v,wv);n=int(round(v.dur*FPS));mb=6.7*8e6/v.dur-200e3;rate=int(min(9e6,mb)) if v.dur<100 else 5000000
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{v.h}','-r',str(FPS),'-i','-','-i',wv,'-c:v','libx264','-preset','medium','-crf',str(crf),'-maxrate',str(rate),'-bufsize',str(rate*2),'-pix_fmt','yuv420p','-threads','2','-c:a','aac','-b:a','160k','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','-movflags','+faststart',f'{out}/{id}.mp4'],stdin=subprocess.PIPE)
    z=skia.Surface(W,v.h);c=z.getCanvas();kill();b=np.zeros((v.h,W,4),np.uint8)
    for i in range(n):c.clear(0xFF000000);v.draw(c,i/FPS);z.readPixels(skia.ImageInfo.Make(W,v.h,skia.kRGBA_8888_ColorType,skia.kOpaque_AlphaType),b,W*4);p.stdin.write(b.tobytes())
    p.stdin.close();p.wait();kill();return v.dur
def sheet(items,out,k=.25,cols=8):
    """contact sheet: [(id,[seconds])]"""
    from PIL import Image;import io as _io;I=[]
    for id,ts in items:
        kill()
        for t in ts:m=VID[id].still(t if t>=0 else VID[id].dur+t,None,k);I.append(Image.open(_io.BytesIO(bytes(m.encodeToData()))).convert('RGB'))
    h=max(m.height for m in I);S_=Image.new('RGB',((int(W*k)+4)*min(cols,len(I)),(h+4)*((len(I)+cols-1)//cols)),'#777')
    for j,m in enumerate(I):S_.paste(m,((j%cols)*(int(W*k)+4),(j//cols)*(h+4)))
    S_.save(out,quality=87);kill()
