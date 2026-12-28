"""Full shelf, timed to the recorded voice. w('word') = the second that word is said, see voice.py and timing.json.
The owner is Ate in every scene, the sales agent is Kuya. Preview: python tools/paper-kit/stills.py videos/full-shelf/scenes.py     Video (cloud): python videos/full-shelf/render.py"""
import os,sys
HERE_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE_,'..','..','tools','paper-kit'));sys.path.insert(0,HERE_)
from paper import *
from voice import *
OWN='MAY-ARI'
def closed(w=620,h=230):return once('closed',lambda:paper(w,h,'#D9281E',5,lambda c:(text(c,'SARADO',w/2,h*.76,'AC',190,PAPER,'c')),11,7))
def cal(a,b,w=270,h=290,seed=15):
    def d(q):
        q.drawRect(RC(0,0,w,82),P(RED));text(q,a,w/2,62,'AC',50,PAPER,'c');text(q,b,w/2,232,'AC',150,NAVY,'c');[q.drawCircle(x,22,12,P(PAPER)) for x in(62,w-62)]
    return once(('cal',a,b,w,h),lambda:paper(w,h,PAPER,seed,d,8,6,ss=1.5))
def gap(w=360,h=126):
    def d(q):q.drawRRect(rr(0,0,w,h,14),P('#2E190B'));q.drawRRect(rr(6,6,w-12,h-12,12),S(YEL,6));text(q,'BEST SELLER',w/2,54,'AC',44,YEL,'c');text(q,'0 LEFT',w/2,108,'AC',54,WHITE,'c')
    return once('gap',lambda:bake(w,h,d,ss=1.5,g=.3,pad=18,sh=.35))
def board(w,h,rows,seed=81):return once(('board',w,h),lambda:paper(w,h,'#E9D3A6',seed,lambda q:[q.drawRect(RC(0,(i+1)*h/rows-8,w,13),P('#A8713C')) for i in range(rows-1)]))

def s01(c,T,D):
    """HOOK: the shelves are full, the CLOSED sign still falls"""
    w=at(1);t=w('magsara');bg(c,T,'yellow');rays(c,540,1040,'#FFE680',.55,18,1400,T*3);shake(c,T,[t+.12])
    head(c,T,0,'PUNO ANG ESTANTE.',66,360,200,NAVY);strip(c,T,w('bakit'),'BAKIT NAGSARA?',540,500,140,NAVY,YEL)
    throw(c,store(1.0,900,900),540,1040,-1.2,T,0,0,snd=None);throw(c,closed(),540,1090,-9,T,t,'t',1.12,snd='boom',vol=.8)
    for x in(300,770):throw(c,tape(170,56),x,985+(-60 if x>500 else 72),-14,T,t+.22,'z',snd=None)
    say(c,T)

def s02(c,T,D):
    """empty shelf, worried owner, then a promo shows up"""
    w=at(2);k=w('mahina');pm=w('promo',1,-.2);bg(c,T,'navy');newsprint(c,T,280,1320,.10,6,4,'#8FA6FF')
    head(c,T,0,'BAKANTE?',66,365,205);strip(c,T,w('nakakakaba',1,.1),'KABADO.',600,505,152,YEL,NAVY,f='FR',r=-3)
    throw(c,store(.25,620,680),325,1010,-1.5,T,0,'l',snd='paper',vol=.5)
    for i in range(3):
        a=w('bakanteng')+i*.2;ev(a+.3,'pop',.3)
        if .38<T<a+.55:u=pr(T,a,.5);put(c,tin('#D9281E' if i%2==0 else '#128A3E',84,104),200+i*120,900+i*20+u*560,i*40*u,1,1-max(0,u-.7)*3)
    face(c,'ate',800,985,.82,'worry' if T>w('kasi') else 'calm',(-.7,.1),2,T=T,tag=OWN)
    hand(c,T,k,'mahina ba?',850,668,88,YEL,-3,.4)
    throw(c,once('promo',lambda:label('PROMO!','AC',190,RED,PAPER,9,50,30)),400,1130,-8,T,pm,'z',snd='hit',vol=.6);shake(c,T,[pm+.1]);say(c,T)

