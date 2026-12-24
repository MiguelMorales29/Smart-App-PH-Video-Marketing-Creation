"""Scene templates on top of mk.py: title, device, cards, zoom, storefront beside dashboard, price card."""
from mk import *
HL=os.environ.get('MK_HOME','st/home.png')   # still of the dashboard home, 2880x1800
PUB=os.environ.get('MK_SHOP_MEDIA','')      # folder with one sub-folder per demo shop (brand/, items/, banners/)
SH={'ks':'kanto-smash','aq':'aqualinis','ta':'tala-apparel','kj':'kape-juan','lr':'lola-remy'}
def cutp(k):return f'{HERE}/cut/{k}.png'
def icon(s):return f'{PUB}{SH[s]}/brand/icon-512.png'
def item(s,k):return f'{PUB}{SH[s]}/items/{k}-640.webp'
def ban(s,n=0):
    import glob
    return sorted(glob.glob(f'{PUB}{SH[s]}/banners/*1600*.webp'))[n]
def SC(*parts):
    def f(c,u,D,s):
        for p in parts:p(c,u,D,s)
    return f
def T(L,y=230,z=128,**k):return lambda c,u,D,s:title(c,u,s,L,y,z,**k)
def D3(sp,x,y,w,*r,**k):return lambda c,u,D,s:dev3(c,u,sp,x,y,w,*r,**k)
def CD(sp,x,y,w,a=0,frm='b',*r,**k):return lambda c,u,D,s:card(c,u,sp,x,y,w,a,frm,*r,**k)
def CP(L,y=1500,z=50):return lambda c,u,D,s:cap(c,u,s,L if isinstance(L,list) else [(.6,L)],y,z)
def SB(t,y,a=.4,z=42,**k):return lambda c,u,D,s:sub(c,u,s,t,y,a,z,**k)
def SR(sp,keys,**k):return lambda c,u,D,s:screen(c,u,sp,keys,s,**k)
def PL(t,x,y,z=44,a=.3,bg=None,co=None,sh=14):
    def f(c,u,D,s):ev(a,'pop',.3);pill(c,t,x,y,z,bg or s['pb'],co or s['pi'],'MB',spr(u,a),1,sh)
    return f
def SMP(y=1650):return lambda c,u,D,s:text(c,'Demo shop, sample na numbers',540,y,'PJ',27,s['sub'],'c',0,.85*pr(u,.5,.4))
LAP=(70,640,940,588)          # laptop screen box, 16:10
def WIN(y=620,h=860,x=60,w=960):return (x,y,w,h)
def PH(y=560,w=520):h=w*2868/1320;return (540-w/2,y,w,h)
def PAD(y=560,w=720):h=w*2388/1668;return (540-w/2,y,w,h)
# ---- storefront beside dashboard, in four layouts
def duo(sf,db,L,kind='two',dir_=1,lab=('STOREFRONT','DASHBOARD')):
    def f(c,u,D,s):
        LM={'ks':HL,'ta':'st/ta_L_15_menu_0.3.png','kj':'st/kj_L_02_orders_6.png','aq':'st/aq_L_01_home_9.png'}
        y=title(c,u,s,L,205,112)
        if kind=='two':
            w=436;h=w*2.173;top=620;p0,p1=(282,1040),(798,1040);dev3(c,u,sf,282,top+h/2,w,0,13,0,.15,'l');dev3(c,u,db,798,top+h/2,w,0,-13,0,.35,'r');lx=(282,798);ly=top-80
        elif kind=='lap':
            dev3(c,u,LM.get(db[:2],HL),560,800,880,6,-6,0,.15,'b');dev3(c,u,sf,300,1230,390,2,16,-4,.4,'l');p0,p1=(300,1100),(720,820);lx=(720,760);ly=1290
        elif kind=='pad':
            dev3(c,u,db,690,1060,640,3,-14,2,.15,'r');dev3(c,u,sf,260,1200,370,2,16,-3,.4,'l');p0,p1=(260,1100),(740,950);lx=(240,760);ly=560
        else:                                                   # stacked cards
            dev3(c,u,sf,320,1130,440,8,20,-8,.1,'l');dev3(c,u,db,770,1200,440,8,-20,8,.3,'r');p0,p1=(320,1000),(770,1050);lx=(300,790);ly=590
        q=spr(u,.7);q2=spr(u,.95);ev(.7,'pop',.3);ev(.95,'pop',.3)
        if kind=='lap':pill(c,lab[0],760,1230,36,WHITE,NAVY,'MB',q,1,16);pill(c,'kita ng customer',760,1300,30,s['pb'],s['pi'],'PJ',q,1,10);pill(c,lab[1],760,1420,36,BLUE,WHITE,'MB',q2,1,16);pill(c,'hawak mo',760,1490,30,s['pb'],s['pi'],'PJ',q2,1,10)
        else:
            pill(c,lab[0],lx[0],ly,36,WHITE,NAVY,'MB',q,1,16);pill(c,lab[1],lx[1],ly,36,BLUE,WHITE,'MB',q2,1,16)
        for i in range(3):
            a=1.35+i*.8
            if a+.9<D:pulse(c,u,a,*( (p0,p1) if dir_>0 else (p1,p0)))
        if u>1.5:cap(c,u,s,[(1.5,'Isang system. *Sa ’yo lahat.*')],1690,44)
    return f
