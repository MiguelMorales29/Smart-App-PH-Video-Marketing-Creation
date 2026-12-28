"""Stacked fees, timed to the recorded voice. w('word') = the second that word is said, see voice.py and timing.json.
Preview: python tools/paper-kit/stills.py videos/stacked-fees/scenes.py     Video (cloud): python videos/stacked-fees/render.py"""
import os,sys
HERE_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE_,'..','..','tools','paper-kit'));sys.path.insert(0,HERE_)
from paper import *
from voice import *
SELL='SELLER'
FEES=[('Commission 6%','60'),('Shipping program 5.5%','55'),('Payment fee 2.24%','22'),('Growth fee 1.5%','15'),('Per order fee','3')]

def slip(tag,name,amt,w=640,h=196,col=PAPER,seed=10):
    def d(q):
        q.drawRect(RC(0,0,22,h),P(RED));text(q,name,54,84,'AC',fit(name,'AC',62,w*.56),NAVY);text(q,tag,54,150,'SM',36,'#3F475C');text(q,amt,w-36,h*.69,'AC',124,RED,'r')
    return once(('slip',name,amt,w,h),lambda:paper(w,h,col,seed,d,8,6,ss=1.5))
def stub(s,w,h=250):
    """what is left of the 1,000 coupon: it gets shorter with every fee"""
    return once(('stub',s,w,h),lambda:paper(w,h,'#CFE0FF',71,lambda q:(q.drawRect(RC(16,16,w+60,h-32),S('#0A35C9',5)),text(q,'NATIRA',44,58,'SM',30,'#0A35C9'),text(q,s,w/2-6,h*.76,'AC',fit(s,'AC',150,w-90),'#0A35C9','c')),8,9,sides='r',ss=1.5))
def tag_card(big,small,w=520,h=210,col=PAPER,ink=NAVY,acc=RED,seed=30,z=120):
    def d(q):q.drawRRect(rr(18,18,w-36,h-36,16),S(acc,5));text(q,small,w/2,64,'SM',fit(small,'SM',34,w-70),acc,'c');text(q,big,w/2,h*.80,'AC',fit(big,'AC',z,w-64),ink,'c')
    return once(('tag_',big,small,w,h,col),lambda:paper(w,h,col,seed,d,9,6,ss=1.5))
def formula(w=880,h=720):
    def d(q):
        q.drawRect(RC(0,0,w,112),P(NAVY));text(q,'PRICE FORMULA',w/2,80,'AC',72,YEL,'c')
        q.drawRRect(rr(44,146,w-88,226,16),P('#FFF4CC'));q.drawRRect(rr(44,146,w-88,226,16),S(NAVY,4));text(q,'1. TOTOONG % NG BAWAS',74,206,'SM',36,NAVY);text(q,'₱ na bawas ÷ benta = %',w/2,316,'AC',fit('₱ na bawas ÷ benta = %','AC',88,w-140),NAVY,'c')
        q.drawRRect(rr(44,398,w-88,290,16),P('#E6F0FF'));q.drawRRect(rr(44,398,w-88,290,16),S('#0A35C9',4));text(q,'2. TAMANG PRESYO',74,458,'SM',36,'#0A35C9');text(q,'(puhunan + tubo)',w/2,556,'AC',86,NAVY,'c');text(q,'÷ (100% − %) = presyo',w/2,650,'AC',fit('÷ (100% − %) = presyo','AC',86,w-130),'#0A35C9','c')
    return once('formula',lambda:paper(w,h,PAPER,44,d,10,6,ss=1.5))

def appphone(w=330,h=600):
    """a made-up selling app: no real name, no real colours"""
    def d(q):
        q.drawRRect(rr(0,0,w,h,52),P(NAVY));q.drawRRect(rr(18,18,w-36,h-36,38),P('#F6F1E6'));q.drawRRect(rr(w/2-46,32,92,24,12),P(NAVY));x=w/2;q.drawRRect(rr(x-92,150,184,190,26),P('#6A2BE0'));p=skia.Path();p.moveTo(x-44,178);p.cubicTo(x-44,90,x+44,90,x+44,178);q.drawPath(p,S('#6A2BE0',15));text(q,'APP',x,276,'AC',96,PAPER,'c')
        for i in range(2):q.drawRRect(rr(44,384+i*84,w-88,62,14),P('#D9CFBC'));q.drawRRect(rr(56,396+i*84,38,38,8),P(YEL));q.drawRect(RC(110,408+i*84,120,14),P(NAVY,.65))
    return once('appphone',lambda:bake(w,h,d,border=10,g=.4,ss=1.5))