def s03(c,T,D):
    """the sales agent talks"""
    w=at(3);t2=w('two');t20=w('twenty');bg(c,T,'teal');newsprint(c,T,280,1320,.10,8,-4,'#9BF2E6')
    if T<t2:head(c,T,0,'BOSS!',66,385,240)
    else:head(c,T,t2,'₱2 OFF!',66,380,225)
    strip(c,T,t20,'BASTA 20 PIECES',540,520,130,YEL,NAVY,f='AC',r=-2)
    throw(c,halftone('crate_plastic',400),770,1330,4,T,.5,'r',snd='paper',vol=.5);throw(c,halftone('box',350),800,1090,-5,T,1.0,'r',snd='pop',vol=.45);throw(c,halftone('box',290),770,850,7,T,1.5,'t',snd='pop',vol=.4);ev(.55,'whoosh',.4)
    face(c,'kuya',330,1065,1.06,'talk',(.6,-.1),-2,T=T,tag='SALES AGENT',rest='happy')
    throw(c,once('off',lambda:coin('−₱2',210)),170,712,-10,T,t2+.35,'z',snd='coin',vol=.4)
    sample(c,T,t2);say(c,T)

def s04(c,T,D):
    """20 tins rain in, 40 saved"""
    w=at(4);t=w('forty');bg(c,T,'green');rays(c,540,980,'#1BA84F',.42,16,1300,T*2);head(c,T,0,'20 PIECES',66,365,195) if T<w('tipid') else head(c,T,w('tipid'),'TIPID:',66,365,195)
    strip(c,T,t,'₱40',640,475,185,YEL,NAVY,f='AC',r=-3);put(c,board(860,620,4),500,920,.5);cols=['#D9281E','#1746F2','#128A3E','#FF7A1A']
    for i in range(20):r,k=divmod(i,5);throw(c,tin(cols[i%4],108,130),172+k*164,697+r*155,h1(i,2)*4,T,.02+i*.05,'t',snd='tick' if i%4==0 else None,vol=.22)
    face(c,'ate',265,1210,.72,'happy',(.6,-.3),-2,T=T,a=.5,tag=OWN);throw(c,coin('₱40',290,YEL),720,1310,-7,T,t,'z',snd='coin',vol=.6);ring(c,T,t+.35,720,1310,178,170,WHITE,12)
    sample(c,T,.3);say(c,T)

def s05(c,T,D):
    """one month later only 5 are gone"""
    w=at(5);t=w('five');bg(c,T,'kraft');newsprint(c,T,260,1360,.09,11,3,NAVY);head(c,T,0,'1 MONTH LATER',540,350,175,NAVY,'c')
    throw(c,halftone('wall_clock',330,'#0B1633','#FFFBF0'),300,560,-3,T,0,'l',snd='tick',vol=.45);an=T*14
    if T>.3:
        c.save();c.translate(300,560);c.drawLine(0,0,82*math.cos(an),82*math.sin(an),S(RED,10));c.drawLine(0,0,54*math.cos(an/12-1.2),54*math.sin(an/12-1.2),S(NAVY,11));c.drawCircle(0,0,12,P(NAVY));c.restore()
    dd=int(1+29*io(pr(T,.25,1.1)));[ev(.3+i*.22,'page',.4) for i in range(5)];put(c,cal('DAY',str(dd)),750,565,2+h1(dd)*2)
    put(c,board(900,640,4,83),505,1075,.4)
    for i in range(20):
        r,k=divmod(i,5);x=165+k*170;y=845+r*160
        if i<5:
            a=t+i*.09
            if T<a+.25:u=pr(T,a,.25);put(c,tin('#128A3E',110,132),x,y-u*u*500,h1(i,2)*3+u*20,1,1-u)
            else:text(c,'SOLD',x,y+20,'AC',58,'#0B6A2D','c')
        else:put(c,tin('#D9281E',110,132,dull=T>t+.5),x,y,h1(i,4)*3)
    ev(t+.05,'whoosh',.35);throw(c,once('l5',lambda:label('5 LANG!','AC',130,YEL,NAVY,42,40,22)),690,1130,-7,T,w('lang'),'z',snd='stamp',vol=.55);sample(c,T,.3);say(c,T)

