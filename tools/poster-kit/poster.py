"""pk: poster kit. Block-letter headlines, ribbons, torn price tabs, peel stickers, bursts, halftone and paper grain on top of stills.py. See README.md."""
from art import *
import random
CUT=HERE+'/cut/'
def hero(c,n,x,y,w,a=1,rot=0,fe=0):
    """a 3D render, x y = centre. fe = share of the width that fades at each side, for shadows cut off by the frame"""
    p=f'{HERE}/3d/{n}.png';im=img(p);h=w*im.height()/im.width();c.save();c.translate(x,y);c.rotate(rot);r_=RC(-w/2,-h/2,w,h)
    if fe:c.saveLayer(r_)
    c.drawImageRect(im,skia.Rect.MakeWH(im.width(),im.height()),r_,CUB,skia.Paint(AntiAlias=True))
    if fe:c.drawRect(r_,skia.Paint(BlendMode=skia.BlendMode.kDstIn,Shader=skia.GradientShader.MakeLinear([(-w/2,0),(w/2,0)],[C('#000000',0),C('#000000'),C('#000000'),C('#000000',0)],[0,fe,1-fe,1])));c.restore()
    c.restore()
def ph(c,p,x,y,h,rot=0,sh=.45,flip=False,a=1):
    """photo cut-out with a soft drop shadow"""
    im=img(p if p[0]=='/' else CUT+p+'.png');w=h*im.width()/im.height();c.save();c.translate(x,y);c.rotate(rot);c.scale(-1 if flip else 1,1);q=skia.Paint(AntiAlias=True)
    if sh:q.setImageFilter(skia.ImageFilters.DropShadow(0,h*.035,h*.03,h*.03,C('#000000',sh)))
    c.drawImageRect(im,skia.Rect.MakeWH(im.width(),im.height()),RC(-w/2,-h/2,w,h),CUB,q);c.restore();return w
def block(c,s,x,y,f,z,col,ex=None,dep=14,ang=60,out=None,ow=10,mx=1000,al='c',skew=0,rot=0,tr=0,grad=None,sy=1.):
    """block letters: fill, outline and a solid extrusion. y = baseline"""
    z=fit(s,f,z,mx,tr);c.save();c.translate(x,y);c.rotate(rot);c.skew(-skew,0);c.scale(1,sy);dx,dy=math.cos(math.radians(ang)),math.sin(math.radians(ang));SJ=lambda k,w:S(k,w)
    if ex:
        for i in range(dep,0,-1):
            if out:text(c,s,dx*i,dy*i,f,z,ex,al,tr,paint=SJ(ex,ow*2))
            text(c,s,dx*i,dy*i,f,z,ex,al,tr)
    if out:text(c,s,0,0,f,z,out,al,tr,paint=SJ(out,ow*2))
    if grad:text(c,s,0,0,f,z,col,al,tr,paint=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,-z*.75),(0,0)],[C(g) for g in grad])))
    else:text(c,s,0,0,f,z,col,al,tr)
    c.restore();return z
def rays(c,x,y,col,a=.1,n=28,R=1700,rot=0,duty=.5):
    p=skia.Path()
    for i in range(n):
        t=2*math.pi*i/n+rot;d=2*math.pi/n*duty;p.moveTo(x,y);p.lineTo(x+R*math.cos(t),y+R*math.sin(t));p.lineTo(x+R*math.cos(t+d),y+R*math.sin(t+d));p.close()
    c.drawPath(p,P(col,a))
def glow(c,x,y,r,col,a=1):c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[C(col,a),C(col,0)])))
def halft(c,x0,y0,w,h,col,a=1,cell=22,fn=lambda u,v:v,mx=.72):
    """dots that grow with fn(u,v) 0..1"""
    q=P(col,a);j=0;y=y0
    while y<y0+h:
        x=x0+(cell/2 if j%2 else 0)
        while x<x0+w:
            r=cell*mx*max(0,min(1,fn((x-x0)/w,(y-y0)/h)))
            if r>.6:c.drawCircle(x,y,r,q)
            x+=cell
        y+=cell*.866;j+=1