def s01(c,T,D):
    """HOOK: a happy seller, then the 1,000 coupon tears and only a 45 coin is left"""
    w=at(1);tr=w('natira');co=w('forty')
    bg(c,T,'red');newsprint(c,T,560,900,.07);shake(c,T,[tr+.1,co+.12])
    head(c,T,0,'₱1,000 BENTA.',66,390,215);strip(c,T,co-.05,'₱45 ANG NATIRA.',540,560,165,f='AC')
    a,b=once('bill',lambda:torn_two(900,430,money(),610,560,12));k=ou(pr(on(T,20),tr,.45));ev(tr,'paper',.95)
    put(c,halftone('box',400),905,1010,8+h1(math.floor(T*4),1)*.3)
    if T<tr:throw(c,once('whole',lambda:bake(900,430,money(),ss=1.4,g=.45)),525,840,-4,T,0,0,.98,snd=None)
    else:put(c,a,505-52*k,850-12*k,-4-4*k,.98);put(c,b,525+76*k,850+34*k,-4+11*k,.98)
    face(c,'girl',300,1182,.84,'shock' if T>tr+.1 else 'happy',(.7,.2) if T>co else (.3,-.6),T=T,tag=SELL,enter=False)
    throw(c,coin('₱45',350),770,1270,-9,T,co-.05,'z',snd='coin');ring(c,T,co+.35,770,1273,215,205,WHITE,12)
    sample(c,T,.3);say(c,T)

def s02(c,T,D):
    """the seller talks: so many orders"""
    w=at(2);bg(c,T,'navy');newsprint(c,T,280,1320,.11,4,-4,'#8FA6FF')
    head(c,T,0,'ANG DAMING',66,375,195);strip(c,T,w('dami'),'ORDER!',560,515,160,r=-3)
    for i,(x,y,z,r) in enumerate(((800,1290,390,-5),(775,1040,350,7),(800,815,300,-8))):throw(c,halftone('box',z),x,y,r,T,.05+i*.5,'t',snd='pop',vol=.45)
    throw(c,halftone('alarm_clock',230,'#C9251A','#FFF5F2'),190,745,-10+(9*math.sin(T*28) if T>.9 else 0),T,.3,'l',snd='tick',vol=.4)
    face(c,'girl',335,1095,1.0,'shock' if T<w('ang',1,-.05) else 'talk',(.55,-.1),-2,T=T,tag=SELL,rest='shock');say(c,T)

def s03(c,T,D):
    """receipt prints under the whole coupon"""
    w=at(3);bg(c,T,'kraft');newsprint(c,T,260,1360,.09,7,3,NAVY);head(c,T,0,'TINGNAN ANG',540,365,190,NAVY,'c');strip(c,T,w('resibo'),'RESIBO',540,505,160,YEL,NAVY,f='AC',r=-3)
    for i in range(4):ev(.6+i*.3,'key',.35)
    rk=ou(pr(on(T,7),.5,1.4));rec=receipt([('Order online','₱1,000'),('Commission','?'),('Shipping program','?'),('Iba pang fees','?')],700,'RESIBO',None,19,92)
    c.save();c.clipRect(RC(0,875,W,640));put(c,rec,540,862+(rec.h/2)*rk-18*(1-rk),1.2,1);c.restore()
    throw(c,once('whole2',lambda:bake(840,356,money('₱1,000',840,356),ss=1.5,g=.45)),540,790,-1.5,T,.05,'t',snd='paper',vol=.55)
    throw(c,tape(180,54),235,625,-22,T,.30,'z',snd=None);throw(c,tape(180,54),835,615,18,T,.36,'z',snd=None);sample(c,T,w('sample'));say(c,T)

