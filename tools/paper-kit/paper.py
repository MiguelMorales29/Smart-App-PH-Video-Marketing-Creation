"""paper: the torn paper look of the "30% cut" Reels, as a small kit on top of tools/motion-kit/mk.py.
Halftone cut-outs, torn strips, receipts, tape, marker rings, rubber stamps, drawn people. Everything is drawn from the time T alone,
so the same scene function gives a preview still now and the moving video later.

A scene is  def s01(c, T, D):  c = canvas 1080x1920, T = seconds since the scene started, D = its length.
Read .agents/skills/paper-collage/SKILL.md first.
"""
import os,sys,math,re,random,functools
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'..','motion-kit'))
import mk,skia,numpy as np
from PIL import Image
from mk import W,H,C,P,S,RC,rr,clamp,pr,lerp,io,ou,spr,h1,text,tw,fit,ev,CUB
CUTS=os.path.join(HERE,'cutouts');LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
NAVY,WHITE,PAPER,YEL,RED,INK,MINT='#0B1633','#FBF8F0','#FFFDF6','#FFD60A','#D9281E','#15120E','#2DE8B3'
# background colour, halftone dot colour
BG={'red':('#FF4A22','#DB3410'),'teal':('#00796B','#005A50'),'navy':('#0D1A4A','#070F30'),'blue':('#1746F2','#0C2FC4'),'purple':('#6A2BE0','#4E19B5'),
    'yellow':('#FFC400','#F09A00'),'green':('#128A3E','#0B6A2D'),'kraft':('#C99A62','#A97A45'),'news':('#E9E0CB','#C9BC9C'),'pink':('#F0447C','#CC2A61')}
_C={}
def once(k,fn):
    """draw a sprite one time and keep it"""
    if k not in _C:_C[k]=fn()
    return _C[k]
