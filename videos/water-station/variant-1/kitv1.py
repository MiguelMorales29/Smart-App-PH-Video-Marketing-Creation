"""variant 1 kit: the torn paper look of the first water station Reel, cleaned up.
Full colour photo cut-outs (no halftone dots), thick letters on the yellow strips, paper people with real arms and hands,
glossy phones, and small icon tags: Owner / Customer. Everything is drawn from the time T, so a still and the later video use the same code."""
import os,sys,math,random
HERE=os.path.dirname(os.path.abspath(__file__))
for q in (os.path.join(HERE,'..','..','..','tools','paper-kit'),):
    if os.path.exists(q):sys.path.insert(0,q);break
import paper as pp
from paper import *
from mk import plane,lin,shade_
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
OBJ=os.path.join(HERE,'obj')
AS=os.path.join(HERE,'..','vox','assets')
def _smooth(c,p,rect,col,fn,cell=13,r1=6,a=.35):
    """soft shade in place of dots"""
    x,y,w,h=rect;c.save();c.clipPath(p,True);c.drawRect(RC(x,y,w,h),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(x,y),skia.Point(x+w,y)],[C(col,0),C(col,a*.35),C(col,a)],[0,.45,1])));c.restore()
def _blush(c,rect,col,a=1,cell=22,r0=0,r1=8,ang=45,fn=None):
    x,y,w,h=rect;c.drawOval(RC(x,y,w,h),P(col,a*.55,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,13)))
pp._clipdots=_smooth;_dots=pp.dots
# --------------------------------------------------------- walls
WALL={'blue':'#1746F2','red':'#FF4A22','teal':'#00796B','navy':'#0D1A4A','purple':'#6A2BE0','orange':'#F0501E','green':'#128A3E','sky':'#0E7CC4'}
def wall(c,T,name):
    def f():
        s=skia.Surface(W+160,H+160);d=s.getCanvas();d.clear(C(WALL[name]));d.drawRect(RC(0,0,W+160,H+160),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,H*.45),skia.Point(0,H+160)],[C('#000000',0),C('#000000',.22)])));d.drawPaint(pp._gp(.62));return s.makeImageSnapshot()
    k=math.floor(T*4);c.save();c.translate(W/2+h1(k,1)*3,H/2+h1(k,2)*3);c.drawImage(once(('wall',name),f),-W/2-80,-H/2-80,LIN);c.restore()
# --------------------------------------------------------- photos and screens
def obj(n,w,border=10,g=.18,sat=1.18):
    def f():
        im=skia.Image.open(f'{OBJ}/{n}.png').withDefaultMipmaps();h=w*im.height()/im.width();k=.213*(1-sat),.715*(1-sat),.072*(1-sat)
        M=[k[0]+sat,k[1],k[2],0,0,k[0],k[1]+sat,k[2],0,0,k[0],k[1],k[2]+sat,0,0,0,0,0,1,0]
        return bake(w,h,lambda c:c.drawImageRect(im,RC(0,0,w,h),LIN,skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Matrix(M))),ss=1.7,g=g,border=border,pad=50)
    return once(('obj',n,w,border),f)
def scr(n):return once(('scr',n),lambda:skia.Image.open(f'{AS}/{n}.jpg').withDefaultMipmaps())
def status(c,w,col=NAVY,t='9:41'):
    """status bar, w = screen width, drawn from 0,0"""
    k=w/400;text(c,t,58*k,38*k,'PJ',19*k,col,'c')
    for i in range(4):c.drawRRect(rr((308+i*6)*k,(38-5-i*3)*k,4*k,(5+i*3)*k,1.2*k),P(col))
    c.drawRRect(rr(343*k,24*k,27*k,14*k,4*k),S(col,1.6*k,.9));c.drawRRect(rr(345.5*k,26.5*k,19*k,9*k,2*k),P(col));c.drawRRect(rr(372*k,28*k,2.4*k,6*k,1*k),P(col))