def s04(c,T,D):
    """first two fees tear off, each with its name"""
    w=at(4);t1,t2=w('sixty'),w('fifty');bg(c,T,'teal');newsprint(c,T,280,1320,.10,9,-3,'#9CF2E7');shake(c,T,[t1+.1,t2+.1])
    head(c,T,0,'MGA BAWAS',540,380,200,al='c');v,wd=('₱1,000',800) if T<t1 else ('₱940',750) if T<t2 else ('₱885',700)
    throw(c,stub(v,wd),140+wd/2,590,-2,T,0,'t',snd=None)
    for a,t0,o,x,y,r in ((0,t1,slip('6%','Commission','−₱60' if T>=t1 else '...',800,240,PAPER,41),500,935,-3),(w('shipping'),t2,slip('5.5%','Shipping program','−₱55' if T>=t2 else '...',800,240,YEL,42),560,1230,2.5)):
        throw(c,o,x,y,r,T,a,'t',1+.10*(1-ou(pr(on(T,24),t0,.25))) if T>=t0 else 1,snd='paper',vol=.7);ev(t0,'paper',.8);ev(t0+.1,'stamp',.5)
    sample(c,T,0);say(c,T)

def s05(c,T,D):
    """three small fees, the coupon gets shorter each time"""
    w=at(5);t=[w('twenty'),w('fifteen'),w('three')];bg(c,T,'purple');newsprint(c,T,280,1320,.10,12,4,'#C9B3FF');shake(c,T,[q+.1 for q in t],9)
    head(c,T,0,'MAY 3 PA!',540,380,200,al='c');k=sum(T>=q for q in t);v,wd=[('₱885',700),('₱863',670),('₱848',645),('₱845',635)][k]
    throw(c,stub(v,wd,220),140+wd/2,570,-2,T,0,0,snd=None)
    A_=[0,w('growth'),w('bawat')];am=lambda i,v:v if T>=t[i] else '...'
    for i,(o,x,y,r) in enumerate(((slip('2.24%','Payment fee',am(0,'−₱22'),760,206,PAPER,51),480,835,-3),(slip('1.5%','Growth fee',am(1,'−₱15'),760,206,'#FFE680',52),570,1070,2.5),(slip('fixed','Per order fee',am(2,'−₱3'),760,206,PAPER,53),480,1305,-2))):
        throw(c,o,x,y,r,T,A_[i],'rlr'[i],1+.10*(1-ou(pr(on(T,24),t[i],.25))) if T>=t[i] else 1,snd='paper',vol=.6);ev(t[i],'paper',.7);ev(t[i]+.1,'tick',.5)
    sample(c,T,0);say(c,T)

def s06(c,T,D):
    """each one looks small, the total does not"""
    w=at(6);t=w('one');bg(c,T,'yellow');rays(c,540,940,'#FFE680',.55,18,1400,T*2.5);shake(c,T,[t+.1])
    if T<w('pinagsama',1,-.3):head(c,T,0,'ISA-ISA:',66,375,205,NAVY);strip(c,T,w('liit'),'MALIIT LANG',590,505,140,NAVY,YEL,f='AC',r=-3)
    elif T<t:head(c,T,w('pinagsama',1,-.3),'PINAGSAMA:',66,375,190,NAVY)
    else:head(c,T,t,'₱155',66,375,230,NAVY);strip(c,T,t+.45,'BAWAS AGAD',600,520,150,NAVY,YEL,f='AC',r=-3)
    ev(t,'hit',.5);ev(t+.05,'boom',.6)
    throw(c,receipt(FEES,800,'SAMPLE ORDER:  ₱1,000',('BAWAS','₱155' if T>=t else '...'),29,84),520,1000,-1.2,T,.0,'b',.93,snd='paper',vol=.6)
    ring(c,T,t+.35,745,1243,180,82,RED,14,-4)
    throw(c,once('rate',lambda:paper(800,70,NAVY,66,lambda q:text(q,'Sample lang. Iba-iba per app at category.',400,49,'PJ',fit('Sample lang. Iba-iba per app at category.','PJ',38,740),PAPER,'c'),6,4)),540,1438,.4,T,.45,'b',snd=None)
    sample(c,T,0);say(c,T)

