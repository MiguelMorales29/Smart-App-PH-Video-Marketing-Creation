"""flat vector 2D/3D kit: people with real proportions, two tone shading, isometric props"""
from lib import *
import skia
SK=['#E9B48C','#C98A5E','#A9683F','#F0C6A2','#8C5433'];INK='#1B2140'
def mix(a,b,t):
    A=[int(a[i:i+2],16) for i in(1,3,5)];B=[int(b[i:i+2],16) for i in(1,3,5)];return '#%02X%02X%02X'%tuple(round(x+(y-x)*t) for x,y in zip(A,B))
dk=lambda c,t=.22:mix(c,'#1B1040',t);lt=lambda c,t=.25:mix(c,'#FFFFFF',t)
def F(c,p,col,a=1):c.drawPath(p,P(col,a))
def L(c,p,col,w,a=1):q=S(col,w);q.setStrokeCap(skia.Paint.kRound_Cap);q.setStrokeJoin(skia.Paint.kRound_Join);q.setAlphaf(a);c.drawPath(p,q)
def _abs(d):
    """turn relative path letters into absolute, because the drawing library reads only absolute ones"""
    import re
    if not re.search('[a-z]',d.replace('e','')):return d
    T_=re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?',d);o=[];i=0;x=y=0.;n={'M':2,'L':2,'Q':4,'C':6,'Z':0,'A':7}
    cmd=None
    while i<len(T_):
        if T_[i].isalpha():cmd=T_[i];i+=1
        k=n[cmd.upper()]
        if k==0:o.append('Z');continue
        v=[float(q) for q in T_[i:i+k]];i+=k
        if cmd.islower():v=[q+(x if j%2==0 else y) for j,q in enumerate(v)]
        x,y=v[-2:];o.append(cmd.upper()+' '.join(f'{q:.2f}' for q in v))
    return ' '.join(o)
def pth(d):return path(_abs(d))
def circ(x,y,r,r2=None):p=skia.Path();p.addOval(RC(x-r,y-(r2 or r),2*r,2*(r2 or r)));return p
def rrp(x,y,w,h,r):p=skia.Path();p.addRRect(rr(x,y,w,h,r));return p
def poly(L_):p=skia.Path();p.moveTo(*L_[0]);[p.lineTo(*q) for q in L_[1:]];p.close();return p
def shade(c,p,col,dx=.3,dy=0,d=None):
    """two tone: dark side on the right, light copy shifted to the left"""
    b=p.getBounds();c.save();c.clipPath(p,True);c.drawPaint(P(d or dk(col,.20)));c.translate(-b.width()*dx,-b.height()*dy);c.drawPath(p,P(col));c.restore()
def limb(pts,ws,n=14):
    """tapered smooth limb through 3 joints"""
    a,b,e=pts;P_=[]
    def bz(p,q,r,t):return tuple((1-t)**2*p[i]+2*(1-t)*t*q[i]+t*t*r[i] for i in(0,1))
    k=.22;m1=tuple(a[i]+(b[i]-a[i])*(1-k) for i in(0,1));m2=tuple(b[i]+(e[i]-b[i])*k for i in(0,1))
    P_=[a,tuple((a[i]+m1[i])/2 for i in(0,1)),m1]+[bz(m1,b,m2,t/6) for t in range(1,6)]+[m2,tuple((m2[i]+e[i])/2 for i in(0,1)),e];N=len(P_)
    l=[];r=[]
    for i,(x,y) in enumerate(P_):
        q=P_[min(i+1,N-1)];o=P_[max(i-1,0)];dx,dy=q[0]-o[0],q[1]-o[1];d=math.hypot(dx,dy) or 1;t=i/(N-1);w=(ws[0]+(ws[1]-ws[0])*min(1,t*2) if t<.5 else ws[1]+(ws[2]-ws[1])*(t-.5)*2)/2
        l.append((x-dy/d*w,y+dx/d*w));r.append((x+dy/d*w,y-dx/d*w))
    p=poly(l+r[::-1]);return skia.Op(skia.Op(p,circ(a[0],a[1],ws[0]/2),skia.PathOp.kUnion_PathOp),circ(e[0],e[1],ws[2]/2),skia.PathOp.kUnion_PathOp) 
def ik(a,t,l1,l2,bend):
    dx,dy=t[0]-a[0],t[1]-a[1];d=max(1,min(math.hypot(dx,dy),l1+l2-1));an=math.atan2(dy,dx);A=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))));j=(a[0]+l1*cos(an+bend*A),a[1]+l1*sin(an+bend*A));e=(a[0]+d*cos(an),a[1]+d*sin(an));return j,e
cos,sin=math.cos,math.sin
AUD=[]
def cap2(c,x,y,an,l,w,col):
    a=math.radians(an);L(c,pth(f'M{x} {y} L{x+cos(a)*l} {y+sin(a)*l}'),col,w)
