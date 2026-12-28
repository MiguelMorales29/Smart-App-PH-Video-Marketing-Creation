"""Family rules. Scenes 2 and 9 are finished examples: match their size, layers and polish in the scenes you add.
See brief.md for the scene table. Preview: python tools/paper-kit/stills.py videos/family-rules/scenes.py"""
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','paper-kit'))
from paper import *

def bottle(w=150,h=430,col='#8A2E12'):
    """plain soft drink bottle, no brand"""
    def d(c):
        p=skia.Path();p.moveTo(w*.36,34);p.lineTo(w*.64,34);p.lineTo(w*.66,120);p.cubicTo(w*.70,190,w,190,w,260);p.lineTo(w*.97,h-10);p.quadTo(w/2,h+8,w*.03,h-10);p.lineTo(0,260);p.cubicTo(0,190,w*.30,190,w*.34,120);p.close();c.drawPath(p,P(col));c.save();c.clipPath(p,True);c.drawRect(RC(0,262,w,96),P(PAPER));c.drawRect(RC(w*.72,0,w*.3,h),P('#000000',.18));c.drawRect(RC(w*.14,180,w*.09,h),P('#FFFFFF',.35));c.restore();c.drawRRect(rr(w*.31,0,w*.38,38,8),P(YEL));text(c,'₱25',w/2,332,'AC',66,NAVY,'c')
    return once('bottle',lambda:bake(w,h,d,border=9,g=.4))

# ------------------------------------------------------------ local props
def _weight_sprite(w=300,h=320):
    def d(c):
        # handle loop at top
        c.drawRRect(rr(w*.28,8,w*.44,92,40),S('#222631',34))
        c.drawRRect(rr(w*.28,8,w*.44,92,40),S('#3E4455',14))
        # trapezoidal heavy iron weight body
        body=poly([(w*.18,86),(w*.82,86),(w*.97,h-16),(w*.03,h-16)])
        c.drawPath(body,P('#1B1F29'))
        # subtle left bevel sheen and bottom highlight rim
        c.save();c.clipPath(body,True)
        c.drawRect(RC(0,86,w*.18,h),P('#FFFFFF',.10))
        c.drawRect(RC(w*.76,86,w*.24,h),P('#000000',.25))
        c.drawPath(poly([(0,h-42),(w,h-42),(w,h),(0,h)]),P('#000000',.30))
        c.restore()
        c.drawPath(body,S('#3D4454',6))
        text(c,'×2',w/2,208,'AC',128,YEL,'c')
        text(c,'BIGAT',w/2,276,'AC',56,PAPER,'c')
    return once('fr_weight_x2',lambda:bake(w,h,d,border=10,g=.45,blur=16,sh=.5))

def _bawal_sign(w=660,h=250):
    def d(c):
        c.drawPath(tornrect(0,0,w,h,61,6),P(PAPER))
        q=tornrect(14,14,w-28,h-28,62,4)
        c.drawPath(q,P('#FFF3D1'))
        c.drawPath(tornrect(26,26,w-52,h-52,63,3),S(RED,10))
        text(c,'BAWAL ANG',w/2,108,'AC',74,RED,'c')
        text(c,'KAMAG-ANAK',w/2,194,'AC',86,NAVY,'c')
    return once('fr_bawal_sign',lambda:bake(w,h,d,border=6,g=.4,ss=1.5))

def _slate_text(w=520,h=230):
    def d(c):
        c.drawRRect(rr(0,0,w,h,16),P('#192E26',.88))
        text(c,'WALANG SAMAAN',w/2,h*.41,'AC',fit('WALANG SAMAAN','AC',66,w-36),WHITE,'c')
        text(c,'NG LOOB',w/2,h*.76,'AC',fit('NG LOOB','AC',78,w-48),YEL,'c')
        c.drawLine(w*.14,h*.86,w*.86,h*.86,S(YEL,7))
    return once(('fr_slate_text',w,h),lambda:bake(w,h,d,sh=0,g=.3,pad=16))