def ribbon(c,pts,w,c1,c2,ph0=0,turns=1.2,edge=.12):
    """satin ribbon along a cubic path, shows its two sides as it twists. pts = 4 points or more (3n+1)"""
    Q=[]
    for k in range(0,len(pts)-1,3):
        a,b,d,e=pts[k:k+4]
        for i in range(60):
            t=i/60;m=1-t;Q.append(tuple(m**3*a[j]+3*m*m*t*b[j]+3*m*t*t*d[j]+t**3*e[j] for j in(0,1)))
    Q.append(tuple(pts[-1]));n=len(Q);N=[]
    for i in range(n):
        x0,y0=Q[max(0,i-2)];x1,y1=Q[min(n-1,i+2)];L=math.hypot(x1-x0,y1-y0) or 1;k=i/(n-1);f=math.cos(ph0+k*turns*2*math.pi);A=w/2*min(1,min(k,1-k)*7+.02)*(abs(f)*.94+.06);N.append((-(y1-y0)/L*A,(x1-x0)/L*A,f))
    for i in range(n-1):
        (x,y),(X,Y)=Q[i],Q[i+1];(a,b,f),(a2,b2,_)=N[i],N[i+1];col=mixc('#000000',c1 if f>0 else c2,.8+.2*abs(f));p=skia.Path();p.moveTo(x-a,y-b);p.lineTo(X-a2,Y-b2);p.lineTo(X+a2,Y+b2);p.lineTo(x+a,y+b);p.close();c.drawPath(p,P(col));c.drawPath(p,S(col,1.6))
        if f>0:p=skia.Path();p.moveTo(x-a*.55,y-b*.55);p.lineTo(X-a2*.55,Y-b2*.55);p.lineTo(X-a2*.2,Y-b2*.2);p.lineTo(x-a*.2,y-b*.2);p.close();c.drawPath(p,P(WHITE,.25))
def torn(x,y,w,h,seed=1,j=7,step=13,sides='lr'):
    rd=random.Random(seed);p=skia.Path();J=lambda on:rd.uniform(-j,j) if on else 0
    P_=[(x+i*(w/max(1,int(w/step))),y+J('t' in sides)) for i in range(int(w/step)+1)]+[(x+w+J('r' in sides),y+i*(h/max(1,int(h/step)))) for i in range(1,int(h/step)+1)]+[(x+w-i*(w/max(1,int(w/step))),y+h+J('b' in sides)) for i in range(1,int(w/step)+1)]+[(x+J('l' in sides),y+h-i*(h/max(1,int(h/step)))) for i in range(1,int(h/step))]
    p.moveTo(*P_[0]);[p.lineTo(*q) for q in P_[1:]];p.close();return p
def shp(c,p,col,sh=.35,dy=8,b=10):
    q=P(col)
    if sh:q.setImageFilter(skia.ImageFilters.DropShadow(0,dy,b,b,C('#000000',sh)))
    c.drawPath(p,q)
def ptab(c,x,y,w=330,h=170,bgc='#FF2D3F',ink=WHITE,rot=-3,f='AS',small='a month',seed=2):
    """torn price tab. x y = centre"""
    c.save();c.translate(x,y);c.rotate(rot);shp(c,torn(-w/2,-h/2,w,h,seed,7,12,'lrtb'),bgc,.4);text(c,'₱399',0,h*.13,f,fit('₱399',f,h*.72,w-44),ink,'c');text(c,small,0,h*.38,'BC',h*.24,ink,'c');c.restore()
def sticker(c,x,y,r,col,L,ink='#0B1633',rot=-10,f='BC',peel=True,burst=0,z=None,dark=None):
    """round sticker with a peeled corner, or a burst with that many points"""
    c.save();c.translate(x,y);c.rotate(rot);q=skia.Path()
    if burst:
        for i in range(burst*2):a=math.pi*i/burst;R=r*(1.08 if i%2==0 else .92);(q.moveTo if i==0 else q.lineTo)(R*math.cos(a),R*math.sin(a))
        q.close()
    else:q.addCircle(0,0,r)
    shp(c,q,col,.4,10,12)
    if peel and not burst:
        g=skia.Path();g.moveTo(-r*.98,-r*.2);g.quadTo(-r*.5,-r*.45,-r*.2,-r*.98);g.quadTo(-r*.62,-r*.86,-r*.86,-r*.62);g.quadTo(-r*.95,-r*.45,-r*.98,-r*.2);g.close();c.save();c.clipPath(q,True);h=skia.Path();h.moveTo(-r*1.1,-r*.2);h.lineTo(-r*.98,-r*.2);h.quadTo(-r*.5,-r*.45,-r*.2,-r*.98);h.lineTo(-r*.2,-r*1.1);h.lineTo(-r*1.1,-r*1.1);h.close();c.restore();shp(c,g,mixc(col,'#FFFFFF',.45),.35,4,5)
    else:c.drawPath(q,S(ink,3,.0))
    if not burst:c.drawCircle(0,0,r*.9,S(ink,3,.35))
    n=len(L);z=z or r*1.5/(n+.6);Z=[fit(l,f,z,r*(1.55 if n<4 else 1.35)) for l in L];H=sum(q*.92 for q in Z);yy=-H/2
    for l,q in zip(L,Z):yy+=q*.92;text(c,l,0,yy-q*.12,f,q,ink,'c')
    c.restore()
