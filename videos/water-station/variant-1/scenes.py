"""Variant 1, 'May water station business ka ba?'. Locked script, torn paper look of the first Reel, improved.
python videos/water-station/variant-1/stills.py        makes the previews"""
from kitv1 import *
from kitv1 import _smooth,_bb
K=dict
def table(c,y,col='#B9783F',dark='#8A5427'):
    c.drawRect(RC(-20,y,W+40,H-y+20),P(col));c.drawRect(RC(-20,y,W+40,22),P('#FFFFFF',.20));[c.drawLine(-20,y+120+i*130,W+20,y+120+i*130,S(dark,4,.45)) for i in range(7)];c.drawRect(RC(-20,y,W+40,H-y),pp._gp(.55))
def floor(c,y,col,a=1):c.drawRect(RC(-20,y,W+40,H-y+20),P(col,a));c.drawRect(RC(-20,y,W+40,14),P('#FFFFFF',.14));c.drawRect(RC(-20,y,W+40,H-y),pp._gp(.5))
LINK='aqualinis.webserbisyo.com'
def qrim(c,x,y,w,ink='#0A1233'):
    """the sample shop's own QR, drawn sharp from its link, with the shop's app icon exactly in the middle. w = the whole code, no margin"""
    def mat():
        import qrcode
        q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,border=0);q.add_data('https://'+LINK);q.make(fit=True);return q.get_matrix()
    M_=once('qrm',mat);n=len(M_);u=w/n;k=int(n*.26)|1;a=(n-k)//2;p=skia.Path()
    for r in range(n):
        for q in range(n):
            if M_[r][q] and not(a<=r<a+k and a<=q<a+k):p.addRect(RC(x+q*u,y+r*u,u*1.02,u*1.02))
    c.drawPath(p,P(ink));g=k*u*.90;o=x+(w-g)/2;t=y+(w-g)/2
    im=once('qric',lambda:skia.Image.open(f"{AS}/icons/aqualinis-app-icon.png").withDefaultMipmaps());c.save();c.clipRRect(rr(o,t,g,g,g*.225),True);c.drawImageRect(im,RC(o,t,g,g),LIN);c.restore()
QH=1.40
def qrface(c,w):
    """the blue sticker itself, everything on one centre line: title, QR, or visit, the web link"""
    m=w*.05;c.drawRRect(rr(m,m,w-2*m,w*QH-2*m,w*.06),P('#0E7CC4'));text(c,'SCAN TO ORDER',w/2,w*.205,'AC',fit('SCAN TO ORDER','AC',w*.17,w*.78),WHITE,'c')
    c.drawRRect(rr(w*.14,w*.26,w*.72,w*.72,w*.05),P('#FFFFFF'));qrim(c,w*.19,w*.31,w*.62)
    text(c,'or visit',w/2,w*1.085,'PJ',w*.088,WHITE,'c');c.drawRRect(rr(w*.085,w*1.13,w*.83,w*.155,w*.045),P(YEL));z=fit(LINK,'PJ',w*.1,w*.77);text(c,LINK,w/2,w*1.2075+z*.33,'PJ',z,'#0A0A0A','c')
def qrstick(w=300):
    def d(c):c.drawPath(tornrect(0,0,w,w*QH,61,4),P(WHITE));c.save();c.scale(w/600,w/600);qrface(c,600);c.restore()   # laid out big, so small stickers keep the same spacing
    return once(('qs',w),lambda:bake(w,w*QH,d,ss=3,g=.10,pad=40,blur=8))
# ------------------------------------------------------------------ 1
def stall(w=900,h=760,sign='WATER STATION',col='#FF4A22'):
    def back(c):
        c.drawRect(RC(50,120,w-100,h-330),P('#FFF0D2'));c.drawRect(RC(50,120,w-100,90),P('#E9C88E',.55))
        for y in(338,):c.drawRect(RC(70,y,w-140,14),P('#C98F52'))
        for x in(50,w-76):c.drawRect(RC(x,120,26,h-200),P('#0A1233'))
    def front(c):
        c.drawRect(RC(24,h-240,w-48,34),P('#0A1233'));c.drawRect(RC(40,h-206,w-80,206),P(col));[c.drawRect(RC(40+i*(w-80)/9,h-206,5,206),P('#000000',.13)) for i in range(1,9)]
        m=8;aw=w/m
        for i in range(m):p=skia.Path();x=i*aw;p.moveTo(x,40);p.lineTo(x+aw,40);p.lineTo(x+aw,140);p.quadTo(x+aw/2,206,x,140);p.close();c.drawPath(p,P(col if i%2==0 else PAPER))
        c.drawRRect(rr(w/2-260,-36,520,100,16),P('#0A1233'));text(c,sign,w/2,38,'AC',fit(sign,'AC',76,470),YEL,'c')
    return once(('stb',w,h,sign,col),lambda:bake(w,h,back,ss=1.4,g=.45,pad=60)),once(('stf',w,h,sign,col),lambda:bake(w,h,front,ss=1.4,g=.45,border=9,pad=70))
def s01(c,T,D):
    wall(c,T,'blue');floor(c,1330,'#0E2FB8');hd(c,T,.05,'MAY WATER');strip2(c,T,.4,'STATION KA BA?',540,498,118)
    b,f=stall();cy=985
    if T>0:put(c,b,540,cy)
    for x in(210,870):put(c,obj('gallon',88,0),x,cy-130)
    fig(c,T,'ate',540,915,.62,'talk',L=K(t=(20,330),k='open',b=-1,a=-100,s=1),R=K(t=(470,960),k='rest',b=-1,a=150,s=1),h=420)
    put(c,f,540,cy);
    for x,y,w,r in((150,1235,205,-5),(930,1240,205,6),(770,1290,180,-3)):throw(c,obj('gallon',w),x,y,r,T,.5,'t',snd='pop')
    cap(c,T,D,['May water station','business ka ba?'],1470-60)
