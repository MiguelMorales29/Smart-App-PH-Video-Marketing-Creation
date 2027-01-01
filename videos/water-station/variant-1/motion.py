"""what moves in variant 1: phones with live screens, tapping hands, held phones, subtitles on the recorded voice.
All of it is drawn from the time, 30 pictures a second, with the paper pieces moving on 12 to 15 steps a second."""
import json
from kitv1 import *
from kitv1 import _smooth,_bb
import scenes as SC
from scenes import K,table,floor,qrstick,stall,page,pencil,oldphone,appicon,home,ticket,lock,alert,bell,moto,stampcard,stamper,resibo,glyph
TM=json.load(open(os.path.join(HERE,'timing.json')));WORDS=[(w,t) for l in TM['lines'] for w,t in l]
_cl=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
import re
def said(t0,t1):
    """w('sales')= seconds inside the shot when "sales" is said, a little early. w('mo',2) = second time in this shot"""
    def w(word,k=1,dt=-.10):
        h=[t for a,t in WORDS if t0-.05<=t<t1 and _cl(a)==_cl(word)]
        if len(h)<k:raise KeyError((word,k,t0,t1))
        return max(0,h[k-1]-t0+dt)
    return w
def osc(T,f=1.5,n=8):return math.sin(2*math.pi*(math.floor(T*f*n)%n)/n)
def lift(n,kind='open',k=0,lean=10,S=None):
    """a raised hand that looks natural: the elbow stays low beside the body, the forearm goes up and swings from the elbow (k = -1 to 1), the hand follows the forearm.
    n = 'L' or 'R'. kind open = wave, thumb = thumbs up. lean = how far the forearm leans out, in degrees"""
    f=-1 if n=='L' else 1;sx=112 if n=='L' else 488;el=(sx+f*98,612+205);an=math.radians(-90+f*(lean+9*k));t=(el[0]+215*math.cos(an),el[1]+215*math.sin(an));l1=math.hypot(98,205)
    b=min((-1,1),key=lambda b:abs(ik((sx,612),t,l1,215,b)[0][0]-el[0])+abs(ik((sx,612),t,l1,215,b)[0][1]-el[1]))
    d=math.degrees(an);h=d+4*k*f if kind=='open' else d-f*40
    return dict(t=t,k=kind,b=b,a=h,l1=l1,l2=215)
# --------------------------------------------------------- things that come in
def ent(T,a,frm='b',x=0,y=0,r=0,s=1,out=None,od='b',d=.36):
    """where a piece is at time T: thrown in at a, settles with a small swing, leaves at out"""
    if T<a:return None
    t=on(T,24);q=pr(t,a,d);e=ou(q) if frm!=0 else 1;dx={'l':-1300,'r':1300}.get(frm,0)*(1-e);dy={'b':1500,'t':-1500}.get(frm,0)*(1-e);z=lerp(.3,1,spr(t,a)) if frm=='p' else lerp(1.7 if frm=='z' else 1.1,1,e)
    R_=r+(1-e)*(12 if frm in('l','t') else -12)+(1.4*math.exp(-(t-a-d)*5)*math.sin((t-a-d)*20) if q>=1 and frm!=0 else 0)+h1(math.floor(T*5),int(x+y))*.18
    if out is not None and T>out:
        k=pr(t,out,.28)**2;dx+={'l':-1500,'r':1500}.get(od,0)*k;dy+={'b':1900,'t':-1900}.get(od,0)*k;R_+=k*14
        if k>=1:return None
    return x+dx,y+dy,R_,s*z
def inn(c,e,fn):
    if e is None:return
    c.save();c.translate(e[0],e[1]);c.rotate(e[2]);c.scale(e[3],e[3]);fn(c);c.restore()