def s06(c,T,D):
    """15 left, 420 pesos fall asleep"""
    w=at(6);tm=w('times');t4=w('four');z=w('natutulog');bg(c,T,'purple');newsprint(c,T,280,1320,.10,13,-4,'#C9B3FF')
    if T<tm:head(c,T,0,'15 PA!',66,370,215)
    else:head(c,T,tm,'15 × ₱28 =',66,365,195)
    strip(c,T,t4,'₱420',560,505,185,YEL,NAVY,f='AC',r=3);throw(c,halftone('pillows',860,'#2B1464','#F4EEFF'),520,1220,-2,T,0,'b',snd='swish',vol=.4)
    for i in range(15):
        r,k=divmod(i,5);tip=lerp(0,80+h1(i,7)*14,ou(pr(T,z+.2+i*.04,.45)));throw(c,tin('#D9281E',118,144,dull=True),178+k*170+h1(i,3)*10,790+r*170+h1(i,5)*8,tip,T,.05+i*.045,'t',snd='tick' if i%4==0 else None,vol=.25)
    for i in range(15):
        r,k=divmod(i,5);tip=lerp(0,80+h1(i,7)*14,ou(pr(T,z+.2+i*.04,.45)));throw(c,once('p28',lambda:label('₱28','AC',46,YEL,NAVY,71,14,8)),178+k*170+h1(i,3)*10,790+r*170+h1(i,5)*8,tip-4,T,tm+.35+i*.07,'z',snd='tick' if i%2==0 else None,vol=.3)
    ev(t4+.15,'stamp',.5);hand(c,T,z+.2,'Zzz...',880,655,130,YEL,-10,.5);sample(c,T,.3);say(c,T)

def s07(c,T,D):
    """STRONGEST CONTRAST: 5 tins left, 15 stay and turn grey"""
    w=at(7);n=w('nakulong');t=w('four');bg(c,T,'navy');newsprint(c,T,300,1300,.10,5,-5,'#8FA6FF')
    head(c,T,0,'TIPID: ₱40',66,350,190);strip(c,T,t-.1,'NAKULONG: ₱420',540,490,140,'#FF4A22',PAPER,'AC');put(c,once('b7',lambda:paper(960,820,'#E9D3A6',71,lambda q:[q.drawRect(RC(0,196+i*196,960,14),P('#A8713C')) for i in range(4)])),540,1010,.6)
    for i in range(20):
        r,k=divmod(i,5);x=176+k*182;y=720+r*196
        if i in(2,6,9,13,17):text(c,'SOLD',x,y+16,'AC',62,'#0B6A2D','c')
        else:put(c,tin('#D9281E',128,158,dull=T>n+.05*(i%5)),x,y,h1(i)*4)
    ev(n,'swish',.4);rubber(c,T,t+.25,'15 NAKATENGGA',540,1130,150,RED,-8);sample(c,T,.3);say(c,T)

def s08(c,T,D):
    """the best seller is out, no money to restock"""
    w=at(8);t=w('ubos');bg(c,T,'red');newsprint(c,T,280,1320,.10,16,-4,INK);head(c,T,0,'BEST SELLER:',66,362,190);strip(c,T,t,'UBOS NA!',560,502,160,YEL,NAVY,f='FR',r=-3);shake(c,T,[t+.1],8)
    throw(c,store(.85,800,800,dusty=True),600,1000,-1,T,0,'b',snd='swish',vol=.45);throw(c,tin('#128A3E',120,150,name='BEST'),655,905,-2,T,0,'b',snd=None,out=w('mo'),od='t')
    if T>w('mo'):throw(c,gap(),655,905,-2,T,t,'z',snd='err',vol=.5);ring(c,T,t+.35,655,905,225,105,YEL,14,-3)
    face(c,'ate',265,1165,.82,'worry',(.6,-.6),-2,T=T,tag=OWN);throw(c,once('rs',lambda:label('WALANG PANG-RESTOCK','AC',74,PAPER,NAVY,49,34,18)),650,1330,-3,T,w('walang'),'r',snd='paper',vol=.5);say(c,T)