# ------------------------------------------------------------------ 2
ROWS=[('Aling Nena','2 gal','₱60'),('Mang Tonyo','3 gal','₱90'),('Joy (kulang 10)','1 gal','₱20?'),('Rico','5 gal','₱150'),('Bagong suki','2 gal','₱60'),('Trisha','4 gal','₱120'),('Ramon','1 gal','₱30')]
def page(w=900,h=760,n=7,total=True):
    def d(c):
        c.drawRect(RC(0,0,w,h),P('#FFF6DC'));[c.drawLine(0,128+i*72,w,128+i*72,S('#9DB9E8',3,.8)) for i in range(12)];c.drawLine(96,0,96,h,S('#F08A8A',4));[c.drawLine(x,50,x,h,S('#9DB9E8',3,.6)) for x in(w*.58,w*.76)]
        text(c,'ORDERS  Jan 2',120,92,'CB',66,'#1B2C8F')
        for i,(a,b,e) in enumerate(ROWS[:n]):
            y=184+i*72;text(c,a,120,y,'CB',52,'#1B2C8F');text(c,b,w*.61,y,'CB',52,'#1B2C8F');text(c,e,w*.79,y,'CB',52,'#1B2C8F')
            if i==2:c.drawLine(110,y-14,w-40,y-22,S(RED,9));c.drawLine(118,y-24,w-60,y-8,S(RED,6))
        if total and n>6:c.drawLine(w*.56,640,w-30,636,S('#1B2C8F',6));text(c,'TOTAL = ???',w*.50,706,'CB',66,RED)
    return once(('page',w,h,n,total),lambda:paper(w,h,'#FFF6DC',21,d,7,5,sides='b',ss=1.5,g=.35,pad=60))
def pencil():
    def d(c):
        c.drawRRect(rr(60,0,330,44,6),P('#FFC400'));c.drawRect(RC(60,15,330,14),P('#FFFFFF',.35));p=poly([(60,0),(60,44),(0,22)]);c.drawPath(p,P('#F3DDAE'));c.drawPath(poly([(20,14),(20,30),(0,22)]),P(NAVY));c.drawRect(RC(366,0,16,44),P('#B9BEC9'));c.drawRRect(rr(382,0,40,44,10),P('#FF8FB0'))
    return once('pencil',lambda:bake(424,44,d,ss=1.8,g=.35,border=5,pad=36,blur=8))
def s02(c,T,D):
    wall(c,T,'red');table(c,1350);hd(c,T,.05,'MANUAL',z=215,y=392);strip2(c,T,.4,'PA RIN?',610,505,142,r=-3)
    def desk(q):
        q.save();q.translate(300,300);q.scale(1/.74,1/.74);q.translate(-650,-815);table(q,1120);q.save();q.translate(500,1262);q.scale(1,.60);put(q,page(880,690),0,0,-5);q.restore();put(q,pencil(),640,1120,-52);q.restore()
    fig(c,T,'ate',650,815,.74,'worry',L=K(t=(120,850),k='pinch',b=1,a=62,s=-1,z=2,l1=190,l2=170),R=K(t=(474,262),k='open',b=1,a=-128,s=-1),look=(-.5,.9),tilt=-4,held=desk,h=900)
    throw(c,obj('gallon',170),905,1290,5,T,.5,'r')
    cap(c,T,D,['Manual pa rin ba','ang workflow mo?'],1410)
# ------------------------------------------------------------------ 3
def s03(c,T,D):
    wall(c,T,'blue');table(c,1390,'#0B2490','#071A6B');hd(c,T,.05,'HINDI NA KAILANGANG',z=150,y=345);strip2(c,T,.4,'ISULAT ANG SALES',540,462,106,r=-2)
    throw(c,page(900,770),520,960,-3,T,0,0);cross(c,T,.9,520,960,720,520,'#FF2B12',38)
    fig(c,T,'ate',880,1150,.60,'happy',h=1100,L=K(t=(60,560),k='thumb',b=-1,a=-25,s=1),R=K(t=(470,960),k='fist',b=-1,a=165,s=-1),look=(-.7,-.3))
    cap(c,T,D,['Sa Smart App PH,','hindi mo na kailangang','isulat ang sales mo','sa notebook.'],1410)
# ------------------------------------------------------------------ 4
def hole(w,h,seed=5):
    J=jag(0,0,w,0,seed,16,18)+jag(w,0,w,h,seed+1,16,18)+jag(w,h,0,h,seed+2,16,18)+jag(0,h,0,0,seed+3,16,18);return J
def s04(c,T,D):
    wall(c,T,'navy');hd(c,T,.05,'POS + SALES',y=362,z=180);strip2(c,T,.4,'AUTOMATIC NA',540,480,118,r=-2)
    put(c,page(1180,1000,7,False),540,1060,-3);J=[(x+70,y+600) for x,y in hole(940,900)];o=poly([(540+(x-540)*1.035,1050+(y-1050)*1.035) for x,y in J]);c.drawPath(o,P(PAPER));c.save();c.clipPath(poly(J),True);c.drawRect(RC(0,500,W,1100),P('#0A1233'));rays(c,540,1000,'#1746F2',.55,18,900,8);c.restore()
    throw(c,card('dashboard/04-sales-today-card',(0,0,1040,870),560),735,870,3,T,.3,'r')
    throw(c,card('dashboard/05-best-sellers-card',(0,0,1040,640),500),760,1235,-2,T,.45,'r')
    throw(c,phone('dashboard/02-pos-2-items-390',380,top='#F8F6F1'),270,1060,-4,T,.2,'l')
    bigarm(c,T,'ate',-130,1330,322,1012,'point',.72,side=1,ang=-32,a=.5,bend=-1)
    def tot(q):q.drawRRect(rr(0,0,300,120,26),P('#1746F2'));text(q,'₱390',150,90,'AEB',74,WHITE,'c')
    throw(c,once('tot',lambda:bake(300,120,tot,border=10,g=.15)),430,1215,-5,T,.7,'z',snd='cash')
    tag(c,T,.6,'owner',890,628,38,3);cap(c,T,D,['May POS and','sales dashboard ka na,','kaya automatic na','ang computation.'],1410)
# ------------------------------------------------------------------ 5
def s05(c,T,D):
    wall(c,T,'teal');floor(c,1300,'#00574E');hd(c,T,.05,'IDIKIT ANG QR',y=362,z=180);strip2(c,T,.4,'SA BAWAT GALON',540,482,112,r=-2)
    for x,y,w,r,a in((185,1050,290,-3,.15),(905,1050,290,3,.25)):throw(c,obj('gallon',w),x,y,r,T,a,'b');throw(c,qrstick(150),x-22,y+105,r+1,T,a+.4,'z')
    throw(c,obj('gallon',450),530,1010,0,T,.3,'b');throw(c,qrstick(262),478,1120,-4,T,.9,'z')
    bigarm(c,T,'ate',1180,1640,628,1210,'pinch',1.05,side=1,ang=-160,a=.8,bend=-1)
    cap(c,T,D,['I-print mo ang QR mo,','at idikit sa','bawat galon.'],1410)