def _mini_list(w=210,h=150):
    def d(c):
        c.drawPath(tornrect(0,0,w,h,81,4),P('#FFF8D6'))
        c.drawLine(42,0,42,h,S('#E8604C',2,.8))
        for i in range(4):
            y=30+i*28
            c.drawLine(14,y+12,w-14,y+12,S('#7FA6E8',1.5,.7))
            c.drawRRect(rr(16,y-10,18,18,4),S(NAVY,2.5))
            p=skia.Path();p.moveTo(19,y-1);p.lineTo(24,y+5);p.lineTo(35,y-12);c.drawPath(p,S('#128A3E',4.5))
            c.drawLine(54,y+1,w-(32 if i<3 else 56),y+1,S(NAVY,5))
    return once('fr_mini_list',lambda:bake(w,h,d,border=5,g=.35,pad=16,blur=6))

def _crack(c,x0,y0,x1,y1,k,w=16,seed=7,col_edge=PAPER,col_in=None):
    if k<=0:return
    pts=jag(x0,y0,x1,y1,seed,11,14)
    p=poly([(x-w/2,y) for x,y in pts]+[(x+w/2,y) for x,y in reversed(pts)])
    c.save();c.clipRect(RC(0,y0-20,W,(y1-y0+40)*k))
    c.drawPath(p,P(col_edge))
    if col_in:
        pin=poly([(x-w*.26,y) for x,y in pts]+[(x+w*.26,y) for x,y in reversed(pts)])
        c.drawPath(pin,P(col_in))
    c.restore()

# ------------------------------------------------------------ scenes
def s01(c,T,D):
    """HOOK: brought in cousin to lighten work, big x2 weight drops between them"""
    bg(c,T,'red');newsprint(c,T,250,1360,.10,3,-3,YEL)
    hit=1.8;shock=T>=hit+.08
    shake(c,T,[hit+.08],18)
    head(c,T,0,'KINUHA SI PINSAN.',66,352,148,mx=950)
    strip(c,T,.35,'BAKIT BUMIGAT?',540,492,118,col=YEL,ink=NAVY,f='FR',r=-2.5)
    throw(c,halftone('register',405),540,1295,2,T,.1,'b',snd='paper')
    md='shock' if shock else 'happy'
    face(c,'ate',220,885,.70,md,(.55,0) if not shock else (.4,.25),-3,T=T)
    face(c,'pinsan',840,885,.70,md,(-.55,0) if not shock else (-.4,.25),3,T=T+.12)
    ev(.25,'pop',.35)
    throw(c,_weight_sprite(),540,955,-2,T,hit,'t',.95,snd='boom',vol=.8)
    if shock:
        ev(hit+.10,'hit',.45)
        ring(c,T,hit+.28,540,960,168,182,YEL,11,-5,.38)
    caption(c,T,'Kinuha mo si pinsan para gumaan. Bakit bumigat?',said=int(clamp(T/.42,0,8))+1)

def s02(c,T,D):
    """HOOK, second beat: the cousin takes a drink, the owner says nothing"""
    bg(c,T,'teal');newsprint(c,T,300,1300,.10,4,5,'#BFF5E4');shake(c,T,[2.05])
    head(c,T,0,'KUHA MUNA AKO,',66,350,175);strip(c,T,.4,'HA, INSAN?',590,490,140)
    throw(c,halftone('register',430),850,1235,4,T,0,0);face(c,'pinsan',320,960,.98,'talk',(.5,0),-2,T=T+.07);face(c,'ate',800,890,.66,'shy',(-.9,.6),2)
    throw(c,bottle(),560,1180,12,T,.6,'b',.95,snd='pop')
    throw(c,once('ls',lambda:label('LISTA MO NA LANG!','AC',62,PAPER,NAVY,6,30,20)),380,1395,-3,T,1.3,'l')
    caption(c,T,'Insan, kuha muna ako ng softdrinks, ha.',said=int(clamp(T/.36,0,7))+1)