def hand(c,p,ang,kind,sk,side=1):
    """clear hands. local x = along the forearm, thumb on the -y side. kinds: rest open point fist grip thumb offer push pinch think"""
    d=dk(sk,.26);e=dk(sk,.12)
    if kind=='rest' and sin(math.radians(ang))>.45:side=-side
    c.save();c.translate(*p);c.rotate(ang);c.scale(1.2,1.2*side)
    palm=lambda x1=30,h=19:F(c,pth(f'M-10 -13 C0 -15 6 {-h-1} 16 {-h} C{x1} {-h} {x1+4} {-h+6} {x1+4} 0 C{x1+4} {h-6} {x1} {h} 16 {h} C6 {h} 0 14 -10 13 Z'),sk)
    if kind=='open':
        for y,an,l in((-13,-20,27),(-4.5,-6,33),(4.5,7,31),(12.5,21,23)):cap2(c,24,y,an,l,10.5,sk)
        palm(26,18);cap2(c,4,-12,-58,25,12,sk);L(c,pth('M8 -8 Q17 -2 15 10'),d,2.2,.7)
    elif kind=='rest':
        F(c,pth('M-10 -13 C6 -17 20 -17 30 -14 C44 -10 52 0 50 9 C47 17 38 19 28 17 C16 17 4 15 -10 13 Z'),sk)
        L(c,pth('M29 -5 Q39 -2 46 6 M27 4 Q35 6 41 13'),d,2.2,.8);L(c,pth('M2 -8 Q14 -18 27 -15 Q32 -13 33 -8'),e,13.5);L(c,pth('M2 -10 Q14 -19 27 -16 Q31 -14 32 -10'),sk,11)
    elif kind=='point':
        cap2(c,24,-12,-3,38,11,sk);palm(24,18)
        for y in(-1,8,16):cap2(c,22,y,0,8 if y<16 else 5,10,sk)
        L(c,pth('M18 -6 L33 -6 M20 3.6 L34 3.6 M20 12 L32 12'),d,2.2,.8);L(c,pth('M4 -9 Q14 -8 22 3'),e,13);L(c,pth('M4 -10 Q14 -9 21 1'),sk,10.5)
    elif kind in('fist','think'):
        F(c,pth('M-10 -13 C2 -15 6 -21 18 -21 C34 -21 39 -14 39 0 C39 14 34 20 18 20 C6 20 2 14 -10 13 Z'),sk);L(c,pth('M26 -10 L38 -10 M27 0 L39 0 M26 10 L37 10'),d,2.4,.8)
        L(c,pth('M6 -14 Q20 -16 24 -2'),e,14);L(c,pth('M6 -15 Q19 -17 23 -4'),sk,11.5)
    elif kind=='grip':
        F(c,pth('M-10 -13 C0 -15 4 -22 16 -22 C30 -22 34 -18 34 0 C34 18 30 21 16 21 C4 21 0 14 -10 13 Z'),sk)
        for y in(-15,-5,5,14.5):L(c,pth(f'M14 {y} L33 {y}'),sk,10.5)
        L(c,pth('M17 -10 L37 -10 M17 0 L38 0 M17 10 L36 10'),d,2.3,.8);L(c,pth('M0 -12 Q8 -24 24 -25'),sk,12)
    elif kind=='thumb':
        cap2(c,10,-10,-82,33,13.5,sk);F(c,pth('M-10 -13 C2 -15 8 -20 18 -20 C34 -20 39 -14 39 0 C39 14 34 20 18 20 C6 20 2 14 -10 13 Z'),sk);L(c,pth('M22 -9 L38 -9 M23 1 L39 1 M22 11 L37 11'),d,2.4,.8);L(c,pth('M5 -19 Q9 -10 18 -9'),d,2.2,.6)
    elif kind=='offer':
        F(c,pth('M-10 -13 C6 -16 16 -14 26 -12 C44 -10 58 -12 68 -9 C72 -5 70 1 64 2 C52 6 44 14 30 17 C14 20 4 15 -10 13 Z'),sk);L(c,pth('M34 -3 Q50 -2 64 -4 M32 5 Q44 5 54 4'),d,2.2,.7);cap2(c,8,-8,-40,27,11.5,sk)
    elif kind=='push':
        F(c,pth('M-10 -13 C2 -15 4 -26 8 -48 C10 -58 24 -58 24 -46 L22 6 C22 18 12 20 2 17 C-4 15 -6 13 -10 13 Z'),sk);L(c,pth('M4 -8 Q-4 -22 -2 -32'),sk,11);L(c,pth('M16 -44 L15 -18'),d,2.2,.6)
    elif kind=='pinch':
        palm(22,17)
        for y,l in((4,14),(12,11)):cap2(c,20,y,14,l,10,sk)
        L(c,pth('M20 -10 Q38 -16 44 -4'),sk,10.5);L(c,pth('M6 -10 Q22 -26 42 -6'),sk,11);L(c,pth('M22 -1 L34 2 M22 8 L32 11'),d,2.2,.7)
    c.restore()
# mood: upper lid 0..1, lower lid 0..1, brow inner (+ = down), brow outer, raise, mouth
MOOD=dict(happy=(.16,.10,-2,0,2,'smile'),calm=(.24,0,0,0,0,'small'),sad=(.30,0,-9,5,3,'frown'),worry=(.06,0,-9,5,5,'wavy'),mad=(.34,.14,9,-5,-3,'grit'),tired=(.52,.10,-3,4,0,'flat'),sly=(.38,.16,3,-4,0,'smirk'),
 wow=(0,0,-1,1,11,'o'),laugh=(None,0,-1,1,7,'big'),sleep=(None,1,0,2,0,'tiny'),calmshut=(None,1,-1,1,3,'smile'),strain=(.40,.30,9,-3,-5,'teeth'),shock=(0,0,-6,3,13,'scream'),think=(.22,0,2,-3,3,'side'),proud=(.36,.12,-1,-2,6,'smirk'),grin=(.10,.12,-2,0,6,'big'),annoyed=(.46,.05,4,-2,-1,'side'),cry=(.36,.2,-11,6,5,'frownbig'),panic=(0,0,-10,4,9,'wavyopen'),love=(.14,.2,-4,1,5,'smile'),touched=(.22,.24,-9,4,5,'smile'))
def mouth(c,k,x,sk,lip=None):
    M='#6E2430';d=lip or M;y=35
    if k=='smile':L(c,pth(f'M{x-18} {y-6} Q{x} {y+13} {x+18} {y-6}'),d,5);L(c,pth(f'M{x-20} {y-9} L{x-16} {y-4} M{x+20} {y-9} L{x+16} {y-4}'),d,4)
    elif k=='small':L(c,pth(f'M{x-12} {y} Q{x+2} {y+6} {x+13} {y-2}'),d,5)
    elif k=='tiny':L(c,pth(f'M{x-7} {y+2} Q{x} {y+7} {x+7} {y+2}'),d,5)
    elif k=='flat':L(c,pth(f'M{x-13} {y+3} L{x+13} {y+1}'),d,5)
    elif k=='frown':L(c,pth(f'M{x-15} {y+7} Q{x} {y-6} {x+15} {y+7}'),d,5)
    elif k=='smirk':L(c,pth(f'M{x-13} {y+1} Q{x+6} {y+9} {x+19} {y-9}'),d,5);L(c,pth(f'M{x+17} {y-13} Q{x+23} {y-9} {x+22} {y-4}'),dk(sk,.3),3.5)
    elif k=='side':L(c,pth(f'M{x-4} {y+4} Q{x+8} {y-3} {x+19} {y+1}'),d,5)
    elif k=='wavy':L(c,pth(f'M{x-16} {y+4} Q{x-8} {y-5} {x} {y+2} Q{x+8} {y+9} {x+16} {y}'),d,5)
    elif k=='o':F(c,circ(x,y+4,10,14),M);F(c,circ(x,y+13,7,5),'#E8606A')
    else:
        q={'big':f'M{x-24} {y-9} Q{x} {y-3} {x+24} {y-9} Q{x+21} {y+24} {x} {y+24} Q{x-21} {y+24} {x-24} {y-9} Z','scream':f'M{x-15} {y-6} Q{x} {y-14} {x+15} {y-6} Q{x+20} {y+27} {x} {y+28} Q{x-20} {y+27} {x-15} {y-6} Z','frownbig':f'M{x-20} {y+16} Q{x-14} {y-7} {x} {y-7} Q{x+14} {y-7} {x+20} {y+16} Q{x} {y+7} {x-20} {y+16} Z','grit':f'M{x-19} {y+10} Q{x-13} {y-5} {x} {y-5} Q{x+13} {y-5} {x+19} {y+10} Q{x} {y+15} {x-19} {y+10} Z','teeth':f'M{x-23} {y-5} Q{x} {y-8} {x+23} {y-5} Q{x+25} {y+13} {x+19} {y+13} Q{x} {y+10} {x-19} {y+13} Q{x-25} {y+13} {x-23} {y-5} Z','wavyopen':f'M{x-20} {y+8} Q{x-12} {y-9} {x-2} {y-3} Q{x+8} {y-10} {x+20} {y+4} Q{x+12} {y+19} {x} {y+13} Q{x-12} {y+20} {x-20} {y+8} Z'}[k]
        p=pth(q);F(c,p,M);c.save();c.clipPath(p,True)
        if k in('teeth','grit'):F(c,rrp(x-28,y-14,56,40,0),'#FFFFFF');L(c,pth(f'M{x-24} {y+(2 if k=="teeth" else 4)} L{x+24} {y+(2 if k=="teeth" else 4)}'+''.join(f' M{x+a} {y-9} L{x+a} {y+16}' for a in(-14,-5,4,13))),'#B9A9B5',2.2)
        elif k in('big','wavyopen'):F(c,rrp(x-28,y-13,56,14 if k=='big' else 9,3),'#FFFFFF')
        if k in('big','scream'):F(c,circ(x,y+(25 if k=='big' else 28),15,11),'#E8606A')
        c.restore();L(c,p,dk(M,.1),2.5)