# --------------------------------------------------------- live phone
def simg(c,key,w,dy=0,a=1,top=True):
    """a screen picture, under the status bar. dy = scroll in screen units of a 1084 wide picture"""
    im=scr(key) if isinstance(key,str) else key;s=w*.145 if top else 0;k=w/im.width();p=skia.Paint(AntiAlias=True);p.setAlphaf(a);c.drawImageRect(im,RC(0,s-dy*k,w,im.height()*k),LIN,p)
def phl(c,T,e,w,draw,top='#E3F0FE',ink=NAVY,t='9:41',bar=True,hold=None,buzz=0,ratio=2.1):
    """phone with a moving screen. draw(c,w,h) paints it. hold = dict(who,side,arm,low,s): side = where the thumb is on the screen ('R' = their right hand facing us, or our own right hand)"""
    if e is None:return
    b=w*.022;h=w*ratio;o=phone('shell%s'%top,w,lambda c,w,h:None,ratio,top,bar=False)
    def go(c):
        if buzz:c.translate(buzz*osc(T,9,4),0)
        H_=hold and handparts(o,**hold);f=1 if not hold or hold.get('side','R')=='R' else -1
        if hold:
            c.save();c.scale(f,1)
            if hold.get('arm',True):put(c,H_[0],0,550)
            put(c,H_[1],0,0);c.restore()
        put(c,o,0,0);c.save();c.translate(-w/2,-h/2);c.save();c.clipRRect(rr(0,0,w,h,w*.13),True);c.drawRect(RC(0,0,w,h),P(top));draw(c,w,h)
        if bar:
            status(c,w,ink,t)
        p=skia.Path();p.moveTo(w*.62,0);p.lineTo(w,0);p.lineTo(w,h*.34);p.lineTo(w*.30,h);p.lineTo(w*.02,h);p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(w,0),skia.Point(w*.2,h)],[C('#FFFFFF',.12),C('#FFFFFF',.01)])))
        c.restore();c.drawRRect(rr(w*.36,w*.036,w*.28,w*.078,w*.039),P('#000000'));c.restore()
        if hold:c.save();c.scale(f,1);put(c,H_[2],0,0);c.restore()
    inn(c,e,go)
def handparts(o,who='girl',side='R',arm=True,low=.20,s=1.):
    sk,skd,_=pp.WHO[who];yy=o.h*low
    def back(q):
        q.translate(900,300)
        for p in(limbp((420,1150),(330,700),(60,yy+70),250*s,210*s,170*s),limbp((60,yy+150),(30,yy+60),(0,yy-40),200*s,230*s,210*s)):q.drawPath(p,P(sk));_smooth(q,p,_bb(p),skd,None,a=.4)
    def palm(q):
        q.translate(o.w/2+120,o.h/2+60);p=skia.Path();p.addRRect(rr(-o.w/2-46*s,yy-104*s,200*s,232*s,54*s));q2=limbp((o.w/2-60*s,yy+190*s),(o.w/2+4*s,yy+120*s),(o.w/2+22*s,yy+46*s),150*s,120*s,74*s)
        for z in(p,q2):q.drawPath(z,P(sk));_smooth(q,z,_bb(z),skd,None,a=.4)
    def front(q):
        q.translate(o.w/2+120,o.h/2+60);d=dk(sk,.34)
        for i in range(4):
            y0=yy-74*s+i*56*s;l=[92,112,106,84][i]*s;x0=-o.w/2-26;q.drawLine(x0,y0+10*s,x0+l,y0,S(sk,52*s));q.drawArc(RC(x0+l-16*s,y0-19*s,34*s,38*s),-70,140,False,S('#FFE3CF',5*s,.8))
            if i:q.drawLine(x0+4,y0-22*s,x0+l-4*s,y0-28*s,S(d,3.4*s,.6))
        q.drawLine(o.w/2+30,yy+70*s,o.w/2-52*s,yy-62*s,S(sk,62*s));q.drawArc(RC(o.w/2-82*s,yy-92*s,44*s,44*s),150,150,False,S('#FFE3CF',6*s,.8))
    key=(who,o.w,o.h,s,low)
    return (once(('hpb',)+key,lambda:bake(1800,1700,back,ss=1,g=.5,blur=14,pad=10)) if arm else None,once(('hpp',)+key,lambda:bake(o.w+240,o.h+120,palm,ss=1.4,g=.5,blur=10,pad=20)),once(('hpf',)+key,lambda:bake(o.w+240,o.h+120,front,ss=1.4,g=.5,blur=8,pad=10)))
