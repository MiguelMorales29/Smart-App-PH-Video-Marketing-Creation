"""Variant 1, the moving version. 'May water station business ka ba?', every shot tied to the recorded voice (timing.json).
python still.py 3.2 8.1 ...   looks at moments     python render.py voice.mp3 out.mp4   makes the video"""
from motion import *
from motion import _smooth,_bb
from scenes import payscreen
from PIL import Image as PI
SH=[]
def shot(t0,t1,cut='tear'):
    def f(fn):SH.append((t0,t1,fn,cut));return fn
    return f
def title(c,T,a,s1,b,s2,z1=190,y1=372,z2=130,y2=498,r=-2.5,frm='r',out=None):
    """headline plus yellow strip"""
    if out is not None and T>=out:return
    hd(c,T,a,s1,y=y1,z=z1);strip2(c,T,b,s2,540,y2,z2,r=r,frm=frm)
# --------------------------------------------------------- the shop, as one long page that can scroll
def _pil(k):return PI.open(f'{AS}/{k}.jpg').convert('RGB')
def _sk(im):return skia.Image.fromarray(np.ascontiguousarray(np.dstack([np.asarray(im),np.full(im.size[::-1],255,'u1')])),colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
def shoppage():
    def f():
        a,b,g=_pil('customer/01-home-open'),_pil('customer/02-menu'),_pil('customer/05-menu-groceries');B=PI.new('RGB',(1084,1590+1470),(227,240,254));B.paste(b.crop((0,430,1084,2020)),(0,0));B.paste(g.crop((0,548,1084,2018)),(0,1590))
        return _sk(B),_sk(b.crop((0,0,1084,430))),_sk(g.crop((0,0,1084,430))),_sk(b.crop((0,2030,1084,2216)))
    return once('shoppage',f)
def shopmenu(c,w,h,sc=0):
    """product page, scrolled by sc picture units (0 = refills, 1560 = groceries)"""
    B,h1_,h2_,nav=shoppage();k=w/1084;s=w*.145;c.save();c.clipRect(RC(0,s+430*k,w,h));c.drawImageRect(B,RC(0,s+(430-sc)*k,w,B.height()*k),LIN);c.restore()
    c.drawImageRect(h2_ if sc>1100 else h1_,RC(0,s,w,430*k),LIN);c.drawImageRect(nav,RC(0,s+2030*k,w,186*k),LIN)
def slide(c,w,h,p,A,B,d='l'):
    """screen A goes away and B comes in, p 0 to 1. l = from the right, u = from the bottom"""
    p=io(clamp(p))
    if p<1:c.save();c.translate(-w*.3*p if d=='l' else 0,0);A(c,w,h);c.restore()
    if 0<p<1:c.drawRect(RC(0,0,w,h),P('#000000',.25*p))
    if p>0:c.save();c.translate(w*(1-p) if d=='l' else 0,h*(1-p) if d=='u' else 0);c.drawRect(RC(0,0,w,h),P('#E3F0FE'));B(c,w,h);c.restore()
def toast(c,T,a,w,h,s,y=.80):
    """small black message of the phone"""
    if T<a:return
    k=spr(T,a);k_=w/400;z=19*k_;W_=tw(s,'PJ',z)+54*k_;c.save();c.translate(w/2+10*k_,h*y+(1-k)*90*k_);c.drawRRect(rr(-W_/2,-24*k_,W_,48*k_,24*k_),P('#0A1233',.94));c.drawCircle(-W_/2+24*k_,0,9*k_,P('#2BC48A'));text(c,s,10*k_,7*k_,'PJ',z,'#FFFFFF','c');c.restore()
def gal(c,T,a,w,x,y,r,frm='t',snd='boom'):
    if T>=a:inn(c,ent(T,a,frm,x,y,r),lambda c:put(c,obj('gallon',w),0,0))
    ev(a+.2,snd,.35)
def piece(c,T,a,o,x,y,r=0,frm='z',s=1,snd='pop',vol=.45,out=None,od='b'):
    if snd:ev(a+.05,snd,vol)
    inn(c,ent(T,a,frm,x,y,r,s,out,od),lambda c:put(c,o,0,0))
# ========================================================= 1  May water station business ka ba?
@shot(0,1.70)
def v01(c,T,D):
    w=said(0,1.7);wall(c,T,'blue');floor(c,1330,'#0E2FB8');hd(c,T+.3,.05,'MAY WATER');strip2(c,T+.1,.2,'STATION KA BA?',540,498,118)
    b,f=stall();cy=985;put(c,b,540,cy)
    for x in(210,870):put(c,obj('gallon',88,0),x,cy-130)
    k=osc(T,1.7);fig(c,T,'ate',540,915,.62,'talk' if .1<T<1.5 else 'happy',L=K(t=(18+16*k,330),k='open',b=-1,a=-96+15*k),R=K(t=(470,960),k='fist',b=-1,a=150),h=420)
    put(c,f,540,cy)
    for x,y,w_,r,a,f_ in((150,1235,205,-5,-.25,'l'),(930,1240,205,6,.15,'r'),(770,1290,180,-3,.36,'r')):gal(c,T,a,w_,x,y,r,f_)
# ========================================================= 2  Manual pa rin ba ang workflow mo?
def slip(i):
    def d(c):
        c.drawPath(tornrect(0,0,210,250,300+i,5,'b'),P(['#FFF6DC','#FFFFFF','#FFE3EC'][i%3]));text(c,['UTANG','ORDER','BAYAD?'][i%3],105,58,'CB',46,RED if i%3!=1 else '#1B2C8F','c');[c.drawLine(28,96+j*36,182-(j%2)*50,96+j*36,S('#1B2C8F',5,.45)) for j in range(4)]
    return once(('slip',i),lambda:bake(210,250,d,ss=1.5,g=.3,pad=40))
@shot(1.70,3.76)
def v02(c,T,D):
    wall(c,T,'red');table(c,1350);title(c,T,.0,'MANUAL',.5,'PA RIN?',215,392,142,505,-3)
    for i,(x,y,r,a) in enumerate(((175,760,-12,.35),(925,930,10,.6),(170,1010,8,.9))):piece(c,T,a,slip(i),x,y,r,'lrl'[i],snd='paper',vol=.35)
    u=on(T,15);wr=(u*2.2)%1;px=lerp(-70,150,wr);py=10*math.sin(u*34)
    def desk(q):
        q.save();q.translate(300,300);q.scale(1/.78,1/.78);q.translate(-600,-815);table(q,1120);q.save();q.translate(520,1262);q.scale(1,.60);put(q,page(880,690),0,0,-4);q.restore();put(q,pencil(),628+px*.5,1128+py,-52);q.restore()
    fig(c,T,'ate',600,815,.78,'worry',L=K(t=(182+px*.64,868+py*1.2),k='pinch',b=1,a=62,z=2,l1=200,l2=190),R=K(t=(650,690+18*osc(T,1.1)),k='offer',b=-1,a=-24+8*osc(T,1.1)),look=(-.5+.3*osc(T,.6),.9),tilt=-4+2*osc(T,1.1),held=desk,h=900);drops(c,T,455,700)
    for k in range(3):ev(.25+k*.45,'pencil',.5)
    gal(c,T,.25,170,925,1290,5,'r','pop')
# ========================================================= 3a  Sa Smart App PH,
def smicon(w):return appicon(w,'own',border=14)
@shot(3.76,5.42)
def v03(c,T,D):
    w=said(3.76,5.42);wall(c,T,'blue');rays(c,540,840,'#4B7BFF',.40,18,1500,T*14);floor(c,1400,'#0C2FC4')
    piece(c,T,w('smart')-.12,smicon(290),540,420,-4,'z',snd='win',vol=.5);hd(c,T,w('smart')+.02,'SMART APP PH',y=735,z=200,x=540,al='c',mx=940)
    strip2(c,T,w('app'),'PARA SA WATER STATION',540,825,80,r=-2)
    fig(c,T,'ate',540,1115,.66,'happy',L=K(t=(-10,420),k='open',b=-1,a=-105+10*osc(T)),R=K(t=(610,420),k='open',b=1,a=-75-10*osc(T)),look=(0,-.8),h=700)
    table(c,1440,'#0B2490','#071A6B')
# ========================================================= 3b  hindi mo na kailangang isulat ang sales mo sa notebook
@shot(5.42,8.50,'up')
def v04(c,T,D):
    w=said(5.42,8.5);wall(c,T,'red');table(c,1400);title(c,T,.02,'HINDI NA KAILANGANG',w('isulat'),'ISULAT ANG SALES',155,345,112,466,-2)
    a=w('notebook')+.12;q=pr(on(T,24),a,.5)
    if q<1:
        c.save();c.translate(-900*q**2,500*q**2-260*math.sin(q*math.pi));c.rotate(-50*q,400,960);c.scale(1-.25*q,1-.25*q);put(c,page(860,770),470,930,-4)
        cross(c,T,w('hindi')+.45,470,930,660,480,'#FF2B12',40);c.restore()
    ev(a,'page',.8);ev(a+.05,'whoosh',.5)
    done=T>a+.1;k=osc(T,1.3)
    fig(c,T,'ate',775,955,.92,'happy',L=K(t=((60,560+10*k) if not done else (30,420)),k='thumb' if not done else 'open',b=-1,a=-25 if not done else -100+12*k),R=K(t=(478,930),k='fist',b=-1,a=165),look=(-.8,.1) if not done else (-.2,0),h=900,tilt=3)
    table(c,1430)
# ========================================================= 4a  May POS
def crop2(c,key,w,r):
    """only a part r=(x,y,w,h) of a screen picture, in its place"""
    im=scr(key);k=w/im.width();s=w*.145;c.drawImageRect(im,RC(*r),RC(r[0]*k,s+r[1]*k,r[2]*k,r[3]*k),LIN)
@shot(8.50,9.80)
def v05(c,T,D):
    w=said(8.5,9.8);wall(c,T,'navy');rays(c,540,1000,'#1746F2',.45,18,1500,T*10);table(c,1500,'#0B1A55','#050D30');title(c,T,.02,'MAY',w('pos'),'POS KA NA',215,392,142,515,-3)
    e=ent(T,.05,'b',455,1095,-3);ph=455
    t1,t2=.62,.98
    def scn(c,w_,h):
        simg(c,'dashboard/01-pos-empty',w_)
        if T>t1:crop2(c,'dashboard/02-pos-2-items-390',w_,(360,625,370,500))
        if T>t2:simg(c,'dashboard/02-pos-2-items-390',w_)
    phl(c,T,e,ph,scn,top='#F8F6F1')
    if e:
        p1,p2=onph(e,ph,656,907,1100),onph(e,ph,984,1880,1100);reach(c,T,.3,[(.45,p1[0]+60,p1[1]+80,0),(t1,*p1,1),(t2,*p2,1)],'ate',-138)
    tag(c,T,.3,'owner',880,690,44,4)
# ========================================================= 4b  and sales dashboard ka na, kaya automatic na ang computation
def salescard(w,v):
    """the real sales card. The total counts up"""
    h=w*.895
    def d(c):
        c.save();c.clipRRect(rr(0,0,w,h,26),True);im=scr('dashboard/04-sales-today-card');c.drawImageRect(im,RC(0,0,967,865),RC(0,0,w,h),LIN)
        if v<4725:k=w/967;c.drawRect(RC(20*k,150*k,362*k,96*k),P('#FFFFFF'));text(c,f'₱{v:,}',36*k,229*k,'PJ',88*k,'#0A0A0A')
        c.restore()
    return lru(('scard',w,v),lambda:bake(w,h,d,ss=1.5,g=0,border=10,pad=60,blur=18,sh=.5),16)
@shot(9.80,13.60,'push')
def v06(c,T,D):
    w=said(9.8,13.6);wall(c,T,'navy');table(c,1500,'#0B1A55','#050D30');a=w('automatic')
    if T<a-.08:title(c,T,.0,'SALES',.2,'DASHBOARD',215,392,132,515,-3)
    else:title(c,T,a-.08,'AUTOMATIC',a+.22,'ANG COMPUTATION',195,378,112,498,-2.5)
    piece(c,T,.05,laptop('dashboard/06-home-desktop-full',800,(0,0,1027,616)),430,905,-3,'l',snd='whoosh',vol=.4,out=a+.05,od='l')
    q=pr(T,a+.35,w('computation')-a-.1);v=int(4725*ou(q)) if T>a+.35 else 0;v=4725 if q>=1 else v//5*5
    piece(c,T,a,salescard(640,v),395,950,-2,'r',snd='whoosh',vol=.4)
    for i in range(7):ev(a+.4+i*.11,'tick',.5)
    ev(w('computation')+.05,'cash',.75)
    fig(c,T,'ate',850,960 if T>a else 1010,.66,'shock' if a+.3<T<a+.9 else 'happy',L=K(t=(-10,640+8*osc(T)) if T>a else (80,760),k='point' if T>a else 'fist',b=1,a=195 if T>a else 20),R=K(t=(478,930),k='fist',b=-1,a=165),look=(-.9,.1),h=900);table(c,1440,'#0B1A55','#050D30')
    if T>a:
        piece(c,T,w('ang')+.0,card('dashboard/05-best-sellers-card',(0,90,1219,520),520),330,1310,2,'b',snd='paper',vol=.4)
        check(c,T,w('computation'),705,705,1.15)
    tag(c,T,.3,'owner',890,1300,42,3)
# ========================================================= 5a  I-print mo ang QR mo
def poster(w=420):
    def d(c):
        h=w*1.36;c.drawRect(RC(0,0,w,h),P('#FFFFFF'));c.drawRect(RC(w*.04,w*.04,w*.92,h-w*.08),P('#0E7CC4'));text(c,'SCAN TO ORDER',w/2,w*.22,'AC',fit('SCAN TO ORDER','AC',w*.17,w*.80),WHITE,'c');c.drawRRect(rr(w*.11,w*.29,w*.78,w*.78,w*.04),P('#FFFFFF'));SC.qrim(c,w*.14,w*.32,w*.72);text(c,'AquaLinis',w/2,w*1.24,'PJ',w*.12,YEL,'c')
    return once(('poster',w),lambda:bake(w,w*1.36,d,ss=1.8,g=.15,pad=40,blur=10))
def printer(front):
    def b(c):c.drawRRect(rr(60,0,640,120,30),P('#3A4257'));c.drawRRect(rr(110,26,540,22,10),P('#14171F'))
    def f(c):
        c.drawRRect(rr(0,0,760,250,44),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,250)],[C('#F4F6FA'),C('#C5CBD8')])));c.drawRRect(rr(90,26,580,26,12),P('#14171F'));c.drawCircle(670,150,18,P('#1FA65A'));c.drawRRect(rr(60,190,640,60,16),P('#A4ACBD'));[c.drawRRect(rr(90+i*60,128,42,42,10),P('#DDE2EC')) for i in range(3)]
    return once(('prn',front),lambda:bake(760,250 if front else 120,f if front else b,ss=1.4,g=.35,border=8 if front else 0,pad=50))