# ------------------------------------------------------------------ 6
def s06(c,T,D):
    wall(c,T,'orange');table(c,1330);hd(c,T,.05,'NAUBOS NA?',y=372,z=190);strip2(c,T,.4,'SCAN LANG',540,498,142,r=-3)
    throw(c,obj('jug',440),265,1020,-3,T,.1,'l');throw(c,qrstick(215),250,1010,-4,T,.1,0)
    holdphone(c,T,.35,phone('customer/01-home-open',430),775,1060,5,'girl')
    for sx in(-1,1):
        for sy in(-1,1):x,y=250+sx*135,1010+sy*165;p=skia.Path();p.moveTo(x-sx*52,y);p.lineTo(x,y);p.lineTo(x,y-sy*52);c.drawPath(p,S(YEL,13))
    tag(c,T,.6,'customer',880,640,38,4);cap(c,T,D,['Pag naubos ang tubig,','scan lang, order na.'],1410)
# ------------------------------------------------------------------ 7
def oldphone():
    def d(c):
        p=pp._path('M130 230 L390 230 L450 460 L70 460 Z');c.drawPath(p,P('#D9281E'));_smooth(c,p,(200,230,260,230),'#5A0A06',None,a=.5);c.drawPath(pp._path('M40 190 C40 60 130 20 260 20 C390 20 480 60 480 190 L480 220 C480 250 400 260 390 220 L380 170 L140 170 L130 220 C120 260 40 250 40 220 Z'),P('#E8331A'));c.drawPath(pp._path('M70 110 C110 56 180 44 260 44'),S('#FFFFFF',12,.35))
        c.drawCircle(260,345,86,P(PAPER));[c.drawCircle(260+58*cos(a*.63),345+58*sin(a*.63),12,P(NAVY)) for a in range(10)];c.drawCircle(260,345,26,P(YEL))
    return once('oldp',lambda:bake(520,480,d,ss=1.8,g=.4,border=12,pad=60))
def s07(c,T,D):
    wall(c,T,'blue');hd(c,T,.05,'HINDI NA NEED',y=372,z=185);strip2(c,T,.4,'TUMAWAG',540,498,150,r=-3)
    fig(c,T,'girl',800,830,.84,'happy',L=K(t=(40,960),k='',b=1),R=K(t=(470,900),k='fist',b=-1,a=165,s=-1),look=(-.9,.5),h=900);table(c,1345)
    holdphone(c,T,.1,phone('customer/03-item-5-gallon-refill',300,border=10),500,1105,-5,'girl',frm=0,s=.72,arm_=False)
    throw(c,oldphone(),190,1185,-6,T,.1,'l',.64);cross(c,T,.8,190,1185,270,250,YEL,30)
    tag(c,T,.6,'customer',850,1275,38,-3);cap(c,T,D,['Hindi na need tumawag','ng customers mo','every time na','mag-oorder.'],1410)
# ------------------------------------------------------------------ 8
def appicon(w,kind='aq',name=None,border=0):
    im=skia.Image.open(f"{AS}/icons/{'aqualinis-app-icon' if kind=='aq' else 'smart-app-dashboard-icon'}.png").withDefaultMipmaps()
    def d(c):c.save();c.clipRRect(rr(0,0,w,w,w*.225),True);c.drawImageRect(im,RC(0,0,w,w),LIN);c.restore()
    return once(('ic',w,kind,border),lambda:bake(w,w,d,ss=2,g=0,border=border,pad=50,blur=12))
def glyph(c,i,w):
    """plain icons of our own for the other apps"""
    G=[('#FF5A4E','#FF8A5C'),('#1FA65A','#48D07F'),('#2B6BFF','#5FA0FF'),('#FFB300','#FFD54A'),('#7A4DFF','#A98BFF'),('#0FA3B1','#58D3DC'),('#FF4F8B','#FF8FB5'),('#3A4257','#66708A'),('#F2733A','#FFA36B')][i%9]
    c.drawRRect(rr(0,0,w,w,w*.225),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(w,w)],[C(G[1]),C(G[0])])));k=w/100;c.save();c.scale(k,k);q=S('#FFFFFF',8);f=P('#FFFFFF')
    if i==0:c.drawRRect(rr(24,28,52,48,8),q);c.drawLine(24,46,76,46,q);c.drawLine(40,20,40,34,q);c.drawLine(60,20,60,34,q)
    elif i==1:c.drawRRect(rr(20,26,60,40,16),f);c.drawPath(poly([(32,60),(32,80),(52,62)]),f)
    elif i==2:c.drawRRect(rr(18,32,64,44,10),q);c.drawCircle(50,54,12,q);c.drawLine(38,30,62,30,q)
    elif i==3:c.drawCircle(50,50,18,f);[c.drawLine(50+28*cos(a*.785),50+28*sin(a*.785),50+36*cos(a*.785),50+36*sin(a*.785),q) for a in range(8)]
    elif i==4:c.drawLine(42,70,42,28,q);c.drawLine(42,28,70,22,q);c.drawLine(70,22,70,62,q);c.drawCircle(34,70,9,f);c.drawCircle(62,62,9,f)
    elif i==5:c.drawCircle(50,50,28,q);c.drawLine(50,50,50,32,q);c.drawLine(50,50,64,56,q)
    elif i==6:c.drawPath(pp._path('M50 78 C10 50 24 20 50 38 C76 20 90 50 50 78 Z'),f)
    elif i==7:c.drawCircle(50,50,16,q);[c.drawLine(50+24*cos(a*.785),50+24*sin(a*.785),50+34*cos(a*.785),50+34*sin(a*.785),S('#FFFFFF',11)) for a in range(8)]
    else:c.drawRRect(rr(26,20,48,60,8),q);[c.drawLine(38,38+j*13,62,38+j*13,S('#FFFFFF',6)) for j in range(3)]
    c.restore()