def s07(c,T,D):
    """STRONGEST CONTRAST: where the 1,000 went"""
    w=at(7);t=[w('eight',1,0),w('puhunan',1,.1),w('forty')];bg(c,T,'navy');newsprint(c,T,300,1300,.10,3,5,'#8FA6FF')
    head(c,T,0,'₱1,000 PASOK.',66,360,190);strip(c,T,.35,'SAAN NAPUNTA?',560,500,140)
    parts=[('PUHUNAN','₱800','#1746F2',PAPER),('BAWAS NG APP','₱155','#FF4A22',PAPER),('SA IYO','₱45',YEL,NAVY)];y=625
    for i,(n,v,col,ink) in enumerate(parts):
        h=[290,205,160][i]
        def d(q,h=h,n=n,v=v,ink=ink,i=i):z=[170,130,120][i];text(q,n,46,h*.5+z*.20,'AC',[84,76,90][i],ink);text(q,v,834,h*.5+z*.36,'AC',z,ink,'r')
        gap=[0,14,34][i]*ou(pr(T,t[2]+.2,.4));throw(c,once(('part',i),lambda:paper(880,h,col,60+i,d,9,6)),520+[0,18,-14][i],y+h/2+gap,[-.6,1.2,-2][i],T,t[i],'r',snd='coin' if i==2 else 'paper',vol=.55);y+=h+6
    ring(c,T,t[2]+.45,510,y-45,470,115,WHITE,12,-1)
    p=w('at');hand(c,T,w('packaging'),'wala pa ang packaging...',540,1442,86,r=-1) if T<p else hand(c,T,p,'at ang puyat mo!',540,1444,92,r=-1,d=.35)
    ev(w('packaging'),'swish',.22);ev(p,'swish',.22);sample(c,T,0);say(c,T)

def s08(c,T,D):
    """the apps bring the buyers"""
    w=at(8);bg(c,T,'green');rays(c,540,1040,'#1BA84F',.42,16,1300,-T*2.2)
    head(c,T,0,'HINDI KALABAN',66,365,170);k=w('sila',1,-.2)
    if T<k:strip(c,T,w('apps',1,-.35),'ANG APPS',560,505,150,YEL,NAVY,f='AC',r=-2)
    else:strip(c,T,k,'DALA NILA: BUYERS',540,500,125,YEL,NAVY,f='AC',r=-2)
    throw(c,appphone(),540,1010 if T<k else lerp(1010,1240,ou(pr(on(T),k,.3))),-3,T,0,'b',1.12 if T<k else lerp(1.12,.8,ou(pr(on(T),k,.3))),snd='paper',vol=.5)
    for i,(p,x,y) in enumerate((('kuya',215,850),('girl',540,810),('ate',865,850))):
        a=w('sila')+i*.28;ev(a+.05,'pop',.45);face(c,p,x,y-10,.64,'happy',(.4-.4*i,.5),0,T=T,a=a)
    throw(c,once('buy',lambda:label('MGA BUYERS','AC',88,PAPER,NAVY,7,300,14)),540,1040,-.8,T,w('sila'),'b',snd=None)
    throw(c,halftone('box',300),255,1330,-5,T,w('nagdadala'),'l',snd='paper',vol=.5);throw(c,halftone('box',300),810,1330,5,T,w('buyers'),'r',snd='paper',vol=.5);say(c,T)

def s09(c,T,D):
    """what is missing is the math"""
    w=at(9);bg(c,T,'red');newsprint(c,T,280,1320,.10,14,-5,INK);head(c,T,0,'ANG KULANG:',66,360,195);strip(c,T,w('math'),'MATH!',560,510,175,YEL,NAVY,f='AC',r=-3)
    throw(c,halftone('chalkboard',600,'#1E1B18','#F4EFE6'),540,1095,-2,T,.0,'b',snd='paper',vol=.55)
    def board(q):q.drawRect(RC(0,0,470,430),P('#1C2621'));q.drawRect(RC(14,14,442,402),S('#FBF8F0',3,.35));text(q,'PRESYO',235,170,'CB',124,WHITE,'c');T>=w('math') and text(q,'= ???',235,335,'CB',150,YEL,'c')
    throw(c,once(('chalk',T>=w('math')),lambda:bake(470,430,board,ss=1.5,g=.45,sh=.15,pad=20)),540,1060,-2,T,0,'b',.93,snd=None);ring(c,T,w('bago'),540,1115,178,80,RED,12,-3);say(c,T)