def onph(e,w,px,py,iw=1084,ratio=2.1,top=True):
    """a spot of the screen picture -> place in the frame, for a finger"""
    x,y=px*w/iw-w/2,(w*.145 if top else 0)+py*w/iw-w*ratio/2;a=math.radians(e[2]);return e[0]+e[3]*(x*cos(a)-y*sin(a)),e[1]+e[3]*(x*sin(a)+y*cos(a))
# --------------------------------------------------------- a hand that taps
def reach(c,T,a,keys,who='girl',ang=-130,s=.92,side=None,out=None,kind='point'):
    """our own hand comes from outside the frame and taps. keys = [(time,x,y,tap)]. ang = where the finger points. From the right it is a right hand, from the left a left hand"""
    if side is None:side=1 if math.cos(math.radians(ang))<=0 else -1
    for t,x,y,tp in keys:
        if tp:ev(t,'tap',.75)
    if T<a or not keys:return
    t_=on(T,24);x,y=keys[0][1:3]
    for i in range(1,len(keys)):
        t1=keys[i][0];k=io(pr(t_,max(keys[i-1][0]+.08,t1-.34),t1-max(keys[i-1][0]+.08,t1-.34)-.03));x=lerp(x,keys[i][1],k);y=lerp(y,keys[i][2],k)
    dx,dy=math.cos(math.radians(ang)),math.sin(math.radians(ang));e=ou(pr(t_,a,.34))
    if out is not None:e*=1-pr(t_,out,.25)**2
    lift=18
    for t,_,_,tp in keys:
        if tp and abs(T-t)<.12:lift=lerp(-2,18,abs(T-t)/.12)
    for t,X,Y,tp in keys:                                           # ring where it tapped
        q=pr(T,t,.38)
        if tp and 0<q<1:c.drawCircle(X,Y,20+74*ou(q),S('#FFFFFF',11*(1-q)+1,1-q));c.drawCircle(X,Y,20+74*ou(q),S('#0E7CC4',5*(1-q)+1,1-q))
    if e<=0:return
    off={'point':70*2.5,'pinch':44*2.5,'grip':30*2.5}[kind]
    def d(q):
        q.translate(900,900);q.scale(s,s);wr=(-dx*off,-dy*off);n=(-dy,dx);f=1 if dx<=0 else -1;el=(wr[0]-dx*330+n[0]*30*f,wr[1]-dy*330+n[1]*30*f);sh=(wr[0]-dx*760+n[0]*130*f,wr[1]-dy*760+n[1]*130*f);sk,skd,_=pp.WHO[who]
        p=limbp(sh,el,wr,128,92,66);q.drawPath(p,P(sk));_smooth(q,p,_bb(p),skd,None,a=.45)
        m=(lerp(sh[0],el[0],.35),lerp(sh[1],el[1],.35));g=limbp(sh,(lerp(sh[0],m[0],.5),lerp(sh[1],m[1],.5)),m,150,146,142);q.drawPath(g,P(TOP[who]));_smooth(q,g,_bb(g),INK,None,a=.24);hnd(q,wr,ang,kind,sk,side)
    o=once(('reach',who,ang,s,side,kind),lambda:bake(1800,1800,d,ss=1,g=.5,blur=12,pad=0))
    put(c,o,x-dx*(900*(1-e)+lift),y-dy*(900*(1-e)+lift))