def head(c,x,y,f,sk,hair,hc,mood,look,s=1,glasses=False,beard=None,tilt=0,hat=None,back=False,t=None):
    """head centre x,y ; f = -1..1 facing. t = traits: face(1 width), jaw, nose, stache, mole, freck, ear, old, lash, lip"""
    t=t or {};d=dk(sk,.18);c.save();c.translate(x,y);c.rotate(tilt);c.scale(s,s);fx=f*15;j=t.get('jaw',0);fw=t.get('face',1)
    c.scale(fw,1)
    H=pth(f'M-52 -20 C-54 -66 -30 -80 0 -80 C30 -80 54 -66 52 -20 C52 {22+j*.6} {42+j*.5} 50 {22+j*.75} {64+j*.05} C10 {72+j*.1} -10 {72+j*.1} {-22-j*.75} {64+j*.05} C{-42-j*.5} 50 -52 {22+j*.6} -52 -20 Z')
    if back:
        if hair=='long':F(c,pth('M-64 -28 C-68 -98 68 -98 64 -28 C66 24 74 74 64 108 C40 120 -40 120 -64 108 C-74 74 -66 24 -64 -28 Z'),dk(hc,.25))
        if hair=='bob':F(c,pth('M-66 -28 C-70 -100 70 -100 66 -28 C70 6 70 34 58 50 L-58 50 C-70 34 -70 6 -66 -28 Z'),dk(hc,.25))
        if hair=='pony':F(c,pth(f'M{-f*38} -58 C{-f*112} -72 {-f*118} 6 {-f*88} 58 C{-f*80} 18 {-f*70} -10 {-f*40} -20 Z'),dk(hc,.2));F(c,rrp(-f*52-9,-62,18,26,8),t.get('tieco','#FF4F9A'))
        if hair=='bun':F(c,circ(-f*14,-96,30),dk(hc,.12))
        if hair=='hijab':F(c,pth('M-74 -16 C-78 -108 78 -108 74 -16 C78 40 92 82 104 116 C50 140 -50 140 -104 116 C-92 82 -78 40 -74 -16 Z'),dk(hc,.2))
        c.restore();return
    if hair not in('hijab','bob','long'):
        for sx in(-1,1):
            F(c,circ(sx*52-fx*.5,-2,12,16),d if sx*f>=0 else sk);L(c,pth(f'M{sx*54-fx*.5} -9 Q{sx*59-fx*.5} -1 {sx*53-fx*.5} 5'),dk(sk,.3),2.5,.7)
            if t.get('ear'):F(c,circ(sx*54-fx*.5,18,5.5),t['ear'])
    shade(c,H,sk,.14)
    c.save();c.clipPath(H,True)
    if beard:F(c,pth('M-60 8 C-30 26 30 26 60 8 L60 90 L-60 90 Z'),beard,.92);F(c,circ(fx,36,20,12),sk)
    if t.get('stub'):F(c,pth(f'M-60 12 C-30 24 {fx-20} 20 {fx} 20 C{fx+20} 20 30 24 60 12 L60 90 L-60 90 Z'),dk(sk,.5),.16)
    c.restore()
    lt_,lb_,bi,bo,ra_,mk_=MOOD.get(mood,MOOD['calm']);ey=-8;ew=23;br=t.get('brow') or (dk(hc,.1) if hc in('#EDE6DA','#D9D4CC') else (dk(hc,.35) if hair!='hijab' else '#2A1B1A'));bw=t.get('bw',7)
    for sx in(-1,1):
        X=fx+sx*ew;k=.92 if sx*f>0 else 1;big=1.14 if mood in('wow','shock','panic') else 1;W_,H_=13*k*big,15*big
        F(c,circ(X+sx*8,18,11,7),'#F0705A',.38 if mood in('laugh','grin','love','strain','mad') else .24)
        if lt_ is None:
            u=11 if mood=='laugh' else -9;L(c,pth(f'M{X-13} {ey+3} Q{X} {ey-u} {X+13} {ey+3}'),INK,5.5)
            if t.get('lash'):L(c,pth(f'M{X+sx*13} {ey+3} L{X+sx*20} {ey-1}'),INK,4)
        else:
            E_=circ(X,ey,W_,H_);F(c,E_,'#FFFFFF');c.save();c.clipPath(E_,True);px=X+look[0]*6+f*2.2;py=ey+look[1]*6+1.5;ir=9.2 if big==1 else 7.6
            F(c,circ(px,py,ir,ir*1.1),INK);F(c,circ(px+3,py-3.6,3.1),'#FFFFFF');F(c,circ(px-3,py+4,1.6),'#FFFFFF',.7);F(c,rrp(X-20,ey-H_-2,40,5,0),'#B8C2DA',.5)
            le=ey-H_+2*H_*lt_;sl=(bi-2)*.42*sx if mood in('mad','strain','sad','cry','worry','annoyed') else 0
            F(c,pth(f'M{X-22} {ey-30} L{X+22} {ey-30} L{X+22} {le-sl} Q{X} {le-4} {X-22} {le+sl} Z'),mix(sk,d,.45))
            if lb_:F(c,pth(f'M{X-22} {ey+30} L{X+22} {ey+30} L{X+22} {ey+H_-2*H_*lb_} Q{X} {ey+H_-2*H_*lb_-5} {X-22} {ey+H_-2*H_*lb_} Z'),mix(sk,d,.2))
            c.restore()
            if lt_>0:c.save();c.clipPath(circ(X,ey,W_+2.4,H_+2.4),True);L(c,pth(f'M{X-20} {le+sl} Q{X} {le-4} {X+20} {le-sl}'),INK,4.4);c.restore()
            else:c.save();c.clipRect(RC(X-20,ey-30,40,24));c.drawPath(E_,S(INK,3.6));c.restore()
            if t.get('lash'):L(c,pth(f'M{X+sx*W_*.86} {le+1} L{X+sx*(W_+8)} {le-6}'),INK,4)
            if mood=='tired':L(c,pth(f'M{X-11} {ey+H_+4} Q{X} {ey+H_+9} {X+11} {ey+H_+4}'),dk(sk,.3),3,.7)
        by=ey-24-ra_;up=0
        if mood in('sly','think','proud','annoyed') and sx==(1 if f>=0 else -1):up=-9
        xi,xo=X-sx*13,X+sx*14;L(c,pth(f'M{xi} {by+bi+up*.6} Q{X} {by-5+up+(bi+bo)*.2} {xo} {by+bo+up*.4+3}'),br,bw)
    n=t.get('nose',0);nx=fx+f*3;NC=dk(sk,.34)
    if n==0:L(c,pth(f'M{nx} -1 Q{nx+f*13+(5 if f==0 else 0)} 13 {nx-f*2} 16'),NC,4.2)
    elif n==1:L(c,pth(f'M{nx-10} 13 Q{nx-7} 19 {nx} 17 Q{nx+7} 19 {nx+10} 13'),NC,4.2)
    else:F(c,circ(nx+f*3,11,12,9),dk(sk,.12));L(c,pth(f'M{nx+f*3-10} 14 Q{nx+f*3} 23 {nx+f*3+10} 14'),NC,4)
    if t.get('freck'):[F(c,circ(fx+a,b,2),dk(sk,.4),.7) for a,b in((-31,13),(-24,18),(-34,20),(31,13),(24,18),(34,20))]
    mouth(c,mk_,fx+f*2,sk,t.get('lip'))
    if t.get('stache'):F(c,pth(f'M{fx+f*2} 21 C{fx+f*2+9} 16 {fx+f*2+24} 20 {fx+f*2+27} 31 C{fx+f*2+16} 30 {fx+f*2+8} 30 {fx+f*2} 27 C{fx+f*2-8} 30 {fx+f*2-16} 30 {fx+f*2-27} 31 C{fx+f*2-24} 20 {fx+f*2-9} 16 {fx+f*2} 21 Z'),t['stache'] if isinstance(t['stache'],str) else dk(hc,.1))
    if t.get('mole'):F(c,circ(fx-f*26,32,3.2),'#4A2418')
    if t.get('old'):L(c,pth(f'M{fx-42} 6 l-6 -4 M{fx-42} 11 l-7 1 M{fx+42} 6 l5 -4 M{fx-28} 24 Q{fx-31} 32 {fx-27} 40 M{fx+28} 24 Q{fx+31} 32 {fx+27} 40'),dk(sk,.3),3,.8);L(c,pth(f'M{fx-18} -52 Q{fx} -57 {fx+18} -52'),dk(sk,.28),3,.7)
    if mood in('cry','touched'):[F(c,pth(f'M{fx+sx*30} 10 C{fx+sx*30-9} 24 {fx+sx*30-6} 34 {fx+sx*30} 34 C{fx+sx*30+6} 34 {fx+sx*30+9} 24 {fx+sx*30} 10 Z'),'#5CC4FF') for sx in(-1,1)]
    if glasses:[c.drawCircle(fx+sx*ew,ey,20.5,S(INK,5)) for sx in(-1,1)];L(c,pth(f'M{fx-3} {ey-2} L{fx+3} {ey-2} M{fx-ew-20} {ey-3} L-50 {ey-7} M{fx+ew+20} {ey-3} L50 {ey-7}'),INK,5)
    # front hair
    if hair=='short':shade(c,pth(f'M-56 -14 C-62 -84 -34 -98 4 -98 C46 -98 62 -70 56 -14 C52 -26 48 -36 42 -46 C{20+fx} -38 {-10+fx} -42 {-24+fx*.6} -58 C-36 -48 -50 -34 -56 -14 Z'),hc,.2)
    elif hair=='side':shade(c,pth(f'M-56 -10 C-66 -84 -36 -106 10 -102 C56 -100 66 -62 55 -10 C52 -26 50 -38 44 -48 C16 -40 -14 -46 -34 -62 C-40 -46 -52 -34 -56 -10 Z'),hc,.2)
    elif hair in('long','bob','pony','bun'):shade(c,pth(f'M-58 2 C-68 -78 -36 -98 0 -98 C40 -98 68 -78 58 2 C54 -24 46 -42 {18+fx} -62 C{0+fx*.5} -44 -34 -34 -46 -28 C-52 -20 -54 -12 -58 2 Z'),hc,.2)
    elif hair=='curly':
        q=skia.Path()
        for i,(a,b,r) in enumerate(((-50,-32,20),(-46,-58,23),(-26,-78,25),(2,-86,26),(30,-78,25),(47,-56,23),(51,-30,19),(-20,-58,20),(8,-62,22),(30,-56,18))):q=skia.Op(q,circ(a,b,r),skia.PathOp.kUnion_PathOp)
        shade(c,q,hc,.16)
    elif hair=='bald':
        for sx in(-1,1):F(c,pth(f'M{sx*44} -36 C{sx*62} -34 {sx*62} -2 {sx*52} 6 C{sx*50} -8 {sx*48} -22 {sx*44} -36 Z'),hc)
    elif hair=='hijab':
        r=skia.Op(pth('M-74 -14 C-80 -108 80 -108 74 -14 C78 34 74 74 40 96 C14 108 -14 108 -40 96 C-74 74 -78 34 -74 -14 Z'),pth('M-44 -14 C-46 -62 -26 -68 0 -68 C26 -68 46 -62 44 -14 C44 24 34 48 0 66 C-34 48 -44 24 -44 -14 Z'),skia.PathOp.kDifference_PathOp);shade(c,r,hc,.14)
    elif hair=='spiky':shade(c,pth(f'M-56 -8 C-64 -60 -58 -80 -44 -92 L-34 -112 L-20 -98 L-4 -120 L10 -101 L30 -116 L38 -96 L56 -98 L55 -76 C62 -54 58 -28 55 -10 C52 -28 48 -40 40 -48 L{24+fx} -36 L{8+fx} -50 L{-10+fx} -36 L-26 -52 C-40 -44 -50 -28 -56 -8 Z'),hc,.2)
    if hat=='cap':shade(c,pth('M-60 -36 C-62 -104 62 -104 60 -36 Q0 -54 -60 -36 Z'),'#E3172B',.2);F(c,pth(f'M{-44+f*24} -44 Q{f*50} -66 {44+f*42} -40 Q{f*50} -34 {-44+f*24} -44 Z'),'#A80F20')
    if hat=='chef':F(c,rrp(-46,-106,92,48,8),'#E4E8F2');q=skia.Path();[q.addPath(circ(a,b,r)) for a,b,r in((-32,-122,28),(0,-136,32),(32,-122,28))];q=skia.Op(q,rrp(-46,-124,92,40,4),skia.PathOp.kUnion_PathOp);F(c,q,'#FFFFFF')
    if hat=='hard':shade(c,pth('M-60 -34 C-62 -106 62 -106 60 -34 Z'),'#FFC21A',.2);F(c,rrp(-70,-42,140,13,6),'#E09A00');F(c,rrp(-9,-100,18,60,7),'#FFE07A')
    if mood in('worry','panic','strain'):
        X=-f*62;F(c,pth(f'M{X} -66 C{X-13} -46 {X-10} -32 {X} -32 C{X+10} -32 {X+13} -46 {X} -66 Z'),'#5CC4FF');F(c,circ(X-3,-41,2.6,4),'#FFFFFF',.8)
    if mood in('mad','strain') and not hat:L(c,pth(f'M{-f*30-9} -58 l7 7 l-7 7 M{-f*30+11} -58 l-7 7 l7 7'),'#D3122A',4.2)
    c.restore()