@shot(13.60,15.20)
def v07(c,T,D):
    w=said(13.6,15.2);wall(c,T,'teal');table(c,1400);title(c,T,.02,'I-PRINT',w('qr'),'ANG QR MO',215,392,142,515,-3)
    e=ent(T,-.1,'b',540,1330);k=pr(on(T,24),.12,.95);k=k if k<1 else 1;y=lerp(1290,905,io(k))+ (3*math.sin(T*60) if k<1 else 0)
    c.save();c.clipRect(RC(0,0,W,1222));put(c,poster(400),540,y,0);c.restore();put(c,printer(True),540,1322);ev(.12,'printer',.8);ev(1.05,'ding',.4)
    fig(c,T,'ate',155,1000,.50,'happy',L=K(t=(140,960),k='fist',b=1,a=20),R=K(t=(600,700),k='offer',b=-1,a=-20),look=(.9,-.1),h=900) if False else None
    tag(c,T,.35,'owner',880,1180,44,4)
# ========================================================= 5b  at idikit sa bawat galon
@shot(15.20,17.04,'push')
def v08(c,T,D):
    w=said(15.2,17.04);wall(c,T,'teal');table(c,1330);title(c,T,.0,'IDIKIT',w('bawat'),'SA BAWAT GALON',215,392,112,510,-2)
    for x,y,g,r,a in((190,1040,300,-3,-.1),(900,1040,300,3,-.05),(535,1010,440,0,-.15)):gal(c,T,a,g,x,y,r,'b',None)
    for x,y,z,r,a in((488,1118,258,-4,w('idikit')+.1),(168,1140,152,-3,w('bawat')+.06),(880,1140,152,3,w('galon')+.06)):piece(c,T,a,qrstick(z),x,y,r,'z',snd='stamp',vol=.8)
    a0=w('idikit')+.1;reach(c,T,.0,[(a0,612,1236,0),(w('bawat')+.1,246,1212,0),(w('galon')+.1,960,1212,0)],'ate',-140,1.0,kind='pinch')
    check(c,T,w('galon')+.25,735,760,1.1)