# --------------------------------------------------------- small things
def check(c,T,a,x,y,s=1.,col='#0E9F6E',snd='ok'):
    ev(a,snd,.5);g=spr(T,a)*s
    if T<a:return
    c.save();c.translate(x,y);c.scale(g,g);c.drawCircle(3,8,58,P('#1A0B06',.25));c.drawCircle(0,0,56,P(WHITE));c.drawCircle(0,0,47,P(col));p=skia.Path();p.moveTo(-22,0);p.lineTo(-6,17);p.lineTo(24,-17);c.drawPath(p,S(WHITE,13,1,PathEffect=skia.TrimPathEffect.Make(0,max(.001,pr(T,a+.05,.2)))));c.restore()
def confetti(c,T,a,x,y,n=34,R=700,seed=1):
    if T<a:return
    u=on(T-a,24);cols=('#FFD60A','#1746F2','#E8331A','#FFFDF6','#0E9F6E','#FF8FB0')
    for i in range(n):
        g=h1(i,seed)*math.pi*.95-math.pi/2;v=(.55+.45*abs(h1(i,seed+1)))*R;k=1-math.exp(-u*3.2);X=x+math.cos(g)*v*k;Y=y+math.sin(g)*v*k+430*u*u
        if Y>H+60:continue
        c.save();c.translate(X,Y);c.rotate(h1(i,3)*180+u*h1(i,4)*420);c.scale(1,.35+.65*abs(math.cos(u*6+i)));c.drawRect(RC(-13,-9,26,18),P(cols[i%6]));c.restore()
def drops(c,T,x,y,n=3):
    """sweat"""
    for i in range(n):
        k=(on(T,15)*1.1+i/n)%1;c.save();c.translate(x+[-1,1][i%2]*(8+i*22),y+k*70-i*18);p=pp._path('M0 -20 C10 -6 14 2 14 8 C14 18 7 23 0 23 C-7 23 -14 18 -14 8 C-14 2 -10 -6 0 -20 Z');c.drawPath(p,P('#8FD3FF',1-k));c.restore()
def ringing(c,T,a,x,y,R=170,col=YEL,n=3):
    for i in range(n):
        for sx in(-1,1):
            k=(on(T,10)*1.6+i/n)%1;c.drawArc(RC(x-R-k*70,y-R-k*70,2*(R+k*70),2*(R+k*70)),-35 if sx>0 else 145,70,False,S(col,12,(1-k)*.9))
def num(c,s,x,y,z,col='#0A0A0A',al='l',f='PJ'):text(c,s,x,y,f,z,col,al)
def lab(s,z=44,col=YEL,ink='#0A0A0A',seed=14,f='AEB'):return label(s,f,z,col,ink,seed,int(z*.58),int(z*.27))
# --------------------------------------------------------- subtitles on the voice
LN=[(l[0][1],l) for l in TM['lines']]
def subs(c,t,y=1410,z=72):
    i=max([j for j,(a,_) in enumerate(LN) if t>=a-.07] or [0]);a,l=LN[i];ws=[w for w,_ in l];s=' '.join(ws);z=fit(s,'AC',z,840);sp=z*.30;B=[tw(w,'AC',z) for w in ws];TW=sum(B)+sp*(len(ws)-1);w=int(TW/40)*40+112
    q=1 if i==0 else lerp(.88,1,ou(pr(t,a-.07,.12)));end=LN[i+1][0] if i+1<len(LN) else 99
    if t>TM['voice']+.25:return
    c.save();c.translate(540,y);c.scale(q,q);put(c,once(('cap',w,int(z)),lambda:paper(w,z*1.66,'#17130F',11,None,9,6)),0,0,-.5);x=-TW/2
    for j,(w_,t0) in enumerate(l):
        n=l[j+1][1] if j+1<len(l) else end;text(c,w_,x,z*.355,'AC',z,YEL if t0-.05<=t<n-.05 else WHITE,a=1 if t>=t0-.05 else .5);x+=B[j]+sp
    c.restore()