def strip(c,x,y,w,h,bgc,L,ink,rot=0,f='BC',seed=5,al='c',z=None,sides='lr',pl=30,pr=30):
    c.save();c.translate(x,y);c.rotate(rot);shp(c,torn(-w/2,-h/2,w,h,seed,6,12,sides),bgc,.35);n=len(L);z=z or h*.8/n;lh=1.24 if f=='PJ' else .96
    Z=[fit(l,f,z,w-pl-pr) for l in L];H=sum(q*lh for q in Z);yy=-H/2
    for l,q in zip(L,Z):yy+=q*lh;text(c,l,{'c':(pl-pr)/2,'l':-w/2+pl}[al],yy-q*.17,f,q,ink,al)
    c.restore()
def spark(c,x,y,r,col=WHITE):
    p=skia.Path();p.moveTo(x,y-r);p.quadTo(x+r*.1,y-r*.1,x+r*.62,y);p.quadTo(x+r*.1,y+r*.1,x,y+r);p.quadTo(x-r*.1,y+r*.1,x-r*.62,y);p.quadTo(x-r*.1,y-r*.1,x,y-r);p.close();c.drawPath(p,P(col))
def ticks(c,x,y,r,col=WHITE,rot=0,n=3,l=44,w=12,sp=24):
    for i in range(n):a=math.radians(rot+(i-(n-1)/2)*sp);c.drawLine(x+r*math.cos(a),y+r*math.sin(a),x+(r+l)*math.cos(a),y+(r+l)*math.sin(a),S(col,w))
def foot(c,ink=WHITE,y=1318,note='Demo shop, sample na numbers.',cta_=True,bar=None,ci='#0B1633',cb=WHITE):
    if bar:c.drawRect(RC(0,y-66,W,1350-y+66),P(bar))
    text(c,note,46,y-10,'PJ',25,ink,'l',a=.85)
    t='Comment SMART APP';z=30;w=tw(t,'MB',z);c.drawRRect(rr(W-w-84,y-47,w+48,58,29),P(cb));text(c,t,W-60,y-8,'MB',z,ci,'r')
def grain2(c,a=.10,h=1350):
    n=np.random.default_rng(5).normal(128,60,(h//2,W//2)).clip(0,255).astype(np.uint8);A=np.dstack([n,n,n,np.full_like(n,255)]);im=skia.Image.fromarray(A.copy(),colorType=skia.kRGBA_8888_ColorType);q=skia.Paint(Alphaf=a,BlendMode=skia.BlendMode.kOverlay);c.drawImageRect(im,skia.Rect.MakeWH(W//2,h//2),RC(0,0,W,h),LIN,q)
def vig(c,a=.35,h=1350):c.drawRect(RC(0,0,W,h),skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,h/2),h*.78,[C('#000000',0),C('#000000',0),C('#000000',a)],[0,.62,1])))
def icons(c,x,y,L,ink,gap=190,s=.52,bgc=None,lab=None):
    """row of feature icons with labels under them"""
    F_={'QR':ic_qr,'POS':ic_pos,'PUSH':ic_bell,'STAMP':ic_stamp,'APP':ic_web,'ITEMS':ic_inv}
    for i,(k,l) in enumerate(L):
        X=x+(i-(len(L)-1)/2)*gap
        if bgc:c.drawRRect(rr(X-gap*.44,y-72,gap*.88,144,30),P(bgc))
        c.save();c.translate(X,y-(0 if bgc else 0));c.scale(s,s);F_[k](c,0,0);c.restore();text(c,l,X,y+104,'BC',fit(l,'BC',34,gap-14),ink,'c')