# ========================================================= 6a  Pag naubos ang tubig
def jugw(c,x,y,w,lvl,T):
    """clear empty gallon with a water level inside. lvl 1 = full"""
    o=obj('jug',w);put(c,o,x,y,-3)
    if lvl>.02:
        im=once('jugraw',lambda:skia.Image.open(f'{OBJ}/jug.png').withDefaultMipmaps());h=w*im.height()/im.width();c.save();c.translate(x,y);c.rotate(-3);c.translate(-w/2,-h/2);c.saveLayer(RC(0,0,w,h),None);c.drawImageRect(im,RC(0,0,w,h),LIN)
        top=h*(.97-.72*lvl);p=skia.Path();p.moveTo(0,h);p.lineTo(0,top)
        for i in range(21):p.lineTo(w*i/20,top+7*math.sin(i*.7+T*9))
        p.lineTo(w,h);p.close();q=skia.Path();q.addRect(RC(0,0,w,h));q=skia.Op(q,p,skia.PathOp.kDifference_PathOp);c.drawPath(q,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear));c.drawPaint(skia.Paint(Color=C('#1E8FE0',.62),BlendMode=skia.BlendMode.kSrcATop));c.restore();c.restore()
@shot(17.04,18.48)
def v09(c,T,D):
    w=said(17.04,18.48);wall(c,T,'orange');table(c,1380);title(c,T,.0,'NAUBOS NA',w('ang'),'ANG TUBIG?',195,378,138,505,-3)
    jugw(c,300,1040,470,1-io(pr(T,.1,.8)),T);piece(c,T,-.5,qrstick(215),285,1060,-4,0,snd=None);ev(.15,'glug',.8);ev(.9,'err',.4)
    u=T>.85;fig(c,T,'girl',790,880,.88,'shock' if u else 'calm',L=K(t=(40,430) if u else (110,900),k='open' if u else 'fist',b=-1 if u else 1,a=-105 if u else 30),R=K(t=(560,430) if u else (490,900),k='open' if u else 'fist',b=1 if u else -1,a=-75 if u else 150),look=(-.9,.5),h=900);table(c,1440)
    tag(c,T,.3,'customer',860,1292,42,-3)
# ========================================================= 6b  scan lang, order na.
def camview(c,w,h,T):
    """phone camera on the sticker"""
    c.drawRect(RC(0,0,w,h),P('#0B1A2E'));c.save();c.clipRect(RC(0,h*.10,w,h*.72));z=1.06+.02*math.sin(T*3);put(c,obj('jug',w*1.55,0),w*.5,h*.47,-3,z,lift=0);c.drawRect(RC(0,0,w,h),P('#0A1233',.10));put(c,qrstick(215),w*.5,h*.45,-3,w/215*.60*z,lift=0);c.restore()
    x,y=w*.5,h*.45;r=w*.36
    for sx in(-1,1):
        for sy in(-1,1):X,Y=x+sx*r,y+sy*r*1.18;p=skia.Path();p.moveTo(X-sx*w*.12,Y);p.lineTo(X,Y);p.lineTo(X,Y-sy*w*.12);c.drawPath(p,S(YEL,w*.022))
    ly=y+r*1.1*math.sin(T*8);c.drawRect(RC(x-r,ly-30,2*r,30),P('#FFD60A',.18));c.drawLine(x-r,ly,x+r,ly,S(YEL,6));c.drawCircle(w/2,h*.91,w*.085,S('#FFFFFF',w*.014));c.drawCircle(w/2,h*.91,w*.062,P('#FFFFFF'))
@shot(18.48,20.34,'push')
def v10(c,T,D):
    w=said(18.48,20.34);wall(c,T,'orange');table(c,1400);o=w('order')
    if T<o-.05:title(c,T,.0,'SCAN',.18,'LANG',230,400,160,520,-3)
    else:title(c,T,o-.05,'ORDER',w('na'),'NA!',230,400,160,520,-3)
    put(c,obj('jug',380),215,1060,-4);put(c,qrstick(178),205,1070,-5);ev(.42,'shutter',.6)
    e=ent(T,-.2,'b',690,1095,4);ph=455;t=.50;o2=o+.12
    def scn(c,w_,h):slide(c,w_,h,pr(T,t,.26),lambda c,w_,h:camview(c,w_,h,T),lambda c,w_,h:(shopmenu(c,w_,h,0),toast(c,T,o2+.05,w_,h,'5-Gallon Refill added')),'u')
    phl(c,T,e,ph,scn,ink='#FFFFFF' if T<t+.1 else NAVY,hold=dict(who='girl',s=1.05,low=.24))
    if e:p=onph(e,ph,463,1178);reach(c,T,t+.28,[(o2-.3,p[0]-40,p[1]+90,0),(o2,*p,1)],'girl',-55,.95);ev(t,'slide',.5);ev(o2+.1,'pop',.5)
    tag(c,T,.3,'customer',880,1390,42,3) if False else None
# ========================================================= 7  Hindi na need tumawag ng customers mo every time na mag-oorder.
@shot(20.34,24.24)
def v11(c,T,D):
    w=said(20.34,24.24);wall(c,T,'blue');b=w('every')-.05;table(c,1400)
    if T<b:
        title(c,T,.02,'HINDI NA NEED',w('tumawag'),'TUMAWAG',185,372,150,500,-3)
        k=T<w('tumawag')+.3;c.save();c.translate(330,1050);c.rotate(4*osc(T,7,4) if k else 0);put(c,oldphone(),0,0,-4,1.02);c.restore();ringing(c,T,0,330,1010,290) if k else None
        for i in range(3):ev(.05+i*.36,'ring',.5)
        cross(c,T,w('tumawag')+.12,330,1050,470,420,YEL,44)
        u=T>w('customers')-.1;fig(c,T,'girl',820,880,.82,'happy' if u else 'worry',L=K(t=(95,830) if u else (150,430),k='thumb' if u else 'fist',b=1 if u else -1,a=-20 if u else -70),R=K(t=(490,930),k='fist',b=-1,a=160),look=(-.9,.3),h=900);table(c,1440);tag(c,T,.4,'customer',850,1292,42,-3)
    else:
        title(c,T,b,'SA PHONE LANG,',w('mag-oorder')-.05,'ORDER NA',180,368,146,495,-3);U=T-b
        e=ent(U,0,'b',430,1085,-4);ph=450;t1=.55;t2=1.12;ev(b,'whoosh',.4)
        fig(c,T,'girl',850,900,.70,'happy',L=K(t=(-40,790),k='fist',b=1,a=180),R=K(t=(560,470),k='open',b=1,a=-80+12*osc(T)),look=(-.9,.5),h=900);table(c,1440)
        def scn(c,w_,h):slide(c,w_,h,pr(U,t1+.05,.24),lambda c,w_,h:shopmenu(c,w_,h,0),lambda c,w_,h:(simg(c,'customer/03-item-5-gallon-refill',w_),toast(c,U,t2+.08,w_,h,'Added to cart')),'u')
        phl(c,T,e,ph,scn,hold=dict(who='girl',s=.95,arm=False,low=.27))
        if e:p1,p2=onph(e,ph,300,820),onph(e,ph,694,2125);reach(c,T,b+.2,[(b+.3,p1[0]+70,p1[1]+70,0),(b+t1,*p1,1),(b+t2,*p2,1)],'girl',-128,.9) if False else taps(c,U,[(t1,*p1),(t2,*p2)],b)
        tag(c,T,b+.25,'customer',880,1292,42,-3)
def taps(c,U,L,b):
    """only the touch rings (the hand that holds the phone taps with its thumb)"""
    for t,x,y in L:
        ev(b+t,'tap',.7);q=pr(U,t-.06,.42)
        if 0<q<1:c.drawCircle(x,y,20+80*ou(q),P('#0E7CC4',.25*(1-q)));c.drawCircle(x,y,20+80*ou(q),S('#FFFFFF',12*(1-q)+1,1-q));c.drawCircle(x,y,20+80*ou(q),S('#0E7CC4',6*(1-q)+1,1-q))