CAST=dict(
 joy=dict(hair='bun',seed=1,t=dict(jaw=7,face=1.05,lash=1,ear='#FFD60A',lip='#C2263A',mole=1),build=1.10),
 dan=dict(hair='short',seed=2,t=dict(jaw=12,face=1.08,nose=2,stache=1,bw=9,stub=1),build=1.24),
 migs=dict(hair='spiky',seed=1,t=dict(nose=1,freck=1),build=.88),
 lola=dict(hair='bun',hc='#D9D4CC',seed=0,t=dict(old=1,nose=1,ear='#FFFFFF',lash=1,jaw=4),glasses=True,build=1.04),
 lolo=dict(hair='bald',hc='#EDE6DA',seed=2,t=dict(old=1,nose=2,stache='#EDE6DA'),build=1.02),
 tess=dict(hair='bob',seed=3,t=dict(lash=1,ear='#19C0A0',lip='#C2263A',nose=0,bw=6),build=.94),
 aya=dict(hair='pony',seed=0,t=dict(lash=1,freck=1,nose=1),build=.92),
 jun=dict(hair='curly',seed=4,t=dict(nose=2,bw=8,jaw=4),build=1.0),
 noor=dict(hair='hijab',hc='#8A4DFF',seed=0,t=dict(lash=1,lip='#C2263A',nose=1),build=1.0),
 ben=dict(hair='side',seed=0,t=dict(jaw=3,nose=0,bw=8),build=.96),
 lea=dict(hair='long',seed=0,t=dict(lash=1,ear='#FFD60A',lip='#D6455A',nose=1,mole=1),build=.95),
 boy=dict(hair='short',seed=1,t=dict(nose=1,jaw=-2,face=.98),build=.95))