def phone(key,w,draw=None,ratio=2.1,top='#E3F0FE',ink=NAVY,bar=True,border=12,t='9:41'):
    """glossy phone with a thin frame and a white paper edge. key = a screen picture, or any name when draw(c,w,h) paints the screen"""
    def f():
        h=w*ratio;b=w*.022;r=w*.13;W2,H2=w+2*b,h+2*b
        def d(c):
            c.drawRRect(rr(0,0,W2,H2,r+b),P('#FFFDF6') if False else skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(W2,H2)],[C('#8B909C'),C('#2A2E38'),C('#0A0C12'),C('#747A88')],[0,.25,.7,1])));c.drawRRect(rr(b*.28,b*.28,W2-b*.56,H2-b*.56,r+b*.7),P('#05060A'))
            c.save();c.clipRRect(rr(b,b,w,h,r),True);c.translate(b,b);c.drawRect(RC(0,0,w,h),P(top))
            if draw:draw(c,w,h)
            else:
                im=scr(key);s=w*.145 if bar else 0;c.drawImageRect(im,RC(0,s,w,w*im.height()/im.width()),LIN)
            if bar:status(c,w,ink,t)
            p=skia.Path();p.moveTo(w*.62,0);p.lineTo(w,0);p.lineTo(w,h*.34);p.lineTo(w*.30,h);p.lineTo(w*.02,h);p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(w,0),skia.Point(w*.2,h)],[C('#FFFFFF',.13),C('#FFFFFF',.015)])))
            c.restore();c.drawRRect(rr(b+w*.36,b+w*.036,w*.28,w*.078,w*.039),P('#000000'))
        return bake(W2,H2,d,ss=1.5,g=0,border=border,pad=70,blur=20,sh=.5)
    return once(('ph',key,w,t),f)
def laptop(key,w,crop=None,draw=None,ratio=.60):
    def f():
        h=w*ratio;b=w*.018
        def d(c):
            x0=w*.08;c.drawRRect(rr(x0-b,0,w+2*b,h+2*b,w*.025),P('#05060A'));c.save();c.clipRRect(rr(x0,b,w,h,w*.012),True);c.translate(x0,b);c.drawRect(RC(0,0,w,h),P('#F8F6F1'))
            if draw:draw(c,w,h)
            else:im=scr(key);q=crop or (0,0,im.width(),im.width()*ratio);c.drawImageRect(im,RC(*q),RC(0,0,w,h),LIN)
            c.restore();y=h+2*b;c.drawRRect(rr(0,y-2,w*1.16,w*.045,w*.02),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y),skia.Point(0,y+w*.045)],[C('#E6E9EF'),C('#8F95A2')])));c.drawRRect(rr(w*.49,y-2,w*.18,w*.014,w*.007),P('#7B818E'))
        return bake(w*1.16,h+2*b+w*.045,d,ss=1.5,g=0,border=11,pad=70,blur=20,sh=.5)
    return once(('lap',key,w),f)
def card(key,crop,w,r=26,border=10,sh=.5):
    """a part of a real screen, cut out and made big. crop = x,y,w,h in picture pixels"""
    def f():
        im=scr(key);h=w*crop[3]/crop[2]
        def d(c):c.save();c.clipRRect(rr(0,0,w,h,r),True);c.drawImageRect(im,RC(*crop),RC(0,0,w,h),LIN);c.restore()
        return bake(w,h,d,ss=1.7,g=0,border=border,pad=60,blur=18,sh=sh)
    return once(('card',key,crop,w),f)
# --------------------------------------------------------- words
def strip2(c,T,a,s,x=540,y=505,z=112,r=-2.5,mx=880,col=YEL,ink='#0A0A0A',frm='r',seed=3):
    """yellow torn strip with thick letters"""
    z=fit(s,'AEB',z,mx-84);throw(c,once(('S2',s,int(z),col),lambda:paper(tw(s,'AEB',z)+84,z*.74+62,col,seed,lambda q:text(q,s,(tw(s,'AEB',z)+84)/2,(z*.74+62)/2+z*.345,'AEB',z,ink,'c'),8,5,g=.3)),x,y,r,T,a,frm)