# ========================================================= 8  Pwede rin nilang i-install ang water station mo as an app.
@shot(24.24,27.62)
def v12(c,T,D):
    w=said(24.24,27.62);wall(c,T,'purple');rays(c,430,1080,'#FFFFFF',.07,16,1500,T*9);table(c,1560,'#4A1DAE','#33118A');title(c,T,.02,'I-INSTALL NILA',w('as'),'AS AN APP',180,362,142,490,-3)
    e=ent(T,.0,'b',420,1090,-4);ph=455;t1=w('i-install')+.25;t2=t1+.55;g=w('station')
    def hm(c,w_,h):
        home()(c,w_,h)
        if T<g+.05:k=w_/400;c.drawRRect(rr((25+3*94-8)*k,(92+112-8)*k,84*k,112*k,16*k),P('#1470C8'))      # the icon is not there yet
    def scn(c,w_,h):slide(c,w_,h,pr(T,t2,.28),lambda c,w_,h:simg(c,'customer/12-get-the-app',w_,120*io(pr(T,.5,.5))),hm,'u')
    phl(c,T,e,ph,scn,ink='#FFFFFF' if T>t2+.15 else NAVY)
    if e:p=onph(e,ph,420,690-120);reach(c,T,.45,[(t1-.3,p[0]+90,p[1]+90,0),(t1,*p,1)],'girl',-132,out=t1+.35)
    ev(t2,'slide',.5);k=pr(T,g,.3);X,Y=onph(e or(0,0,0,1),ph,0,0);ev(g,'spark',.5);ev(w('as')+.05,'win',.35)
    if T>=g:
        ic=appicon(300,border=14);s=spr(T,g);piece(c,T,g,ic,800,900,7+3*math.sin(T*3),'p',snd=None);piece(c,T,g+.15,lab('AquaLinis',52,WHITE,'#0A1233',7,'PJ'),790,1100,4,'b',snd='paper',vol=.3);confetti(c,T,g+.05,800,900,26,520,3)
    tag(c,T,.3,'customer',195,655,42,-4)
# ========================================================= 9  Naka-save na ang address nila, kaya isang tap lang ang next order.
def address():
    def ad(q):
        q.drawPath(pp._path('M74 50 C104 50 124 72 124 98 C124 134 92 152 74 186 C56 152 24 134 24 98 C24 72 44 50 74 50 Z'),P('#D9281E'));q.drawCircle(74,98,19,P(WHITE));text(q,'Naka-save na',150,78,'PJ',34,NAVY,a=.75);text(q,'12 Sampaguita St.',150,136,'PJ',52,NAVY);text(q,'Blue gate',150,186,'PJ',34,NAVY,a=.75)
    return once('addr',lambda:paper(640,230,'#FFEFC2',31,ad,9,6,ss=1.6,g=.3))
def again(ok):
    def bt(q):q.drawRRect(rr(0,0,600,180,60),P('#0E9F6E' if ok else '#0E7CC4'));text(q,'Order placed!' if ok else 'Order again',300,118,'PJ',76 if not ok else 70,WHITE,'c')
    return once(('oa',ok),lambda:bake(600,180,bt,ss=1.7,g=.12,border=12,pad=50))
@shot(27.62,31.92)
def v13(c,T,D):
    w=said(27.62,31.92);a=w('isang')-.05;wall(c,T,'teal');table(c,1420,'#00574E','#003F39')
    if T<a:title(c,T,.02,'NAKA-SAVE NA',w('address')-.05,'ANG ADDRESS',195,375,132,500,-3)
    else:title(c,T,a,'ISANG TAP',w('next'),'NEXT ORDER NA',215,390,118,512,-2)
    e=ent(T,.0,'l',320,1095,-5);ph=445;phl(c,T,e,ph,lambda c,w_,h:simg(c,'customer/04-saved-address',w_,0))
    piece(c,T,.35,address(),690,770,3,'r',snd='paper');check(c,T,w('address')+.1,985,672,1)
    tp=w('tap')+.1;ok=T>tp+.03;d=.94 if abs(T-tp)<.07 else 1;piece(c,T,a,again(ok),690,985,-2,'p',d,snd='pop')
    gal(c,T,w('next'),200,945,1265,6,'r');reach(c,T,a+.1,[(tp-.3,800,1120,0),(tp,725,1018,1)],'girl',-118,out=w('order')+.15);ev(tp+.08,'win',.5);confetti(c,T,tp+.08,700,1000,30,620,5)
    tag(c,T,.4,'customer',190,655,42,-4)
# ========================================================= 10  Flexible din ang payment. GCash, Maya, bank transfer, or COD.
@shot(31.92,37.42)
def v14(c,T,D):
    w=said(31.92,37.42);wall(c,T,'blue');table(c,1560,'#0C2FC4','#08218F');title(c,T,.02,'FLEXIBLE',w('payment')-.1,'ANG PAYMENT',210,382,128,508,-3)
    A=[w('gcash'),w('maya'),w('bank'),w('cod')];sel=max([i for i,a in enumerate(A) if T>=a] or [0]);e=ent(T,.0,'b',540,1105);ph=440
    phl(c,T,e,ph,lambda c,w_,h:payscreen(c,w_,h,sel))
    for i,(n,col,ink,x,y,r,sd) in enumerate((('GCash','#0E5FD8',WHITE,190,790,-8,151),('Maya','#0B9E5E',WHITE,890,810,7,155),('Bank|transfer','#FF7A1A',NAVY,190,1190,6,159),('COD',YEL,NAVY,890,1190,-7,163))):
        a=A[i];piece(c,T,a,ticket(n,col,ink,sd,350,212),x,y,r,'z',1.06 if T<a+.5 else 1,snd='coin',vol=.6)
        if T>=a:y_=(206+i*82+35)*ph/400-ph*2.1/2+1105;q=pr(T,a,.4);q<1 and (c.drawCircle(540+(344-200)*ph/400,y_,14+60*ou(q),S('#0E7CC4',8*(1-q)+1,1-q)))
        ev(a,'tap',.6)
    check(c,T,w('cod')+.38,540,1330,1.2) if False else None;tag(c,T,.4,'customer',540,620,40,0)
# ========================================================= 11  Diretso sa 'yo ang bayad, at ise-send lang nila ang receipt.
@shot(37.42,41.06)
def v15(c,T,D):
    w=said(37.42,41.06);b=w('ise-send')-.1;wall(c,T,'red')
    if T<b:title(c,T,.02,'DIRETSO SA ’YO',w('ang'),'ANG BAYAD',180,362,146,490,-3)
    else:title(c,T,b,'ISE-SEND LANG',w('receipt')-.05,'ANG RECEIPT',185,365,128,490,-3)
    r=w('receipt');got=T>r+.15;k=osc(T,1.3)
    fig(c,T,'ate',800,870,.84,'happy',h=1100,L=K(t=(85,820+10*k),k='offer',b=1,a=-28),R=K(t=(560,820-10*k) if not got else (560,430),k='offer' if not got else 'thumb',b=-1 if not got else 1,a=-20 if not got else 205),look=(-.8,.3));table(c,1440)
    e=ent(T,.0,'l',260,1075,-6);ph=430;phl(c,T,e,ph,lambda c,w_,h:simg(c,'customer/08-order-placed-send-receipt',w_,0))
    for i in range(9):                                            # coins fly from the phone to the owner
        a=w('yo')-.15+i*.13;q=pr(on(T,24),a,.55);ev(a+.5,'coin',.35) if i%2==0 else None
        if 0<q<1:x=lerp(330,800+40*h1(i,2),q);y=lerp(950,1180,q)-430*math.sin(q*math.pi)*(.8+.2*h1(i,4));put(c,coin('₱',104),x,y,q*300)
    if T>w('bayad'):piece(c,T,w('bayad'),lab('₱280',70,YEL,'#0A0A0A',23),800,1165,-3,'z',snd='cash',vol=.5,out=b+.1)
    if T>b:
        q=io(pr(T,b+.35,r-b-.25));put(c,resibo(),lerp(300,640,q),lerp(1000,1090,q)-260*math.sin(q*math.pi),-8+16*q,lerp(.55,.95,q));ev(b+.35,'whoosh',.5);ev(r+.1,'win',.4);check(c,T,r+.12,790,905,.9)
    tag(c,T,.4,'customer',215,650,42,-4);tag(c,T,.6,'owner',905,1292,42,3)
# ========================================================= 12  May bagong order? May notification ka agad.
@shot(41.06,44.05)
def v16(c,T,D):
    w=said(41.06,44.05);b=w('notification')-.25;wall(c,T,'orange')
    if T<b:title(c,T,.02,'MAY BAGONG',w('order')-.05,'ORDER?',200,378,160,510,-3)
    else:title(c,T,b,'MAY ALERT',w('agad')-.1,'KA AGAD',215,388,150,515,-3)
    n=T>b+.15;k=osc(T,1.4);fig(c,T,'ate',815,845,.74,('shock' if T<b+.8 else 'happy') if n else 'happy',h=1100,L=K(t=(40,430) if n else (120,880),k='open' if n else 'fist',b=-1 if n else 1,a=(-105+8*k) if n else 25),R=K(t=(560,430) if n else (480,930),k='open' if n else 'fist',b=1 if n else -1,a=(-75-8*k) if n else 160),look=(-.8,.6 if n else -.2));table(c,1440)
    e=ent(T,.0,'l',320,1095,-4);ph=450;bz=10 if b<T<b+.5 or w('agad')<T<w('agad')+.4 else 0;phl(c,T,e,ph,lock('11:45'),ink='#FFFFFF',t='',buzz=bz)
    piece(c,T,b,alert('New order #022 · ₱120','Joy · Delivery. Open Orders to accept it.','own',900),545,1105,-2,'t',snd='notif',vol=.9);ev(b+.02,'buzz',.6)
    a=w('agad');piece(c,T,a,alert('Payment photo to check · #022','Open the order to see it.','own',860),520,1285,1.5,'t',snd='notif',vol=.7)
    c.save();c.translate(600,690);c.rotate((16*osc(T,4,8)*math.exp(-(T-b)*1.1)) if T>b else 0);piece(c,T,b+.05,bell(),0,0,-10,'z',.66,snd='ding',vol=.5);c.restore();tag(c,T,.4,'owner',880,700 if False else 640,44,4) if False else tag(c,T,.4,'owner',200,655,42,-4) if T<b else None