AUTO={'bun':'joy','bob':'tess','pony':'aya','curly':'jun','hijab':'noor','side':'ben','long':'lea','short':'boy','bald':'lolo'}
def man(c,x,y,s=1.,f=1,look=(0,0),mood='happy',hair=None,hc=None,sk=None,top='#FF6B4A',pants='#27366B',shoe='#FFFFFF',L_=None,R_=None,lb=-1,rb=1,lh='rest',rh='rest',legs=None,lean=0,tilt=0,sleeve='short',apron=None,skirt=None,glasses=None,beard=None,hat=None,pattern=None,coat=None,front='both',sit=False,shadow=True,la=None,ra=None,held=None,seed=None,tie=None,collar=True,who=None,wear=None,build=None,t=None,up=0,crouch=0,belly=None,over=None,le=None,re_=None):
    """standing person, y = ground. L_/R_ hand targets relative to the shoulder in body units (screen left / right). f facing. who = CAST name, wear = tee polo ringer pocket stripe hoodie sando blazer dress, up = shoulders raised, crouch = knees bent"""
    who=who or AUTO.get(hair or 'short','boy');K=CAST[who];hair=hair or K['hair'];seed=K['seed'] if seed is None else seed;hc=hc or K.get('hc','#2A1B1A');glasses=K.get('glasses',False) if glasses is None else glasses;tr=dict(K['t'],**(t or {}));build=build or K['build']
    if hc in('#D9D4CC','#EDE6DA'):tr.setdefault('old',1)
    wear=wear or {'joy':'tee','dan':'polo','migs':'hoodie','lola':'tee','lolo':'polo','tess':'blouse','aya':'ringer','jun':'stripe','noor':'plain','ben':'polo','lea':'blouse','boy':'pocket'}[who]
    if apron or pattern or tie or coat:wear='plain' if wear not in('polo','ringer') or pattern or tie or coat else wear
    sk=sk or SK[seed%5];c.save();c.translate(x,y);c.scale(s,s)
    if not tilt and not held:tilt=f*(-3 if seed%2 else 3)
    if shadow and not sit:F(c,circ(14,4,120,15),INK,.18)
    B=build;hb=.5+.5*B;hipy=-330+crouch;hw=30*hb;hp=[(-hw,hipy),(hw,hipy)];SY=-560+crouch-up;sx_=66*(.35+.65*B);sh=[(-sx_+lean,SY),(sx_+lean,SY)];hx=lean*1.25;ft=legs or [(-42,-30),(42,-30)]
    if sit:hipy=-190;hp=[(-hw,hipy),(hw,hipy)];SY=-420-up;sh=[(-sx_+lean,SY),(sx_+lean,SY)];ft=legs or [(96*f-26,-30),(96*f+34,-30)]
    order=[0,1] if f>0 else [1,0];shorts=wear in('sando',) or tr.get('shorts')
    for i in order:
        LL=162 if sit else max(150,math.hypot(ft[i][0]-hp[i][0],ft[i][1]-hp[i][1])/2+.35);j,e=ik(hp[i],ft[i],LL,LL,(-1 if f>0 else 1));far=i==order[0];sc=pants if not skirt else sk
        p=limb((hp[i],j,e),(76*hb,58*hb,42) if not skirt else(56,44,32))
        if shorts and not skirt:
            shade(c,limb((hp[i],j,e),(62,46,32)),dk(sk,.10) if far else sk,.18);q=tuple(j[k]+(e[k]-j[k])*.10 for k in(0,1));m=tuple((hp[i][k]+j[k])/2 for k in(0,1));c.save();c.clipRect(RC(-300,-900,600,900+q[1]+4));shade(c,limb((hp[i],m,q),(80*hb,80*hb,80*hb)),dk(sc,.12) if far else sc,.18);c.restore();F(c,rrp(q[0]-39*hb,q[1]-8,78*hb,12,4),lt(sc,.14))
        else:shade(c,p,dk(sc,.12) if far else sc,.18)
        X,Y=e[0],e[1]+16
        if shorts:F(c,pth(f'M{X-20*f} {Y-18} L{X+16*f} {Y-18} C{X+28*f} {Y-10} {X+56*f} {Y-8} {X+58*f} {Y+6} L{X-22*f} {Y+6} Z'),dk(sk,.06));F(c,rrp(min(X-26*f,X+63*f),Y+5,89,10,4),'#1557FF' if top!='#1557FF' else '#E3172B');L(c,pth(f'M{X+8*f} {Y+4} Q{X+22*f} {Y-14} {X+38*f} {Y+2}'),'#1557FF' if top!='#1557FF' else '#E3172B',6)
        else:
            F(c,pth(f'M{X-23*f} {Y-16} L{X+18*f} {Y-16} C{X+30*f} {Y-10} {X+62*f} {Y-8} {X+62*f} {Y+10} L{X-25*f} {Y+10} Z'),shoe);F(c,rrp(min(X-26*f,X+63*f),Y+8,89,8,3),dk(shoe,.55) if shoe=='#FFFFFF' else dk(shoe,.4));L(c,pth(f'M{X+20*f} {Y-8} L{X+28*f} {Y-1} M{X+29*f} {Y-10+4} L{X+37*f} {Y+1}'),dk(shoe,.35),3)
            if not skirt:F(c,rrp(X-24,Y-32,48,15,5),lt(sc,.18))
    top_=SY;w=80*B;hy=top_-112+up*.75
    if hair!='spiky':head(c,hx+f*4,hy,f,sk,hair,hc,mood,look,1.08,back=True,tilt=tilt,t=tr)
    cl=coat or top;acc='#FFFFFF' if top not in('#FFFFFF',) else '#E3172B'
    def arm(i):
        """one rule for every arm: upper arm 120, forearm 108, always. The elbow goes down and out, never into the chest. Reports what it had to correct."""
        U_,F_=120,108;T=(L_,R_)[i];kind=(lh,rh)[i];sd=1 if i==1 else -1;a=(sh[i][0],sh[i][1]+28);O=(sh[i][0],SY+8);T=T or((-30-8*B,226) if i==0 else(30+8*B,226));t_=(O[0]+T[0],O[1]+T[1]);dx,dy=t_[0]-a[0],t_[1]-a[1];D=math.hypot(dx,dy) or 1
        k=min(1.06,max(1,D/(U_+F_-3)));u_,f_=U_*k,F_*k;mx=u_+f_-3;mn=46;d=max(mn,min(D,mx));e=(a[0]+dx/D*d,a[1]+dy/D*d);an0=math.atan2(dy,dx);A=math.acos(max(-1,min(1,(u_*u_+d*d-f_*f_)/(2*u_*d))));js=[(a[0]+u_*cos(an0+q*A),a[1]+u_*sin(an0+q*A)) for q in(-1,1)];q_=(le,re_)[i]
        j=min(js,key=lambda p:math.hypot(p[0]-O[0]-q_[0],p[1]-O[1]-q_[1])) if q_ else max(js,key=lambda p:sd*(p[0]-a[0])+.8*(p[1]-a[1]))
        an=math.degrees(math.atan2(e[1]-j[1],e[0]-j[0]));aa=(la,ra)[i]
        if kind=='thumb' and aa is None:aa=-12 if i else 192
        wr=0 if aa is None else (aa-an+180)%360-180
        if kind not in('thumb',) and abs(wr)>62:aa=an+math.copysign(62,wr)
        AUD.append((who,'LR'[i],round(D-mx) if D>mx+4 else 0,round(wr)))
        sq=skia.Path(limb((a,j,e),(60*hb,50*hb,38)));sq.offset(8,12);c.save();c.clipPath(TP[0],True);F(c,sq,INK,.15);c.restore()
        short=sleeve=='short' and wear not in('hoodie','blouse');v=(j[0]-a[0],j[1]-a[1]);vx,vy=v[0]/u_,v[1]/u_
        def crease(p,col):
            """thin line that separates the arm from the shirt, only where they overlap"""
            c.save();c.clipPath(TP[0],True);w=skia.Path();w.addRect(skia.Rect(-900,-1200,900,100));w=skia.Op(w,circ(a[0],a[1]-6,40*hb),skia.PathOp.kDifference_PathOp);c.clipPath(w,True);L(c,p,col,4);c.restore()
        if short:
            bare=limb((a,j,e),(44*hb,40*hb,29));F(c,bare,sk)
            if wear!='sando':
                h=.60*u_;hx_,hy_=a[0]+vx*h,a[1]+vy*h;m=(a[0]+vx*h*.5,a[1]+vy*h*.5);far=(a[0]+vx*(h+40),a[1]+vy*(h+40));cut=poly([(hx_-vy*90-vx*200,hy_+vx*90-vy*200),(hx_-vy*90,hy_+vx*90),(hx_+vy*90,hy_-vx*90),(hx_+vy*90-vx*200,hy_-vx*90-vy*200)])
                c.save();c.clipPath(bare,True);sd_=skia.Path(cut);sd_.offset(vx*13,vy*13);c.clipPath(sd_,True);F(c,bare,dk(sk,.26));c.restore()
                sl=skia.Op(limb((a,m,far),(58*hb,62*hb,70*hb)),cut,skia.PathOp.kIntersect_PathOp);F(c,sl,cl);c.save();c.clipPath(sl,True);z=1 if vy>=0 else -1;F(c,poly([(a[0]+14*hb,a[1]-60),(a[0]+200,a[1]-60),(hx_+200,hy_+90),(hx_+(16*hb if abs(vy)>.4 else 0),hy_+90)]) if abs(vy)>.55 else poly([(a[0]-200,max(a[1],m[1])+12*hb),(a[0]+200,max(a[1],m[1])+12*hb),(a[0]+200,a[1]+300),(a[0]-200,a[1]+300)]),dk(cl,.16));c.restore()
                crease(sl,dk(cl,.30));wd=34*hb;co=acc if wear in('ringer','stripe') else dk(cl,.24);c.save();c.clipPath(sl,True);L(c,pth(f'M{hx_-vx*5-vy*wd*1.3} {hy_-vy*5+vx*wd*1.3} L{hx_-vx*5+vy*wd*1.3} {hy_-vy*5-vx*wd*1.3}'),co,10 if wear in('ringer','stripe','polo') else 6);c.restore()
        else:
            p=limb((a,j,e),(58*hb,50*hb,40));F(c,p,cl);c.save();c.clipPath(p,True);q=skia.Path(limb((a,j,e),(58*hb,50*hb,40)));q.offset(-9*hb,-10*hb);F(c,skia.Op(p,q,skia.PathOp.kDifference_PathOp),dk(cl,.16));c.restore();crease(p,dk(cl,.30))
            w=(e[0]-j[0],e[1]-j[1]);D2=math.hypot(*w) or 1;nx,ny=-w[1]/D2*19,w[0]/D2*19;L(c,pth(f'M{e[0]+nx} {e[1]+ny} L{e[0]-nx} {e[1]-ny}'),dk(cl,.24) if wear!='blouse' else lt(cl,.4),12)
        hand(c,(e[0],e[1]),aa if aa is not None else an,kind,sk,sd)
    b=hipy+(26 if not skirt else -10);by=(B-1)*70*f if B>1.05 else 0;R=w+max(0,by);Lx=w+max(0,-by);SW=sx_+28*hb
    T_=pth(f'M{-32+lean} {top_-26} C{-60+lean} {top_-20} {-SW+14+lean} {top_-12} {-SW+lean} {top_+30} C{-SW+10+lean*.8} {top_+90} {-Lx+4+lean*.3} {top_+150} {-Lx+2} {b-60} L{-w+4} {b} Q0 {b+13} {w-4} {b} L{R-2} {b-60} C{R-4+lean*.3} {top_+150} {SW-10+lean*.8} {top_+90} {SW+lean} {top_+30} C{SW-14+lean} {top_-12} {60+lean} {top_-20} {32+lean} {top_-26} Q{lean} {top_-4} {-32+lean} {top_-26} Z')
    TP=[T_];fr=1 if front=='R' else 0
    if front!='both':arm(1-fr)
    if skirt:shade(c,pth(f'M{-w+8} {b-10} L{w-8} {b-10} C{w+16} {b+70} {w+34} {b+120} {w+36} {b+156} Q0 {b+178} {-w-36} {b+156} C{-w-34} {b+120} {-w-16} {b+70} {-w+8} {b-10} Z'),skirt,.16)
    shade(c,T_,top,.14)
    c.save();c.clipPath(T_,True)
    if pattern:pattern(c,top_,b)
    elif wear=='stripe':[F(c,rrp(-180,top_+52+i*52,360,20,0),acc,.92) for i in range(5)];F(c,poly([(w*.45,top_-40),(200,top_-40),(200,b+20),(w*.45,b+20)]),INK,.14)
    elif wear=='pocket':F(c,rrp(f*14+lean*.6 if f>0 else -58+lean*.6,top_+74,44,48,7),dk(top,.14));F(c,rrp(f*14+lean*.6 if f>0 else -58+lean*.6,top_+74,44,9,3),dk(top,.26))
    elif wear=='ringer':F(c,pth(f'M{lean-8} {top_+92} l6 -18 l6 18 l19 1 l-15 12 l5 18 l-15 -10 l-15 10 l5 -18 l-15 -12 Z'),acc)
    elif wear=='tee':F(c,rrp(-200,top_+88,400,30,0),acc,.9)
    if wear in('tee',):F(c,poly([(w*.5,top_-40),(220,top_-40),(220,b+20),(w*.5,b+20)]),INK,.10)
    if coat:
        for sx in(-1,1):shade(c,poly([(sx*24+lean,top_-40),(sx*130+lean,top_-40),(sx*150,b+30),(sx*40,b+30)]),coat,.1);F(c,poly([(sx*24+lean,top_-30),(sx*62+lean,top_-10),(sx*44+lean*.8,top_+90),(sx*30+lean*.6,top_+130)]),dk(coat,.16))
    if not apron and not coat:L(c,pth(f'M{-w} {b-12} Q0 {b+2} {w} {b-12}'),dk(top,.18),4,.7)
    c.restore()
    if wear=='hoodie':L(c,pth(f'M{lean-15} {top_-4} L{lean-17} {top_+56} M{lean+15} {top_-4} L{lean+17} {top_+48}'),'#FFFFFF',5);F(c,pth(f'M{-46+lean*.3} {b-92} L{46+lean*.3} {b-92} L62 {b-26} L-62 {b-26} Z'),dk(top,.16))
    if wear=='polo' and not apron:F(c,rrp(lean-9,top_-8,18,78,5),dk(top,.16));[F(c,circ(lean,top_+a,3.6),'#FFFFFF') for a in(18,42,62)]
    if tie:F(c,poly([(lean-11,top_-8),(lean+11,top_-8),(lean+7,top_+14),(lean+17,top_+110),(lean,top_+134),(lean-17,top_+110),(lean-7,top_+14)]),tie)
    if apron:
        A=pth(f'M{-44+lean} {top_+34} L{44+lean} {top_+34} L{54} {top_+112} L{R-4} {top_+130} L{w+4} {b+70} Q0 {b+92} {-w-4} {b+70} L{-Lx+4} {top_+130} L{-54} {top_+112} Z');shade(c,A,apron,.14);L(c,pth(f'M{-42+lean} {top_+36} L{-28+lean} {top_-20} M{42+lean} {top_+36} L{28+lean} {top_-20}'),dk(apron,.1),8);F(c,rrp(-34,top_+140,68,46,8),dk(apron,.14));L(c,pth(f'M-34 {top_+154} L34 {top_+154}'),lt(apron,.3),3)
    nx=lean*1.1;F(c,rrp(nx-22*hb,hy+44,44*hb,top_-hy-44,18),dk(sk,.2));F(c,pth(f'M{nx-26} {top_-26} Q{nx} {top_+8} {nx+26} {top_-26} L{nx+20} {top_-38} L{nx-20} {top_-38} Z'),dk(sk,.2))
    if hair!='hijab':
        if wear=='polo' or tie or coat:[F(c,poly([(nx+q*4,top_+6),(nx+q*22,top_-36),(nx+q*46,top_-22),(nx+q*34,top_+16)]),(lt(top,.35) if not tie else '#FFFFFF') if wear=='polo' or top!='#FFFFFF' else '#E4E8F2') for q in(-1,1)]
        elif wear=='hoodie':L(c,pth(f'M{nx-46} {top_-20} Q{nx} {top_+22} {nx+46} {top_-20}'),dk(top,.2),20)
        elif wear=='blouse':L(c,pth(f'M{nx-34} {top_-26} L{nx} {top_+30} L{nx+34} {top_-26}'),lt(top,.42),9)
        elif collar:L(c,pth(f'M{nx-34} {top_-26} Q{nx} {top_+4} {nx+34} {top_-26}'),acc if wear=='ringer' else dk(top,.18),9)
    head(c,hx+f*4,hy,f,sk,hair,hc,mood,look,1.08,glasses,beard,tilt,hat,t=tr)
    if held:held(c)
    arm(fr)
    if front=='both':arm(1-fr)
    if over:over(c)
    c.restore()