def home(hi=None,own='aq'):
    """iPhone-style home screen. The shop's icon sits among plain app icons"""
    def d(c,w,h):
        c.drawRect(RC(0,0,w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(w,h)],[C('#0A3FA8'),C('#1E8FE0'),C('#8FE3F5')],[0,.55,1])));k=w/400
        for x,y,r,a in((60,300,190,.10),(360,520,240,.10),(120,760,220,.12)):c.drawCircle(x*k,y*k,r*k,P('#FFFFFF',a,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,30*k)))
        N=['Calendar','Messages','Camera','Weather','Music','Clock','Health',None,'Notes'];iw=68*k
        for j,i in enumerate([0,1,2,3,4,5,6,7]):
            x=(25+j%4*94)*k;y=(92+j//4*112)*k
            if j==7:put(c,appicon(iw),x+iw/2,y+iw/2,lift=0);nm='AquaLinis'
            else:c.save();c.translate(x,y);glyph(c,i,iw);c.restore();nm=N[i]
            text(c,nm,x+iw/2,y+iw+20*k,'PJ',14*k,'#FFFFFF','c')
        c.drawRRect(rr(14*k,h-112*k,w-28*k,96*k,34*k),P('#FFFFFF',.28))
        for j,i in enumerate([1,2,4,8]):c.save();c.translate((25+j*94)*k,h-98*k);glyph(c,i,iw);c.restore()
    return d
def s08(c,T,D):
    wall(c,T,'purple');floor(c,1500,'#4A1DAE');rays(c,540,980,'#FFFFFF',.07,16,1300,5);hd(c,T,.05,'I-INSTALL NILA',y=362,z=180);strip2(c,T,.4,'AS AN APP',540,488,142,r=-3)
    throw(c,phone('homescreen',520,home(),ink='#FFFFFF'),400,1130,-4,T,.1,'b')
    throw(c,appicon(300,border=14),760,905,7,T,.5,'z',snd='pop');throw(c,label('AquaLinis','PJ',50,WHITE,'#0A1233',7,26,12),715,1105,4,T,.6,'b')
    bigarm(c,T,'girl',1260,1420,828,945,'point',.95,side=-1,ang=-140,a=.8,bend=1)
    tag(c,T,.7,'customer',215,640,40,-4);cap(c,T,D,['Pwede rin nilang','i-install ang','water station mo','as an app.'],1410)
# ------------------------------------------------------------------ 9
def s09(c,T,D):
    wall(c,T,'teal');floor(c,1420,'#00574E');hd(c,T,.05,'ISANG TAP',y=385,z=215);strip2(c,T,.4,'NEXT ORDER NA',540,512,118,r=-2)
    throw(c,phone('customer/04-saved-address',440),300,1110,-5,T,.1,'l')
    def ad(q):
        q.drawPath(pp._path('M74 50 C104 50 124 72 124 98 C124 134 92 152 74 186 C56 152 24 134 24 98 C24 72 44 50 74 50 Z'),P('#D9281E'));q.drawCircle(74,98,19,P(WHITE));text(q,'Naka-save na',150,78,'PJ',34,NAVY,a=.75);text(q,'12 Sampaguita St.',150,136,'PJ',52,NAVY);text(q,'Blue gate',150,186,'PJ',34,NAVY,a=.75)
    throw(c,once('addr',lambda:paper(640,230,'#FFEFC2',31,ad,9,6,ss=1.6,g=.3)),690,760,3,T,.35,'r')
    g=spr(T,.7);c.save();c.translate(985,668);c.scale(g,g);c.drawCircle(0,0,56,P(WHITE));c.drawCircle(0,0,48,P('#0E9F6E'));p=skia.Path();p.moveTo(-22,0);p.lineTo(-6,17);p.lineTo(24,-17);c.drawPath(p,S(WHITE,13));c.restore()
    def bt(q):q.drawRRect(rr(0,0,560,170,56),P('#0E7CC4'));text(q,'Order again',280,112,'PJ',76,WHITE,'c')
    throw(c,once('oa',lambda:bake(560,170,bt,ss=1.7,g=.12,border=12,pad=50)),735,1010,-2,T,.55,'z',snd='pop')
    throw(c,obj('gallon',210),930,1250,6,T,.9,'t');bigarm(c,T,'girl',560,2120,690,1050,'point',.95,side=-1,ang=-76,a=.8,bend=-1)
    tag(c,T,.7,'customer',190,655,38,-4);cap(c,T,D,['Naka-save na','ang address nila,','kaya isang tap lang','ang next order.'],1410)
# ------------------------------------------------------------------ 10
def ticket(n,col,ink,seed,w=400,h=210):
    def d(c):
        c.drawPath(tornrect(0,0,w,h,seed,7),P(WHITE));c.drawPath(tornrect(10,10,w-20,h-20,seed+1,6),P(col));L=n.split('|');z=min(fit(q,'AEB',76 if len(L)>1 else 92,w-110) for q in L)
        for i,q in enumerate(L):text(c,q,w/2,h/2+z*.35+(i-(len(L)-1)/2)*z*1.02,'AEB',z,ink,'c')
        [c.drawCircle(x,h/2,28,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)) for x in(0,w)]
    return once(('tk',n,w),lambda:bake(w,h,d,ss=1.7,g=.35,pad=44))
def payscreen(c,w,h,sel=0):
    k=w/400;c.drawRect(RC(0,0,w,h),P('#E3F0FE'));im=scr('customer/06-checkout-cash-gcash-maya');c.drawImageRect(im,RC(0,0,1084,140),RC(0,58*k,w,52*k),LIN)
    c.drawRRect(rr(14*k,124*k,372*k,520*k,26*k),P('#FFFFFF'));c.drawCircle(46*k,166*k,16*k,P('#0E7CC4'));text(c,'3',46*k,173*k,'PJ',18*k,'#FFFFFF','c');text(c,'Payment method',76*k,174*k,'PJ',22*k,'#0A0A0A')
    for i,(n,co,g) in enumerate((('GCash','#0E5FD8','G'),('Maya','#0B9E5E','m'),('Bank transfer','#3A4257','B'),('Cash on delivery','#C77700','₱'))):
        y=(206+i*82)*k;on_=i==sel;c.drawRRect(rr(30*k,y,340*k,70*k,16*k),P('#E8F1FB' if on_ else '#FFFFFF'));c.drawRRect(rr(30*k,y,340*k,70*k,16*k),S('#8FBCE6' if on_ else '#CBD9E8',2*k));c.drawCircle(66*k,y+35*k,21*k,P(co))
        if g=='B':
            p=poly([(54*k,y+32*k),(78*k,y+32*k),(66*k,y+22*k)]);c.drawPath(p,P('#FFFFFF'));[c.drawRect(RC((56+j*7.4)*k,y+34*k,4*k,10*k),P('#FFFFFF')) for j in range(3)];c.drawRect(RC(54*k,y+45*k,24*k,3*k),P('#FFFFFF'))
        else:text(c,g,66*k,y+43*k,'PJ',22*k,'#FFFFFF','c')
        text(c,n,100*k,y+42*k,'PJ',20*k,'#0A0A0A');c.drawCircle(344*k,y+35*k,12*k,S('#0E7CC4' if on_ else '#B9CBDE',(7 if on_ else 2.4)*k))
    c.drawRRect(rr(30*k,546*k,340*k,78*k,18*k),P('#EAF2FB'));text(c,'Amount to pay',48*k,592*k,'PJ',19*k,'#0A0A0A');text(c,'₱390',352*k,594*k,'PJ',26*k,'#0A0A0A','r');c.drawRRect(rr(14*k,668*k,372*k,72*k,36*k),P('#0E7CC4'));text(c,'Place order',w/2,713*k,'PJ',25*k,'#FFFFFF','c')