# ========================================================= 13  On the way na ang delivery? Makikita rin 'yan ng customers mo.
def wheelspin(c,x,y,r,T):
    for a in range(6):g=a*1.0472-T*13;c.drawLine(x,y,x+r*.58*cos(g),y+r*.58*sin(g),S('#DFE3EA',7))
def rider2(c,T,x,y,s):
    """Kuya on the motorcycle. The wheels turn, the body bounces on the road"""
    b=3*math.sin(on(T,20)*26);c.save();c.translate(x,y);c.scale(s,s);c.save();c.translate(0,b*.5);put(c,moto(),0,0)
    for wx in(110,610):
        X,Y=wx-360,410-255;c.drawCircle(X,Y,92*.55,P('#5A6070'));wheelspin(c,X,Y,92,T);c.drawCircle(X,Y,92*.16,P('#14171F'))
    c.restore();c.save();c.translate(0,b)
    put(c,obj('gallon',170,6),262,-225,4+.6*b);put(c,obj('gallon',170,6),392,-215,7+.5*b)
    def rack(q):q.drawRRect(rr(0,0,330,26,8),P('#3A4050'));q.drawLine(14,-90,14,10,S('#3A4050',14));q.drawLine(316,-90,316,10,S('#3A4050',14));q.drawLine(14,-70,316,-70,S('#3A4050',12))
    put(c,once('rack',lambda:bake(330,26,rack,ss=1.5,g=.3,pad=110)),322,-66,2)
    def leg(q):
        for dx,co in((26,'#142052'),(0,'#22337A')):
            p=limbp((430+dx,150),(215+dx,190),(262+dx,372),112,92,70);q.drawPath(p,P(co));_smooth(q,p,_bb(p),'#0A0F2A',None,a=.4);q.drawPath(pp._path(f'M{218+dx} 360 L{300+dx} 356 L{304+dx} 404 L{176+dx} 410 C{164+dx} 388 {196+dx} 376 {218+dx} 360 Z'),P('#FFFDF6' if dx==0 else '#CFCABF'))
    put(c,once('leg',lambda:bake(620,460,leg,ss=1.4,g=.45,pad=40)),-10,35)
    fig(c,T,'kuya',52,-370,.58,'happy',L=K(t=(30,612),k='grip',b=-1,a=176,S=1,l1=130,l2=120),R=K(t=(70,655),k='grip',b=1,a=178,S=1,l1=235,l2=225),look=(-.9,.1),h=400);c.restore()
    for i in range(3):k=(on(T,15)*3+i/3)%1;c.drawCircle(330+k*150,190-k*40-i*6,10+34*k,P('#E9EDF4',.55*(1-k)))
    for i in range(4):k=(on(T,15)*2.4+i*.27)%1;c.drawLine(300+k*420,-330+i*110,300+k*420+120,-330+i*110,S(WHITE,9,.55*(1-k)))
    c.restore()