def s09(c,T,D):
    """the Cavite study: 7 of 10 owners, never 70% of stores"""
    w=at(9);s0=w('sampung');p=w('pito');bg(c,T,'news');newsprint(c,T,260,1360,.11,22,2,NAVY)
    if T<s0:head(c,T,0,'MALIIT NA STUDY',540,365,175,NAVY,'c')
    elif T<p:head(c,T,s0,'10 MAY-ARI',66,370,215,NAVY)
    else:head(c,T,p,'7 SA 10',66,370,215,NAVY)
    strip(c,T,w('ganito'),'GANITO RIN',620,505,145,NAVY,YEL,f='AC',r=-2)
    throw(c,once('sheet',lambda:paper(940,740,'#FFFDF4',29,lambda q:(q.drawRect(RC(28,28,884,92),P(NAVY)),text(q,'NOVELETA, CAVITE',470,96,'AC',68,YEL,'c')),10,6,ss=1.4)),530,975,.5,T,0,'b',snd='page',vol=.5)
    for i in range(10):
        r,k=divmod(i,5);x=180+k*175;y=870+r*275;g=i<7 and T>p+i*.13
        if i<7:ev(p+i*.13,'tick',.35)
        throw(c,store(1.0,900,900,dusty=g),x,y,h1(i,4)*3,T,s0+i*.12,'z',.182,snd='pop' if i%3==0 else None,vol=.25)
        if g:throw(c,once('zz',lambda:label('Zzz','AC',44,YEL,NAVY,51,16,8)),x+8,y-4,-8,T,p+i*.13,'z',snd=None)
    if T<s0:throw(c,halftone('clipboard',330,'#0B1633','#FFFBF0'),530,1015,-4,T,.1,'b',out=s0-.2)
    throw(c,once('src',lambda:paper(900,72,NAVY,63,lambda q:text(q,'Pallera et al., 2026. 10 owners lang ang tinanong.',450,49,'PJ',fit('Pallera et al., 2026. 10 owners lang ang tinanong.','PJ',36,850),PAPER,'c'),6,4)),530,1415,.3,T,w('study'),'b',snd=None);say(c,T)

def s10(c,T,D):
    """the owner says it. Ate stands in for the owner in the study"""
    w=at(10);bg(c,T,'blue');newsprint(c,T,260,1360,.11,31,-3,'#8CB0FF');L=[('PARANG',190,w('parang'),0),('NATUTULOG',190,w('natutulog'),1),('YUNG PUHUNAN.',150,w('yung'),0)]
    def q(n):
        def d(k):
            for i,(s,z,_,hi) in enumerate(L[:n]):
                y=205+i*190
                if hi:k.drawPath(tornrect(60,y-155,780,180,72,5),P(YEL))
                text(k,s,450,y,'AC',fit(s,'AC',z,740),NAVY,'c')
        return once(('q',n),lambda:paper(900,660,PAPER,35,d,12,8,ss=1.5))
    throw(c,q(max(1,sum(T>=a for _,_,a,_ in L))),530,640,-1.5,T,0,'t',snd='paper',vol=.65);throw(c,tape(210,58),165,335,-16,T,.2,'z',snd=None);throw(c,tape(210,58),885,325,14,T,.25,'z',snd=None)
    face(c,'ate',540,1190,.78,'talk',(0,0),0,T=T,tag='SABI NG ISANG MAY-ARI',desk=640,rest='worry');say(c,T)