def hd(c,T,a,s,y=375,z=190,x=78,mx=920,al='l',col=WHITE):head(c,T,a,s,x,y,z,col,al,0,mx)
def icon(c,kind,x,y,s,col):
    """owner = small store front, customer = person. s = height"""
    c.save();c.translate(x,y);k=s/100;c.scale(k,k)
    if kind=='owner':
        p=skia.Path();p.moveTo(-44,-46);p.lineTo(44,-46);p.lineTo(54,-14);p.lineTo(-54,-14);p.close();c.drawPath(p,P(col));[c.drawArc(RC(-54+i*27,-30,27,32),0,180,True,P(col)) for i in range(4)]
        q=skia.Path();q.addRRect(rr(-44,6,88,44,6));z=skia.Path();z.addRect(RC(8,16,22,34));z.addRect(RC(-32,16,28,18));c.drawPath(skia.Op(q,z,skia.PathOp.kDifference_PathOp),P(col))
    else:
        c.drawCircle(0,-24,24,P(col));p=skia.Path();p.moveTo(-46,50);p.cubicTo(-46,10,-24,6,0,6);p.cubicTo(24,6,46,10,46,50);p.close();c.drawPath(p,P(col))
    c.restore()
def tag(c,T,a,kind,x,y,z=40,r=-3):
    """small label: icon + Owner (navy and yellow) or icon + Customer (white and navy)"""
    s='Owner' if kind=='owner' else 'Customer';bgc,co=('#0A1233',YEL) if kind=='owner' else ('#FFFFFF','#0A1233');w=tw(s,'PJ',z)+z*2.45;h=z*1.72
    def d(q):q.drawRRect(rr(0,0,w,h,h/2),P(bgc));icon(q,kind,z*.98,h/2,z*.92,co);text(q,s,z*1.72,h/2+z*.345,'PJ',z,co)
    o=once(('tag',kind,z),lambda:bake(w,h,d,ss=1.8,g=0,border=6,pad=40,blur=10));ev(a,'pop',.3)
    if T>=a:put(c,o,x,y,r,spr(T,a))
def cap(c,T,D,L,y=1385,z=70):
    """paper subtitles: the word being said is yellow, the next words are dimmed. L = list of short lines; the time is shared by word length until the voice is in"""
    N=sum(len(q)+3 for q in L);t=.1;span=(D-.2)/N
    for l in L:
        e=t+(len(l)+3)*span
        if T<e or l is L[-1]:break
        t=e
    ws=l.split();z=fit(l,'AC',z,820);sp=z*.30;B=[tw(w,'AC',z) for w in ws];TW=sum(B)+sp*(len(ws)-1);w=int(TW/40)*40+110;u=t;m=(len(l)+3)*span/sum(len(q)+1 for q in ws)
    put(c,once(('cap',w,int(z)),lambda:paper(w,z*1.66,'#17130F',11,None,9,6)),540,y,-.5);x=540-TW/2
    for i,q in enumerate(ws):
        n=u+(len(q)+1)*m;now=u<=T<n;text(c,q,x,y+z*.355,'AC',z,YEL if now else WHITE,a=1 if T>=u else .5);x+=B[i]+sp;u=n
