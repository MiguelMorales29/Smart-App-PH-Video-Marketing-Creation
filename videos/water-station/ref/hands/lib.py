import os,sys,math,random
R='/home/claude/miguelmorales29/smart-app-ph-video-marketing-creation'
sys.path.insert(0,R+'/tools/paper-kit');sys.path.insert(0,R+'/tools/motion-kit')
import mk as _m,skia as _sk
# easier reading: wider gaps between words in the condensed font, and Inter ExtraBold for the yellow boxes
_m._T['IX']=_sk.Typeface.MakeFromFile('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
_tw0,_tx0=_m.tw,_m.text
GAP={'AC':.10,'IX':.03}
def _tw(s,n,z,tr=0):return _tw0(s,n,z,tr)+GAP.get(n,0)*z*s.count(' ')
def _tx(c,s,x,y,n,z,col,al='l',tr=0,a=1,paint=None):
    g=GAP.get(n,0)
    if not g or ' ' not in s:return _tx0(c,s,x,y,n,z,col,al,tr,a,paint)
    w=_tw(s,n,z,tr);X=x-{'l':0,'c':w/2,'r':w}[al];sp=_tw0(' ',n,z)+g*z+2*tr*z
    for q in s.split(' '):
        if q:_tx0(c,q,X,y,n,z,col,'l',tr,a,paint);X+=_tw0(q,n,z,tr)
        X+=sp
    return w
_m.tw,_m.text=_tw,_tx
import paper as pk
from mk import *
from paper import *
HERE=os.path.dirname(os.path.abspath(__file__));T=9.0;W,H=1080,1920
for k,f in {'BC':'BC','BG':'BG','LO':'LO','RI':'RI','DI':'DI','PM':'PM','UF':'UF','LI':'LI','RS':'RS','YT':'YT','SG':'SG','PF':'PF','CH':'CH','BU':'BU','SH':'SH','SW':'SW','DM':'DM','PFI':'PFI','UL':'UL','AS':'AS','KA':'KA'}.items():
    mk.FN[k]=f
# make a second set of people: same drawing code, other colours
def variant(name,base,skin,dark,hair):
    old=pk.WHO[base];keep=pk._C.pop(('who',base),None);pk.WHO[base]=(skin,dark,hair);o=pk.person(base);pk.WHO[base]=old;pk._C.pop(('who',base),None);pk._C[('who',name)]=o
    if keep:pk._C[('who',base)]=keep
variant('nanay','girl','#CF9465','#A86C42','#C9C4BE')
variant('ate2','ate','#DDA476','#B5784C','#3A221B')
variant('boy2','pinsan','#D79C6C','#AC6F46','#2A1B14')
def cut(n,w,border=0,ss=1.6,g=0,sh=.45,blur=16,crop=None,dark=0):
    def f():
        m=Image.open(f'{HERE}/cut/{n}.png').convert('RGBA')
        if crop:m=m.crop((int(crop[0]*m.width),int(crop[1]*m.height),int(crop[2]*m.width),int(crop[3]*m.height)));m=m.crop(m.getbbox())
        h=int(w*m.height/m.width);m=m.resize((int(w*ss),int(h*ss)),Image.LANCZOS);a=np.asarray(m,'f4')/255;a[...,:3]*=(1-dark)*a[...,3:];im=skia.Image.fromarray(np.ascontiguousarray((a*255).astype('u1')),colorType=skia.kRGBA_8888_ColorType)
        return bake(w,h,lambda c:c.drawImageRect(im,RC(0,0,w,h),LIN),ss=ss,g=g,border=border,blur=blur,sh=sh,pad=60)
    return once(('cut',n,w,border,crop,dark),f)
def radial(c,x,y,r,col,a,col2=None,a2=0,mode=None):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[C(col,a),C(col2 or col,a2)]))
    if mode:p.setBlendMode(mode)
    c.drawCircle(x,y,r,p)
ADD=skia.BlendMode.kPlus;SCR=skia.BlendMode.kScreen;MUL=skia.BlendMode.kMultiply
def grain(c,a=.35):c.drawPaint(pk._gp(a))
def vig(c,a=.6,y=900,r=1300):c.drawRect(RC(0,0,W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(540,y),r,[C('#000000',0),C('#000000',0),C('#000000',a)],[0,.5,1])))
def linp(x,y,x2,y2,cols,pos=None):return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x,y),skia.Point(x2,y2)],[C(*q) if isinstance(q,tuple) else C(q) for q in cols],pos))
def glow(c,s,x,y,f,z,col,al='c',gc=None,g=22,a=.8):
    w=tw(s,f,z);X=x-{'l':0,'c':w/2,'r':w}[al];text(c,s,X,y,f,z,gc or col,paint=P(gc or col,a,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,g)));text(c,s,X,y,f,z,col)
