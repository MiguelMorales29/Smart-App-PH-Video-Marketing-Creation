"""voice: ties the paper scenes to the recorded voice. timing.json beside this file holds the start of every spoken word.
    w=at(5)          first line of scene 5
    w('fifty')       second (inside the scene) when "fifty" is said, a little early so the paper lands on the word. w('hindi',2) = second time
    say(c,T)         caption: the words being said, white only
    face(...)        same as in paper.py, plus: enters from below, blinks, moves a little, tag = name strip that covers the cut of the shoulders,
                     mood 'talk' opens the mouth only while the recorded voice is loud (rest = the mood in the pauses)"""
import os,json,math
import paper as PK
from paper import *
TM=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timing.json')))
CUR=[0];HOLD=[None]
def D_(n):return TM['scenes'][n-1]['dur']
def at(n):
    CUR[0]=n;S_=TM['scenes'][n-1]['spoken']
    def w(word,k=1,dt=-.12):
        h=[t for s,t in S_ if s==word]
        if len(h)<k:raise KeyError(f'scene {n}: "{word}" is not said {k} times')
        return max(0,h[k-1]+dt)
    return w
def level(n,T):
    i=int((TM['scenes'][n-1]['start']+T)*30);M=TM['mouth'];return max(M[max(0,i-1):i+2] or [0]) if 0<=i<len(M) else 0
def tagstrip(s,w,col=PAPER,ink=NAVY):
    z=fit(s,'AC',58,w-60);return once(('tag',s,int(w),col),lambda:PK.paper(w,86,col,17,lambda q:text(q,s,w/2,62 if z>50 else 58,'AC',z,ink,'c'),7,5))
def face(c,who,x,y,s=1,mood='happy',look=None,r=0,flip=False,T=0,a=0,tag=None,rest='calm',tagcol=PAPER,tagink=NAVY,enter=True,desk=None):
    n=CUR[0];t=on(T,24);e=ou(pr(t,a,.32)) if enter else 1
    if T<a:return
    y+=(1-e)*900;op=1;ph=(T+abs(h1(int(x),3))*2.1)%2.9
    if 2.72<ph<2.84:op=.05
    dy=3.5*math.sin(t*2.3+x);tl=1.6*math.sin(t*1.6+x*.7);k=T
    if mood=='talk':
        v=level(n,T)
        if v<.16:mood=rest
        else:v=clamp(v*1.05,.24,1);k=math.asin(clamp((v-.2)/.8))/9
    PK.face(c,who,x,y+dy,s,mood,look,r,flip,op,k,tl)
    if tag:put(c,tagstrip(tag,desk or 470*s+40,tagcol,tagink),x,y+318*s,r*.4+.6)
def chunks(n):
    o=[]
    for ci,w,a,b in TM['scenes'][n-1]['words']:
        if not o or o[-1][0]!=ci:o.append([ci,a,[]])
        o[-1][2].append((w,a))
    return o
def _say(c,T,n,y=1545):
    C_=chunks(n);i=max([j for j,q in enumerate(C_) if T>=q[1]-.06] or [0]);_,a,ws=C_[i]
    s=' '.join(w for w,_ in ws);z=fit(s,'AC',78,880);sp=z*.30;q=1 if i==0 and T<a else min(1,.86+.14*ou(pr(T,a-.06,.12)))
    P_=[(p,t) for w,t in ws for p in w.split(' ')];L=[tw(p,'AC',z) for p,_ in P_];TW=sum(L)+sp*(len(L)-1);W_=int(TW/30)*30+100
    c.save();c.translate(540,y);c.scale(q,q);put(c,once(('cap2',W_,int(z)),lambda:PK.paper(W_,z*1.55,'#17130F',11,None,8,5)),0,0,-.6);x=-TW/2
    for (p,t),l in zip(P_,L):text(c,p,x,z*.35,'AC',z,WHITE,a=1 if T>=t-.05 else .5);x+=l+sp
    c.restore()
def say(c,T):
    if HOLD[0] is not None:HOLD[0].append((T,CUR[0]))
    else:_say(c,T,CUR[0])
def swap(T,t,a,b):return a if T<t else b