# --------------------------------------------------------- arms and hands (shapes from our flat people kit, paper finish)
def dk(h,t=.22):return mk.mixc(h,'#1B1040',t)
cos,sin=math.cos,math.sin
def FP(c,d,col,a=1):c.drawPath(pp._path(d),P(col,a))
def LP(c,d,col,w,a=1):c.drawPath(pp._path(d),S(col,w,a))
def _cap(c,x,y,an,l,w,col):a=math.radians(an);c.drawLine(x,y,x+cos(a)*l,y+sin(a)*l,S(col,w))
def hnd(c,p,ang,kind,sk,side=1,k=2.5):
    """a hand. local x runs along the forearm, thumb on the -y side. open point fist grip thumb offer push pinch rest"""
    d=dk(sk,.34);e=dk(sk,.14);c.save();c.translate(*p);c.rotate(ang);c.scale(k,k*side)
    def palm(x1=30,h=19):FP(c,f'M-10 -13 C0 -15 6 {-h-1} 16 {-h} C{x1} {-h} {x1+4} {-h+6} {x1+4} 0 C{x1+4} {h-6} {x1} {h} 16 {h} C6 {h} 0 14 -10 13 Z',sk)
    if kind in('open','back'):
        for y,an,l in((-13,-20,27),(-4.5,-6,33),(4.5,7,31),(12.5,21,23)):_cap(c,24,y,an,l,10.5,sk)
        for y,an,l in((-8.7,-13,11),(0,0,13),(8.5,14,10)):_cap(c,25,y,an,l,1.5,d)
        palm(26,18);_cap(c,4,-12,-58,25,12,sk)
        if kind=='open':LP(c,'M8 -8 Q17 -2 15 10',d,1.8,.7);LP(c,'M20 -11 Q24 0 20 11',d,1.5,.35)
        else:[c.drawArc(RC(20,y-4,8,8),-70,140,False,S(d,1.5,.45)) for y in(-12,-4,4,12)]
    elif kind=='rest':
        FP(c,'M-10 -13 C6 -17 20 -17 30 -14 C44 -10 52 0 50 9 C47 17 38 19 28 17 C16 17 4 15 -10 13 Z',sk);LP(c,'M29 -5 Q39 -2 46 6 M27 4 Q35 6 41 13',d,2,.8);LP(c,'M2 -8 Q14 -18 27 -15 Q32 -13 33 -8',e,13.5);LP(c,'M2 -10 Q14 -19 27 -16 Q31 -14 32 -10',sk,11)
    elif kind=='point':
        _cap(c,24,-12,-3,42,11,sk);FP(c,'M62 -19 Q72 -19 72 -14 Q70 -10 63 -10 Z','#FFE3CF',.75);palm(24,18)
        for y in(-1,8,16):_cap(c,22,y,0,8 if y<16 else 5,10,sk)
        LP(c,'M18 -6 L33 -6 M20 3.6 L34 3.6 M20 12 L32 12',d,1.9,.8);LP(c,'M4 -9 Q14 -8 22 3',e,13);LP(c,'M4 -10 Q14 -9 21 1',sk,10.5)
    elif kind=='fist':
        FP(c,'M-10 -13 C2 -15 6 -21 18 -21 C34 -21 39 -14 39 0 C39 14 34 20 18 20 C6 20 2 14 -10 13 Z',sk);LP(c,'M26 -10 L38 -10 M27 0 L39 0 M26 10 L37 10',d,2,.8);LP(c,'M6 -14 Q20 -16 24 -2',e,14);LP(c,'M6 -15 Q19 -17 23 -4',sk,11.5)
    elif kind=='grip':
        FP(c,'M-10 -13 C0 -15 4 -22 16 -22 C30 -22 34 -18 34 0 C34 18 30 21 16 21 C4 21 0 14 -10 13 Z',sk)
        for y in(-15,-5,5,14.5):LP(c,f'M14 {y} L33 {y}',sk,10.5)
        LP(c,'M17 -10 L37 -10 M17 0 L38 0 M17 10 L36 10',d,2,.8);LP(c,'M0 -12 Q8 -24 24 -25',sk,12)
    elif kind=='thumb':
        _cap(c,10,-10,-82,33,13.5,sk);FP(c,'M-10 -13 C2 -15 8 -20 18 -20 C34 -20 39 -14 39 0 C39 14 34 20 18 20 C6 20 2 14 -10 13 Z',sk);LP(c,'M22 -9 L38 -9 M23 1 L39 1 M22 11 L37 11',d,2,.8);LP(c,'M5 -19 Q9 -10 18 -9',d,1.9,.6)
    elif kind=='offer':
        FP(c,'M-10 -13 C6 -16 16 -14 26 -12 C44 -10 58 -12 68 -9 C72 -5 70 1 64 2 C52 6 44 14 30 17 C14 20 4 15 -10 13 Z',sk);LP(c,'M34 -3 Q50 -2 64 -4 M32 5 Q44 5 54 4',d,1.9,.7);_cap(c,8,-8,-40,27,11.5,sk)
    elif kind=='pinch':
        palm(22,17)
        for y,l in((4,14),(12,11)):_cap(c,20,y,14,l,10,sk)
        LP(c,'M20 -10 Q38 -16 44 -4',sk,10.5);LP(c,'M6 -10 Q22 -26 42 -6',sk,11);LP(c,'M22 -1 L34 2 M22 8 L32 11',d,1.9,.7)
    elif kind=='fingers':            # only the four fingers that wrap over the edge of something held
        for y in(-15,-5,5,14.5):LP(c,f'M6 {y} L30 {y}',sk,10.6)
        LP(c,'M8 -10 L33 -10 M8 0 L34 0 M8 10 L32 10',d,1.9,.7)
    c.restore()