# ---- closing card: storefront, dashboard, price, what to comment
def outro(L,kind='price',sf='ks_menu',db='ks_dhome',ask='SMART APP'):
    def ask_(c,u,s,y,a=1.5):
        q=spr(u,a);ev(a,'ok',.35)
        if q>0:k=1+.03*math.sin(max(0,u-a)*5);c.save();c.translate(540,y);c.scale(q*k,q*k);shade_(c,-420,-72,840,144,72,24,14,.35);c.drawRRect(rr(-420,-72,840,144,72),P(WHITE));text(c,'Comment ',-tw('Comment SMART APP','MB',58)/2,21,'MB',58,NAVY);text(c,ask,-tw('Comment SMART APP','MB',58)/2+tw('Comment ','MB',58),21,'MB',58,BLUE);c.restore()
    def f(c,u,D,s):
        if kind=='price':
            title(c,u,s,L,200,108);dev3(c,u,sf,330,1775,420,0,12,-6,.1,'b');dev3(c,u,db,750,1775,420,0,-12,6,.2,'b');
            k=count(c,u,.35,.7,0,399,peso,430,770,'AEB',250,s['acc'],'c',-.05,700);q=pr(u,.8,.3);text(c,'a month',800,770,'MB',56,s['ink'],'l',0,q) if 1 else 0;sub(c,u,s,'Storefront, dashboard, stamp card, at push.\nKasama na lahat.',880,.9,42,s['ink'],al='c');ask_(c,u,s,1075)
        elif kind=='ticket':
            title(c,u,s,L,200,100);y0=560;h=880;q=oux(pr(u,.1,.6));ev(.15,'paper',.4);c.save();c.translate(0,(1-q)*1300);p=skia.Path();p.moveTo(130,y0)
            for i in range(21):p.lineTo(130+i*41,y0-(18 if i%2 else 0))
            p.lineTo(950,y0+h)
            for i in range(20,-1,-1):p.lineTo(130+i*41,y0+h+(18 if i%2 else 0))
            p.close();c.drawPath(p,P('#FFFDF6',1,ImageFilter=drop(20,34,.35)));text(c,'SMART APP PH',540,y0+90,'SM',50,NAVY,'c')
            for i,(a_,b_) in enumerate((('Sariling storefront','kasama'),('Dashboard ng orders','kasama'),('Stamp card','kasama'),('Push notification','kasama'),('Members list','kasama'))):
                k=pr(u,.6+i*.14,.2);ev(.6+i*.14,'tick',.45);yy=y0+190+i*72;text(c,a_,180,yy,'SM',36,NAVY,'l',0,k);text(c,b_,900,yy,'SM',36,'#0A8F6A','r',0,k)
            c.drawLine(180,y0+550,900,y0+550,S(NAVY,4,1,PathEffect=skia.DashPathEffect.Make([16,12],0)));text(c,'TOTAL',180,y0+670,'SM',56,NAVY,'l',0,pr(u,1.3,.2));k=lerp(1.6,1,ou(pr(u,1.35,.22)));ev(1.4,'cash',.4)
            if u>1.35:c.save();c.translate(900,y0+690);c.scale(k,k);text(c,'₱399',0,0,'AEB',130,BLUE,'r',-.05);c.restore();text(c,'a month',900,y0+760,'SM',36,NAVY,'r',0,pr(u,1.5,.2))
            c.restore();ask_(c,u,s,1590,1.8)
        elif kind=='bento':
            title(c,u,s,L,195,100);G=[(60,520,560,430,'cr:now'),(640,520,380,430,'cr:stampcard'),(60,970,380,430,None),(460,970,560,430,'cr:notif')]
            for i,(x,y,w,h,k) in enumerate(G):
                e=spr(u,.1+i*.12,1.7,8);ev(.14+i*.12,'pop',.32)
                if e<=0:continue
                c.save();c.translate(x+w/2,y+h/2);c.scale(e,e);c.translate(-x-w/2,-y-h/2);box(c,x,y,w,h,44,WHITE if k else BLUE,1,22,.25)
                if k:im=src(k);iw,ih=im.width(),im.height();c.save();c.clipRRect(rr(x,y,w,h,44),True);ww=w*(1.0 if k!='cr:now' else 1.25);c.drawImageRect(im,skia.Rect.MakeWH(iw,ih),RC(x if k=='cr:now' else x+(w-ww)/2,y+(0 if ww*ih/iw>h else (h-ww*ih/iw)/2),ww,ww*ih/iw),LIN);c.restore()
                else:text(c,'₱399',x+w/2,y+235,'AEB',fit('₱399','AEB',150,320,-.05),YEL,'c',-.05);text(c,'a month',x+w/2,y+305,'MB',46,WHITE,'c')
                c.restore()
            ask_(c,u,s,1530,1.3)
        elif kind=='trio':
            title(c,u,s,L,200,108);dev3(c,u,{'ta':'st/ta_L_15_menu_0.3.png'}.get(db[:2],HL),540,810,820,8,0,0,.1,'z');dev3(c,u,{'ta':'ta_T_01_home@1','lr':'lr_T_01_home@1'}.get(db[:2],'ks_T_01_home@1'),250,1130,330,4,16,-4,.25,'l');dev3(c,u,sf,845,1130,270,4,-16,4,.35,'r')
            q=spr(u,.8);ev(.8,'pop',.4)
            if q>0:c.save();c.translate(540,1492);c.scale(q,q);n1=tw('₱399','AEB',150,-.05);n2=tw(' a month','MB',56);text(c,'₱399',-(n1+n2)/2,50,'AEB',150,s['acc'],'l',-.05);text(c,' a month',(n1-n2)/2,50,'MB',56,s['ink']);c.restore()
            ask_(c,u,s,1660,1.2)
        elif kind=='type':
            y=title(c,u,s,L,300,140);count(c,u,.6,.8,9999,399,peso,540,1010,'AEB',330,s['acc'],'c',-.05,960);sub(c,u,s,'a month',1110,1.2,64,s['ink'],'MB',al='c');sub(c,u,s,'Storefront nila. Dashboard mo.',1210,1.4,46,s['ink'],al='c');ask_(c,u,s,1400,1.7)
        logo(c,540,1810 if kind!='price' else 1212,40,s['ink'] if kind!='price' else s['ink'])
    return f
