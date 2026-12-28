"""Family rules, timed to the recorded voice. w('word') = the second that word is said, see voice.py and timing.json.
Ate is the owner, the young man is the cousin. Preview: python tools/paper-kit/stills.py videos/family-rules/scenes.py     Video (cloud): python videos/family-rules/render.py"""
import os,sys
HERE_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE_,'..','..','tools','paper-kit'));sys.path.insert(0,HERE_)
from paper import *
from voice import *
OWN,PIN='MAY-ARI','PINSAN'
def bottle(w=150,h=430,col='#8A2E12'):
    """plain soft drink bottle, no brand"""
    def d(c):
        p=skia.Path();p.moveTo(w*.36,34);p.lineTo(w*.64,34);p.lineTo(w*.66,120);p.cubicTo(w*.70,190,w,190,w,260);p.lineTo(w*.97,h-10);p.quadTo(w/2,h+8,w*.03,h-10);p.lineTo(0,260);p.cubicTo(0,190,w*.30,190,w*.34,120);p.close();c.drawPath(p,P(col));c.save();c.clipPath(p,True);c.drawRect(RC(0,262,w,96),P(PAPER));c.drawRect(RC(w*.72,0,w*.3,h),P('#000000',.18));c.drawRect(RC(w*.14,180,w*.09,h),P('#FFFFFF',.35));c.restore();c.drawRRect(rr(w*.31,0,w*.38,38,8),P(YEL));text(c,'₱25',w/2,332,'AC',66,NAVY,'c')
    return once('bottle',lambda:bake(w,h,d,border=9,g=.4))
def weight(w=320,h=340):
    def d(c):
        c.drawRRect(rr(w*.28,8,w*.44,92,40),S('#222631',34));c.drawRRect(rr(w*.28,8,w*.44,92,40),S('#3E4455',14));b=poly([(w*.18,86),(w*.82,86),(w*.97,h-16),(w*.03,h-16)]);c.drawPath(b,P('#1B1F29'))
        c.save();c.clipPath(b,True);c.drawRect(RC(0,86,w*.18,h),P('#FFFFFF',.10));c.drawRect(RC(w*.76,86,w*.24,h),P('#000000',.25));c.restore();c.drawPath(b,S('#3D4454',6));text(c,'×2',w/2,220,'AC',140,YEL,'c');text(c,'BIGAT',w/2,298,'AC',72,PAPER,'c')
    return once('weight',lambda:bake(w,h,d,border=10,g=.45,blur=16,sh=.5))
def bawal(w=780,h=300):
    def d(c):c.drawPath(tornrect(0,0,w,h,61,6),P(PAPER));c.drawPath(tornrect(14,14,w-28,h-28,62,4),P('#FFF3D1'));c.drawPath(tornrect(28,28,w-56,h-56,63,3),S(RED,11));text(c,'BAWAL ANG',w/2,132,'AC',96,RED,'c');text(c,'KAMAG-ANAK',w/2,240,'AC',116,NAVY,'c')
    return once('bawal',lambda:bake(w,h,d,border=6,g=.4,ss=1.5))
def slate(w=430,h=330):
    def d(c):c.drawRRect(rr(0,0,w,h,16),P('#192E26',.94));[text(c,s,w/2,y,'AC',fit(s,'AC',100,w-40),k,'c') for s,y,k in(('WALANG',105,WHITE),('SAMAAN',200,WHITE),('NG LOOB',297,YEL))]
    return once('slate',lambda:bake(w,h,d,sh=0,g=.3,pad=16))
def minilist(w=230,h=165):
    def d(c):
        c.drawPath(tornrect(0,0,w,h,81,4),P('#FFF8D6'));c.drawLine(42,0,42,h,S('#E8604C',2,.8))
        for i in range(4):y=34+i*31;c.drawRRect(rr(16,y-10,18,18,4),S(NAVY,2.5));p=skia.Path();p.moveTo(19,y-1);p.lineTo(24,y+5);p.lineTo(35,y-12);c.drawPath(p,S('#128A3E',4.5));c.drawLine(54,y+1,w-(32 if i<3 else 56),y+1,S(NAVY,5))
    return once('ml',lambda:bake(w,h,d,border=5,g=.35,pad=16,blur=6))
def crack(c,x0,y0,x1,y1,k,w=16,seed=7,edge=PAPER,ink=None):
    if k<=0:return
    q=jag(x0,y0,x1,y1,seed,11,14);c.save();c.clipRect(RC(0,y0-20,W,(y1-y0+40)*k));c.drawPath(poly([(x-w/2,y) for x,y in q]+[(x+w/2,y) for x,y in reversed(q)]),P(edge));ink and c.drawPath(poly([(x-w*.26,y) for x,y in q]+[(x+w*.26,y) for x,y in reversed(q)]),P(ink));c.restore()