def s03(c,T,D):
    """HIYA: thin torn crack appears behind Ate, tape seals her shy bubble"""
    bg(c,T,'navy');newsprint(c,T,250,1360,.16,5,4,'#2D4291')
    _crack(c,535,230,515,1520,io(pr(on(T,24),.2,.55)),w=16,seed=7,col_edge=PAPER,col_in='#070D28')
    head(c,T,0,'₱25 LANG.',66,355,175)
    strip(c,T,.35,'NAKAKAHIYA.',560,495,122,r=-2.5)
    face(c,'ate',385,1075,1.18,'shy',(-.8,.6),-2,T=T)
    throw(c,bottle(),795,1245,10,T,.4,'r',.68,snd='pop',vol=.35)
    # bubble tries to pop open twice before tape slaps it shut
    b_scale=0
    if T>=.45:
        if T<.9:b_scale=lerp(.55,1.0,ou(pr(T,.45,.22)))
        elif T<1.15:b_scale=lerp(1.0,.82,pr(T,.9,.22))
        elif T<1.5:b_scale=lerp(.82,1.02,ou(pr(T,1.15,.2)))
        else:b_scale=1.0
    if b_scale>0:
        put(c,bubble('Uh... insan...',390,PAPER,NAVY,32,54,'l'),720,765,-3,b_scale)
        ev(.48,'pop',.35)
    throw(c,tape(290,58),720,755,-14,T,1.5,'r',snd='paper',vol=.6)
    throw(c,tape(290,58),720,755,13,T,1.75,'l',snd='stamp',vol=.55)
    sample(c,T,.3)
    caption(c,T,'₱25 lang. Nakakahiyang pagsabihan. Tumahimik ka.',said=int(clamp(T/.52,0,6))+1)

def s04(c,T,D):
    """MATH: 30 small bottles fill 6 x 5 grid, coin ₱750 slams in front"""
    bg(c,T,'yellow');newsprint(c,T,250,1360,.10,6,-3,'#C88400')
    rays(c,520,1010,'#FFE66D',.42,18,1250,rot=T*.03)
    head(c,T,0,'₱25 × 30 =',540,355,165,col=NAVY,al='c')
    strip(c,T,.35,'₱750 / BUWAN',540,495,118,col=RED,ink=PAPER,f='AC',r=-2)
    b=bottle()
    for row in range(5):
        for col_i in range(6):
            idx=row*6+col_i
            x=185+col_i*134
            y=668+row*160
            t0=.22+(idx**.70)*.11
            rot=((idx%3)-1)*5+h1(idx,9)*4
            snd='tick' if idx%5==0 else None
            throw(c,b,x,y,rot,T,t0,'t',.33,snd=snd,vol=.32)
    shake(c,T,[1.80],14)
    throw(c,coin('₱750',370,YEL),520,1005,-4,T,1.72,'z',1.02,snd='coin',vol=.75)
    ring(c,T,2.08,520,1005,215,210,NAVY,14,-6,.42)
    sample(c,T,.3)
    caption(c,T,'Pero araw-araw? ₱750 sa isang buwan.',said=int(clamp(T/.55,0,6))+1)

def s05(c,T,D):
    """EMPATHY: neither is bad, just an unwritten blank sheet between them"""
    bg(c,T,'green');newsprint(c,T,250,1360,.11,7,3,'#074A20')
    head(c,T,0,'HINDI SIYA MASAMA.',540,352,126,al='c',mx=950)
    strip(c,T,.42,'HINDI KA MADAMOT.',540,492,96,col=YEL,ink=NAVY,f='FR',r=-1.8,mx=940)
    face(c,'pinsan',235,875,.74,'calm',(.85,0),-2,T=T)
    face(c,'ate',775,875,.74,'calm',(-.85,0),2,T=T+.1)
    qsheet=once('fr_blank_q',lambda:note(['','',''],None,410,'#FFF9DC',0,33,54,84))
    throw(c,qsheet,505,1165,-3,T,1.0,'b',.98,snd='paper',vol=.55)
    throw(c,tape(150,44),505,1005,4,T,1.25,'z',snd=None)
    if T>=1.25:
        q=pr(on(T,24),1.25,.18)
        c.save();c.translate(505,1185);c.rotate(-3);c.scale(lerp(1.5,1,ou(q)),lerp(1.5,1,ou(q)))
        text(c,'?',0,54,'AC',175,RED,'c',a=min(1,q*2.5));c.restore()
    hand(c,T,1.6,'walang usapan lang',505,1418,68,YEL,-2)
    caption(c,T,'Wala lang kayong pinag-usapan.',said=int(clamp(T/.7,0,4))+1)