def s10(c,T,D):
    wall(c,T,'blue');floor(c,1500,'#0C2FC4');hd(c,T,.05,'FLEXIBLE',y=375,z=205);strip2(c,T,.4,'ANG PAYMENT',540,502,128,r=-3)
    throw(c,phone('payment',430,payscreen),540,1110,0,T,.1,'b')
    for n,col,ink,x,y,r,a,sd in(('GCash','#0E5FD8',WHITE,180,800,-8,.4,151),('Maya','#0B9E5E',WHITE,900,800,7,.55,155),('Bank|transfer','#FF7A1A',NAVY,180,1180,6,.7,159),('COD',YEL,NAVY,900,1180,-7,.85,163)):throw(c,ticket(n,col,ink,sd,330,200),x,y,r,T,a,'z',snd='coin')
    tag(c,T,.8,'customer',540,624,36,0);cap(c,T,D,['Flexible din ang payment.','GCash, Maya,','bank transfer, or COD.'],1410)
# ------------------------------------------------------------------ 11
def resibo():
    def d(c):
        w,h=300,390;c.drawPath(tornrect(0,0,w,h,141,6,'b'),P('#FFFFFF'));c.drawCircle(150,86,44,P('#0E9F6E'));p=skia.Path();p.moveTo(129,86);p.lineTo(144,102);p.lineTo(173,70);c.drawPath(p,S('#FFFFFF',11));text(c,'RECEIPT',150,184,'AC',58,NAVY,'c');text(c,'₱280',150,262,'AEB',66,'#0E5FD8','c');[c.drawLine(44,296+i*26,256-(i%2)*60,296+i*26,S(NAVY,5,.25)) for i in range(3)]
    return once('res',lambda:bake(300,390,d,ss=1.7,g=.25,pad=44))
def s11(c,T,D):
    wall(c,T,'red');floor(c,1400,'#C9330F');hd(c,T,.05,'DIRETSO SA ’YO',y=362,z=180);strip2(c,T,.4,'ANG BAYAD',540,488,142,r=-3)
    fig(c,T,'ate',810,840,.80,'talk',h=1200,L=K(t=(95,830),k='offer',b=1,a=-35,s=1),R=K(t=(520,820),k='offer',b=-1,a=215,s=-1),look=(-.7,.5));table(c,1440)
    throw(c,phone('customer/08-order-placed-send-receipt',400),235,1080,-6,T,.1,'l');throw(c,resibo(),615,1095,8,T,.5,'l',.86);[throw(c,coin('₱',z),x,y,r,T,.6,'l') for x,y,z,r in((500,800,108,-10),(880,1130,116,12),(790,1215,100,-6))]
    arrow(c,T,.7,(450,690),(560,640),(610,830),YEL,16,50)
    tag(c,T,.6,'customer',205,640,36,-4);tag(c,T,.7,'owner',900,1290,38,3);cap(c,T,D,['Diretso sa ’yo ang bayad,','at ise-send lang nila','ang receipt.'],1410)
# ------------------------------------------------------------------ 12
def lock(t,date='Saturday, 2 January',cols=('#071233','#163C9E','#4F8BEA')):
    def d(c,w,h):
        c.drawRect(RC(0,0,w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(w*.6,h)],[C(q) for q in cols])));k=w/400
        for x,y,r in((330,620,210),(60,420,170)):c.drawCircle(x*k,y*k,r*k,P('#FFFFFF',.09,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,24*k)))
        text(c,date,w/2,120*k,'PJ',19*k,'#FFFFFF','c',a=.9);text(c,t,w/2,212*k,'PJ',92*k,'#FFFFFF','c');c.drawRRect(rr(w*.32,h-16*k,w*.36,5*k,3*k),P('#FFFFFF',.8))
    return d
def alert(t1,t2,own='aq',w=860,z=47):
    """one phone notification, big enough to read. The words are the app's own"""
    h=200 if t2 else 150
    def d(c):
        c.drawRRect(rr(0,0,w,h,48),P('#F8FAFF'));put(c,appicon(116,own),40+58,h/2,lift=0)
        text(c,t1,182,86,'PJ',fit(t1,'PJ',z,w-182-(120)),'#0A0A0A');text(c,t2,182,144,'PJ',fit(t2,'PJ',z*.72,w-182-44),'#3A4257');text(c,'now',w-40,70,'PJ',26,'#6A7389','r')
        if own!='aq':c.drawRRect(rr(40,h/2-58,116,116,26),S('#D5DCEB',3))
    return once(('al',t1,t2,w),lambda:bake(w,h,d,ss=1.8,g=0,border=9,pad=60,blur=20,sh=.5))
def bell():
    def d(q):q.drawCircle(130,232,28,P('#0A1233'));p=pp._path('M130 20 C200 20 216 80 216 140 L246 206 L14 206 L44 140 C44 80 60 20 130 20 Z');q.drawPath(p,P(YEL));_smooth(q,p,(110,20,140,190),'#C77700',None,a=.45);q.drawPath(p,S('#0A1233',9));q.drawCircle(130,14,13,P('#0A1233'))
    return once('bell',lambda:bake(260,270,d,ss=1.7,g=.35,border=10,pad=50))
def s12(c,T,D):
    wall(c,T,'orange');floor(c,1400,'#B8370F');hd(c,T,.05,'MAY BAGONG ORDER?',y=352,z=160);strip2(c,T,.4,'MAY ALERT KA AGAD',540,466,102,r=-2)
    fig(c,T,'ate',815,800,.78,'shock',h=1200,L=K(t=(70,470),k='open',b=-1,a=-112,s=1),R=K(t=(560,470),k='open',b=1,a=-70,s=-1),look=(-.8,.6));table(c,1440)
    throw(c,phone('lock-owner',440,lock('11:45'),ink='#FFFFFF',t=''),320,1100,-5,T,.1,'l')
    throw(c,alert('New order #022 · ₱120','Joy · Delivery. Open Orders to accept it.','own',880),540,1085,-2,T,.6,'t',snd='notif')
    throw(c,bell(),150,1270,-14+6*math.sin(T*18)*math.exp(-T),T,.4,'z',.72,snd='notif')
    tag(c,T,.7,'owner',860,1250,40,3);cap(c,T,D,['May bagong order?','May notification ka agad.'],1410)