RULES=['Trabaho','Oras','Sweldo','Kinuha: nakalista']

def s01(c,T,D):
    """HOOK: the cousin came to make work lighter, a weight drops"""
    w=at(1);h=w('bumigat',1,-.2);sh=T>=h+.1;bg(c,T,'red');newsprint(c,T,250,1360,.10,3,-3,YEL);shake(c,T,[h+.1],18)
    head(c,T,0,'KINUHA SI PINSAN.',66,360,165);strip(c,T,w('bakit'),'BAKIT BUMIGAT?',540,500,130,r=-2.5)
    throw(c,halftone('register',500),540,1240,2,T,0,0,snd=None)
    md='shock' if sh else 'happy';face(c,'ate',235,880,.80,md,(.5,.2),-2,T=T,tag=OWN,enter=False);face(c,'pinsan',845,880,.80,md,(-.5,.2),2,T=T,a=w('pinsan',1,-.3),tag=PIN);ev(w('pinsan',1,-.25),'pop',.4)
    throw(c,weight(),540,1030,-2,T,h,'t',1.05,snd='boom',vol=.85);ev(h+.1,'hit',.45);say(c,T)

def s02(c,T,D):
    """the cousin talks and takes a drink, the owner says nothing"""
    w=at(2);bg(c,T,'teal');newsprint(c,T,300,1300,.10,4,5,'#BFF5E4');head(c,T,0,'KUHA MUNA AKO,',66,350,180);strip(c,T,w('ha',1,-.2),'HA, INSAN?',590,492,145)
    throw(c,halftone('register',430),850,1290,4,T,0,'r',snd=None);face(c,'ate',830,860,.68,'shy',(-.9,.4),2,T=T,a=.1,tag=OWN)
    face(c,'pinsan',330,1000,1.02,'talk',(.6,0),-2,T=T,tag=PIN,rest='happy');throw(c,bottle(),655,1230,12,T,w('softdrinks'),'b',.98,snd='pop')
    throw(c,once('ls',lambda:label('LISTA MO NA LANG!','AC',84,YEL,NAVY,6,32,20)),660,1424,-2,T,w('lista'),'r');say(c,T)

def s03(c,T,D):
    """HIYA: she wants to say something, tape closes the bubble"""
    w=at(3);n=w('nakakahiyang');tp=w('tumahimik');bg(c,T,'navy');newsprint(c,T,250,1360,.16,5,4,'#2D4291')
    head(c,T,0,'₱25 LANG.',66,360,200);strip(c,T,n,'NAKAKAHIYA.',560,500,135,r=-2.5);throw(c,bottle(),850,1230,10,T,.15,'r',.85,snd='pop',vol=.35)
    face(c,'ate',375,1035,1.14,'shy',(.6,-.4) if n+.4<T<tp else (-.8,.6),-2,T=T,tag=OWN);b=n+.5
    if T>=b:
        u=T-b;put(c,bubble('Uh... insan...',500,PAPER,NAVY,32,84,'l'),750,735,-3,.55+.45*ou(min(1,u/.2)) if u<.5 else 1-.12*abs(math.sin((u-.5)*5)) if T<tp else .97);ev(b,'pop',.4)
    throw(c,tape(520,78),752,720,-14,T,tp,'r',snd='paper',vol=.7);throw(c,tape(520,78),752,740,13,T,tp+.45,'l',snd='stamp',vol=.6);sample(c,T,.3);say(c,T)

def s04(c,T,D):
    """25 a day becomes 750 a month"""
    w=at(4);t=w('seven');f=w('fifty');bg(c,T,'yellow');rays(c,520,1010,'#FFE66D',.42,18,1250,rot=T*3);head(c,T,0,'₱25 × 30 =',540,360,190,col=NAVY,al='c');strip(c,T,f,'₱750 / BUWAN',540,502,130,col=RED,ink=PAPER,f='AC',r=-2)
    for r in range(5):
        for k in range(6):i=r*6+k;throw(c,bottle(),165+k*150,668+r*175,((i%3)-1)*5+h1(i,9)*4,T,.1+(i**.75)*.13,'t',.37,snd='tick' if i%4==0 else None,vol=.32)
    shake(c,T,[f+.1],14);throw(c,coin('₱750',460,YEL),540,1015,-4,T,f,'z',1.02,snd='coin',vol=.8);ring(c,T,f+.35,540,1015,265,258,NAVY,14,-6,.42);sample(c,T,.3);say(c,T)