def s06(c,T,D):
    """ESCALATION: crack tears straight through family dinner table, chairs tilt away"""
    bg(c,T,'purple');newsprint(c,T,250,1360,.12,8,-4,'#39108A')
    hit=1.1
    split=io(pr(on(T,24),hit,.28))
    shake(c,T,[hit+.06],20)
    head(c,T,0,'UMABOT SA',540,352,162,al='c')
    strip(c,T,.3,'FAMILY DINNER',540,492,116,col=YEL,ink=NAVY,r=-2.2)
    # 2 back chairs tucked behind table
    throw(c,halftone('monobloc',205,'#2C0A63','#F5EEFF'),300,825,-6,T,.18,'l',snd=None)
    throw(c,halftone('monobloc',205,'#2C0A63','#F5EEFF'),730,825,6,T,.22,'r',snd=None)
    throw(c,halftone('round_table',560,'#2C0A63','#F5EEFF'),515,990,0,T,.1,'b',snd='paper',vol=.4)
    # 2 outer front chairs turn away dramatically as crack lands
    put(c,halftone('monobloc',225,'#2C0A63','#F5EEFF'),210-split*42,1170+split*18,-6-split*24,1,1,1,flip=True)
    put(c,halftone('monobloc',225,'#2C0A63','#F5EEFF'),805+split*42,1170+split*18,6+split*24,1,1,1,flip=False)
    # red-thread crack rips straight through the dinner table
    if T>=hit:
        ev(hit,'paper',.95);ev(hit+.04,'boom',.55)
        _crack(c,515,595,515,1375,split,w=46,seed=19,col_edge=PAPER,col_in='#1E0A3D')
    hand(c,T,1.55,'tahimik na lang...',515,1415,66,YEL,-2)
    caption(c,T,'Umaabot hanggang family dinner.',said=int(clamp(T/.7,0,4))+1)

def s07(c,T,D):
    """TURN: not banned, just one clear sheet of paper"""
    bg(c,T,'kraft');newsprint(c,T,250,1360,.12,9,3,'#7A5126')
    head(c,T,0,'HINDI BAWAL.',540,352,162,col=NAVY,al='c')
    strip(c,T,.35,'1 PAPEL LANG',540,492,120,col=NAVY,ink=YEL,f='AC',r=-2)
    throw(c,_bawal_sign(),465,730,-5,T,.15,'l',.88,snd='paper',vol=.45)
    cross(c,T,.75,465,730,490,165,RED,20)
    pad=once('fr_s07_pad',lambda:note(['1. ____','2. ____','3. ____','4. ____'],'MALINAW NA RULES',580,'#FFFDF2',0,41,50,86))
    throw(c,pad,540,1155,2.5,T,1.45,'b',.95,snd='paper',vol=.65)
    throw(c,tape(185,52),540,862,-3,T,1.72,'z',snd=None)
    caption(c,T,'Isang papel lang. Apat na linya.',said=int(clamp(T/.55,0,6))+1)

def s08(c,T,D):
    """FRAMEWORK: four lines on a pad over a big clipboard"""
    bg(c,T,'blue');newsprint(c,T,250,1360,.12,10,-3,'#0B279A')
    head(c,T,0,'APAT NA LINYA',540,358,150,al='c',mx=950)
    throw(c,halftone('clipboard',650,'#071F86','#EAF0FF'),525,925,-2,T,.12,'b',snd='paper',vol=.45)
    ticks=int(clamp((T-.9)/.85,0,4))
    for i in range(4):ev(.9+i*.85,'tick',.55)
    n=once(('fr_s08_note',ticks),lambda:note(['Trabaho','Oras','Sweldo','Lahat ng kinuha, nakalista'],'RULES SA TINDAHAN',625,'#FFF6C9',ticks,21,52,98))
    throw(c,n,520,960,1.5,T,.35,'b',.96,snd='paper',vol=.5)
    throw(c,tape(185,50),520,635,-3,T,.65,'z',snd=None)
    hand(c,T,3.9,'isulat na!',525,1418,72,YEL,-2)
    caption(c,T,'Trabaho. Oras. Sweldo. At lahat ng kinukuha, nakalista.',said=int(clamp(T/.65,0,8))+1)