# ------------------------------------------------------------------ 13
def moto():
    """delivery motorcycle from the side, facing left, with a rack for the gallons"""
    def wheel(c,x,y,r):c.drawCircle(x,y,r,P('#14171F'));c.drawCircle(x,y,r*.66,P('#C9CED8'));c.drawCircle(x,y,r*.55,P('#5A6070'));[c.drawLine(x,y,x+r*.58*cos(a*1.0472),y+r*.58*sin(a*1.0472),S('#DfE3EA'.upper(),7)) for a in range(6)];c.drawCircle(x,y,r*.16,P('#14171F'))
    def d(c):
        c.drawLine(150,210,112,400,S('#9AA1AF',20));c.drawLine(150,210,112,400,S('#D9DEE7',8));wheel(c,110,410,92);wheel(c,610,410,92)
        c.drawLine(440,400,690,378,S('#7B818E',22));c.drawLine(450,396,690,374,S('#C9CED8',8))                             # exhaust
        p=pp._path('M250 330 C300 400 420 420 520 372 L640 330 C650 270 610 236 560 236 L440 250 C380 262 330 270 300 250 L250 240 Z');c.drawPath(p,P('#D9281E'));_smooth(c,p,(400,230,260,190),'#5A0A06',None,a=.55);c.drawRRect(rr(300,330,130,80,16),P('#3A4050'));[c.drawLine(312,346+i*16,418,346+i*16,S('#7B818E',5)) for i in range(4)]
        p=pp._path('M120 120 C90 130 72 170 84 214 L104 262 C140 300 220 322 268 316 L286 250 C240 250 204 226 190 180 L178 120 Z');c.drawPath(p,P('#E8331A'));_smooth(c,p,(150,120,140,200),'#5A0A06',None,a=.45);c.drawOval(RC(74,146,46,62),P('#FFF3B8'));c.drawOval(RC(74,146,46,62),S('#9AA1AF',6))
        c.drawPath(pp._path('M330 250 C340 214 400 206 470 212 L640 206 C668 206 668 246 640 248 L350 268 Z'),P('#171A22'));c.drawPath(pp._path('M36 330 C50 290 150 290 180 340'),S('#E8331A',22));c.drawPath(pp._path('M540 330 C560 290 660 290 690 344'),S('#B81F16',20))
        c.drawLine(150,128,206,64,S('#14171F',16));c.drawLine(206,64,250,74,S('#14171F',20))
    return once('moto',lambda:bake(720,510,d,ss=1.5,g=.4,border=10,pad=60))
def rider(c,T,x,y,s):
    """Kuya on the motorcycle with two gallons at the back"""
    c.save();c.translate(x,y);c.scale(s,s)
    put(c,moto(),0,0);
    put(c,obj('gallon',170,6),262,-225,4);put(c,obj('gallon',170,6),392,-215,7)
    def rack(q):q.drawRRect(rr(0,0,330,26,8),P('#3A4050'));q.drawLine(14,-90,14,10,S('#3A4050',14));q.drawLine(316,-90,316,10,S('#3A4050',14));q.drawLine(14,-70,316,-70,S('#3A4050',12))
    put(c,once('rack',lambda:bake(330,26,rack,ss=1.5,g=.3,pad=110)),322,-66,2)
    def leg(q):
        for dx,co in((26,'#142052'),(0,'#22337A')):
            p=limbp((430+dx,150),(215+dx,190),(262+dx,372),112,92,70);q.drawPath(p,P(co));_smooth(q,p,_bb(p),'#0A0F2A',None,a=.4);q.drawPath(pp._path(f'M{218+dx} 360 L{300+dx} 356 L{304+dx} 404 L{176+dx} 410 C{164+dx} 388 {196+dx} 376 {218+dx} 360 Z'),P('#FFFDF6' if dx==0 else '#CFCabf'.upper()))
    put(c,once('leg',lambda:bake(620,460,leg,ss=1.4,g=.45,pad=40)),-10,35)
    fig(c,T,'kuya',52,-370,.58,'happy',L=K(t=(30,612),k='grip',b=-1,a=176,s=1,l1=130,l2=120),R=K(t=(70,655),k='grip',b=1,a=178,s=1,l1=235,l2=225),look=(-.9,.1),h=400)
    c.restore()