def _bb(p):b=p.getBounds();return b.left()-2,b.top()-2,b.width()+4,b.height()+4
def limbp(a,b,e,w0,w1,w2):
    """smooth tapered limb: shoulder a, elbow b, wrist e"""
    k=.24;m1=[lerp(a[i],b[i],1-k) for i in(0,1)];m2=[lerp(b[i],e[i],k) for i in(0,1)];Q=[a,[lerp(a[i],m1[i],.5) for i in(0,1)],m1]+[[(1-t)**2*m1[i]+2*(1-t)*t*b[i]+t*t*m2[i] for i in(0,1)] for t in[j/12 for j in range(1,12)]]+[m2,[lerp(m2[i],e[i],.5) for i in(0,1)],e];n=len(Q);l=[];r=[]
    for i,(x,y) in enumerate(Q):
        q,o=Q[min(i+1,n-1)],Q[max(i-1,0)];dx,dy=q[0]-o[0],q[1]-o[1];D=math.hypot(dx,dy) or 1;t=i/(n-1);w=(lerp(w0,w1,t*2) if t<.5 else lerp(w1,w2,t*2-1))/2;l.append((x-dy/D*w,y+dx/D*w));r.append((x+dy/D*w,y-dx/D*w))
    p=poly(l+r[::-1])
    for (x,y),w in((a,w0),(e,w2),(Q[len(Q)//2],w1*.99),(Q[len(Q)//2-3],w1*.97),(Q[len(Q)//2+3],w1*.97)):q=skia.Path();q.addCircle(x,y,w/2);p=skia.Op(p,q,skia.PathOp.kUnion_PathOp)
    return p
def ik(a,t,l1,l2,bend):
    dx,dy=t[0]-a[0],t[1]-a[1];d=max(1,min(math.hypot(dx,dy),l1+l2-2));d=max(d,abs(l1-l2)+2);an=math.atan2(dy,dx);A=math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));return (a[0]+l1*cos(an+bend*A),a[1]+l1*sin(an+bend*A)),(a[0]+d*cos(an),a[1]+d*sin(an))
TOP={'ate':'#12A594','kuya':'#FFFDF6','pinsan':'#FFC400','girl':'#FF8FB0'}
def arm(c,who,sh,tgt,kind,bend,side=1,ang=None,l1=235,l2=215,hk=2.5,part='all'):
    """sleeve, upper arm, elbow, forearm, hand. tgt = where the wrist goes, ang = turn of the hand (None = along the forearm)"""
    sk,skd,_=pp.WHO[who];el,wr=ik(sh,tgt,l1,l2,bend);top=TOP[who]
    fa=math.degrees(math.atan2(wr[1]-el[1],wr[0]-el[0]));ang=fa if ang is None else ang
    if part!='hand':
        p=limbp(sh,el,wr,106,86,66);c.drawPath(p,P(sk));_smooth(c,p,_bb(p),skd,None,a=.5)
        m=[lerp(sh[i],el[i],.60) for i in(0,1)];m0=[lerp(sh[i],el[i],.30) for i in(0,1)];q=limbp(sh,m0,m,128,128,132);dx,dy=el[0]-sh[0],el[1]-sh[1];D=math.hypot(dx,dy);ux,uy=dx/D,dy/D
        cut=poly([(m[0]-uy*200-ux*600,m[1]+ux*200-uy*600),(m[0]+uy*200-ux*600,m[1]-ux*200-uy*600),(m[0]+uy*200,m[1]-ux*200),(m[0]-uy*200,m[1]+ux*200)]);q=skia.Op(q,cut,skia.PathOp.kIntersect_PathOp);c.drawPath(q,P(top))
        if who=='kuya':
            c.save();c.clipPath(q,True)
            for i in range(-3,7):x,y=sh[0]+ux*(i*28-20),sh[1]+uy*(i*28-20);c.drawLine(x-uy*90,y+ux*90,x+uy*90,y-ux*90,S('#0047FF',12,.9,False))
            c.restore()
        _smooth(c,q,_bb(q),INK,None,a=.24);c.drawLine(m[0]-uy*64,m[1]+ux*64,m[0]+uy*64,m[1]-ux*64,S(dk(top,.35),5,.5))
    if part!='arm':hnd(c,wr,ang,kind,sk,side,hk)
    return el,wr
def torso(who,h=620):
    def d(c):
        p=pp._path(f'M62 130 C74 62 126 22 214 0 C240 60 360 60 386 0 C474 22 526 62 538 130 C528 260 492 380 486 {h} L114 {h} C108 380 72 260 62 130 Z');c.drawPath(p,P(TOP[who]))
        if who=='kuya':c.save();c.clipPath(p,True);[c.drawRect(RC(0,40+i*28,600,12),P('#0047FF',.9)) for i in range(60)];c.restore()
        _smooth(c,p,(300,0,240,h),INK,None,a=.25)
        if who=='ate':
            FP(c,f'M176 150 C240 184 360 184 424 150 L446 300 C460 420 462 500 464 {h} L136 {h} C138 500 140 420 154 300 Z',PAPER);LP(c,'M186 158 L214 6 M414 158 L386 6',PAPER,22);FP(c,'M300 236 C326 272 340 292 340 316 C340 340 322 354 300 354 C278 354 260 340 260 316 C260 292 274 272 300 236 Z','#0E7CC4');LP(c,f'M214 430 L386 430 L386 {h} M214 430 L214 {h}','#D8D2C2',5)
    return once(('torso',who,h),lambda:bake(600,h,d,ss=1.5,blur=9,sh=.38,pad=60,g=.5))
def face2(c,who,mood,look,tilt_,T,blink=1):
    tilt=tilt_
    """the same head as the 30% cut people, without the old shoulders. centre 300,300"""
    o=person(who);q=dict(pp.MOOD[mood]);look=look or q.get('look',(0,0));k=q.get('k',0)*(1 if mood!='talk' else abs(math.sin(T*9))*.4+.6);op=min(blink,q.get('op',1));brow=q.get('brow',0);tb=q.get('tilt_brow',0);ps=lambda sp,**z:put(c,sp,300,320,**z)
    c.save();c.rotate(tilt,300,470);ps(o.head,lift=.7);ps(o.top,lift=.8);lx=look[0]*7
    for sx in(-1,1):pp._eye(c,300+sx*70+lx,276,op,look);c.save();c.translate(300+sx*72+lx,218-brow*20);c.rotate(sx*tb);c.drawPath(pp._path('M-38 6 Q0 -14 38 4'),S(o.hair,16));c.restore()
    c.save();c.translate(lx*1.6,0);c.drawImageRect(o.nose.im,RC(-10,-10,620,660),LIN);c.restore()
    if o.tache:ps(o.tache,lift=.4)
    pp._mouth(c,300+lx,414 if o.tache else 398,q['m'],k);c.restore()
_LRU={}
def lru(k,fn,n=70):
    """like once, for pictures of moving arms: keeps only the newest ones"""
    if k in _LRU:v=_LRU.pop(k)
    else:v=fn()
    _LRU[k]=v
    while len(_LRU)>n:_LRU.pop(next(iter(_LRU)))
    return v
def thumb(n,q):
    """thumb side for a person who faces us. L = their right hand (left on screen). Palm to us (open, offer): the thumb points to their head.
    Back of the hand to us (everything else): the thumb is on the inner side. Thumbs up: always up"""
    k=q.get('k')
    if 'S' in q:return q['S']
    if k in('open','offer'):return -1 if n=='L' else 1
    if k=='thumb':return 1 if math.cos(math.radians(q.get('a',0)))>0 else -1
    return 1 if n=='L' else -1
def fig(c,T,who,x,y,s,mood='happy',L=None,R=None,look=None,tilt=0,r=0,behind=None,held=None,after=None,h=620,alive=True):
    """one paper person. x,y = middle of the face, face height about 250*s. L and R = dict(t=(x,y) wrist in the 600 box, k=hand, b=elbow side, a=hand turn, s=thumb side, z=1 when in front of the head).
    behind(c) is drawn behind the arms, held(c) between the arms and the fingers, after(c) on top"""
    pp.dots=_blush;o=person(who);ts=torso(who,h);SH={'L':(112,612),'R':(488,612)};A={'L':L or dict(t=(120,1010),k='rest',b=1,a=80),'R':R or dict(t=(480,1010),k='rest',b=-1,a=100)}
    op=1
    if alive:
        t=on(T,12);ph=(T+abs(h1(int(x),3))*2.1)%2.7;op=.05 if 2.5<ph<2.63 else 1;tilt+=1.5*math.sin(t*1.9+x);y+=3*math.sin(t*2.4+x*.3)
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(r);c.translate(-300,-300)
    if o.back:c.save();c.rotate(tilt,300,470);put(c,o.back,300,320);c.restore()
    put(c,o.neck,300,320,lift=.5)
    def arms(z,part='all'):
        key=('arms',who,z,part,repr(A),s>1.2)
        def d(q):
            q.translate(500,0)
            for n in 'LR':
                a=A[n]
                if a.get('z',1)==z and a.get('k'):arm(q,who,SH[n],a['t'],a['k'],a['b'],thumb(n,a),a.get('a'),a.get('l1',235),a.get('l2',215),a.get('hk',2.5),part if part!='auto' else 'all')
        if any(A[n].get('z',1)==z for n in 'LR'):put(c,lru(key,lambda:bake(1600,1500,d,ss=1.25,blur=10,sh=.42,pad=20,g=.5)),300,750)
    arms(0);put(c,ts,300,500+h/2)
    face2(c,who,mood,look,tilt,T,op)
    if behind:behind(c)
    arms(1)
    if held:held(c)
    arms(2);(after(c) if after else None);c.restore();pp.dots=_dots
def bigarm(c,T,who,x0,y0,x1,y1,kind,s=1.,side=1,ang=None,a=0,bend=1):
    """one arm that comes in from the edge of the picture and touches something at x1,y1 (the finger tip for 'point')"""
    if T<a:return
    k=ou(pr(on(T,20),a,.3));dx,dy=(x0-x1)*.6*(1-k),(y0-y1)*.6*(1-k);an=math.degrees(math.atan2(y1-y0,x1-x0)) if ang is None else ang;off={'point':70*2.5,'pinch':44*2.5}.get(kind,30*2.5)*s;wx,wy=x1-cos(math.radians(an))*off,y1-sin(math.radians(an))*off
    def d(q):q.scale(s,s);D=max(260,math.hypot(wx-x0,wy-y0)/s);arm(q,who,(x0/s+200/s,y0/s+200/s),(wx/s+200/s,wy/s+200/s),kind,bend,side,ang,D*.56,D*.56)
    put(c,once(('ba',who,x0,y0,x1,y1,kind,s,side,ang),lambda:bake(W+400,H+400,d,ss=1,blur=16,sh=.45,pad=0,g=.5)),W/2+dx,H/2+dy)

def holdphone(c,T,a,o,x,y,r,who,frm='b',s=1.,right=True,arm_=True,low=.20):
    """a phone in a real hand: palm behind it, four fingers over one edge, the thumb over the other. o = phone sprite"""
    if T<a:return
    sk,skd,_=pp.WHO[who];q=ou(pr(on(T),a,.34));c.save();c.translate(0,(1-q)*1500 if frm=='b' else 0);f=1 if right else -1;c.save();c.translate(x,y);c.rotate(r);c.scale(f,1)
    def back(q):
        q.translate(900,300);p=limbp((420,1150),(330,700),(60,o.h*low+70),250*s,210*s,170*s);q.drawPath(p,P(sk));_smooth(q,p,_bb(p),skd,None,a=.5);p=limbp((60,o.h*low+150),(30,o.h*low+60),(0,o.h*low-40),200*s,230*s,210*s);q.drawPath(p,P(sk))
    if arm_:put(c,once(('hpb',who,o.w,o.h,s,low),lambda:bake(1800,1700,back,ss=1,g=.5,blur=14,pad=10)),0,550)
    def palm(q):
        q.translate(o.w/2+120,o.h/2+60);yy=o.h*low;p=skia.Path();p.addRRect(rr(-o.w/2-46*s,yy-104*s,200*s,232*s,54*s));q2=limbp((o.w/2-60*s,yy+190*s),(o.w/2+4*s,yy+120*s),(o.w/2+22*s,yy+46*s),150*s,120*s,74*s)
        for z in(p,q2):q.drawPath(z,P(sk));_smooth(q,z,_bb(z),skd,None,a=.4)
    put(c,once(('hpp',who,o.w,o.h,s,low),lambda:bake(o.w+240,o.h+120,palm,ss=1.4,g=.5,blur=10,pad=20)),0,0)
    c.restore();put(c,o,x,y,r);c.save();c.translate(x,y);c.rotate(r);c.scale(f,1)
    def front(q):
        q.translate(o.w/2+120,o.h/2+60);d=dk(sk,.34);yy=o.h*low
        for i in range(4):
            y0=yy-74*s+i*56*s;l=[92,112,106,84][i]*s;x0=-o.w/2-26;q.drawLine(x0,y0+10*s,x0+l,y0,S(sk,52*s));q.drawArc(RC(x0+l-16*s,y0-19*s,34*s,38*s),-70,140,False,S('#FFE3CF',5*s,.8))
            if i:q.drawLine(x0+4,y0-22*s,x0+l-4*s,y0-28*s,S(d,3.4*s,.6))
        q.save();q.drawLine(o.w/2+30,yy+70*s,o.w/2-52*s,yy-62*s,S(sk,62*s));q.drawArc(RC(o.w/2-82*s,yy-92*s,44*s,44*s),150,150,False,S('#FFE3CF',6*s,.8));q.restore()
    put(c,once(('hpf',who,o.w,o.h,s,low),lambda:bake(o.w+240,o.h+120,front,ss=1.4,g=.5,blur=8,pad=10)),0,0);c.restore();c.restore()