def s05(c,T,D):
    """nobody is bad, they just never talked about it"""
    w=at(5);a=w('hindi',2);n=w('wala');bg(c,T,'green');newsprint(c,T,250,1360,.11,7,3,'#074A20')
    if T<a:head(c,T,0,'HINDI SIYA MASAMA.',540,360,160,al='c')
    elif T<n:head(c,T,a,'HINDI KA MADAMOT.',540,360,160,al='c')
    else:head(c,T,n,'WALA LANG',540,365,185,al='c');strip(c,T,w('kayong'),'PINAG-USAPAN',540,505,130,r=-1.8)
    lk=T>=n;face(c,'pinsan',265,860,.80,'calm' if lk else 'happy',(.85,.2 if lk else 0),-2,T=T,tag=PIN);face(c,'ate',815,860,.80,'calm' if lk else 'happy' if T>a else 'calm',(-.85,.2 if lk else 0),2,T=T,tag=OWN)
    if T<n:ring(c,T,a if T>=a else w('siya'),815 if T>=a else 265,822,215,238,YEL,13,-4)
    else:throw(c,once('blank',lambda:note(['','',''],None,520,'#FFF9DC',0,33,54,96)),540,1335,-3,T,n,'b',.84,snd='paper',vol=.55);throw(c,tape(160,46),540,1172,4,T,n+.3,'z',snd=None);T>=n+.4 and text(c,'?',555,1405,'AC',lerp(300,210,ou(pr(on(T,24),n+.4,.18))),RED,'c')
    ev(n+.45,'pop',.4);say(c,T)

def s06(c,T,D):
    """the small thing reaches the family table"""
    w=at(6);h=w('family',1,-.25);k=io(pr(on(T,24),h,.28));bg(c,T,'purple');newsprint(c,T,250,1360,.12,8,-4,'#39108A');shake(c,T,[h+.06],20)
    head(c,T,0,'MALIIT LANG...' if T<w('umaabot') else 'UMABOT SA',540,360,180,al='c');strip(c,T,h,'FAMILY DINNER',540,500,128,r=-2.2);M=lambda z:halftone('monobloc',z,'#2C0A63','#F5EEFF')
    throw(c,M(225),290,830,-6,T,.1,'l',snd=None);throw(c,M(225),780,830,6,T,.15,'r',snd=None);throw(c,halftone('round_table',620,'#2C0A63','#F5EEFF'),535,1020,0,T,0,'b',snd='paper',vol=.4)
    if not k:throw(c,bottle(),535,735,3,T,w('maliit'),'t',.62,snd='pop',vol=.4)
    e=1-ou(pr(T,.1,.35));put(c,M(250),215-k*48-e*700,1215+k*18,-6-k*24,1,1,1,flip=True);put(c,M(250),855+k*48+e*700,1215+k*18,6+k*24)
    if T>=h:crack(c,540,600,540,1430,k,w=52,seed=19,ink='#1E0A3D')
    ev(h,'paper',1);ev(h+.04,'boom',.7);say(c,T)

def s07(c,T,D):
    """not banned, just one page with four lines"""
    w=at(7);b=w('bawal');p=w('isang');n=w('apat');bg(c,T,'kraft');newsprint(c,T,250,1360,.12,9,3,'#7A5126')
    if T<b:head(c,T,0,'ANG SOLUSYON?',540,365,180,col=NAVY,al='c')
    elif T<p:head(c,T,b,'HINDI BAWAL.',540,365,190,col=NAVY,al='c')
    else:head(c,T,p,'ISANG PAPEL',540,365,190,col=NAVY,al='c');strip(c,T,n,'4 NA LINYA',540,508,145,col=NAVY,ink=YEL,f='AC',r=-2)
    if T<p+.3:throw(c,bawal(),540,900,-4,T,w('hindi'),'l',1.1,snd='paper',vol=.45,out=p,od='l');cross(c,T,b,540,900,700,250,RED,30) if T<p else None
    if T<w('hindi',1,.1):throw(c,once('qq',lambda:label('?','AC',420,YEL,NAVY,12,120,40)),540,980,5,T,.1,'z',snd='pop',out=w('hindi',1,-.2))
    k=int(clamp((T-n)/.16+1,0,4)) if T>=n else 0
    throw(c,once(('pad',k),lambda k=k:note([f'{i+1}. ______' if i<k else '' for i in range(4)],'RULES NATIN',780,'#FFFDF2',0,41,78,140)),540,1020,1.5,T,p,'b',1,snd='paper',vol=.65);[ev(n+i*.16,'tick',.4) for i in range(4)];throw(c,tape(200,56),540,640,-3,T,p+.3,'z',snd=None);say(c,T)