# ---------- 3D props, flat shaded
def iso(c,x,y,w,d,h,col,k=.5,top=None,a=1):
    """box seen from above: x,y = front bottom corner, w to the right-back, d to the left-back"""
    ux,uy=w*.87,-w*k;vx,vy=-d*.87,-d*k
    F(c,poly([(x,y),(x+ux,y+uy),(x+ux,y+uy-h),(x,y-h)]),dk(col,.30),a);F(c,poly([(x,y),(x+vx,y+vy),(x+vx,y+vy-h),(x,y-h)]),col,a);F(c,poly([(x,y-h),(x+ux,y+uy-h),(x+ux+vx,y+uy+vy-h),(x+vx,y+vy-h)]),top or lt(col,.30),a)
def block(c,x,y,w,h,col,dep=46,r=0):
    """front facing block with a top and a side"""
    F(c,poly([(x,y),(x+dep,y-dep*.7),(x+w+dep,y-dep*.7),(x+w,y)]),lt(col,.32));F(c,poly([(x+w,y),(x+w+dep,y-dep*.7),(x+w+dep,y+h-dep*.7),(x+w,y+h)]),dk(col,.28));F(c,rrp(x,y,w,h,r),col)
def disc(c,x,y,rx,ry,h,col):F(c,rrp(x-rx,y,2*rx,h,0),dk(col,.22));F(c,circ(x,y+h,rx,ry),dk(col,.22));F(c,circ(x,y,rx,ry),col)
def ext(c,s,x,y,z,col,f='AC',dx=1,dy=1,n=16,side=None,al='c',mx=1000):
    """extruded letters"""
    z=fit(s,f,z,mx)
    for i in range(n,0,-1):text(c,s,x+dx*i,y+dy*i,f,z,side or dk(col,.42),al)
    text(c,s,x,y,f,z,col,al)