def street(c,T,v=900):
    """houses and road that go by"""
    def bld(q):
        x=0
        for i,(w,h,co) in enumerate(((220,330,'#0D6B30'),(170,250,'#0A5A28'),(250,400,'#0D6B30'),(200,290,'#0A5A28'),(240,360,'#0D6B30'),(200,270,'#0A5A28'))):
            q.drawRect(RC(x,420-h,w+2,h),P(co));q.drawPath(poly([(x-14,420-h),(x+w/2,420-h-60),(x+w+14,420-h)]),P('#094B22'))
            [q.drawRRect(rr(x+30+a*70,460-h+b*92,40,54,6),P('#FFD97A',.75)) for a in range(int((w-40)//70)) for b in range(int((h-90)//92))];x+=w
    o=once('bld2',lambda:bake(1280,420,bld,ss=1,g=.4,pad=70));t=on(T,24);x=(t*v*.35)%1280
    for i in(-1,0):put(c,o,640+x+i*1280,1110,lift=0)
    put(c,o,640+x-2*1280+1280*2 if x<0 else 640+x+1280,1110,lift=0)
    c.drawPath(tornrect(-60,1290,W+160,700,77,9,'t'),P(PAPER));c.drawPath(tornrect(-60,1304,W+160,700,78,8,'t'),P('#3A3F4E'));c.drawRect(RC(0,1310,W,H-1310),pp._gp(.5))
    for i in range(-1,7):X=i*230+(t*v)%230;c.drawRRect(rr(X,1520,140,18,7),P(YEL))
@shot(44.05,47.82)
def v17(c,T,D):
    w=said(44.05,47.82);b=w('makikita')-.25;wall(c,T,'green');street(c,T)
    if T<b:title(c,T,.02,'ON THE WAY NA',w('delivery')-.05,'ANG DELIVERY',190,372,124,498,-2.5)
    else:title(c,T,b,'KITA RIN',w('customers')-.05,'NG CUSTOMERS MO',215,390,106,512,-2)
    k=io(pr(T,b,.45));x=lerp(lerp(1500,500,ou(pr(T,0,.7))),735,k);s=lerp(1.08,.86,k);rider2(c,T,x,lerp(1130,1190,k),s);ev(0,'motor',.55);ev(.55,'beep',.4)
    e=ent(T,b,'l',265,1095,-5);ph=440;phl(c,T,e,ph,lambda c,w_,h:simg(c,'customer/09-order-on-the-way',w_,0))
    piece(c,T,b+.3,card('customer/09-order-on-the-way',(36,178,1012,300),600,24),355,845,-3,'z',snd='notif',vol=.6);tag(c,T,b+.35,'customer',205,690,42,-4) if T>=b else None
# ========================================================= 14a  Gusto mo pang palakihin ang benta mo?
def chart(c,T,a):
    def bgp(q):q.drawPath(tornrect(0,0,760,700,401,8),P('#FFFFFF'));[q.drawLine(60,120+i*110,710,120+i*110,S('#DCE6F5',4)) for i in range(5)];q.drawLine(60,620,710,620,S(NAVY,8));text(q,'BENTA',60,86,'AC',70,NAVY)
    piece(c,T,a,once('chart',lambda:bake(760,700,bgp,ss=1.4,g=.3,pad=60)),420,960,-2,'l',snd='paper');e=ent(T,a,'l',420,960,-2)
    def go(c):
        c.translate(-380,-350)
        for i,v in enumerate((120,170,160,250,330,460)):
            q=spr(T,a+.35+i*.11,1.8,9);h=v*q;c.drawRRect(rr(80+i*92,620-h,68,max(0,h),10),P('#FFC400' if i==5 else '#1746F2'));ev(a+.35+i*.11,'pop2',.3)
        k=pr(T,a+.95,.45)
        if k>0:p=skia.Path();p.moveTo(90,470);p.cubicTo(270,430,400,340,590,110);c.drawPath(p,S('#E8331A',18,1,PathEffect=skia.TrimPathEffect.Make(0,max(.001,io(k)))));k>=1 and [c.drawLine(590,110,590+70*cos(z),110+70*sin(z),S('#E8331A',18)) for z in(2.75,1.75)]
    inn(c,e,go)
@shot(47.82,49.96)
def v18(c,T,D):
    w=said(47.82,49.96);wall(c,T,'sky');table(c,1400);title(c,T,.02,'PALAKIHIN',w('benta')-.3,'ANG BENTA MO',200,378,126,502,-2.5);chart(c,T,.1)
    k=osc(T,1.2);fig(c,T,'ate',885,930,.72,'happy',L=K(t=(40,470+12*k),k='thumb',b=-1,a=-30),R=K(t=(480,930),k='fist',b=-1,a=160),look=(-.9,.1),h=900);table(c,1440)
# ========================================================= 14b  Gawin mong tindahan ang water station mo. Tube ice, bigas, itlog, pati homemade leche flan,
@shot(49.96,56.60)
def v19(c,T,D):
    w=said(49.96,56.6);a=w('tindahan');wall(c,T,'purple');rays(c,540,1000,'#FFFFFF',.06,18,1500,T*7);floor(c,1400,'#4A1DAE');title(c,T,.02,'GAWIN MONG',a-.05,'TINDAHAN',195,372,150,498,-3)
    cy=1018;n=T>=a;b,f=stall(980,800,'TUBIG + TINDAHAN' if n else 'WATER STATION','#0E7CC4' if n else '#FF4A22');z=1 if not n else lerp(1.06,1,ou(pr(T,a,.3)));ev(a,'boom',.6);ev(a+.02,'spark',.4)
    c.save();c.translate(540,cy);c.scale(z,z);c.translate(-540,-cy);put(c,b,540,cy)
    for x in(150,930):put(c,obj('gallon',74,0),x,cy-122)
    A=[w('tube'),w('bigas'),w('itlog'),w('leche')-.12];g=max([i for i,q in enumerate(A) if T>=q] or [-1]);k=osc(T,1.5)
    fig(c,T,'ate',540,885,.56,'happy' if T>a+.5 or T<a else 'shock',L=K(t=(20,420+10*k),k='thumb' if g<0 else 'open',b=-1,a=-30 if g<0 else -100+12*k),R=K(t=(570,400),k='open',b=1,a=-75-12*k),look=(0,0) if g<0 else ((-.9,.7),(-.5,.8),(.5,.8),(.9,.7))[g],h=420);put(c,f,540,cy);c.restore()
    for (n_,w_,x,y,r,t_),q in zip((('ice',250,175,1120,-3,'Tube ice'),('bigas',176,405,1110,2,'Bigas'),('itlog',300,655,1160,-2,'Itlog'),('flan',270,905,1160,3,'Leche flan')),A):
        hop=-26*abs(math.sin(pr(T,q+.34,.3)*math.pi)) if T>q else 0;piece(c,T,q,obj(n_,w_),x,y+hop,r,'t',snd='boom',vol=.4);piece(c,T,q+.16,lab(t_,38,YEL,'#0A0A0A',9),x,1288,r,'b',snd='pop',vol=.4)
    if T<A[0]:
        for x,w_ in((150,190),(930,190)):put(c,obj('gallon',w_),x,1240,0)
# ========================================================= 14c  pwede mong idagdag sa menu mo anytime.
def prods(c,w_,h,T,a):
    """the real product list. The three new products slide in and their switch turns on"""
    k=w_/1084;s=w_*.145;im=scr('dashboard/09-products-with-groceries');dy=520;c.drawRect(RC(0,0,w_,h),P('#F8F6F1'));c.drawImageRect(im,RC(0,132+dy,1084,1990-132-dy),RC(0,s+132*k,w_,(1990-132-dy)*k),LIN);c.drawImageRect(im,RC(0,0,1084,132),RC(0,s,w_,132*k),LIN);c.drawImageRect(im,RC(0,1992,1084,224),RC(0,s+1992*k,w_,224*k),LIN)
    for i,y in enumerate((1275,1435,1597)):
        q=pr(T,a+i*.34,.22)
        if q<1:c.drawRect(RC(70*k,s+(y-dy)*k,960*k,146*k),P('#FFFFFF'));c.save();c.clipRect(RC(70*k,s+(y-dy)*k,960*k,146*k));q>0 and c.drawImageRect(im,RC(70,y,960,146),RC((70+900*(1-ou(q)))*k,s+(y-dy)*k,960*k,146*k),LIN);c.restore()
@shot(56.60,59.24)
def v20(c,T,D):
    w=said(56.6,59.24);wall(c,T,'red');table(c,1560,'#C9330F','#9A2408');title(c,T,.02,'IDAGDAG MO',w('menu')-.05,'SA MENU ANYTIME',200,378,112,502,-2.5);e=ent(T,.0,'b',420,1095,-3);ph=455;a=w('idagdag')
    phl(c,T,e,ph,lambda c,w_,h:prods(c,w_,h,T,a),top='#F8F6F1')
    for i,(n_,w_,y) in enumerate((('bigas',150,820),('itlog',240,1040),('flan',220,1230))):
        q=a+i*.34;piece(c,T,q-.1,obj(n_,w_),875,y,[5,-4,3][i],'r',snd='pop',vol=.5);ev(q+.2,'on',.7);check(c,T,q+.22,985,y-70,.62,snd=None)
    tag(c,T,.35,'owner',200,655,44,-4)
# ========================================================= 15  Kaya sa isang delivery, mas marami silang mabibili sa 'yo.
@shot(59.24,62.80)
def v21(c,T,D):
    w=said(59.24,62.8);wall(c,T,'sky');table(c,1400);title(c,T,.02,'ISANG DELIVERY,',w('marami')-.1,'MAS MARAMING BENTA',175,362,98,485,-2);A=[.35,.75,w('mas'),w('marami')+.2]
    def crate(q):
        for (n_,w_,x,y,r),a in zip((('gallon',165,390,725,5),('bigas',165,205,735,-5),('ice',150,296,712,0),('itlog',290,290,772,-2)),A):
            ev(a+.05,'pop',.5);ev(a+.1,'boom',.3);T>=a and put(q,obj(n_,w_,5),x,y+290*(1-spr(T,a,1.9,8)),r)
        def box_(b):b.drawRect(RC(0,0,560,230),P('#C98F52'));b.drawRect(RC(0,0,560,36),P('#DDA769'));b.drawRRect(rr(190,92,180,80,10),P(PAPER));text(b,'AquaLinis',280,146,'PJ',34,'#0E7CC4','c');[b.drawLine(0,y,560,y,S('#8A5427',3,.35)) for y in(80,190)]
        put(q,once('box',lambda:bake(560,230,box_,ss=1.5,g=.45,border=8,pad=50)),290,900)
    hit=sum(6*math.exp(-(T-a-.3)*9)*math.cos((T-a-.3)*30) for a in A if T>a+.3);m='happy'
    c.save();c.translate(0,hit);fig(c,T,'kuya',745,800,.88,m,h=1100,L=K(t=(-10,930),k='',b=1,a=70),R=K(t=(590,930),k='',b=-1,a=110),held=crate,look=(-.3,.7) if T<A[3]+.5 else (0,0),
        after=lambda q:(arm(q,'kuya',(112,612),(-10,905),'grip',1,1,60),arm(q,'kuya',(488,612),(600,905),'grip',-1,-1,120)));c.restore();table(c,1430)
    e=ent(T,.0,'l',235,1030,-5);ph=400;sc=lerp(0,1605,io(pr(T,.5,.9)));phl(c,T,e,ph,lambda c,w_,h:shopmenu(c,w_,h,sc))
    t=w('mabibili');e and taps(c,T,[(w('mas')+.05,*onph(e,ph,463,1131)),(w('marami')+.25,*onph(e,ph,951,1131)),(t,*onph(e,ph,463,1787))],0)
    piece(c,T,t,lab('+₱510',70,YEL,'#0A0A0A',27),870,1292,-4,'z',snd='cash',vol=.7);tag(c,T,.4,'customer',195,612,42,-4)
# ========================================================= 16a  Para bumalik ang customers mo, may digital stamp card ka rin.
@shot(62.80,66.56)
def v22(c,T,D):
    w=said(62.8,66.56);b=w('digital')-.1;wall(c,T,'blue');table(c,1400)
    if T<b:title(c,T,.02,'PARA BUMALIK',w('customers')-.05,'ANG CUSTOMERS MO',195,375,100,500,-2)
    else:title(c,T,b,'MAY DIGITAL',w('card')-.15,'STAMP CARD',205,382,140,508,-3)
    e=ent(T,w('may')-.15,'l',340,1100,-4);ph=450;S3=[b+.5+i*.28 for i in range(3)];k=osc(T,1.4)
    kx=lerp(1250,820,ou(pr(T,.1,.6)))-0;bob=-abs(10*math.sin(T*9)) if T<.8 else 0
    fig(c,T,'girl',kx if e else lerp(1250,540,ou(pr(T,.1,.6))),900+bob,.80,'happy',L=K(t=(60,830),k='grip',b=1,a=120) if not e else K(t=(-20,620),k='point',b=1,a=190),R=K(t=(570,420),k='open',b=1,a=-78+12*k),look=(-.8,.2) if e else(0,0),h=1000) if e or T>=.1 else None
    if not e:x=lerp(1250,540,ou(pr(T,.1,.6)));put(c,obj('gallon',190),x-190,1255+bob,-3)
    table(c,1440)
    def scn(c,w_,h):
        simg(c,'customer/10-stamp-card-empty' if T<S3[0]-.15 else 'customer/11-stamp-card-3-of-10',w_);K_=w_/1084
        if T>=S3[0]-.15:
            for i,a in enumerate(S3):
                x,y=((912+i*46.5)-875)*4.285*K_,w_*.145+(803-634)*4.285*K_
                if T<a:c.drawCircle(x,y,56*K_,P('#DCEBFA'));text(c,str(i+1),x,y+13*K_,'PJ',36*K_,NAVY,'c')
                else:q=pr(T,a,.35);q<1 and c.drawCircle(x,y,(56+120*ou(q))*K_,S('#0E7CC4',8*(1-q)+1,1-q))
    phl(c,T,e,ph,scn)
    for a in S3:ev(a,'stamp',.9)
    tag(c,T,.6,'customer',880,1292,42,-3)
# ========================================================= 16b  Every order, may stamp. Pag napuno, may free tube ice.
@shot(66.56,70.80)
def v23(c,T,D):
    w=said(66.56,70.8);b=w('free')-.1;wall(c,T,'blue');table(c,1400);A=[w('every'),w('order'),w('may')-.02,w('stamp')-.1,w('stamp')+.14,w('stamp')+.34,w('stamp')+.52,w('pag')-.05,w('napuno')]
    if T<w('pag')-.1:title(c,T,.02,'EVERY ORDER',w('stamp')-.1,'MAY STAMP',190,372,142,498,-3)
    else:title(c,T,w('pag')-.1,'PAG NAPUNO,',b,'FREE TUBE ICE',200,378,122,504,-2.5)
    n=sum(T>=a for a in A);sh=sum(math.exp(-(T-a)*16) for a in A if T>=a);X,Y=540,880;put(c,stampcard(n),X+4*sh,Y+6*sh,-3+.5*sh)
    i=min(n,8);P_=[(X-450+110+j%5*170,Y-280+252+j//5*190) for j in range(9)]
    if T<w('napuno')+.35:                                         # the stamper hops from box to box
        nx=P_[i] if n<9 else P_[8];pv=P_[max(0,min(n,9)-1)];ta=A[i] if n<9 else 99;tb=A[n-1] if n else 0;q=clamp((T-tb-.04)/max(.05,ta-tb-.08)) if n<9 else 0;x,y=(lerp(pv[0],nx[0],io(q)),lerp(pv[1],nx[1],io(q))) if n else nx;up=-90*math.sin(clamp(q)*math.pi) if n else -140*(1-pr(T,-.1,.2))
        inn(c,ent(T,-.2,'t',x+8,y-72+up,5),lambda c:put(c,stamper(),0,0));reach(c,T,-.3,[(0,x+30,y-96+up,0)],'ate',-166,.9,side=-1,kind='grip')
    for a in A:ev(a,'stamp',1.)
    full=T>=w('napuno');fig(c,T,'girl',215,1215,.50,'shock' if b<T<b+.7 else 'happy',L=K(t=(40,440),k='open',b=-1,a=-105-8*osc(T)),R=K(t=(560,440),k='open',b=1,a=-75+8*osc(T)),look=(.8,-.5),h=900);table(c,1440)
    full and check(c,T,w('napuno')+.1,930,660,1.)
    ev(b,'win',.8);ev(b+.02,'boom',.6);confetti(c,T,b+.05,700,1000,46,820,8);piece(c,T,b-.05,obj('ice',430),730,1150,4,'t',snd=None)
# ========================================================= 17a  Pwede mo rin silang i-notify:
@shot(70.80,72.60)
def v24(c,T,D):
    w=said(70.8,72.6);wall(c,T,'purple');table(c,1560,'#4A1DAE','#33118A');title(c,T,.02,'I-NOTIFY MO',w('silang')-.05,'ANG SUKI MO',195,375,136,502,-3);e=ent(T,.0,'b',440,1095,-3);ph=455;t=w('i-notify')+.25;im='dashboard/13-write-suki-message'
    def scn(c,w_,h):
        simg(c,im,w_);k=w_/1100;s=w_*.145;q=pr(T,.25,t-.5);full='Isang tap lang ang order. Ihahatid namin sa inyo.'
        if q<1:c.drawRect(RC(55*k,s+1510*k,1000*k,60*k),P('#FFFFFF'));m=full[:int(len(full)*q)];text(c,m,62*k,s+1552*k,'PJM' if False else 'PJ',39*k,'#1A1A1A');c.drawRect(RC((70+tw(m,'PJ',39))*k,s+1516*k,4*k,46*k),P('#1746F2'))
    phl(c,T,e,ph,scn,top='#F8F6F1')
    for i in range(5):ev(.3+i*.17,'key',.5)
    if e:p=onph(e,ph,550,2100,1100);reach(c,T,.6,[(t-.3,p[0]+80,p[1]-120,0),(t,*p,1)],'ate',-128)
    ev(t+.08,'whoosh',.6);tag(c,T,.3,'owner',880,690,44,4)
# ========================================================= 17b  "Suki, paubos na ba ang tubig niyo?"
def window():
    def win(q):q.drawRect(RC(0,0,420,420),P(PAPER));q.drawRect(RC(20,20,380,380),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,20),skia.Point(0,400)],[C('#FFB65C'),C('#FFE3A8')])));q.drawCircle(290,290,70,P('#FFF3C9'));q.drawRect(RC(200,20,20,380),P(PAPER));q.drawRect(RC(20,200,380,20),P(PAPER));q.drawPath(pp._path('M0 -10 L150 -10 C140 120 80 220 0 260 Z'),P('#1746F2'));q.drawPath(pp._path('M420 -10 L270 -10 C280 120 340 220 420 260 Z'),P('#1746F2'))
    return once('win',lambda:bake(420,420,win,ss=1.3,g=.4,pad=50))
@shot(72.60,74.80,'push')
def v25(c,T,D):
    w=said(72.6,74.8);wall(c,T,'red');put(c,window(),830,800);table(c,1300);title(c,T,.0,'PAUBOS NA BA',w('tubig')-.1,'ANG TUBIG NIYO?',190,372,112,498,-2);n=T>.12
    jugw(c,185,1020,330,.16,T);a=w('tubig');fig(c,T,'girl',845,880,.70,'shock' if T<.7 else 'happy',L=K(t=(60,880),k='fist',b=1,a=30) if T<a else K(t=(40,440),k='thumb',b=-1,a=-25),R=K(t=(540,920),k='fist',b=-1,a=150),look=(-.8,.7),h=700);table(c,1400)
    e=ent(T,-.3,'b',480,1100,-3);phl(c,T,e,435,lock('4:08',cols=('#0B5E96','#1C9BE0','#A8ECFF')),ink='#FFFFFF',t='',buzz=10 if .05<T<.5 else 0);ev(.06,'buzz',.6)
    piece(c,T,.06,alert('Suki, paubos na ba ang tubig niyo?','Isang tap lang ang order. Ihahatid namin sa inyo.','aq',930,46),540,1080,-1.5,'t',snd='notif',vol=.9)
    tag(c,T,.3,'customer',200,690,42,-4)
# ========================================================= 18  For only 399 a month, may POS ka na, plus sarili mong website at app.
@shot(74.80,81.00)
def v26(c,T,D):
    w=said(74.8,81.0);wall(c,T,'navy');rays(c,540,560,'#2A5BFF',.38,18,1700,T*12);a=w('399')-.1;table(c,1440,'#0B1A55','#050D30');b=w('pos')-.15
    shake(c,T,[a+.15],12);hd(c,T,.02,'FOR ONLY',y=352,z=170)
    o=once('399',lambda:paper(880,330,YEL,6,lambda q:text(q,'₱399',440,262,'AC',330,'#0A0A0A','c'),10,7,ss=1.5,g=.3,pad=60));big=1.0;k=io(pr(T,b-.1,.4))
    inn(c,ent(T,a,'z',540,lerp(720,560,k),-3,lerp(1.1,1,k)),lambda c:put(c,o,0,0));ev(a+.08,'boom',.9);ev(a+.1,'cash',.9)
    confetti(c,T,a+.1,540,760,44,880,11)
    if T<b:fig(c,T,'ate',540,1180,.62,'shock' if T>a else 'happy',L=K(t=(20,420),k='open',b=-1,a=-105),R=K(t=(580,420),k='open',b=1,a=-75),look=(0,-.9),h=800);table(c,1440,'#0B1A55','#050D30')
    piece(c,T,b,laptop('dashboard/06-home-desktop-full',690,(0,0,1027,616)),400,1060,-3,'l',snd='whoosh')
    piece(c,T,w('pos')+.05,lab('POS',74,YEL,'#0A0A0A',31),190,860,-5,'z');t=w('website')
    e=ent(T,t-.45,'r',850,1115,5);ph=335;sc=lerp(0,900,io(pr(T,t+.1,1.3)));phl(c,T,e,ph,lambda c,w_,h:shopmenu(c,w_,h,sc));ev(t-.4,'whoosh',.5)
    piece(c,T,w('month')-.15,lab('A MONTH',66,WHITE,'#0A0A0A',12),lerp(760,790,k),lerp(960,752,k),4,'r',snd='paper');
    piece(c,T,t,lab('WEBSITE',58,YEL,'#0A0A0A',33),800,1262,-4,'z');piece(c,T,w('app'),appicon(200,border=12),500,1160,-7,'p',snd='win',vol=.5);piece(c,T,w('app')+.1,lab('APP',58,YEL,'#0A0A0A',35),400,1268,4,'z',snd=None)
# ========================================================= 19a  Gusto mo ng ganitong system para sa water station mo?
@shot(81.00,83.90)
def v27(c,T,D):
    w=said(81.0,83.9);wall(c,T,'teal');rays(c,540,980,'#FFFFFF',.06,18,1500,T*8);table(c,1420);title(c,T,.02,'GUSTO MO NG',w('ganitong')-.05,'GANITONG SYSTEM?',200,378,104,500,-2)
    piece(c,T,.1,laptop('dashboard/06-home-desktop-full',560,(0,0,1027,616)),300,1000,-5,'l',snd='whoosh',vol=.4);e=ent(T,.35,'r',855,985,6);phl(c,T,e,330,lambda c,w_,h:shopmenu(c,w_,h,lerp(0,1605,io(pr(T,.8,1.4)))))
    k=osc(T,1.3);fig(c,T,'ate',560,930,.72,'happy',L=K(t=(-30,760+10*k),k='offer',b=1,a=198),R=K(t=(630,760-10*k),k='offer',b=-1,a=-18),look=(0,0),h=900);table(c,1440)
    gal(c,T,w('water'),190,165,1290,-4);gal(c,T,w('station'),190,905,1290,5);tag(c,T,.5,'owner',200,790,40,-4);tag(c,T,.7,'customer',880,1375 if False else 655,40,4)
# ========================================================= 19b  I-comment ang SMART APP o i-message kami, at ipapakita namin kung paano.
def combox(T,a):
    s='SMART APP';n=int(len(s)*pr(T,a,.75));m=s[:n];blink=int(T*3)%2==0
    def d(q):
        q.drawRRect(rr(0,0,900,170,85),P('#FFFFFF'));q.drawCircle(88,85,52,P('#CFE0FF'));icon(q,'customer',88,88,58,'#1746F2');m and text(q,m,166,112,'AEB',74,'#0A0A0A')
        if not m:text(q,'Write a comment',166,106,'PJ',50,'#9AA3B5')
        blink and q.drawRect(RC(170+(tw(m,'AEB',74) if m else -14),44,7,82),P('#1746F2'));q.drawCircle(812,85,56,P('#1746F2'));q.drawPath(poly([(792,56),(792,114),(842,85)]),P('#FFFFFF'))
    return lru(('cmb',n,blink),lambda:bake(900,170,d,ss=1.7,g=0,border=11,pad=60,blur=18,sh=.5),24)
@shot(83.90,88.90)
def v28(c,T,D):
    w=said(83.9,88.9);wall(c,T,'blue');rays(c,540,1000,'#FFFFFF',.08,18,1500,T*8);b=w('i-message')-.15;table(c,1420,'#0C2FC4','#08218F');g=w('ipapakita')-.1
    title(c,T,.02,'I-COMMENT ANG',w('smart')-.15,'SMART APP',172,354,152,484,-2);a=w('smart')-.1;s_=a+.85
    k=osc(T,1.4);u=T>s_;fig(c,T,'ate',360 if T<g else 300,850,.84,'happy',L=K(t=(60,830),k='fist',b=1,a=20),R=K(t=(560,430),k='thumb' if T<g else 'point',b=1,a=205 if T<g else -20) if T<g else K(t=(650,640+8*k),k='offer',b=-1,a=-20),look=(.5,.5),h=1000);table(c,1440,'#0C2FC4','#08218F')
    e=ent(T,.05,'r',790,930,5,out=g,od='r');phl(c,T,e,350,lambda c,w_,h:simg(c,'customer/01-home-open',w_)) if e else None
    if T>=g:
        for i,(key,x,y,r,q) in enumerate((('dashboard/02-pos-2-items-390',640,875,-5,0),('customer/01-home-open',865,905,6,.3))):e=ent(T,g+q,'r',x,y,r);ev(g+q+.05,'whoosh',.4);phl(c,T,e,262,lambda c,w_,h,key=key:simg(c,key,w_),top='#F8F6F1' if i==0 else '#E3F0FE')
    piece(c,T,.15,combox(T,a),540,1215,-2,'b',.94 if abs(T-s_)<.07 else 1,snd='pop')
    for i in range(6):ev(a+i*.12,'key',.6)
    ev(s_,'click',.8);ev(s_+.05,'whoosh',.4)
    def msg(q):q.drawRRect(rr(0,0,560,150,70),P('#0A1233'));q.drawCircle(80,75,46,P(YEL));q.drawPath(pp._path('M80 46 C102 46 116 58 116 74 C116 92 102 102 80 102 L60 114 L62 98 C50 92 44 84 44 74 C44 58 58 46 80 46 Z'),P('#0A1233'));text(q,'i-message kami',148,92,'PJ',48,WHITE)
    piece(c,T,b,once('msg',lambda:bake(560,150,msg,ss=1.7,g=0,border=10,pad=50,blur=16)),690,1040,3,'z',snd='pop',vol=.6,out=g+.0,od='r')
# ========================================================= 19c  May 7 days Free Trial, para makita mo muna ang website at app mo bago ka magbayad.
def badge():
    def tr(q):q.drawCircle(300,300,300,P(WHITE));q.drawCircle(300,300,276,P('#E8331A'));[q.drawCircle(300+252*cos(i*.2618),300+252*sin(i*.2618),7,P(YEL)) for i in range(24)];text(q,'7',300,268,'AC',250,YEL,'c');text(q,'DAYS',300,372,'AC',112,WHITE,'c');text(q,'FREE TRIAL',300,454,'AC',82,YEL,'c')
    return once('badge7',lambda:bake(600,600,tr,ss=1.6,g=.3,pad=60))
@shot(88.90,96.00)
def v29(c,T,D):
    w=said(88.9,96);a=w('7')-.1;b=w('makita')-.25;z=w('bago')-.1;end=94.85-88.9;wall(c,T,'navy');rays(c,540,900,'#2A5BFF',.38,18,1700,T*10);table(c,1440,'#0B1A55','#050D30')
    if T<b:title(c,T,.02,'MAY 7 DAYS',w('free')-.05,'FREE TRIAL',205,382,146,508,-3)
    elif T<z:title(c,T,b,'MAKITA MO MUNA',w('website')-.1,'WEBSITE AT APP MO',182,366,98,488,-2)
    elif T<end:title(c,T,z,'BAGO KA',w('magbayad')-.05,'MAGBAYAD',215,390,142,515,-3)
    else:title(c,T,end,'I-COMMENT ANG',end+.12,'SMART APP',172,354,152,484,-2)
    k=io(pr(T,b-.05,.4));B=(lerp(725,190,k),lerp(905,735,k),lerp(.92,.42,k));ev(a+.05,'boom',.7);ev(a+.08,'win',.5);confetti(c,T,a+.1,540,900,40,820,15)
    o=T>=end
    piece(c,T,b+.05,laptop('dashboard/06-home-desktop-full',640,(0,0,1027,616)),380,1010,-4,'l',snd='whoosh',vol=.4);t=w('website')
    e=ent(T,t-.35,'r',820,1040,5);phl(c,T,e,370,lambda c,w_,h:shopmenu(c,w_,h,lerp(0,1605,io(pr(T,t+.1,1.5)))));ev(t-.3,'whoosh',.5)
    piece(c,T,w('app'),appicon(200,border=12),470,1250,-7,'p',snd='pop',out=end-.1)
    if T>=z and not o:piece(c,T,z+.1,lab('TINGNAN MUNA',58,WHITE,'#0A0A0A',37),330,780,-3,'z',snd=None) if False else None
    k=osc(T,1.5)
    if T<b:fig(c,T,'ate',275,1000,.70,'happy',L=K(t=(20,430),k='open',b=-1,a=-102+12*k),R=K(t=(600,700+8*k),k='offer',b=-1,a=-24),look=(.9,-.2),h=800);table(c,1440,'#0B1A55','#050D30')
    inn(c,ent(T,a,'z',B[0],B[1],-8+3*math.sin(T*2.5),B[2]),lambda c:put(c,badge(),0,0))
    if o:piece(c,T,end+.1,combox(9,0),540,1225,-2,'b',snd='pop');ev(end+.25,'win',.5)