def s11(c,T,D):
    """the tape test, one step at a time"""
    w=at(11);i1=w('isulat');i2=w('idikit');bg(c,T,'yellow');newsprint(c,T,280,1320,.08,37,-3,NAVY);head(c,T,0,'TAPE TEST',66,370,215,NAVY);strip(c,T,.35,'30 DAYS',650,500,150,NAVY,YEL,f='AC',r=3)
    m=w('masking');step=1 if T<i1 else 2 if T<i2 else 3
    throw(c,once(('st',step),lambda step=step:label(['1. KUMUHA NG TAPE','2. ISULAT ANG DATE','3. IDIKIT SA 10 ITEMS'][step-1],'AC',80,PAPER,NAVY,41+step,34,18)),540,680,-1,T,[w('kumuha'),i1,i2][step-1],'l',snd='swish',vol=.35)
    if step<3:
        k=ou(pr(on(T),i1,.35));throw(c,halftone('tape_roll',lerp(560,560,k),'#0B1633','#FFFDF6'),540-190*k,1090+(130*k),-12+T*6,T,.05 if T<m else 0,'b',lerp(1,.62,k),snd='paper',vol=.5)
        if step==2:
            throw(c,tape(760,170,'#FFE680'),590,960,-3,T,i1,'r',snd='paper',vol=.6);u=pr(T,w('date'),.5);ev(w('date'),'swish',.3)
            if u>0:c.save();c.translate(590,960);c.rotate(-3);c.clipRect(RC(-380,-100,760*u,220));text(c,'Jan 5',0,52,'CB',160,NAVY,'c');c.restore()
    else:
        cnt=int(1+9*pr(T,w('ten'),1.2))
        for i,x in enumerate((205,520,835)):
            throw(c,tin('#D9281E',250,308,dull=True,name='SLOW'),x,1040,h1(i,9)*3,T,i2+i*.08,'b',snd='paper',vol=.35);throw(c,tapedate('Jan 5',250),x,955,h1(i,12)*6-2,T,w('ten')+i*.3,'z',snd='paper',vol=.55)
        throw(c,once(('cn',cnt),lambda cnt=cnt:label(f'{cnt} / 10 ITEMS','AC',96,NAVY,YEL,41,36,18)),520,1310,2,T,w('ten'),'b',snd=None);ev(w('hindi'),'stamp',.5)
    say(c,T)

def s12(c,T,D):
    """still there after 30 days: bundle it, move the money"""
    w=at(12);b=w('bundle');ib=w('ibenta');tp=w('tapos',1,-.2);il=w('ilipat');bg(c,T,'teal');newsprint(c,T,280,1320,.10,43,-4,'#9BF2E6')
    if T<b:head(c,T,0,'30 DAYS',66,370,205);strip(c,T,w('nandiyan'),'NANDIYAN PA RIN?',540,510,130,YEL,NAVY,f='AC',r=-2)
    elif T<tp:head(c,T,b,'I-BUNDLE!',66,370,205);strip(c,T,ib,'O MALIIT NA TUBO',540,510,130,YEL,NAVY,f='AC',r=-2)
    else:head(c,T,tp,'ILIPAT ANG PERA',66,365,180);strip(c,T,il,'SA BEST SELLER',560,505,135,YEL,NAVY,f='AC',r=-2)
    if T<b-.1:
        dd=int(1+29*io(pr(T,.05,.9)));put(c,once(('c30',dd),lambda:cal('DAY',str(dd),400,430)),300,880,-4);[ev(.1+i*.2,'page',.4) for i in range(4)];throw(c,tin('#D9281E',300,370,dull=True,name='SLOW'),730,1080,3,T,0,'r');throw(c,tapedate('Jan 5',300),730,990,-2,T,0,'r',snd=None)
    else:
        k=ou(pr(on(T),tp,.35));sc=lerp(1,.62,k);ox=lerp(500,255,k);oy=lerp(1010,1130,k);P2=lambda dx,dy:(ox+dx*sc,oy+dy*sc)
        for o,dx,dy,r,a in((tin('#D9281E',290,360,dull=True,name='SLOW'),-155,0,-4,0),(tin('#1746F2',290,360,name='MABENTA'),150,6,3,b)):x,y=P2(dx,dy);throw(c,o,x,y,r,T,a,'r' if dx>0 else 0,sc,snd='paper' if dx>0 else None)
        x,y=P2(0,-90);throw(c,tape(640,84),x,y,-3,T,b+.35,'z',sc,snd='paper',vol=.6);x,y=P2(0,265);throw(c,once('bt',lambda:label('BUNDLE','AC',100,RED,PAPER,45,40,20)),x,y,-4,T,b+.55,'b',sc,snd='stamp',vol=.5)
        x,y=P2(330,-190);throw(c,coin('+₱',170),x,y,8,T,w('tubo'),'z',sc,snd='coin',vol=.4)
        if T>tp:
            throw(c,tin('#128A3E',310,385,name='BEST'),770,1090,3,T,tp+.1,'r',snd='pop',vol=.55);arrow(c,T,w('pera'),(330,880),(520,700),(715,850),YEL,15,46)
            for i in range(4):
                a=il+i*.16
                if T>a:u=pr(T,a,.4);x=lerp(330,740,u);y=lerp(870,850,u)-170*math.sin(u*math.pi);u<1 and put(c,coin('₱',120,YEL),x,y,u*200)
            ev(il+.3,'cash',.78);ring(c,T,w('bestseller',1,.1),770,1090,215,245,YEL,14,3)
    say(c,T)