def s09(c,T,D):
    """STRONGEST CONTRAST: one red line, family on one side, business on the other, one page for both"""
    c.save();c.clipRect(RC(0,0,540,H));bg(c,T,'pink');c.restore();c.save();c.clipRect(RC(540,0,540,H));bg(c,T,'blue');c.restore()
    k=io(pr(on(T,24),.3,.5));p=poly([(540-16,0)]+[(540-16+h1(i,2)*7,H*i/24) for i in range(25)]+[(540+16+h1(24-i,5)*7,H*(24-i)/24) for i in range(25)]);c.save();c.clipRect(RC(0,0,W,H*k));c.drawPath(p,P(PAPER));c.restore();ev(.3,'paper',.7)
    head(c,T,.05,'PAMILYA',270,380,150,al='c',mx=440);head(c,T,.2,'NEGOSYO',810,380,150,al='c',mx=440)
    throw(c,halftone('round_table',400,'#7A0F3A','#FFF0F5'),268,640,-2,T,.35,'l');throw(c,halftone('monobloc',210,'#7A0F3A','#FFF0F5'),150,800,-5,T,.5,'l');throw(c,halftone('register',330,'#071F86','#EAF0FF'),820,650,3,T,.45,'r')
    throw(c,note(['Trabaho','Oras','Sweldo','Lahat ng kinuha, nakalista'],'ISANG PAPEL',690,ticks=int(clamp((T-1.1)/.35,0,4)),z=60,lh=118),540,1130,-2,T,.75,'b',1.06)
    throw(c,tape(210,60),540,795,3,T,1.0,'z',snd=None);rubber(c,T,2.5,'PATI SI BOSS',745,1010,84,RED,-8)
    caption(c,T,'Pareho ang rules. Pati ikaw, boss.',said=int(clamp((T-1.4)/.36,0,6))+1,y=1560)

def s10(c,T,D):
    """TRANSITION: chalkboard intro to exact words"""
    bg(c,T,'red');newsprint(c,T,250,1360,.10,11,4,YEL)
    head(c,T,0,'PAANO',540,342,182,al='c')
    strip(c,T,.25,'SASABIHIN?',540,482,124,col=YEL,ink=NAVY,r=-2.5)
    throw(c,halftone('chalkboard',520,'#142B22','#EAF8F1'),515,985,-2,T,.2,'t',snd='paper',vol=.6)
    throw(c,_slate_text(380,185),515,945,-2,T,.52,'z',snd=None)
    hand(c,T,1.05,'ganito lang ↓',520,1412,78,YEL,-3,d=.45)
    caption(c,T,'Paano sasabihin nang walang samaan ng loob?',said=int(clamp(T/.38,0,7))+1)

def s11(c,T,D):
    """SCRIPT: owner says the exact calm line in one clear bubble"""
    bg(c,T,'teal');newsprint(c,T,250,1360,.10,12,-3,'#BFF5E4')
    head(c,T,0,'“PARA WALANG',540,352,138,al='c',mx=950)
    strip(c,T,.35,'HULAAN.”',540,492,126,col=YEL,ink=NAVY,r=-2)
    face(c,'ate',245,1235,.84,'talk',(.6,-.3),-2,T=T)
    face(c,'pinsan',775,1255,.60,'calm',(-.7,-.3),3,T=T+.1)
    bub=bubble('Insan, gusto kong tumagal tayo rito. Isulat natin para walang hulaan.',640,PAPER,NAVY,34,48,'l')
    throw(c,bub,505,815,-1.5,T,.45,'z',1.0,snd='pop',vol=.55)
    caption(c,T,'Gusto kong tumagal tayo rito. Isulat natin.',said=int(clamp(T/.55,0,7))+1)

def s12(c,T,D):
    """PAYOFF: cousin shy smile checking the price on the list, 4th box ticks"""
    bg(c,T,'yellow');newsprint(c,T,250,1360,.11,13,3,'#C88400')
    head(c,T,0,'MAGKANO NGA ULIT?',540,360,118,col=NAVY,al='c',mx=940)
    face(c,'pinsan',225,920,.72,'shy',(.9,.2),-2,T=T)
    throw(c,bottle(),275,1265,9,T,.35,'b',.74,snd='pop',vol=.4)
    tk=4 if T>1.45 else 3
    n=once(('fr_s12_note',tk),lambda:note(['Trabaho','Oras','Sweldo','Softdrinks — ₱25'],'LISTAHAN',500,'#FFFDF2',tk,29,44,98))
    throw(c,n,655,955,2.5,T,.22,'r',1.0,snd='paper',vol=.5)
    throw(c,tape(145,44),655,632,-3,T,.5,'z',snd=None)
    if T>1.45:
        ev(1.48,'tick',.6);ev(1.62,'ok',.5)
        ring(c,T,1.52,650,1164,232,48,RED,9,2.5,.35)
    hand(c,T,1.75,'nakalista na!',655,1345,62,RED,-4)
    sample(c,T,.3)
    caption(c,T,'Sige. Magkano nga ulit \'yung softdrinks?',said=int(clamp(T/.48,0,6))+1)