def s10(c,T,D):
    """last five payouts fan out on the clipboard"""
    w=at(10);t=w('last');bg(c,T,'blue');newsprint(c,T,260,1340,.11,17,4,'#8CB0FF');head(c,T,0,'MAMAYA:',540,365,185,WHITE,'c') if T<w('kunin') else head(c,T,w('kunin'),'KUNIN ANG',540,365,185,WHITE,'c');strip(c,T,t,'LAST 5 PAYOUTS',540,505,135,f='AC',r=-2)
    throw(c,halftone('clipboard',680,'#092070','#EEF3FF'),510,1062,-2,T,.05,'b',snd='paper',vol=.5)
    for i,(bx,by,ang,cx) in enumerate(((270,865,-16,56),(415,815,-6,66),(610,815,6,68),(765,865,16,204))):
        def mk(num=i+1,cx=cx):
            def d(q):
                q.drawPath(tornrect(0,0,260,320,90+num,6,'tb'),P('#F4EEDB'));q.drawRect(RC(0,0,260,16),P('#CBD5E1'));q.drawCircle(cx,68,38,P(YEL));q.drawCircle(cx,68,38,S(NAVY,3));text(q,str(num),cx,85,'AC',50,NAVY,'c')
                for li in range(3):q.drawLine(36,146+li*38,224,146+li*38,S('#94A3B8',5))
            return bake(260,320,d,ss=1.5,g=.4)
        throw(c,once(('back',i),mk),bx,by,ang,T,.35+i*.3,'t',1.0,snd='paper',vol=.35)
    def front():
        w_,h=640,480
        def d(q):
            q.drawPath(tornrect(0,0,w_,h,99,7,'tb'),P('#FFFDF6'));q.drawRect(RC(0,0,w_,100),P(NAVY));text(q,'PAYOUT 5',40,72,'AC',66,WHITE);q.drawCircle(w_-66,50,36,P(YEL));text(q,'5',w_-66,67,'AC',50,NAVY,'c')
            for i,(n,v) in enumerate((('Benta','₱1,000'),('Bawas','−₱155'))):text(q,n,44,205+i*110,'PJ',58,NAVY);text(q,v,w_-44,212+i*110,'AC',92,RED if i else NAVY,'r')
            for di in range(20):q.drawLine(40+di*28,362,56+di*28,362,S('#94A3B8',3))
            text(q,'NATANGGAP',44,436,'AC',52,NAVY);text(q,'₱845',w_-44,442,'AC',84,NAVY,'r')
        return bake(w_,h,d,ss=1.5,g=.4)
    throw(c,once('front5',front),515,1165,-1.5,T,w('payouts',1,-.2),'b',1.0,snd='stamp',vol=.65);sample(c,T,w('payouts'));say(c,T)

def s11(c,T,D):
    """three steps, one tick each"""
    w=at(11);t=[w('bawas'),w('benta'),w('percent')];bg(c,T,'yellow');newsprint(c,T,280,1320,.08,21,-3,NAVY)
    head(c,T,0,'BAWAS ÷ BENTA',66,365,175,NAVY);strip(c,T,w('totoong'),'= TOTOONG %',540,505,140,NAVY,YEL,f='AC',r=-2)
    [ev(q+.05,'tick',.55) for q in t];ev(t[2]+.2,'ok',.45)
    throw(c,note(['1. Total ng bawas','2. Hatiin sa total benta','3. Ayan ang totoong %'],'3 STEPS LANG',880,'#FFF6C9',ticks=sum(T>=q for q in t),seed=24,z=74,lh=150),520,1010,-1.5,T,.05,'b',snd='paper',vol=.5)
    throw(c,tape(200,56),215,690,-14,T,.35,'z',snd=None);throw(c,tape(200,56),825,680,12,T,.42,'z',snd=None);say(c,T)