def on(T,f=15):return math.floor(T*f+1e-6)/f
# ------------------------------------------------------------ paper texture
def _noise(w,h,cell,oc=4,seed=0):
    r=np.random.default_rng(seed);o=np.zeros((h,w),'f4');a=1;t=0
    for k in range(oc):
        q=max(2,int(cell/2**k));g=(r.random((h//q+3,w//q+3))*255).astype('u1')
        o+=a*np.asarray(Image.fromarray(g).resize(((w//q+3)*q,(h//q+3)*q),Image.BICUBIC).crop((0,0,w,h)),'f4')/255;t+=a;a*=.5
    return o/t
def _grain():
    def f():
        n=1024;g=(_noise(n,n,240,3,3)-.5)*.5+(_noise(n,n,5,2,4)-.5)*.75+(np.random.default_rng(1).random((n,n))-.5)*.24
        q=_noise(n,n,3,1,8);g=np.clip(g+(q>.86)*.10-(q<.13)*.10+.5,0,1);a=(np.dstack([g,g,g,np.ones_like(g)])*255).astype('u1')
        return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType)
    return once('grain',f)
def _gp(a):
    p=skia.Paint(Shader=_grain().makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror,LIN,skia.Matrix()));p.setAlphaf(a);p.setBlendMode(skia.BlendMode.kSoftLight);return p
class Sprite:pass
def bake(w,h,draw,ss=1.4,g=.5,border=0,blur=14,pad=40,sh=.42,bcol=PAPER):
    """draw(c) in a w x h box -> sprite with paper grain, white sticker border and a soft shadow"""
    pw,ph=int((w+2*pad)*ss),int((h+2*pad)*ss);s=skia.Surface(pw,ph);c=s.getCanvas();c.scale(ss,ss);c.translate(pad,pad);draw(c)
    if g:
        c.resetMatrix();base=s.makeImageSnapshot();c.saveLayer();c.drawImage(base,0,0);c.drawPaint(_gp(g));c.drawImage(base,0,0,LIN,skia.Paint(BlendMode=skia.BlendMode.kDstIn));c.restore()
    im=s.makeImageSnapshot()
    if border:
        s2=skia.Surface(pw,ph);d=s2.getCanvas();b=border*ss
        f=skia.ImageFilters.Blur(1.6*ss,1.6*ss,input=skia.ImageFilters.ColorFilter(skia.ColorFilters.Blend(C(bcol),skia.BlendMode.kSrcIn),skia.ImageFilters.Dilate(b,b)))
        d.drawImage(im,0,0,LIN,skia.Paint(ImageFilter=f));d.drawImage(im,0,0);im=s2.makeImageSnapshot()
    o=Sprite();o.w,o.h,o.pad,o.ss=w,h,pad,ss;o.im=im.withDefaultMipmaps() if hasattr(im,'withDefaultMipmaps') else im
    k=.5;s3=skia.Surface(int(pw/ss*k)+1,int(ph/ss*k)+1);e=s3.getCanvas();e.scale(k/ss,k/ss)
    e.drawImage(im,0,0,LIN,skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur*ss,blur*ss),ColorFilter=skia.ColorFilters.Blend(C('#1A0B06'),skia.BlendMode.kSrcIn)));o.sh=s3.makeImageSnapshot();o.sa=sh;return o
def put(c,o,x,y,r=0,s=1,a=1,lift=1,flip=False):
    """place a sprite: its centre on x,y, r = degrees, s = size"""
    if a<=0 or s==0:return
    def go(im,k,p,dx,dy):c.save();c.translate(x+dx,y+dy);c.rotate(r);c.scale(-s if flip else s,s);c.translate(-o.w/2-o.pad,-o.h/2-o.pad);c.scale(k,k);c.drawImage(im,0,0,LIN,p);c.restore()
    if lift>0:p=skia.Paint();p.setAlphaf(o.sa*a*(1 if lift<=1 else 1/(.6+.4*lift)));go(o.sh,2,p,5*lift,15*lift)
    p=skia.Paint(AntiAlias=True);p.setAlphaf(a);go(o.im,1/o.ss,p,0,0)
# ------------------------------------------------------------ torn edges
def jag(x0,y0,x1,y1,seed,amp=7,step=9):
    r=np.random.default_rng(seed);L=math.hypot(x1-x0,y1-y0);n=max(2,int(L/step));nx,ny=-(y1-y0)/L,(x1-x0)/L;m=max(3,n//7)
    a=np.interp(np.arange(n+1),np.linspace(0,n,m),r.normal(size=m))*amp+r.normal(size=n+1)*amp*.33;a[0]=a[-1]=0
    return [(x0+(x1-x0)*i/n+nx*a[i],y0+(y1-y0)*i/n+ny*a[i]) for i in range(n+1)]
def poly(pts):p=skia.Path();p.moveTo(*[float(v) for v in pts[0]]);[p.lineTo(float(q[0]),float(q[1])) for q in pts[1:]];p.close();return p
def tornrect(x,y,w,h,seed,amp=6,sides='trbl'):
    o=[]
    for i,(k,a,b,cc,d) in enumerate([('t',x,y,x+w,y),('r',x+w,y,x+w,y+h),('b',x+w,y+h,x,y+h),('l',x,y+h,x,y)]):o+=jag(a,b,cc,d,seed*7+i,amp) if k in sides else [(a,b),(cc,d)]
    return poly(o)
def paper(w,h,col=PAPER,seed=1,draw=None,edge=10,amp=7,sides='trbl',**k):
    """torn sheet with a white rim. draw(c) paints on it, in the same w x h box"""
    def d(c):
        c.drawPath(tornrect(0,0,w,h,seed,amp,sides),P(PAPER));l,r,t,b=[edge if q in sides else 0 for q in 'lrtb'];q=tornrect(l,t,w-l-r,h-t-b,seed+50,amp*.8,sides);c.drawPath(q,P(col))
        if draw:c.save();c.clipPath(q,True);draw(c);c.restore()
    return bake(w,h,d,**k)
def torn_two(w,h,draw,x0,x1,seed=3,rim=9,ss=1.4):
    """tear one drawing in two along a line from x0 (top) to x1 (bottom): returns left piece, right piece"""
    J=jag(x0,0,x1,h,seed,9,9)
    def half(s):
        o=([(0,0)]+J+[(0,h)]) if s=='a' else ([(w,0)]+J+[(w,h)]);J2=[(x+(rim if s=='a' else -rim)*(1+.5*h1(i,4)),y) for i,(x,y) in enumerate(J)];q=([(0,0)]+J2+[(0,h)]) if s=='a' else ([(w,0)]+J2+[(w,h)])
        def d(c):c.drawPath(poly(q),P(PAPER));c.save();c.clipPath(poly(o),True);draw(c);c.restore()
        return bake(w,h,d,ss=ss,g=.45)
    return half('a'),half('b')
def dots(c,rect,col,a=1,cell=22,r0=0,r1=8,ang=45,fn=None):
    x,y,w,h=rect;c.save();c.clipRect(RC(x,y,w,h));p=P(col,a);ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang));R=int(math.hypot(w,h)/cell)+2
    for i in range(-R,R):
        for j in range(-R,R):
            X=x+w/2+(i*ca-j*sa)*cell;Y=y+h/2+(i*sa+j*ca)*cell
            if x-cell<X<x+w+cell and y-cell<Y<y+h+cell:
                k=clamp(fn((X-x)/w,(Y-y)/h) if fn else 1)
                if k>.02:c.drawCircle(X,Y,r0+(r1-r0)*k,p)
    c.restore()
def bg(c,T,name='red'):
    """coloured paper wall with a halftone fade and a small paper shake. names: see BG"""
    col,dot=BG[name]
    def f():
        s=skia.Surface(W+160,H+160);d=s.getCanvas();d.clear(C(col));dots(d,(0,0,W+160,H+160),dot,1,20,0,7,45,lambda u,v:clamp((v-.58)*2.2));d.drawPaint(_gp(.62));return s.makeImageSnapshot()
    k=math.floor(T*4);c.save();c.translate(W/2+h1(k,1)*3,H/2+h1(k,2)*3);c.drawImage(once(('bg',name),f),-W/2-80,-H/2-80,LIN);c.restore()
def newsprint(c,T,y=0,h=H,a=.16,seed=2,r=-4,col=INK):
    """columns of grey text lines, so a wall is never only a colour"""
    q=random.Random(seed);c.save();c.translate(W/2,y+h/2);c.rotate(r)
    for i in range(5):
        x=-760+i*310
        for j in range(int(h*1.3/26)):
            if q.random()<.06:continue
            c.drawRect(RC(x,-h*.65+j*26,270*(1 if q.random()<.8 else q.uniform(.3,.9)),8),P(col,a))
    c.restore()
def rays(c,x,y,col=YEL,a=.5,n=18,R=1300,rot=0):
    c.save();c.translate(x,y);c.rotate(rot)
    for i in range(n):
        g=2*math.pi*i/n;d=math.pi/n*.5;c.drawPath(poly([(0,0),(R*math.cos(g-d),R*math.sin(g-d)),(R*math.cos(g+d),R*math.sin(g+d))]),P(col,a))
    c.restore()
# ------------------------------------------------------------ photo cut-outs in two inks
def halftone(name,w,dark='#0A2BB0',light='#F3F7FF',cell=8,con=1.3,crop=None,border=10,gray=False):
    """a photo PNG with no background -> two colour halftone sticker. name = file in cutouts/ or a full path. crop = (x0,y0,x1,y1) in 0..1"""
    def f():
        p=name if os.path.exists(name) else f'{CUTS}/{name}.png';m=Image.open(p).convert('RGBA');m=m.crop(m.getbbox())
        if crop:m=m.crop((int(crop[0]*m.width),int(crop[1]*m.height),int(crop[2]*m.width),int(crop[3]*m.height)));m=m.crop(m.getbbox())
        ss=2;h=int(w*m.height/m.width);a=np.asarray(m.resize((int(w*ss),int(h*ss)),Image.LANCZOS),'f4')/255;g=a[...,:3]@np.array([.3,.59,.11],'f4');al=a[...,3]
        lo,hi=np.percentile(g[al>.5],3),np.percentile(g[al>.5],97);g=np.clip((np.clip((g-lo)/(hi-lo+1e-6),0,1)-.5)*con+.5,0,1);y,x=np.mgrid[0:g.shape[0],0:g.shape[1]];t=math.radians(40);q=cell*ss
        u=(x*math.cos(t)+y*math.sin(t))/q*2*math.pi;v=(-x*math.sin(t)+y*math.cos(t))/q*2*math.pi;k=np.clip((g-((np.cos(u)+np.cos(v))/4+.5))*4.5+.5,0,1)[...,None]
        D,L=[np.array([int(z[i:i+2],16) for i in(1,3,5)],'f4') for z in(dark,light)];A=np.clip((al-.5)*6+.5,0,1)[...,None];o=np.dstack([(D*(1-k)+L*k)*A,A*255]).astype('u1')
        im=skia.Image.fromarray(np.ascontiguousarray(o),colorType=skia.kRGBA_8888_ColorType);return bake(w,h,lambda c:c.drawImageRect(im,RC(0,0,w,h),LIN),ss=1.6,g=.4,border=border,pad=50)
    return once(('ht',name,w,dark,light,crop,border),f)
# ------------------------------------------------------------ things that move on the clock T
def throw(c,o,x,y,r,T,a=0,frm='b',s=1,out=None,snd='paper',vol=.4,od='b'):
    """a sprite is thrown on the table at time a. frm: b l r t, z = from the camera, 0 = already there. out = time it leaves"""
    if snd:ev(a+.10,snd,vol)
    if T<a:return False
    if frm==0:put(c,o,x,y,r+h1(math.floor(T*5),int(x+y))*.2,s);return True
    t=on(T);q=pr(t,a,.34);e=ou(q);dx={'l':-1300,'r':1300}.get(frm,0)*(1-e);dy={'b':1500,'t':-1500}.get(frm,0)*(1-e);z=lerp(1.9 if frm=='z' else 1.22,1,e);al=min(1,q*3) if frm=='z' else 1
    R_=r+(1-e)*(16 if frm in 'lt' else -16)+(1.6*math.exp(-(t-a-.34)*5)*math.sin((t-a-.34)*22) if q>=1 else 0)+h1(math.floor(T*5),int(x+y))*.22
    if out is not None and T>out:
        k=pr(t,out,.3)**2;dx+={'l':-1500,'r':1500}.get(od,0)*k;dy+={'b':1900,'t':-1900}.get(od,0)*k;R_+=k*24
        if k>=1:return False
    put(c,o,x+dx,y+dy,R_,s*z,al,1+(1-e)*4);return True
def head(c,T,a,s,x=66,y=372,z=200,col=WHITE,al='l',r=0,mx=950):
    """headline word stamped down (condensed black). y = baseline"""
    ev(a+.05,'hit',.30)
    if T<a:return
    q=pr(on(T,24),a,.16);g=lerp(1.5,1,ou(q));z=fit(s,'AC',z,mx);w=tw(s,'AC',z);c.save();c.translate({'l':x+w/2,'c':x,'r':x-w/2}[al],y-z*.36);c.rotate(r+h1(math.floor(T*5),int(y))*.18);c.scale(g,g)
    text(c,s,5,z*.36+7,'AC',z,'#1A0B06','c',a=.28*min(1,q*2));text(c,s,0,z*.36,'AC',z,col,'c',a=min(1,q*3));c.restore()
def label(s,f='FR',z=150,col=YEL,ink=NAVY,seed=3,padx=44,pady=26):
    return once(('L',s,f,int(z),col,ink,seed),lambda:(lambda w,h:paper(w,h,col,seed,lambda c:text(c,s,w/2,h/2+z*.355,f,z,ink,'c'),8,5))(tw(s,f,z)+2*padx,z*.74+2*pady+10))
def strip(c,T,a,s,x=560,y=520,z=150,col=YEL,ink=NAVY,f='FR',r=-3,frm='r',mx=960):
    """second line of the headline: serif word on a torn yellow strip"""
    throw(c,label(s,f,fit(s,f,z,mx-90),col,ink),x,y,r,T,a,frm)
def hand(c,T,a,s,x,y,z=84,col=YEL,r=-4,d=.5):
    """marker handwriting that writes itself"""
    ev(a,'swish',.22);k=pr(T,a,d)
    if k<=0:return
    w=tw(s,'CB',z);c.save();c.translate(x,y);c.rotate(r);c.clipRect(RC(-w/2-20,-z*1.2,(w+40)*k,z*1.8));text(c,s,0,0,'CB',z,col,'c');c.restore()
def ring(c,T,a,x,y,rx,ry,col=YEL,w=13,rot=-6,d=.45):
    ev(a,'swish',.4);k=pr(on(T,24),a,d)
    if k<=0:return
    p=skia.Path()
    for i in range(61):
        n=-2.2+i/60*(2*math.pi+.55);g=1+.05*math.sin(n*2+2)+.05*i/60;(p.moveTo if i==0 else p.lineTo)(rx*g*math.cos(n),ry*g*math.sin(n))
    c.save();c.translate(x,y);c.rotate(rot);c.drawPath(p,S(col,w,1,PathEffect=skia.TrimPathEffect.Make(0,max(.001,io(k)))));c.restore()
def arrow(c,T,a,p0,p1,p2,col=YEL,w=12,hd=42):
    k=pr(on(T,24),a,.35)
    if k<=0:return
    p=skia.Path();p.moveTo(*p0);p.quadTo(*p1,*p2);c.drawPath(p,S(col,w,1,PathEffect=skia.TrimPathEffect.Make(0,max(.001,io(k)))))
    if k>=1:
        t=math.atan2(p2[1]-p1[1],p2[0]-p1[0]);[c.drawLine(p2[0],p2[1],p2[0]+hd*math.cos(t+q),p2[1]+hd*math.sin(t+q),S(col,w)) for q in(2.55,-2.55)]
def cross(c,T,a,x,y,w,h,col=RED,z=24):
    """two marker strokes over something"""
    ev(a,'swish',.4)
    for i,(p,q) in enumerate((((x-w/2,y-h/2),(x+w/2,y+h/2)),((x-w/2,y+h/2),(x+w/2,y-h/2)))):
        k=pr(on(T,24),a+i*.2,.2)
        if k>0:c.drawLine(p[0],p[1],lerp(p[0],q[0],k),lerp(p[1],q[1],k),S(col,z))
def rubber(c,T,a,s,x,y,z=150,col=RED,r=-9,sub=None):
    """rubber stamp slam"""
    ev(a+.08,'stamp',.9);ev(a+.08,'boom',.5)
    if T<a:return
    q=pr(on(T,24),a,.13);g=lerp(2.3,1,q**1.5);w=tw(s,'AC',z)+z*.7;h=z*1.18+(z*.5 if sub else 0);c.save();c.translate(x,y);c.rotate(r);c.scale(g,g);c.saveLayerAlpha(None,int(235*min(1,q*1.6)))
    c.drawRRect(rr(-w/2,-h/2,w,h,z*.16),P(PAPER,.94));c.drawRRect(rr(-w/2+6,-h/2+6,w-12,h-12,z*.13),S(col,z*.075));text(c,s,0,z*.10 if sub else z*.36,'AC',z,col,'c')
    if sub:text(c,sub,0,z*.62,'AC',z*.42,col,'c')
    q=random.Random(5);[c.drawCircle(q.uniform(-w/2,w/2),q.uniform(-h/2,h/2),q.uniform(1,3.4),P(PAPER,.9)) for _ in range(90)];c.restore();c.restore()
def shake(c,T,hits,amp=14):
    for a in hits:
        u=T-a
        if 0<=u<.35:k=amp*math.exp(-u*12);c.translate(k*math.sin(u*75),k*math.cos(u*60))
def sample(c,T,a=.2,s='SAMPLE MATH LANG',x=540,y=1630,r=1):
    """small tag under the caption for every example number. Needed on each scene with sample pesos"""
    throw(c,label(s,'MB',28,WHITE,NAVY,8,20,8),x,y,r,T,a,'b',snd=None)
def caption(c,T,s,said=99,y=1545,z=64):
    """spoken words on a black torn strip: white only, words not said yet are dimmed. said = how many words are already spoken"""
    ws=s.split();z=fit(s,'AC',z,880);sp=z*.30;L=[tw(w,'AC',z) for w in ws];TW=sum(L)+sp*(len(ws)-1);w=int(TW/40)*40+90;put(c,once(('cap',w,int(z)),lambda:paper(w,z*1.62,'#17130F',11,None,8,5)),540,y,-.6)
    x=540-TW/2
    for i,q in enumerate(ws):text(c,q,x,y+z*.35,'AC',z,WHITE,a=1 if i<said else .5);x+=L[i]+sp
# ------------------------------------------------------------ ready props
def tape(w=200,h=58,col='#FFF3B8'):
    def d(c):c.drawPath(tornrect(0,0,w,h,5,3,'lr'),P(col,.90));[c.drawLine(i*28,2,i*28+5,h-2,S('#E9D98A',1.5,.6)) for i in range(1,int(w//28))]
    return once(('tape',w,h,col),lambda:bake(w,h,d,sh=.25,blur=5))
def tapedate(s,w=190):
    """masking tape with a date written on it, for the 30 day tape test"""
    def d(c):c.drawPath(tornrect(0,0,w,66,6,3,'lr'),P('#FFE680',.97));text(c,s,w/2,48,'CB',fit(s,'CB',46,w-24),NAVY,'c')
    return once(('td',s,w),lambda:bake(w,66,d,sh=.3,blur=5))
def coin(s='₱45',z=170,col=YEL):
    def d(c):c.drawCircle(z/2,z/2,z/2,P(PAPER));c.drawCircle(z/2,z/2,z*.45,P(col));c.drawCircle(z/2,z/2,z*.39,S(NAVY,z*.022));text(c,s,z/2,z*.63,'AC',fit(s,'AC',z*.38,z*.7),NAVY,'c')
    return once(('coin',s,z,col),lambda:bake(z,z,d,g=.35))
def money(s='₱1,000',w=900,h=430,ink='#0A35C9',base='#CFE0FF'):
    """draw function of a made-up money coupon. Never use a real banknote picture. Use with bake() or torn_two()"""
    def d(c):
        c.drawRect(RC(0,0,w,h),P(base));c.drawRect(RC(20,20,w-40,h-40),S(ink,6));c.drawRect(RC(32,32,w-64,h-64),S(ink,2))
        for k in range(22):
            p=skia.Path()
            for i in range(90):t=i/89*4*math.pi;x=w*.5+(w*.45-k*7)*math.cos(t*.5+.35)*(1+.1*math.sin(t*3+k*.12));y=h*.5+(h*.40-k*3)*math.sin(t*.5+k*.03)*(1+.12*math.cos(t*2));(p.moveTo if i==0 else p.lineTo)(x,y)
            c.drawPath(p,S('#6E95F5',1.4,.55))
        text(c,s,w/2,h*.68,'AC',h*.52,ink,'c');text(c,'BENTA',52,h-54,'AC',h*.13,ink);text(c,'SAMPLE',w-52,h*.20,'SM',h*.075,ink,'r')
    return d
def receipt(rows,w=600,title='RESIBO',total=None,seed=9,lh=82,hi=None):
    """torn thermal receipt. rows = [(name, amount)], total = (name, amount), hi = index of the row in red"""
    h=190+len(rows)*lh+(190 if total else 40)
    def d(c):
        c.drawPath(tornrect(0,0,w,h,seed,8,'tb'),P('#FFFBF0'));text(c,title,w/2,92,'AC',66,NAVY,'c');dash=lambda y:[c.drawLine(36+i*22,y,48+i*22,y,S(NAVY,3)) for i in range(int((w-72)/22))];dash(122)
        for i,(n,v) in enumerate(rows):y=190+i*lh;col=RED if hi==i else NAVY;text(c,n,42,y,'PJ',fit(n,'PJ',40,w*.60),col);text(c,v,w-42,y,'AC',58,col,'r')
        if total:y=190+len(rows)*lh;dash(y-34);text(c,total[0],42,y+74,'AC',74,NAVY);text(c,total[1],w-42,y+80,'AC',110,RED,'r')
    return once(('rec',tuple(rows),title,total,w,hi),lambda:bake(w,h,d,ss=1.5,g=.4))
def note(lines,title=None,w=640,col='#FFF6C9',ticks=0,seed=21,z=58,lh=104):
    """ruled pad paper. ticks = how many lines are checked"""
    h=(170 if title else 70)+len(lines)*lh+40
    def d(c):
        c.drawLine(92,0,92,h,S('#E8604C',3,.8));y0=170 if title else 70
        if title:text(c,title,116,112,'AC',fit(title,'AC',84,w-160),NAVY)
        for i,s in enumerate(lines):
            y=y0+i*lh+58;c.drawLine(16,y+20,w-16,y+20,S('#7FA6E8',2,.7));text(c,s,116,y,'CB',fit(s,'CB',z,w-230),NAVY);c.drawRRect(rr(28,y-42,44,44,8),S(NAVY,4))
            if i<ticks:p=skia.Path();p.moveTo(34,y-22);p.lineTo(48,y-4);p.lineTo(82,y-54);c.drawPath(p,S('#128A3E',11))
    return once(('note',tuple(lines),title,ticks,w,col),lambda:paper(w,h,col,seed,d,9,6,ss=1.5))
def bubble(s,w=520,col=PAPER,ink=NAVY,seed=31,z=58,side='l'):
    """torn paper speech bubble, words wrap by themselves. side = where the tail points: l or r"""
    L=[];cur=''
    for q in s.split():
        if cur and tw(cur+' '+q,'AC',z)>w-90:L.append(cur);cur=q
        else:cur=(cur+' '+q).strip()
    L.append(cur);h=len(L)*z*1.12+84
    def d(c):
        x=w*.2 if side=='l' else w*.8;k=-1 if side=='l' else 1;c.drawPath(tornrect(0,0,w,h,seed,6),P(col));c.drawPath(poly([(x-34,h-14),(x+34,h-14),(x+k*46,h+56)]),P(col));[text(c,q,w/2,42+z*.86+i*z*1.12,'AC',z,ink,'c') for i,q in enumerate(L)]
    return once(('bub',s,w,col,side),lambda:bake(w,h,d,pad=70,g=.35))
def bars(items,w=860,z=120):
    """simple torn bars: [(label, value text, 0..1, colour)]"""
    h=len(items)*(z+74)
    def d(c):
        for i,(n,v,k,col) in enumerate(items):y=i*(z+74);text(c,n,0,y+40,'AC',44,PAPER);b=max(60,w*k);c.drawPath(tornrect(0,y+56,b,z,40+i,6),P(PAPER));c.drawPath(tornrect(8,y+64,b-16,z-16,60+i,5),P(col));t=tw(v,'AC',z*.62);ins=t+40<b;text(c,v,b-28 if ins else b+20,y+56+z*.72,'AC',z*.62,NAVY if ins and col==YEL else PAPER,'r' if ins else 'l')
    return once(('bars',tuple(items)),lambda:bake(w,h,d,g=.3))
def tin(col='#D9281E',w=120,h=150,dull=False,name=''):
    """plain tin with no brand. dull = grey, for stock that does not sell"""
    def d(c):
        b='#8C8F98' if dull else col;c.drawRect(RC(0,14,w,h-28),P(b));[c.drawOval(RC(0,y,w,28),P(q)) for y,q in((h-28,b),(0,'#D7DAE0'))];c.drawOval(RC(8,5,w-16,18),P('#AEB3BD'));c.drawRect(RC(0,h*.34,w,h*.36),P('#C9CCD3' if dull else PAPER))
        if name:text(c,name,w/2,h*.60,'AC',fit(name,'AC',34,w-12),NAVY,'c')
        c.drawRect(RC(w*.72,20,w*.28,h-34),P('#000000',.16));c.drawRect(RC(w*.10,20,w*.08,h-34),P('#FFFFFF',.35))
    return once(('tin',col,w,h,dull,name),lambda:bake(w,h,d,border=5,g=.4,pad=24,blur=7))
def store(full=1.0,w=900,h=900,dusty=False,awning='#0047FF',sign='TINDAHAN'):
    """front of a small sari-sari store, wooden shelves with plain goods. full = 0..1 how much stock is on the shelves"""
    def d(c):
        c.drawRect(RC(40,170,w-80,h-170),P('#7A4A24'));c.drawRect(RC(66,190,w-132,h-330),P('#4A2B14'));q=random.Random(4);cols=['#D9281E','#FFD60A','#128A3E','#1746F2','#F0447C','#FF7A1A','#FBF8F0','#2DE8B3'];rows=3;rh=(h-350)/rows;n=0;N=0
        for r in range(rows):
            y=190+rh*(r+1);x=84
            while x<w-150:
                k=q.choice('tbspj');ww={'t':58,'b':38,'s':66,'p':74,'j':54}[k];hh=rh*{'t':.50,'b':.78,'s':.42,'p':.62,'j':.58}[k];co=q.choice(cols);keep=q.random()<full
                if keep:
                    co='#8E8A82' if dusty else co;c.drawRRect(rr(x,y-hh,ww,hh,ww*.16),P(co));c.drawRect(RC(x,y-hh*.62,ww,hh*.28),P(PAPER,.92));c.drawRect(RC(x+ww*.74,y-hh+6,ww*.26,hh-8),P('#000000',.18))
                    if k in 'bj':c.drawRRect(rr(x+ww*.2,y-hh-12,ww*.6,16,5),P(NAVY))
                x+=ww+8
            c.drawRect(RC(66,y,w-132,18),P('#B9783F'));c.drawRect(RC(66,y+18,w-132,8),P('#000000',.3))
        c.drawRect(RC(20,h-150,w-40,40),P('#D79A5B'));c.drawRect(RC(34,h-110,w-68,110),P('#B9783F'));[c.drawRect(RC(34+i*(w-68)/9,h-110,5,110),P('#000000',.18)) for i in range(9)]
        m=8;aw=w/m
        for i in range(m):p=skia.Path();x=i*aw;p.moveTo(x,60);p.lineTo(x+aw,60);p.lineTo(x+aw,180);p.quadTo(x+aw/2,240,x,180);p.close();c.drawPath(p,P(awning if i%2==0 else PAPER))
        c.drawRRect(rr(w/2-250,0,500,96,14),P(NAVY));text(c,sign,w/2,72,'AC',fit(sign,'AC',70,450),YEL,'c')
    return once(('store',full,w,h,dusty,awning,sign),lambda:bake(w,h,d,ss=1.4,g=.5,border=10,pad=60))
def follow(c,T,a=0,name='Smart App PH'):
    """the last scene of every business tips Reel"""
    head(c,T,a,'FOLLOW',540,560,300,al='c');strip(c,T,a+.3,'for more business tips',540,740,96,r=-2);p=os.path.join(HERE,'..','motion-kit','logo.png');im=mk.img(p)
    def d(q):q.drawRRect(rr(0,0,560,150,75),P('#FFFFFF'));q.drawImageRect(im,RC(22,22,106,106),LIN);text(q,name,150,94,'MB',fit(name,'MB',50,380),NAVY)
    throw(c,once('fol',lambda:bake(560,150,d,g=0)),540,960,1.5,T,a+.55,'b',snd='pop')
# ------------------------------------------------------------ drawn people (original characters). Box 600 x 640, face centre 300,300
@functools.lru_cache(4096)
def _path(s):
    p=skia.Path();n={'M':2,'L':2,'Q':4,'C':6}
    for k,b in re.findall(r'([MLQCZ])([^MLQCZ]*)',s):
        v=[float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',b)]
        if k=='Z':p.close();continue
        for q in range(0,len(v),n[k]):{'M':p.moveTo,'L':p.lineTo,'Q':p.quadTo,'C':p.cubicTo}[k](*v[q:q+n[k]])
    return p
def _fill(c,d,col,a=1):c.drawPath(_path(d),P(col,a))
def _clipdots(c,p,rect,col,fn,cell=13,r1=6,a=.35):c.save();c.clipPath(p,True);dots(c,rect,col,a,cell,0,r1,40,fn);c.restore()
WHO={'ate':('#CF8F5F','#A9643C','#2B1A17'),'kuya':('#B97C4E','#8E5530','#1C1412'),'pinsan':('#C68A5C','#99603A','#1C1412'),'girl':('#E0A878','#B87A4C','#3A221B')}
def person(kind):
    """ate = shop owner, red scarf, apron. kuya = moustache, cap. pinsan = young man, side hair, yellow shirt. girl = customer or seller"""
    def make():
        o=Sprite();sk,skd,hair=WHO[kind];bk=lambda d,**k:bake(600,640,d,ss=1.5,blur=9,sh=.38,pad=60,g=.5,**k)
        def back(c):
            if kind=='ate':
                _fill(c,'M150 300 C120 120 220 40 300 40 C390 40 480 120 452 300 C462 400 440 470 420 500 L180 500 C158 470 140 400 150 300 Z',hair);_fill(c,'M210 62 C180 0 240 -52 306 -50 C376 -50 420 0 392 64 Z',hair)
            else:_fill(c,'M150 300 C110 110 220 60 300 60 C390 60 490 120 452 300 C480 420 470 540 450 590 L150 590 C120 520 128 400 150 300 Z',hair)
        o.back=bk(back) if kind in('ate','girl') else None
        def hd(c):
            for x in(158,442):c.drawOval(RC(x-26,276,52,78),P(sk));c.drawOval(RC(x-12,294,24,42),P(skd))
            f=_path('M166 250 C166 150 230 104 300 104 C370 104 434 150 434 250 C438 350 420 420 372 462 C340 488 260 488 228 462 C180 420 162 350 166 250 Z');c.drawPath(f,P(sk));_clipdots(c,f,(330,120,130,380),skd,lambda u,v:clamp(u*1.5-.35),12,6,.55)
            for x in(214,386):dots(c,(x-46,330,92,70),'#D9482F',.55,11,0,5,40,lambda u,v:clamp(1.15-2.3*math.hypot(u-.5,v-.5)))
        o.head=bk(hd);o.neck=bk(lambda c:_fill(c,'M250 420 L350 420 L354 520 C420 536 420 620 300 630 C180 620 180 536 246 520 Z',skd))
        def top(c):
            if kind=='ate':
                _fill(c,'M160 262 C150 150 210 84 300 84 C392 84 450 150 440 262 C420 214 388 196 340 206 C290 216 230 176 210 196 C184 214 170 232 160 262 Z',hair);b=_path('M156 214 C160 120 226 66 300 66 C376 66 442 120 446 214 C420 168 366 144 300 144 C236 144 182 168 156 214 Z');c.drawPath(b,P('#E8331A'));c.save();c.clipPath(b,True)
                [c.drawCircle(150+i*38+(j%2)*19,72+j*30,6.5,P(WHITE)) for i in range(9) for j in range(5)];c.restore();_fill(c,'M410 96 C440 50 496 40 512 66 C520 92 470 116 424 120 Z','#E8331A');_fill(c,'M412 118 C462 118 506 140 498 172 C484 194 436 168 408 130 Z','#E8331A');[c.drawCircle(x,366,15,S(YEL,8)) for x in(158,442)]
            if kind=='girl':_fill(c,'M160 280 C140 150 210 90 300 90 C392 90 462 150 442 290 C430 236 400 200 352 180 C300 236 220 238 186 230 C172 246 166 260 160 280 Z',hair)
            if kind=='kuya':
                _fill(c,'M162 262 C160 220 172 190 196 178 L406 178 C430 190 440 220 438 262 L424 226 L176 226 Z',hair);_fill(c,'M168 206 C160 110 226 62 304 62 C382 62 440 112 434 206 C350 184 250 184 168 206 Z','#0047FF');_fill(c,'M110 226 C120 190 200 176 300 188 C330 192 336 210 300 214 C230 216 160 232 116 240 Z','#0034BD')
            if kind=='pinsan':_fill(c,'M158 268 C140 150 196 78 292 74 C330 40 420 70 436 130 C456 170 452 226 440 268 C430 226 420 206 400 190 C350 214 262 208 214 176 C190 200 170 230 158 268 Z',hair)
        o.top=bk(top);o.nose=bake(600,640,lambda c:c.drawPath(_path('M300 276 C284 318 270 336 284 350 C294 358 314 358 322 350'),S(skd,9)),ss=1.5,sh=0,g=0,pad=10)
        o.tache=bk(lambda c:_fill(c,'M300 362 C268 346 232 362 216 392 C250 398 280 392 300 384 C320 392 350 398 384 392 C368 362 332 346 300 362 Z',hair)) if kind=='kuya' else None
        def body(c):
            p=_path('M60 640 C60 560 110 520 214 500 C240 560 360 560 386 500 C490 520 540 560 540 640 Z');c.drawPath(p,P({'ate':'#12A594','kuya':WHITE,'pinsan':'#FFC400','girl':'#FF9DB5'}[kind]));_clipdots(c,p,(330,500,220,150),INK,lambda u,v:clamp(u*1.2-.2),13,5,.22)
            if kind=='ate':_fill(c,'M176 640 L186 566 C240 604 360 604 414 566 L424 640 Z',WHITE);c.drawPath(_path('M190 580 L214 506 M410 580 L386 506'),S(WHITE,20))
            if kind=='kuya':[(c.save(),c.clipPath(p,True),c.drawRect(RC(60,540+i*28,480,12),P('#0047FF',.9)),c.restore()) for i in range(5)]
        o.body=bk(body);o.hair=hair;return o
    return once(('who',kind),make)
def _eye(c,x,y,op,look):
    if op<.12:c.drawPath(_path(f'M{x-30} {y+2} Q{x} {y+20} {x+30} {y+2}'),S('#1A100E',9));return
    h=30*op;c.save();p=skia.Path();p.addOval(RC(x-31,y-h,62,h*2));c.drawPath(p,P('#FFFDF8'));c.clipPath(p,True);c.drawCircle(x+look[0]*12,y+look[1]*10,19,P('#23130F'));c.drawCircle(x+look[0]*12+7,y+look[1]*10-7,6,P('#FFFFFF'));c.restore();c.drawPath(_path(f'M{x-33} {y-4} Q{x} {y-h*1.75} {x+33} {y-4}'),S('#1A100E',9))
def _mouth(c,x,y,m,k):
    if m=='o':c.drawOval(RC(x-20-8*k,y-22-16*k,40+16*k,44+32*k),P('#4A1512'));return
    if k<.08:c.drawPath(_path({'smile':f'M{x-52} {y-8} Q{x} {y+40} {x+52} {y-8}','flat':f'M{x-34} {y+4} Q{x} {y} {x+36} {y-2}','sad':f'M{x-38} {y+14} Q{x} {y-14} {x+38} {y+14}'}[m]),S('#6E2018',11));return
    w=50 if m=='smile' else 36;h=14+46*k;p=_path(f'M{x-w} {y-8} Q{x} {y-2} {x+w} {y-8} Q{x+w*.8} {y+h} {x} {y+h} Q{x-w*.8} {y+h} {x-w} {y-8} Z');c.drawPath(p,P('#4A1512'));c.save();c.clipPath(p,True);c.drawRRect(rr(x-w,y-14,2*w,17,6),P('#FFFDF8'));c.drawOval(RC(x-w*.6,y+h*.52,w*1.2,h),P('#E0584A'));c.restore();c.drawPath(p,S('#6E2018',6))
MOOD={'happy':dict(m='smile',brow=.3),'worry':dict(m='sad',brow=.4,tilt_brow=16),'shock':dict(m='o',brow=1,k=.6),'shy':dict(m='flat',brow=.2,tilt_brow=12,look=(-.8,.6)),'calm':dict(m='flat'),'talk':dict(m='smile',k=.55,brow=.4),'sleepy':dict(m='flat',op=.05)}
def face(c,who,x,y,s=1,mood='happy',look=None,r=0,flip=False,op=1,T=0,tilt=0):
    """head and shoulders only, so there are no arms or hands to go wrong. x,y = middle of the face, face height about 380*s"""
    o=person(who);q=dict(MOOD[mood]);look=look or q.get('look',(0,0));k=q.get('k',0)*(1 if mood!='talk' else abs(math.sin(T*9))*.8+.2);op=q.get('op',op);brow=q.get('brow',0);tb=q.get('tilt_brow',0)
    c.save();c.translate(x,y);c.scale(-s if flip else s,s);c.rotate(r);c.translate(-300,-300);pp=lambda sp,**z:put(c,sp,300,320,**z)
    if o.back:c.save();c.rotate(tilt,300,470);pp(o.back);c.restore()
    pp(o.neck,lift=.5);pp(o.body);c.rotate(tilt,300,470);pp(o.head,lift=.7);pp(o.top,lift=.8);lx=look[0]*7
    for sx in(-1,1):_eye(c,300+sx*70+lx,276,op,look);c.save();c.translate(300+sx*72+lx,218-brow*20);c.rotate(sx*tb);c.drawPath(_path('M-38 6 Q0 -14 38 4'),S(o.hair,16));c.restore()
    c.save();c.translate(lx*1.6,0);c.drawImageRect(o.nose.im,RC(-10,-10,620,660),LIN);c.restore()
    if o.tache:pp(o.tache,lift=.4)
    _mouth(c,300+lx,414 if o.tache else 398,q['m'],k);c.restore()