def s13(c,T,D):
    """not always full, always moving"""
    w=at(13);l=w('laging',2);bg(c,T,'green');rays(c,520,1010,'#1BA84F',.42,16,1300,T*3)
    if T<l:head(c,T,0,'HINDI LAGING PUNO',66,365,170)
    else:head(c,T,l,'LAGING',66,370,205);strip(c,T,w('umiikot'),'UMIIKOT!',600,505,165,YEL,NAVY,f='FR',r=-3)
    throw(c,store(.7,660,660),570,1035,-1,T,0,'z',snd=None);g=l-.1
    for i,(p,q,r) in enumerate((((330,690),(570,590),(815,690)),((955,800),(1015,1000),(955,1210)),((165,930),(130,810),(200,720)))):arrow(c,T,g+i*.2,p,q,r,YEL,17,50);ev(g+i*.2,'swish',.35)
    ev(w('umiikot')+.2,'win',.4);face(c,'ate',265,1165,.78,'happy',(.4,-.4),-2,T=T,tag=OWN);say(c,T)

def s14(c,T,D):
    """one lonely tin"""
    w=at(14);bg(c,T,'purple');rays(c,520,1040,'#986BFF',.28,16,1300,T*1.8);head(c,T,0,'IKAW, ANONG',66,368,190);strip(c,T,w('paninda'),'NAKATENGGA?',555,512,155,YEL,NAVY,f='FR',r=-3)
    p=lerp(.96,1.07,io(pr(T,0,D)));c.save();c.translate(505,1000);c.scale(p,p);c.translate(-505,-1000);throw(c,halftone('monobloc',470,'#1D0B4F','#F5F0FF'),505,985,-3,T,0,'b',snd='paper',vol=.45);throw(c,tin('#D9281E',205,254,dull=True,name='?'),505,830,6,T,.4,'t',snd='snap',vol=.55);ring(c,T,w('pinakamatagal'),505,830,178,188,YEL,13,-5);c.restore()
    hand(c,T,w('nang'),'comment mo!',540,1462,96,YEL,-2,.35);say(c,T)

def s15(c,T,D):
    """follow"""
    w=at(15);bg(c,T,'red');rays(c,540,760,'#FF784E',.38,16,1300,T*3);throw(c,store(.7,900,900),285,1275,-3,T,0,'b',.42);throw(c,tin('#128A3E',165,205,name='BEST'),640,1330,5,T,.3,'r');throw(c,coin('₱',210),850,1330,10,T,w('business'),'z',snd='coin',vol=.5)
    follow(c,T);say(c,T)

SCENES=[(f,D_(i),' '.join(q[1] for q in TM['scenes'][i-1]['words'])) for i,f in enumerate([s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15],1)]