def s12(c,T,D):
    """15.5% first, then the price that really leaves 100"""
    w=at(12);k=w('kung',1,-.2);p=w('one',2)
    if T<k:
        bg(c,T,'blue');rays(c,540,980,'#3E6BFF',.4,18,1400,T*3);head(c,T,0,'SA SAMPLE:',540,380,190,al='c')
        f=w('fifteen');throw(c,tag_card('15.5%' if T>=f else '? %','TOTOONG BAWAS',860,520,PAPER,RED,NAVY,97,330),540,900,-2,T,0,'z',1+.12*(1-ou(pr(on(T,24),f,.25))) if T>=f else 1,snd='paper',vol=.5);ev(f+.05,'stamp',.8);ring(c,T,w('five',1,.05),540,975,405,185,YEL,16,-3)
        throw(c,once('eq',lambda:label('₱155 ÷ ₱1,000','AC',104,NAVY,YEL,14,40,20)),540,1300,1.5,T,.1,'b')
    else:
        bg(c,T,'teal');newsprint(c,T,280,1320,.10,27,-4,'#9DF2E6');shake(c,T,[p+.1]);head(c,T,k,'GUSTO MO:',66,365,180);strip(c,T,w('one'),'₱100 TUBO',600,505,150,f='AC',r=-2)
        throw(c,tag_card('₱1,000','LUMANG PRESYO',500,230,'#F5F0E6',NAVY,RED,91,130),330,735,-5,T,k+.05,'l',snd='paper',vol=.45);cross(c,T,w('dapat'),330,752,430,130,RED,20)
        ev(p+.12,'cash',.78);throw(c,tag_card('₱1,065' if T>=p else '₱ ???','DAPAT MGA',800,330,YEL,NAVY,'#0A35C9',92,215),545,1010,-2,T,w('gusto'),'r',1+.14*(1-ou(pr(on(T,24),p,.28))) if T>=p else 1,snd='swish',vol=.5)
        throw(c,once('mbar',lambda:paper(860,104,PAPER,95,lambda q:text(q,'₱1,065 − ₱165 − ₱800 = ₱100',430,74,'AC',fit('₱1,065 − ₱165 − ₱800 = ₱100','AC',66,800),NAVY,'c'),8,5)),540,1262,1,T,p+.3,'b',snd='paper',vol=.4)
        hand(c,T,w('five',2),'may ₱100 ka na!',540,1425,108,YEL,-2,.35)
    ev(k,'whoosh',.35);sample(c,T,0);say(c,T)

def s13(c,T,D):
    """screenshot card, holds still"""
    w=at(13);bg(c,T,'kraft');newsprint(c,T,260,1360,.08,33,3,NAVY);head(c,T,0,"I-SAVE MO ’TO",540,375,195,NAVY,'c')
    throw(c,formula(),540,880,-.8,T,0,'b',snd='page',vol=.5);throw(c,tape(210,58),180,520,-20,T,.22,'z',snd=None);throw(c,tape(210,58),895,512,18,T,.26,'z',snd=None)
    ev(w('ulit',1,-.4),'shutter',.5);hand(c,T,w('save'),'screenshot mo!',540,1390,112,NAVY,-3,.35);say(c,T)

def s14(c,T,D):
    """question to the viewer"""
    w=at(14);bg(c,T,'purple');rays(c,540,1000,'#986BFF',.28,16,1300,T*2);head(c,T,0,'ILANG PERCENT',66,368,180);strip(c,T,w('percent'),'ANG SA IYO?',555,515,155,YEL,NAVY,f='FR',r=-3)
    face(c,'girl',300,1100,.98,'happy',(0,0),0,T=T,tag='IKAW?')
    throw(c,coin('__%',430,YEL),715,855+(math.sin(T*4.5)*10 if T>1 else 0),8*math.sin(T*2.5),T,w('percent'),'z',snd='snap',vol=.55)
    hand(c,T,w('last'),'comment mo!',735,1190,100,YEL,-4);say(c,T)

def s15(c,T,D):
    """follow"""
    w=at(15);bg(c,T,'red');rays(c,540,760,'#FF784E',.38,16,1300,T*3)
    put(c,halftone('box',330),255,1290,-7+h1(math.floor(T*4),1)*.3);throw(c,once('whole3',lambda:bake(560,268,money('₱1,000',560,268),ss=1.5,g=.45)),700,1215,6,T,.25,'r');throw(c,coin('+₱100',230),835,1370,10,T,w('business'),'z',snd='coin',vol=.5)
    follow(c,T);say(c,T)

SCENES=[(f,D_(i),' '.join(q[1] for q in TM['scenes'][i-1]['words'])) for i,f in enumerate([s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15],1)]