def s13(c,T,D):
    wall(c,T,'green')
    def road(q):
        q.drawPath(tornrect(-60,0,W+160,620,77,9,'t'),P(PAPER));q.drawPath(tornrect(-60,14,W+160,620,78,8,'t'),P('#3A3F4E'));[q.drawRRect(rr(-40+i*210,150,130,16,6),P(YEL)) for i in range(7)]
    put(c,once('road',lambda:bake(W+40,600,road,ss=1.1,g=.5,pad=30)),540,1590);hd(c,T,.05,'ON THE WAY NA?',y=362,z=175);strip2(c,T,.4,'KITA RIN NILA',540,486,124,r=-2)
    def bld(q):
        x=0
        for i,(w,h,co) in enumerate(((190,330,'#0D6B30'),(150,250,'#0A5A28'),(220,390,'#0D6B30'),(180,290,'#0A5A28'),(230,360,'#0D6B30'),(170,270,'#0A5A28'))):q.drawRect(RC(x,400-h,w+2,h),P(co));[q.drawRect(RC(x+24+a*56,430-h+b*70,30,38),P('#1FA65A',.55)) for a in range(int((w-30)//56)) for b in range(int((h-60)//70))];x+=w
    put(c,once('bld',lambda:bake(1140,400,bld,ss=1,g=.4,pad=20)),540,1110,lift=0)
    throw(c,phone('customer/09-order-on-the-way',400),225,1010,-5,T,.1,'l')
    throw(c,card('customer/09-order-on-the-way',(36,178,1012,300),560,24),330,800,-3,T,.5,'z')
    rider(c,T,lerp(1500,705,ou(pr(T,.3,.9))),1205,.88)
    tag(c,T,.6,'customer',190,655,38,-4);cap(c,T,D,['On the way na','ang delivery?','Makikita rin ’yan','ng customers mo.'],1440)
# ------------------------------------------------------------------ 14
def s14(c,T,D):
    wall(c,T,'purple');floor(c,1400,'#4A1DAE');hd(c,T,.05,'GAWIN MONG',y=372,z=195);strip2(c,T,.4,'TINDAHAN',540,498,150,r=-3)
    b,f=stall(980,800,'TUBIG + TINDAHAN','#0E7CC4');cy=1018;put(c,b,540,cy)
    for x in(150,930):put(c,obj('gallon',74,0),x,cy-122)
    fig(c,T,'ate',540,885,.56,'talk',L=K(t=(20,420),k='thumb',b=-1,a=-30,s=1),R=K(t=(570,400),k='open',b=1,a=-70,s=-1),h=420)
    put(c,f,540,cy)
    for n,w,x,y,r,a,t_ in(('ice',250,175,1120,-3,.3,'Tube ice'),('bigas',176,405,1110,2,.45,'Bigas'),('itlog',300,655,1160,-2,.6,'Itlog'),('flan',270,905,1160,3,.75,'Leche flan')):
        throw(c,obj(n,w),x,y,r,T,a,'t',snd='pop');throw(c,label(t_,'AEB',36,YEL,'#0A0A0A',9,20,8),x,1282,r,T,a+.15,'b',snd=None)
    cap(c,T,D,['Gusto mo pang palakihin','ang benta mo?','Gawin mong tindahan','ang water station mo.','Tube ice, bigas, itlog,','pati homemade leche flan,','pwede mong idagdag','sa menu mo anytime.'],1410)
# ------------------------------------------------------------------ 15
def s15(c,T,D):
    wall(c,T,'sky');floor(c,1420,'#0A5C94');hd(c,T,.05,'MAS MARAMING BENTA',y=352,z=160);strip2(c,T,.4,'SA ISANG DELIVERY',540,466,106,r=-2)
    def crate(q):
        put(q,obj('bigas',165,5),205,735,-5);put(q,obj('gallon',165,5),390,725,5);put(q,obj('ice',150,5),296,712,0);put(q,obj('itlog',290,5),290,772,-2)
        def box_(b):b.drawRect(RC(0,0,560,230),P('#C98F52'));b.drawRect(RC(0,0,560,36),P('#DDA769'));b.drawRRect(rr(190,92,180,80,10),P(PAPER));text(b,'AquaLinis',280,146,'PJ',34,'#0E7CC4','c');[b.drawLine(0,y,560,y,S('#8A5427',3,.35)) for y in(80,190)]
        put(q,once('box',lambda:bake(560,230,box_,ss=1.5,g=.45,border=8,pad=50)),290,900)
    fig(c,T,'kuya',770,790,.84,'happy',h=1100,L=K(t=(-10,930),k='',b=1,a=70,s=1),R=K(t=(590,930),k='',b=-1,a=110,s=1),held=lambda q:crate(q),look=(-.5,.2),
        after=lambda q:(arm(q,'kuya',(112,612),(-10,905),'grip',1,1,60),arm(q,'kuya',(488,612),(600,905),'grip',-1,-1,120)));table(c,1405)
    throw(c,phone('customer/05-menu-groceries',380),225,1040,-5,T,.1,'l')
    tag(c,T,.6,'customer',195,635,38,-4);cap(c,T,D,['Kaya sa isang delivery,','mas marami silang','mabibili sa ’yo.'],1410)
# ------------------------------------------------------------------ 16
def stampcard(n=10):
    def d(c):
        c.drawRect(RC(0,0,900,560),P('#FFFFFF'));[c.drawLine(x,0,x,560,S('#E3ECF7',2)) for x in range(0,900,50)];[c.drawLine(0,y,900,y,S('#E3ECF7',2)) for y in range(0,560,50)]
        put(c,appicon(92),92,88,lift=0);text(c,'Suki stamp card',160,82,'PJ',46,NAVY);text(c,'10 stamps = Free Tube Ice (2 kg)',160,128,'PJ',32,'#44506B')
        for i in range(10):
            x=110+i%5*170;y=252+i//5*190;c.drawCircle(x,y,68,P('#E6F1FC'));c.drawCircle(x,y,68,S('#B9D5F0',4))
            if i<n and i<9:
                c.save();c.translate(x,y);c.rotate(h1(i,3)*16);c.drawCircle(0,0,64,P('#0E7CC4'));c.drawCircle(0,0,53,S('#FFFFFF',4,.8));FP(c,'M0 -36 C14 -14 26 0 26 14 C26 30 14 38 0 38 C-14 38 -26 30 -26 14 C-26 0 -14 -14 0 -36 Z','#FFFFFF');c.restore()
            elif i<9:text(c,str(i+1),x,y+16,'PJ',46,'#5B7BA3','c')
            else:c.drawCircle(x,y,68,P(YEL));text(c,'FREE',x,y+17,'AC',56,'#0A0A0A','c')
    return once(('sc',n),lambda:paper(900,560,'#FFFFFF',87,d,8,5,ss=1.5,g=.2,pad=60))
def stamper():
    def d(c):c.drawRRect(rr(60,0,90,90,45),P('#8A4B24'));c.drawRRect(rr(82,70,46,70,10),P('#A85F31'));c.drawRRect(rr(20,136,170,54,14),P('#8A4B24'));c.drawRRect(rr(10,186,190,26,8),P('#0E7CC4'));c.drawRRect(rr(74,12,16,58,8),P('#FFFFFF',.3))
    return once('stamper',lambda:bake(210,212,d,ss=1.8,g=.4,border=8,pad=50))
def s16(c,T,D):
    wall(c,T,'blue');floor(c,1400,'#0C2FC4');rays(c,800,1180,YEL,.16,16,1100,4);hd(c,T,.05,'EVERY ORDER',y=372,z=190);strip2(c,T,.4,'MAY STAMP',540,498,142,r=-3)
    throw(c,stampcard(),520,850,-3,T,.1,'l');throw(c,stamper(),800,785,8,T,.6,'t',.95,snd='stamp');bigarm(c,T,'ate',1240,520,850,742,'grip',.95,side=-1,ang=152,a=.6,bend=-1)
    fig(c,T,'girl',235,1180,.50,'shock',h=1300,L=K(t=(40,500),k='open',b=-1,a=-105,s=1),R=K(t=(560,500),k='open',b=1,a=-75,s=-1),look=(.9,-.1))
    table(c,1400);throw(c,obj('ice',360),810,1200,4,T,.8,'b',snd='win');throw(c,label('FREE TUBE ICE','AEB',52,YEL,'#0A0A0A',13,28,14),760,1318,-3,T,.95,'z',snd=None)
    cap(c,T,D,['Para bumalik ang customers mo,','may digital stamp card ka rin.','Every order, may stamp.','Pag napuno, may free tube ice.'],1410)
# ------------------------------------------------------------------ 17
def s17(c,T,D):
    wall(c,T,'red')
    def win(q):q.drawRect(RC(0,0,420,420),P(PAPER));q.drawRect(RC(20,20,380,380),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,20),skia.Point(0,400)],[C('#FFB65C'),C('#FFE3A8')])));q.drawCircle(290,290,70,P('#FFF3C9'));q.drawRect(RC(200,20,20,380),P(PAPER));q.drawRect(RC(20,200,380,20),P(PAPER));q.drawPath(pp._path('M0 -10 L150 -10 C140 120 80 220 0 260 Z'),P('#1746F2'));q.drawPath(pp._path('M420 -10 L270 -10 C280 120 340 220 420 260 Z'),P('#1746F2'))
    put(c,once('win',lambda:bake(420,420,win,ss=1.3,g=.4,pad=50)),800,790);hd(c,T,.05,'I-NOTIFY MO',y=372,z=195);strip2(c,T,.4,'ANG SUKI MO',540,498,136,r=-3);table(c,1190)
    throw(c,obj('jug',330),205,1010,0,T,.1,0)
    fig(c,T,'girl',880,850,.62,'happy',L=K(t=(60,880),k='rest',b=1,a=30,s=-1),R=K(t=(540,920),k='rest',b=-1,a=140),look=(-.8,.7),h=440);table(c,1240)
    throw(c,phone('lock-suki',390,lock('4:08',cols=('#0B5E96','#1C9BE0','#A8ECFF')),ink='#FFFFFF',t=''),500,1120,-3,T,.2,'b')
    throw(c,alert('Suki, paubos na ba ang tubig niyo?','Isang tap lang ang order. Ihahatid namin sa inyo.','aq',900,44),540,1120,-1.5,T,.6,'t',snd='notif')
    tag(c,T,.7,'customer',190,700,38,-4);cap(c,T,D,['Pwede mo rin silang i-notify:','“Suki, paubos na ba','ang tubig niyo?”'],1410)