def lsh(c,p,dx=520,dy=420,a=.12):
    """long flat shadow of a path"""
    q=skia.Path();n=60
    for i in range(0,n):r=skia.Path(p);r.offset(dx*i/n,dy*i/n);q.addPath(r)
    q.setFillType(skia.PathFillType.kWinding);F(c,q,INK,a)
def bgd(c,a,b=None,fl=None,hy=1230,blob=None):
    c.drawPaint(P(a))
    if blob:F(c,circ(*blob[:3]),blob[3])
    if fl:F(c,rrp(-10,hy,W+20,H-hy+20,0),fl);F(c,rrp(-10,hy,W+20,10,0),dk(fl,.12))
def dots(c,x,y,nx,ny,g,col,r=6,a=1):[c.drawCircle(x+i*g,y+j*g,r,P(col,a)) for i in range(nx) for j in range(ny)]
def board(c,x,y,w,h,col,L_,r=26,bc=None,dep=16):
    F(c,rrp(x+dep,y+dep,w,h,r),dk(col,.45));F(c,rrp(x,y,w,h,r),col)
    if bc:c.drawRRect(rr(x+12,y+12,w-24,h-24,r-8),S(bc,6))
    for s,f,z,yy,co in L_:text(c,s,x+w/2,y+yy,f,fit(s,f,z,w-60),co,'c')
