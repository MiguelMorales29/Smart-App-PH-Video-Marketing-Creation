"""Still pictures in the same looks: posters, carousel slides and stories. Register with @im_(name,h), export with save(name)."""
from scenes import *
import mk
PW,PH_=1080,1350
OUT={}
def im_(name,h=1350):
    """register a still picture"""
    def d(fn):OUT[name]=(fn,h);return fn
    return d
def save(name,k=1.,d='img'):
    fn,h=OUT[name];z=skia.Surface(int(W*k),int(h*k));c=z.getCanvas();c.scale(k,k);mk.H=h if h!=1350 else 1920;fn(c);mk.H=1920;os.makedirs(d,exist_ok=True);open(f'{d}/{name}.png','wb').write(bytes(z.makeImageSnapshot().encodeToData()));kill()
U=9.
def bg(c,s,t=3.):s['bg'](c,t)
def ti(c,s,L,y,z,**k):return title(c,U,s,L,y,z,snd=False,mode=k.pop('mode','pop'),**k)
def cd(c,sp,x,y,w,rot=0,rx=0,ry=0,sh=34,z=0):
    c.save();plane(c,x,y,rx,ry,rot,1,z);im=src(sp);h=w*im.height()/im.width();shade_(c,-w/2+4,-h/2+4,w-8,h-8,w*.03+14,sh,sh*.8,.42);c.drawImageRect(im,skia.Rect.MakeWH(im.width(),im.height()),RC(-w/2,-h/2,w,h),LIN if im.width()>w*1.4 else CUB,skia.Paint(AntiAlias=True));c.restore();return h
def dv(c,sp,x,y,w,rx=0,ry=0,rz=0):c.save();plane(c,x,y,rx,ry,rz);dev(c,src(sp,U),w);c.restore()
def win(c,sp,x,y,w,h,reg,r=34,mark=None,s=None):
    """a window onto one part of a real screen. reg=(cx%,cy%,width%)"""
    im=src(sp);sx,sy,sw,sh=region(im,*reg,w,h);shade_(c,x-10,y-10,w+20,h+20,r+10,36,26,.4);c.drawRRect(rr(x-10,y-10,w+20,h+20,r+10),P('#07080A'));c.save();c.clipRRect(rr(x,y,w,h,r),True);c.drawImageRect(im,RC(sx,sy,sw,sh),RC(x,y,w,h),CUB)
    if mark:
        X=lambda p:x+(p/100*im.width()-sx)/sw*w;Y=lambda p:y+(p/100*im.height()-sy)/sh*h;R=rr(X(mark[0]),Y(mark[1]),X(mark[2])-X(mark[0]),Y(mark[3])-Y(mark[1]),22);c.save();c.clipRRect(R,skia.ClipOp.kDifference,True);c.drawRect(RC(x,y,w,h),P('#050A1C',.45));c.restore();c.drawRRect(R,S((s or {}).get('acc',BLUE),8))
    c.restore()
def para(c,t,x,y,z,col,f='PJ',al='c',lh=1.32,mx=960):
    for i,l in enumerate(t.split('\n')):k=fit(l,f,z,mx);text(c,l,x,y+i*z*lh,f,k,col,al)
def price(c,x,y,z,s,al='c',col=None):
    n1=tw('₱399','AEB',z,-.05);n2=tw(' a month','MB',z*.36);x0=x-(n1+n2)/2 if al=='c' else x;text(c,'₱399',x0,y,'AEB',z,col or s['acc'],'l',-.05);text(c,' a month',x0+n1,y,'MB',z*.36,s['ink'])
def cta(c,x,y,z=46):
    a,b='Comment ','SMART APP';w=tw(a+b,'MB',z);shade_(c,x-w/2-46,y-z*1.05,w+92,z*2.1,z*1.05,18,10,.3);c.drawRRect(rr(x-w/2-46,y-z*1.05,w+92,z*2.1,z*1.05),P(WHITE));text(c,a,x-w/2,y+z*.36,'MB',z,NAVY);text(c,b,x-w/2+tw(a,'MB',z),y+z*.36,'MB',z,BLUE)
def proof2(sty,L,sf,db,kind='two',t=3.):
    """second picture of a poster: what the customer sees, what the owner holds, and the price"""
    def f(c):
        s=ST[sty];bg(c,s,t);ti(c,s,L,80,92)
        if kind=='two':
            dv(c,sf,290,760,390,0,12,-2);dv(c,db,790,760,390,0,-12,2);pill(c,'STOREFRONT',290,330,32,WHITE,NAVY,'MB',1,1,14);pill(c,'DASHBOARD',790,330,32,BLUE,WHITE,'MB',1,1,14);lin(c,0,1040,W,310,[('#000000',0),('#000000',.55)])
        else:
            LM={'ks':HL,'ta':'st/ta_L_15_menu_0.3.png','kj':'st/kj_L_02_orders_6.png','aq':'st/aq_L_01_home_9.png'};dv(c,LM.get(db[:2],HL),600,620,800,4,-6,0);dv(c,sf,250,840,300,2,14,-4);pill(c,'STOREFRONT',570,970,30,WHITE,NAVY,'MB',1,1,14);pill(c,'DASHBOARD',860,970,30,BLUE,WHITE,'MB',1,1,14);lin(c,0,1060,W,290,[('#000000',0),('#000000',.5)])
        c.drawRect(RC(0,1130,W,220),P(NAVY));w={**s,'ink':WHITE,'acc':YEL};price(c,50,1225,84,w,'l');para(c,'Storefront, dashboard, stamp card, at push. Kasama na lahat.',540,1308,30,'#C9D4F5');cta(c,815,1200,31)
    return f