def shadowtext(c,s,x,y,f,z,col,al='c',sh='#000000',dx=6,dy=8,a=.45,mx=960,out=None,ow=14):
    z=fit(s,f,z,mx);w=tw(s,f,z);X=x-{'l':0,'c':w/2,'r':w}[al]
    if out:
        text(c,s,X+dx,y+dy,f,z,sh,paint=S(sh,ow,a));text(c,s,X,y,f,z,out,paint=S(out,ow))
    else:text(c,s,X+dx,y+dy,f,z,sh,a=a)
    text(c,s,X,y,f,z,col);return z
def cap(c,s,y=1560):caption(c,T,s,99,y,62)
def smp(c,s='SAMPLE MATH LANG',y=1648):sample(c,T,.2,s,540,y)
def path(d):return pk._path(d)
def P0(paint,**k):return paint
def glasses(c,x,y,s,flip=False,col='#3B2A20'):
    c.save();c.translate(x,y);c.scale(-s if flip else s,s);c.translate(-300,-300)
    for sx in(-1,1):c.drawCircle(300+sx*72,280,56,P('#FFFFFF',.16));c.drawCircle(300+sx*72,280,56,S(col,9))
    c.drawPath(path('M284 272 Q300 262 316 272'),S(col,9));c.restore()
def wrinkle(c,x,y,s,col='#9A6240'):
    c.save();c.translate(x,y);c.scale(s,s);c.translate(-300,-300)
    for d in('M196 330 Q206 340 222 342','M404 330 Q394 340 378 342','M236 372 Q226 396 232 420','M364 372 Q374 396 368 420','M262 176 Q300 166 338 176'):c.drawPath(path(d),S(col,5,.6))
    c.restore()
def soft(c,x,y,w,h,a=.4,b=26,col='#000000'):c.drawOval(RC(x-w/2,y-h/2,w,h),P(col,a,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b)))
def rice(c,shape,rect,n=5200,seed=3,z=1.0,light=(.35,.2)):
    """a heap of rice: thousands of grains, lit from the top left"""
    x,y,w,h=rect;c.save();c.clipPath(shape,True);c.drawRect(RC(*rect),linp(x,y,x+w*.3,y+h,['#FFFDF4','#E7DCC4','#B9A98A']));r=random.Random(seed)
    for i in range(n):
        u,v=r.random(),r.random();X=x+u*w;Y=y+(i/n)*h+r.uniform(-10,10);k=clamp(.98-.36*abs(u-.36)*1.5-.22*(i/n)+r.uniform(-.13,.1));L=r.uniform(21,28)*z;c.save();c.translate(X,Y);c.rotate(r.uniform(0,180))
        c.drawRRect(rr(-L/2,-4.6*z+3,L,9.4*z,5*z),P('#6D5C3E',.28));c.drawRRect(rr(-L/2,-4.6*z,L,9.2*z,5*z),P(mixc('#B7A583','#FFFEF8',k)));c.drawRRect(rr(-L*.32,-3.0*z,L*.5,2.6*z,2),P('#FFFFFF',.55*k));c.restore()
    c.restore()
def leaf(c,x,y,w,h,rot=0,seed=1):
    """banana leaf, midrib along its length"""
    c.save();c.translate(x,y);c.rotate(rot);r=random.Random(seed);n=60;top=[];bot=[]
    for i in range(n+1):
        u=i/n;e=math.sin(math.pi*min(1,u*1.0))**.42;j=r.uniform(-.02,.02);top.append((-w/2+u*w,-h/2*e*(1+j)));bot.append((-w/2+u*w,h/2*e*(1+j)))
    p=poly(top+bot[::-1]);c.drawPath(p,P('#000000',.35,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,24)))
    c.save();c.clipPath(p,True);c.drawRect(RC(-w/2,-h/2,w,h),linp(0,-h/2,0,h/2,['#1F7A33','#46A84A','#2F8E3C','#176A2B'],[0,.45,.55,1]))
    for i in range(int(w/13)):
        X=-w/2+i*13+r.uniform(-3,3);a=r.uniform(.08,.3);co='#0E5220' if i%2 else '#8ED477';c.drawPath(path(f'M{X} 0 Q{X+34} {-h*.28:.0f} {X+80} {-h*.52:.0f}'),S(co,r.uniform(2,5),a));c.drawPath(path(f'M{X} 0 Q{X+34} {h*.28:.0f} {X+80} {h*.52:.0f}'),S(co,r.uniform(2,5),a))
    c.drawRect(RC(-w/2,-9,w,18),linp(0,-9,0,9,['#BFE59A','#7DBB5C']));c.restore();c.restore()
def out(name,fn):
    s=skia.Surface(W,H);c=s.getCanvas();fn(c);im=s.makeImageSnapshot();os.makedirs('fr',exist_ok=True);im.save(f'fr/{name}.png',skia.kPNG)
    m=Image.open(f'fr/{name}.png').convert('RGB');m.save(f'fr/{name}.jpg',quality=90)
def main(d):
    want=sys.argv[1:] or list(d)
    for k in want:out(k,d[k])