# ------------------------------------------------------------------ 18
def s18(c,T,D):
    wall(c,T,'navy');rays(c,540,900,'#2A5BFF',.38,18,1300,T*3);hd(c,T,.05,'FOR ONLY',y=352,z=170,x=78)
    throw(c,once('399',lambda:paper(880,330,YEL,6,lambda q:text(q,'₱399',440,262,'AC',330,'#0A0A0A','c'),10,7,ss=1.5,g=.3,pad=60)),540,560,-3,T,.3,'z',snd='cash')
    floor(c,1400,'#0A1540')
    throw(c,laptop('dashboard/06-home-desktop-full',690,(0,0,1027,616)),400,1050,-3,T,.4,'l');throw(c,phone('customer/01-home-open',310),850,1120,5,T,.5,'r');throw(c,label('A MONTH','AEB',62,WHITE,'#0A0A0A',12,30,14),790,752,4,T,.55,'r')
    throw(c,obj('gallon',200),145,1235,-5,T,.7,'t')
    throw(c,label('POS + WEBSITE + APP','AEB',44,YEL,'#0A0A0A',14,26,12),560,1318,-2,T,.7,'b')
    tag(c,T,.6,'owner',215,815,38,-3);tag(c,T,.7,'customer',900,1235,34,4);cap(c,T,D,['For only ₱399 a month,','may POS ka na, plus','sarili mong website at app.'],1410)
# ------------------------------------------------------------------ 19
def s19(c,T,D):
    wall(c,T,'blue');floor(c,1430,'#0C2FC4');rays(c,540,1000,'#FFFFFF',.08,18,1300,0);hd(c,T,.05,'I-COMMENT ANG',y=352,z=170);strip2(c,T,.4,'SMART APP',540,478,150,r=-2)
    fig(c,T,'ate',360,850,.90,'talk',L=K(t=(70,800),k='thumb',b=1,a=-90+25,s=1),R=K(t=(560,770),k='',b=-1),look=(.6,.1),h=1200);table(c,1440)
    holdphone(c,T,.05,phone('customer/01-home-open',370),770,960,6,'ate',frm=0,s=.9,arm_=False,low=.06)
    def box_(q):q.drawRRect(rr(0,0,860,150,75),P('#FFFFFF'));q.drawCircle(78,75,46,P('#CFE0FF'));icon(q,'customer',78,78,52,'#1746F2');text(q,'SMART APP',150,100,'AEB',66,'#0A0A0A');w=tw('SMART APP','AEB',66);q.drawRect(RC(150+w+10,38,6,74),P('#1746F2'));q.drawCircle(780,75,50,P('#1746F2'));q.drawPath(poly([(762,50),(762,100),(806,75)]),P('#FFFFFF'))
    throw(c,once('cmt',lambda:bake(860,150,box_,ss=1.8,g=0,border=10,pad=60,blur=18,sh=.5)),540,1235,-2,T,.6,'b',snd='pop')
    def tr(q):q.drawCircle(125,125,125,P(WHITE));q.drawCircle(125,125,114,P('#E8331A'));text(q,'7 DAYS',125,112,'AC',62,WHITE,'c');text(q,'FREE TRIAL',125,166,'AC',46,YEL,'c')
    throw(c,once('trial',lambda:bake(250,250,tr,ss=1.8,g=.3,pad=50)),170,1060,-8,T,.8,'z',snd='pop');tag(c,T,.7,'customer',880,1120,34,4)
    cap(c,T,D,['Gusto mo ng ganitong system','para sa water station mo?','I-comment ang SMART APP','o i-message kami,','at ipapakita namin kung paano.','May 7 days Free Trial,','para makita mo muna','ang website at app mo','bago ka magbayad.'],1410)
SCENES=[(s01,2.6,.62),(s02,2.6,.8),(s03,4.8,.86),(s04,5.6,.93),(s05,4.2,.9),(s06,3.6,.9),(s07,4.4,.9),(s08,4.4,.92),(s09,4.8,.9),(s10,5.2,.92),(s11,4.6,.9),(s12,3.6,.93),(s13,3.8,.62),(s14,8.4,.62),(s15,4.4,.9),(s16,8.2,.64),(s17,5.2,.9),(s18,6.0,.9),(s19,9.0,.30)]