def s08(c,T,D):
    """one tick for each spoken rule"""
    w=at(8);t=[w('trabaho',1,0),w('oras'),w('sweldo'),w('nakalista',1,-.25)];bg(c,T,'blue');newsprint(c,T,250,1360,.12,10,-3,'#0B279A');head(c,T,0,'RULES SA TINDAHAN',540,385,190,al='c')
    k=sum(T>=q for q in t);[ev(q+.05,'tick',.6) for q in t];ev(t[3]+.2,'ok',.4);L=[q if i<k or(i==3 and T>=w('lahat')) else '' for i,q in enumerate(RULES)]
    throw(c,halftone('clipboard',760,'#071F86','#EAF0FF'),540,985,-2,T,0,'b',snd='paper',vol=.45)
    throw(c,once(('n8',k,tuple(L)),lambda k=k,L=tuple(L):note(list(L),'APAT LANG',780,'#FFF6C9',k,21,80,150)),540,1030,1.2,T,0,'b',1,snd=None);T>w('lahat') and throw(c,bottle(),915,820,12,T,w('kinukuha'),'r',.72,snd='pop',vol=.4);say(c,T)

def s09(c,T,D):
    """STRONGEST CONTRAST: family on one side, business on the other, one page for both"""
    w=at(9);c.save();c.clipRect(RC(0,0,540,H));bg(c,T,'pink');c.restore();c.save();c.clipRect(RC(540,0,540,H));bg(c,T,'blue');c.restore()
    k=io(pr(on(T,24),.05,.35));p=poly([(524,0)]+[(524+h1(i,2)*7,H*i/24) for i in range(25)]+[(556+h1(24-i,5)*7,H*(24-i)/24) for i in range(25)]);c.save();c.clipRect(RC(0,0,W,H*k));c.drawPath(p,P(PAPER));c.restore();ev(.05,'paper',.7)
    head(c,T,0,'PAMILYA',270,380,150,al='c',mx=440);head(c,T,.12,'NEGOSYO',810,380,150,al='c',mx=440)
    throw(c,halftone('round_table',400,'#7A0F3A','#FFF0F5'),268,610,-2,T,.05,'l',snd=None);throw(c,halftone('register',330,'#071F86','#EAF0FF'),820,625,3,T,.1,'r',snd=None)
    n=int(clamp((T-w('rules'))/.12+1,0,4)) if T>=w('rules') else 0;throw(c,once(('n9',n),lambda n=n:note(RULES,'ISANG PAPEL',820,ticks=n,z=80,lh=134)),540,1090,-1.5,T,.2,'b',1);throw(c,tape(210,60),540,735,3,T,.5,'z',snd=None)
    rubber(c,T,w('ikaw'),'PATI SI BOSS',765,1035,108,RED,-9);say(c,T)

def s10(c,T,D):
    """how to say it"""
    w=at(10);g=w('ganito');bg(c,T,'red');newsprint(c,T,250,1360,.10,11,4,YEL);head(c,T,0,'PAANO',540,360,205,al='c');strip(c,T,w('sasabihin'),'SASABIHIN?',540,505,140,r=-2.5)
    throw(c,halftone('chalkboard',620,'#142B22','#EAF8F1'),535,1080,-2,T,0,'b',snd='paper',vol=.6);throw(c,slate(),535,1045,-2,T,w('walang'),'z',snd='swish',vol=.4)
    throw(c,once('gan',lambda:label('GANITO!','AC',170,YEL,NAVY,33,46,26)),560,1330,-5,T,g,'z',snd='stamp',vol=.6);say(c,T)

def s11(c,T,D):
    """the owner says the exact words"""
    w=at(11);k=w('kaya');p=w('para');bg(c,T,'teal');newsprint(c,T,250,1360,.10,12,-3,'#BFF5E4')
    if T<k:head(c,T,0,'SABIHIN MO:',540,360,180,al='c')
    else:head(c,T,k,'ISULAT NATIN',540,360,180,al='c')
    strip(c,T,p,'PARA WALANG HULAAN',540,500,118,f='AC',r=-2)
    if T<k:throw(c,bubble('Insan, gusto kong tumagal tayo rito.',880,PAPER,NAVY,34,92,'l'),540,730,-1.5,T,.1,'z',1,snd='pop',vol=.55)
    else:throw(c,bubble('Isulat natin, para walang hulaan.',880,PAPER,NAVY,36,92,'l'),540,730,1,T,k,'z',1,snd='pop',vol=.55)
    face(c,'pinsan',835,1235,.62,'calm' if T<p else 'happy',(-.8,-.1),3,T=T,a=.1,tag=PIN);face(c,'ate',330,1155,.92,'talk',(.6,-.1),-2,T=T,tag=OWN,rest='happy')
    say(c,T)

