"""checks every arm in the film: a wrist that bends more than 50 degrees or an elbow higher than the shoulder is listed. python audit.py"""
import film as M,kitv1 as Q
from kitv1 import *
S_={};cur=[0]
def chk(c,T,who,x,y,s,mood='happy',L=None,R=None,**k):
    for n,a,sh in(('L',L,(112,612)),('R',R,(488,612))):
        if not a or not a.get('k'):continue
        el,wr=ik(sh,a['t'],a.get('l1',235),a.get('l2',215),a['b']);fa=math.degrees(math.atan2(wr[1]-el[1],wr[0]-el[0]));b=abs((a.get('a',fa)-fa+180)%360-180);miss=math.hypot(wr[0]-a['t'][0],wr[1]-a['t'][1]);S_[(M.SH.index(cur[0])+1,who,n,a['k'])]=max(S_.get((M.SH.index(cur[0])+1,who,n,a['k']),(0,0,0,0)),(round(b),round(sh[1]-el[1]),round(miss),round(cur[0][0]+T,2)))
M.fig=chk;z=skia.Surface(8,8).getCanvas();z.scale(.01,.01)
for q in M.SH:
    cur[0]=q;D=q[1]-q[0]
    for k in(.1,.3,.5,.7,.9):q[2](z,D*k,D)
for k,(b,up,ms,t) in S_.items():print('BAD ' if b>50 or up>40 else 'ok  ','shot',k[0],*k[1:],'wrist',b,'elbow over shoulder',up,'reach miss',ms,'at',t)