def s13(c,T,D):
    """WARM RESOLUTION: table whole again, chairs slide back in, both happy"""
    bg(c,T,'green');newsprint(c,T,250,1360,.08,14,-3,'#074A20')
    rays(c,520,1040,MINT,.24,18,1250,rot=T*.04)
    head(c,T,0,'PAMILYA PA RIN.',540,352,144,al='c',mx=950)
    strip(c,T,.25,'MALINAW LANG.',540,492,118,col=YEL,ink=NAVY,r=-2)
    face(c,'ate',310,805,.74,'happy',(.55,0),-2,T=T)
    face(c,'pinsan',725,805,.74,'happy',(-.55,0),2,T=T+.1)
    throw(c,halftone('monobloc',215,'#074A20','#E8FFF0'),205,1225,-4,T,.38,'l',snd='pop',vol=.45)
    throw(c,halftone('monobloc',215,'#074A20','#E8FFF0'),815,1225,4,T,.42,'r',snd='pop',vol=.45)
    throw(c,halftone('round_table',500,'#074A20','#E8FFF0'),515,1185,0,T,.12,'b',snd=None)
    throw(c,_mini_list(),515,1085,-6,T,.78,'z',.92,snd='win',vol=.45)
    caption(c,T,'Pamilya pa rin. Malinaw lang.',said=int(clamp(T/.45,0,5))+1)

def s14(c,T,D):
    """QUESTION: slow push-in on one empty monobloc chair"""
    bg(c,T,'purple');newsprint(c,T,250,1360,.12,15,4,'#39108A')
    head(c,T,0,'ANO ANG RULE',540,352,154,al='c',mx=950)
    strip(c,T,.3,'NINYO?',540,492,132,col=YEL,ink=NAVY,r=-2.5)
    z=lerp(.94,1.06,ou(pr(T,0,D)))
    put(c,halftone('monobloc',450,'#2C0A63','#F5EEFF'),505,965,-3,z)
    ev(.45,'snap',.5)
    ring(c,T,.68,505,965,245,285,YEL,14,-5,.45)
    hand(c,T,1.15,'comment sa baba ↓',505,1412,74,YEL,-2)
    caption(c,T,'May kamag-anak ka ba sa negosyo?',said=int(clamp(T/.55,0,6))+1)

def s15(c,T,D):
    """CTA"""
    bg(c,T,'red');newsprint(c,T,250,1360,.08,16,-3,YEL)
    rays(c,540,820,YEL,.25,18,1250,rot=T*.05)
    follow(c,T)
    caption(c,T,'Follow for more business tips.',said=int(clamp(T/.35,0,5))+1)

SCENES=[
    (s01,4.5,'Kinuha mo si pinsan para gumaan ang trabaho. Bakit parang bumigat?'),
    (s02,4.0,'Insan, kuha muna ako ng softdrinks, ha. Lista mo na lang!'),
    (s03,4.5,'Twenty-five pesos lang. Nakakahiyang pagsabihan. Kaya... tumahimik ka.'),
    (s04,4.5,'Pero araw-araw? Seven hundred fifty pesos sa isang buwan.'),
    (s05,5.0,'Hindi siya masamang tao. Hindi ka rin madamot. Wala lang kayong pinag-usapan.'),
    (s06,4.0,"Kaya 'yung maliit na bagay, umaabot hanggang family dinner."),
    (s07,4.5,'Ang solusyon? Hindi kailangang bawal ang kamag-anak. Isang papel lang. Apat na linya.'),
    (s08,5.5,'Trabaho. Oras. Sweldo. At lahat ng kinukuha sa tindahan, nakalista.'),
    (s09,4.0,'Pareho ang rules. Pati ikaw, boss.'),
    (s10,3.0,'Paano sasabihin nang walang samaan ng loob? Ganito.'),
    (s11,5.0,'Insan, gusto kong tumagal tayo rito. Kaya isulat natin... para walang hulaan.'),
    (s12,3.5,"Sige. Um... magkano nga ulit 'yung softdrinks?"),
    (s13,3.0,'Pamilya pa rin. Malinaw lang.'),
    (s14,4.0,'Ikaw, may kamag-anak ka ba sa negosyo? Ano ang rule ninyo?'),
    (s15,3.0,'Follow for more business tips.'),
]