def say(c,x,y,w,h,L_,tx=0,col='#FFFFFF',up=False):
    F(c,rrp(x-w/2+10,y+12,w,h,40),INK,.18);F(c,rrp(x-w/2,y,w,h,40),col);F(c,poly([(x+tx-26,y+h-6),(x+tx+26,y+h-6),(x+tx+(18 if tx>0 else -18),y+h+46)]),col)
    for s,f,z,yy,co in L_:text(c,s,x,y+yy,f,fit(s,f,z,w-60),co,'c')
def lines(st,f,z,mx,one=.84):
    """one line when it stays big, else two balanced lines"""
    if tw(st,f,z)*one<=mx:return[st]
    ws=st.split();return min(([' '.join(ws[:i]),' '.join(ws[i:])] for i in range(1,len(ws))),key=lambda q:max(tw(a,f,z) for a in q)) if len(ws)>1 else [st]
def plate(c,st,ac,an):
    L_=lines(st,'IX',96,870);z=96 if len(L_)==1 else 82;w=max(tw(a,'IX',z) for a in L_)
    if w>870:z*=870/w;w=870
    lh=z*1.08;H_=z*1.36+lh*(len(L_)-1);w+=100;x=540-w/2;y=306;K='#0A0A12'
    F(c,poly([(x+14,y+H_+14),(x+w+14,y+H_+14),(x+w+14,y+14),(x+w,y),(x,y+H_)]),K);F(c,rrp(x,y,w,H_,10),'#FFE94A')
    for i,a in enumerate(L_):text(c,a,540,y+z*.68+z*.365+i*lh,'IX',z,K,'c')
PLATE=[plate]
def wrap(fn,t,st,cp,sm=None,tc='#FFFFFF',ac='#FFD60A',an='#1B2140',to=INK):
    """title, clean yellow plate with a side, and caption pill"""
    def f(c):
        fn(c);z=fit(t,'AC',172,960);ext(c,t,540,262,z,tc,n=12,side=to)
        PLATE[0](c,st,ac,an)
        z=fit(cp,'AC',58,860);w=tw(cp,'AC',z)+70;F(c,rrp(540-w/2+8,1516+8,w,92,46),'#000000',.25);F(c,rrp(540-w/2,1516,w,92,46),INK);c.drawRRect(rr(540-w/2,1516,w,92,46),S('#FFFFFF33' if 0 else mix(INK,'#FFFFFF',.22),4));text(c,cp,540,1562+z*.36,'AC',z,'#FFFFFF','c')
        if sm:z=26;w=tw(sm,'MB',z)+40;F(c,rrp(540-w/2,1622,w,46,23),'#FFFFFF');text(c,sm,540,1654,'MB',z,INK,'c')
    return f
def save(n,fn,d='v2'):
    s=skia.Surface(W,H);c=s.getCanvas();fn(c);im=s.makeImageSnapshot();im.save(f'{HERE}/{d}/{n}.png',skia.kPNG)
    from PIL import Image;Image.open(f'{HERE}/{d}/{n}.png').convert('RGB').save(f'{HERE}/{d}/{n}.jpg',quality=92)
if __name__=='__main__':
    def t(c):
        bgd(c,'#2D6BFF',fl='#1E3FA8',hy=1330,blob=(540,900,520,'#4B84FF'))
        man(c,200,1420,.95,1,mood='happy',hair='short',top='#FF6B4A',R_=(150,-60),rb=1,rh='open',seed=1)
        man(c,540,1440,1.0,1,mood='laugh',hair='long',top='#FFC21A',skirt='#E3172B',L_=(20,150),R_=(-10,140),lh='fist',rh='fist',front='both',lb=1,rb=-1,seed=0)
        man(c,880,1420,.95,-1,mood='mad',hair='bald',hc='#D9D4CC',glasses=True,top='#FFFFFF',apron='#19A566',L_=(-120,-120),lb=-1,lh='point',seed=2)
    def t2(c):
        bgd(c,'#FFB021',fl='#E07A10',hy=1330)
        man(c,190,1420,.9,1,mood='sad',hair='hijab',hc='#7A4DFF',top='#7A4DFF',sleeve='long',seed=3)
        man(c,540,1430,.9,-1,mood='wow',hair='curly',top='#19C98B',L_=(60,-150),R_=(-60,-150),lb=-1,rb=1,front='both',seed=4)
        man(c,880,1420,.9,-1,mood='sly',hair='bun',top='#1557FF',L_=(26,120),lb=1,lh='fist',seed=1);man(c,540,700,.0001)
    save('v_a',wrap(t,'SUBOK LANG','Flat vector','Ganito ang bagong itsura.','SAMPLE'),'tc');save('v_b',t2,'tc')