def s12(c,T,D):
    """the cousin asks the price, it is on the list now"""
    w=at(12);m=w('magkano');q=w('softdrinks');bg(c,T,'blue');newsprint(c,T,250,1360,.12,13,3,'#0B279A')
    if T<m:head(c,T,0,'SIGE... UM...',540,365,185,al='c')
    else:head(c,T,m,'MAGKANO',540,360,195,al='c');strip(c,T,w('nga'),'NGA ULIT?',540,502,145,r=-2)
    k=T>=q+.2;throw(c,once(('n12',k),lambda k=k:note(['Trabaho','Oras','Sweldo','Softdrinks ₱25'],'LISTAHAN',600,'#FFFDF2',4 if k else 3,29,64,118)),730,950,2.5,T,0,'r',1,snd='paper',vol=.5);ev(q+.25,'tick',.6);ev(q+.4,'ok',.4);ring(c,T,q+.25,745,1180,285,58,RED,10,2.5,.3)
    face(c,'pinsan',285,1130,.94,'talk',(.8,-.1) if T>m else (-.5,.5),-2,T=T,tag=PIN,rest='shy');throw(c,bottle(),610,1350,9,T,q,'b',.55,snd='pop',vol=.4);sample(c,T,q);say(c,T)

def s13(c,T,D):
    """the table is whole again"""
    w=at(13);bg(c,T,'green');newsprint(c,T,250,1360,.08,14,-3,'#074A20');rays(c,520,1040,'#1BA84F',.45,18,1250,rot=T*3);head(c,T,0,'PAMILYA PA RIN.',540,360,175,al='c');strip(c,T,w('malinaw'),'MALINAW LANG.',540,500,130,r=-2)
    face(c,'ate',300,850,.82,'happy',(.55,0),-2,T=T);face(c,'pinsan',780,850,.82,'happy',(-.55,0),2,T=T,a=.08);M=lambda z:halftone('monobloc',z,'#074A20','#E8FFF0')
    throw(c,halftone('round_table',640,'#074A20','#E8FFF0'),540,1245,0,T,0,'b',snd=None);throw(c,M(250),165,1210,-4,T,.2,'l',snd='pop',vol=.45);throw(c,M(250),915,1210,4,T,.28,'r',snd='pop',vol=.45);throw(c,minilist(),540,1085,-6,T,w('malinaw'),'z',1.05,snd='win',vol=.45);say(c,T)

def s14(c,T,D):
    """question to the viewer"""
    w=at(14);a=w('ano');bg(c,T,'purple');newsprint(c,T,250,1360,.12,15,4,'#39108A')
    if T<a:head(c,T,0,'MAY KAMAG-ANAK',540,360,175,al='c');strip(c,T,w('negosyo'),'SA NEGOSYO MO?',540,502,130,r=-2.5)
    else:head(c,T,a,'ANO ANG RULE',540,360,180,al='c');strip(c,T,w('ninyo'),'NINYO?',540,505,155,r=-2.5)
    z=lerp(.95,1.05,io(pr(T,0,D)));put(c,halftone('monobloc',480,'#2C0A63','#F5EEFF'),540,975,-3,z);ev(.1,'snap',.5)
    throw(c,once('stk',lambda:label('RESERVED: KAMAG-ANAK','AC',66,PAPER,NAVY,61,30,16)),540,895,-6,T,w('kamag'),'z',snd='paper',vol=.5);hand(c,T,a+.15,'comment mo!',540,1460,100,YEL,-2,.35);say(c,T)

def s15(c,T,D):
    """follow"""
    w=at(15);bg(c,T,'red');newsprint(c,T,250,1360,.08,16,-3,YEL);rays(c,540,760,'#FF784E',.38,16,1300,T*3)
    face(c,'ate',310,1262,.58,'happy',(.3,-.5),-2,T=T,tag=OWN);face(c,'pinsan',770,1262,.58,'happy',(-.3,-.5),2,T=T,a=.12,tag=PIN);follow(c,T);say(c,T)

SCENES=[(f,D_(i),' '.join(q[1] for q in TM['scenes'][i-1]['words'])) for i,f in enumerate([s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15],1)]