def kin(L,z=230,y=None,every=None,sub_=None):
    """one short line at a time, filling the frame"""
    def f(c,u,D,s):
        d=every or D/len(L);i=min(len(L)-1,int(u/d))
        for j in range(len(L)):
            if ON[0]:ev(j*d+.03,'hit' if j%2==0 else 'pop',.4)
        q=L[i] if isinstance(L[i],(list,tuple)) else [L[i]];v=u-i*d;hgt=0;n=s['f']
        for l in q:hgt+=fit(l.replace('*',''),n,z*(.62 if n=='PX' else 1),960,s['tr'])*.96
        title(c,v,s,list(q),(y or 900)-hgt/2,z,.0,snd=False,al='c',mode=s['mode'] if s['mode']!='type' else 'stamp')
        c.drawRRect(rr(390,1640,300,10,5),P(s['ink'],.2));c.drawRRect(rr(390,1640,300*clamp(u/D),10,5),P(s['acc']))
    return f
def steps(items,y=560,dy=150,a=.4,every=.45,x=110,w=860):
    """checklist that ticks itself"""
    def f(c,u,D,s):
        for i,t in enumerate(items):
            a0=a+i*every;q=spr(u,a0,1.8,9);ev(a0,'pop2',.3);ev(a0+.25,'tick',.5)
            if q<=0:continue
            yy=y+i*dy;c.save();c.translate((1-q)*-500,0);box(c,x,yy,w,dy-26,34,WHITE,min(1,q),14,.2);k=ou(pr(u,a0+.22,.25));c.drawCircle(x+66,yy+(dy-26)/2,34,P(BLUE if k>0 else '#D6DCEB'))
            if k>0:p=skia.Path();cy=yy+(dy-26)/2;p.moveTo(x+50,cy+1);p.lineTo(x+62,cy+13);p.lineTo(x+84,cy-12);c.drawPath(p,S(WHITE,8,1,PathEffect=skia.TrimPathEffect.Make(0,k)))
            text(c,t,x+126,yy+(dy-26)/2+15,'PJ',fit(t,'PJ',44,w-160),NAVY);c.restore()
    return f
def pushn(c,x,y,shop,name,a_,b_,k=1,rot=0,al=1,when='ngayon'):
    c.save();c.translate(x,y);c.scale(k,k);c.rotate(rot);shade_(c,-490,-92,980,206,48,26,16,.35*al);c.drawRRect(rr(-490,-92,980,206,48),P(WHITE,al));pic(c,icon(shop),-402,10,118,r=28,a=al);text(c,name,-318,-30,'PJ',32,'#5B5F68','l',0,al);text(c,when,450,-30,'PJ',30,'#8A8E96','r',0,al);text(c,a_,-318,24,'PJ',fit(a_,'PJ',42,760),NAVY,'l',0,al);text(c,b_,-318,76,'PJ',fit(b_,'PJ',35,760),'#30343C','l',0,al);c.restore()
def PN(shop,name,a_,b_,y,a=.5,x=540,k=.95,rot=0):
    def f(c,u,D,s):
        ev(a,'notif',.5);q=spr(u,a,2,8)
        if q>0:pushn(c,x,y-(1-q)*260,shop,name,a_,b_,k*(.7+.3*q),rot,min(1,q*2))
    return f
def nums(rows,y=640,dy=210,a=.3):
    """big figures that roll in a column: (value, format, label)"""
    def f(c,u,D,s):
        for i,(v,fm,l) in enumerate(rows):count(c,u,a+i*.45,.8,0,v,fm,540,y+i*dy,'AEB',150,s['acc'],'c',-.05,900,snd=i==0);sub(c,u,s,l,y+58+i*dy,a+i*.45+.2,38,s['ink'])
    return f
