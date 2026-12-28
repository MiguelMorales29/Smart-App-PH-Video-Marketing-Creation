"""Full shelf. Scenes 1 and 7 are finished examples: match their size, layers and polish in the scenes you add.
See brief.md for the scene table. Preview: python tools/paper-kit/stills.py videos/full-shelf/scenes.py"""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','paper-kit'))
from paper import *

def closed(w=620,h=230):
    return once('closed',lambda:paper(w,h,'#D9281E',5,lambda c:(text(c,'SARADO',w/2,h*.76,'AC',190,PAPER,'c')),11,7))

def _cal_page(top_txt,day_txt,w=270,h=290,seed=15):
    def d(q):
        q.drawRect(RC(0,0,w,82),P(RED))
        text(q,top_txt,w/2,58,'AC',42,PAPER,'c')
        text(q,day_txt,w/2,216,'AC',120,NAVY,'c')
        for rx in(62,w-62):q.drawCircle(rx,22,12,P(PAPER))
    return once(('fs_cal',top_txt,day_txt,w,h,seed),lambda:paper(w,h,PAPER,seed,d,8,6,ss=1.5))

def _gap_badge(w=310,h=106):
    def d(q):
        q.drawRRect(rr(0,0,w,h,14),P('#2E190B'))
        q.drawRRect(rr(6,6,w-12,h-12,12),S(YEL,6))
        text(q,'BEST SELLER',w/2,48,'SM',28,YEL,'c')
        text(q,'UBOS · 0',w/2,90,'AC',44,WHITE,'c')
    return once('fs_gap2',lambda:bake(w,h,d,ss=1.5,g=.3,pad=18,sh=.35))

def _s01(c,T,D):
    """HOOK: the shelves are full, the CLOSED sign still falls"""
    bg(c,T,'yellow');rays(c,540,1040,'#FFE680',.55,18,1400,T*3);shake(c,T,[1.62])
    head(c,T,.02,'PUNO ANG ESTANTE.',66,360,200,NAVY);strip(c,T,1.9,'BAKIT NAGSARA?',540,500,140,NAVY,YEL)
    throw(c,store(1.0,900,900),540,1040,-1.2,T,0,0);throw(c,closed(),540,1090,-9,T,1.5,'t',1.12,snd='boom',vol=.8)
    for x in(300,770):throw(c,tape(170,56),x,985+(-60 if x>500 else 72),-14,T,1.72,'z',snd=None)
    caption(c,T,'Puno ang estante. Puwede pa ring magsara.',said=int(clamp(T/.38,0,7))+1)

s01=_s01

def s02(c,T,D):
    """Empty shelf anxiety: store(.25) + worried ate + arrow"""
    bg(c,T,'navy');newsprint(c,T,280,1320,.10,6,4,'#8FA6FF')
    head(c,T,0,'BAKANTE?',66,365,205);strip(c,T,.35,'KABADO.',560,505,152,YEL,NAVY,f='FR',r=-3)
    # Nearly empty store shifted left so handwriting sits on clean navy wall under Ate
    throw(c,store(.25,580,620),330,1045,-1.5,T,.08,'l',snd='paper',vol=.5)
    # Loose tins dropping off early in the scene
    if T<1.2:
        for i in range(3):
            u=pr(T,.25+i*.18,.48)
            put(c,tin('#D9281E' if i%2==0 else '#128A3E',84,104),240+i*102,970+u*340,i*28*u,1-u*.3,1-u*.9)
    # Ate changes from calm to worry
    face(c,'ate',805,830,.70,'worry' if T>.95 else 'calm',(-.7,.3),3,T=T)
    ev(.95,'swish',.4);ev(.4,'pop',.4)
    arrow(c,T,1.10,(745,985),(665,1035),(585,995),YEL,12,36)
    hand(c,T,1.45,'mahina ba?',795,1210,56,YEL,-4)
    caption(c,T,'Nakakakaba kasi ang bakanteng estante.',said=int(clamp((T-.2)/.42,0,5))+1)

def s03(c,T,D):
    """Sales agent promo pitch: 2 pesos off, basta 20 pieces!"""
    bg(c,T,'teal');newsprint(c,T,280,1320,.10,8,-4,'#9BF2E6')
    head(c,T,0,'2 PESOS OFF!',66,368,185)
    # Sales agent (kuya) + speech bubble
    face(c,'kuya',265,915,.92,'talk',(.6,-.1),-2,T=T)
    throw(c,bubble('Basta 20 pieces!',520,PAPER,NAVY,39,58,'l'),635,610,-2,T,.38,'r',snd='pop',vol=.5)
    # Bulk boxes & plastic crate sliding from right (staying clear of right icon rail)
    ev(.65,'whoosh',.5)
    throw(c,halftone('crate_plastic',390),680,1180,5,T,.62,'r',snd='paper',vol=.5)
    throw(c,halftone('box',330),520,1265,-6,T,.88,'r',snd='pop',vol=.45)
    throw(c,halftone('box',270),665,985,8,T,1.12,'t',snd='pop',vol=.4)
    sample(c,T,.3)
    caption(c,T,'Boss! ₱2 off bawat isa. Basta 20 pieces.',said=int(clamp((T-.2)/.38,0,8))+1)

def s04(c,T,D):
    """20 tins rain into a 5x4 grid, ₱40 saving coin"""
    bg(c,T,'green');rays(c,540,980,'#1BA84F',.42,16,1300,T*2)
    head(c,T,0,'TIPID:',66,360,195);strip(c,T,.30,'₱40',560,495,155,YEL,NAVY,f='AC',r=-3)
    # Backing board for 20 tins
    put(c,once('fs_s04_board2',lambda:paper(820,620,'#E9D3A6',81,lambda q:[q.drawRect(RC(0,152+i*152,820,12),P('#A8713C')) for i in range(3)])),495,945,.5)
    cols=['#D9281E','#1746F2','#128A3E','#FF7A1A']
    for i in range(20):
        r,k=divmod(i,5)
        x=185+k*155;y=725+r*146
        t0=.15+i*.055
        throw(c,tin(cols[i%len(cols)],104,126),x,y,h1(i,2)*4,T,t0,'t',snd='tick' if i%4==0 else None,vol=.22)
    face(c,'ate',220,1365,.60,'happy',(.6,-.3),-2,T=T)
    throw(c,coin('₱40',265,YEL),650,1348,-7,T,1.38,'z',snd='coin',vol=.6)
    ring(c,T,1.72,650,1348,162,155,WHITE,11)
    sample(c,T,.3)
    caption(c,T,"Kinuha mo. Tipid ka ng ₱40. Ang galing, 'di ba?",said=int(clamp((T-.2)/.36,0,9))+1)

def s05(c,T,D):
    """1 month later: spinning wall clock, tearing calendar page, 20 tins (5 faded SOLD, 15 grey)"""
    bg(c,T,'kraft');newsprint(c,T,260,1360,.09,11,3,NAVY)
    head(c,T,0,'1 MONTH LATER',540,348,168,NAVY,'c')
    # Halftone wall clock with fast-spinning hands
    throw(c,halftone('wall_clock',310,'#0B1633','#FFFBF0'),315,610,-3,T,.12,'l',snd='tick',vol=.45)
    ang=T*14.0
    c.save();c.translate(315,610)
    c.drawLine(0,0,78*math.cos(ang),78*math.sin(ang),S(RED,10))
    c.drawLine(0,0,50*math.cos(ang/12-1.2),50*math.sin(ang/12-1.2),S(NAVY,11))
    c.drawCircle(0,0,12,P(NAVY));c.restore()
    # Calendar pages: Day 30 underneath, Day 1 tearing upward
    put(c,_cal_page('DAY','30',225,245,16),730,610,2)
    pk=ou(pr(on(T,18),.45,.55))
    ev(.48,'page',.6)
    if pk<1:put(c,_cal_page('DAY','1',225,245,15),730+190*pk,610-220*pk,-4-22*pk,1-pk*.15,1-pk)
    # 5x4 shelf: top row = 5 faded green tins with one SOLD tag; bottom 3 rows = 15 grey tins
    put(c,once('fs_s05_board20',lambda:paper(820,468,'#E9D3A6',83,lambda q:[q.drawRect(RC(0,114+i*110,820,11),P('#A8713C')) for i in range(4)])),505,1072,.4)
    fade_k=ou(pr(on(T,18),.75,.55))
    for i in range(20):
        r,k=divmod(i,5)
        x=215+k*145;y=912+r*108
        if i<5:
            put(c,tin('#128A3E',74,90),x,y,h1(i,2)*3,1,lerp(1.0,.28,fade_k))
        else:
            put(c,tin('#D9281E',74,90,dull=T>.95),x,y,h1(i,4)*3)
    throw(c,once('fs_s05_sold',lambda:label('SOLD','AC',48,'#128A3E',WHITE,42,34,12)),505,912,-3,T,1.05,'z',snd='stamp',vol=.5)
    hand(c,T,1.25,'5 lang ang nabenta!',505,1392,72,NAVY,-2)
    sample(c,T,.3)
    caption(c,T,'After one month... five lang ang nabenta.',said=int(clamp((T-.2)/.38,0,7))+1)

def s06(c,T,D):
    """15 tins asleep on halftone pillows = ₱420 sleeping capital"""
    bg(c,T,'purple');newsprint(c,T,280,1320,.10,13,-4,'#C9B3FF')
    head(c,T,0,'15 × ₱28 =',66,360,180);strip(c,T,.45,'₱420',590,502,165,YEL,NAVY,f='AC',r=3)
    # Count-up pill showing ₱28 -> ₱420
    n_cnt=int(clamp(pr(T,.3,1.5),0,1)*15)
    cnt_txt=f'{n_cnt} × ₱28 = ₱{n_cnt*28}'
    throw(c,once(('fs_cnt6',n_cnt),lambda cnt_txt=cnt_txt:label(cnt_txt,'AC',56,PAPER,NAVY,21,34,18)),480,655,-1.5,T,.2,'z',snd=None)
    # Big pillows backdrop
    throw(c,halftone('pillows',740,'#2B1464','#F4EEFF'),505,1155,-2,T,.18,'b',snd='swish',vol=.4)
    # 15 dull grey tins tipped sideways sleeping across the pillows
    for i in range(15):
        r,k=divmod(i,5)
        tx=205+k*145+h1(i,3)*14;ty=900+r*128+h1(i,5)*12
        tip=lerp(0,78+h1(i,7)*18,ou(pr(T,.35+i*.06,.45)))
        throw(c,tin('#D9281E',92,114,dull=True),tx,ty,tip,T,.2+i*.04,'t',snd=None)
    ev(1.85,'stamp',.5)
    hand(c,T,1.45,'Zzz... Zzz...',735,760,84,YEL,-8)
    sample(c,T,.3)
    caption(c,T,'Fifteen pa ang nakatengga. ₱420... natutulog.',said=int(clamp((T-.2)/.48,0,6))+1)

def s07(c,T,D):
    """STRONGEST CONTRAST: 5 tins leave, 15 stay and turn grey"""
    bg(c,T,'navy');newsprint(c,T,300,1300,.10,5,-5,'#8FA6FF')
    head(c,T,0,'TIPID: ₱40',66,350,180);strip(c,T,1.5,'NATULOG: ₱420',560,490,140,'#FF4A22',PAPER,'AC')
    c.save();put(c,once('board',lambda:paper(960,820,'#E9D3A6',71,lambda q:[q.drawRect(RC(0,196+i*196,960,14),P('#A8713C')) for i in range(4)])),540,1010,.6);c.restore()
    for i in range(20):
        r,k=divmod(i,5);x=176+k*182;y=720+r*196;sold=i in(2,6,9,13,17);out=.5+.12*i if sold else None
        if sold:
            throw(c,tin('#128A3E',128,158),x,y,h1(i)*3,T,0,0,snd=None) if T<.7+i*.03 else None
            if T>=.7+i*.03:text(c,'SOLD',x,y+16,'AC',44,'#128A3E','c')
        else:throw(c,tin('#D9281E',128,158,dull=T>1.2),x,y,h1(i)*4,T,0,0,snd=None)
    rubber(c,T,1.75,'15 NAKATENGGA',540,1130,150,RED,-8);sample(c,T,.3)
    caption(c,T,'Nakatipid ka ng ₱40. Nakulong ang ₱420.',said=int(clamp(T/.4,0,7))+1)

def s08(c,T,D):
    """Best seller sold out on dusty full shelf"""
    bg(c,T,'red');newsprint(c,T,280,1320,.10,16,-4,INK)
    head(c,T,0,'BEST SELLER:',66,360,180);strip(c,T,.35,'UBOS NA',560,498,152,YEL,NAVY,f='FR',r=-3)
    throw(c,store(.8,680,680,dusty=True),515,965,-1,T,.08,'b',snd='swish',vol=.45)
    # Bright empty gap punch-out right on middle shelf + ring
    throw(c,_gap_badge(310,106),515,925,-2,T,.55,'z',snd='err',vol=.55)
    ring(c,T,.95,515,925,195,88,YEL,13,-3)
    face(c,'girl',215,1325,.66,'worry',(.5,-.6),-2,T=T)
    throw(c,once('fs_s08_restock',lambda:label('walang pang-restock!','AC',48,PAPER,NAVY,49,26,14)),660,1392,-2,T,1.35,'r',snd='paper',vol=.5)
    caption(c,T,"At 'yung best seller mo? Ubos na.",said=int(clamp((T-.2)/.42,0,7))+1)

def s09(c,T,D):
    """Cavite study: 7 of 10 owners (NEVER '70% of stores')"""
    bg(c,T,'news');newsprint(c,T,260,1360,.11,22,2,NAVY)
    head(c,T,0,'7 SA 10',66,362,210,NAVY);strip(c,T,.35,'GANITO RIN',600,485,138,NAVY,YEL,f='AC',r=-2)
    # Torn newspaper grid card holding 10 mini stores in 2 rows of 5
    put(c,once('fs_s09_sheet',lambda:paper(880,680,'#FFFDF4',29,lambda q:(
        q.drawRect(RC(28,28,824,78),P(NAVY)),
        text(q,'NOVELETA, CAVITE · 10 OWNERS',440,80,'AC',fit('NOVELETA, CAVITE · 10 OWNERS','AC',44,780),YEL,'c'),
    ),10,6,ss=1.4)),510,985,.5)
    for i in range(10):
        r,k=divmod(i,5)
        sx=182+k*162;sy=885+r*245
        is_grey=i<7 and T>(.65+i*.22)
        if i<7:ev(.65+i*.22,'tick',.3)
        throw(c,store(1.0,900,900,dusty=is_grey),sx,sy,h1(i,4)*3,T,.18+i*.07,'z',s=.165,snd='pop' if i%3==0 else None,vol=.25)
        if is_grey:
            c.drawCircle(sx+48,sy-56,22,P(RED))
            text(c,'×',sx+48,sy-44,'AC',36,WHITE,'c')
    # Clear small source line above caption
    throw(c,once('fs_s09_src',lambda:paper(850,74,NAVY,63,lambda q:text(q,'Pallera et al., 2026. Noveleta, Cavite. 10 owners lang.',425,48,'PJ',fit('Pallera et al., 2026. Noveleta, Cavite. 10 owners lang.','PJ',27,800),PAPER,'c'),6,4)),505,1418,.3,T,2.2,'b',snd=None)
    caption(c,T,'Sampung may-ari sa Cavite. Pito, ganito rin.',said=int(clamp((T-.2)/.42,0,7))+1)

def s10(c,T,D):
    """Real owner quote — HUGE on torn paper, NO drawn face for the real person"""
    bg(c,T,'blue');newsprint(c,T,260,1360,.11,31,-3,'#8CB0FF')
    def qcard():
        w,h=860,780
        def d(q):
            text(q,'“',120,210,'FR',260,YEL,'c')
            text(q,'PARANG',w/2,275,'AC',148,NAVY,'c')
            # Yellow highlighter bar behind NATUTULOG
            q.drawPath(tornrect(80,318,700,152,72,5),P(YEL))
            text(q,'NATUTULOG',w/2,442,'AC',fit('NATUTULOG','AC',138,670),NAVY,'c')
            text(q,'YUNG PUHUNAN.”',w/2,610,'AC',fit('YUNG PUHUNAN.”','AC',106,770),NAVY,'c')
        return paper(w,h,PAPER,35,d,12,8,ss=1.5)
    throw(c,once('fs_quote',qcard),525,855,-1.5,T,.08,'z',snd='paper',vol=.65)
    throw(c,tape(210,58),195,465,-16,T,.28,'z',snd=None);throw(c,tape(210,58),845,455,14,T,.34,'z',snd=None)
    hand(c,T,.65,'— sabi ng isang may-ari',525,1375,78,YEL,-2)
    caption(c,T,'Parang natutulog yung puhunan.',said=int(clamp((T-.15)/.38,0,4))+1)

def s11(c,T,D):
    """30-day Tape Test: tape_roll + 3 big tins with Jan 5 masking tape + 1..10 counter"""
    bg(c,T,'yellow');newsprint(c,T,280,1320,.08,37,-3,NAVY)
    head(c,T,0,'TAPE TEST',66,368,205,NAVY);strip(c,T,.35,'30 DAYS',655,485,138,NAVY,YEL,f='AC',r=3)
    # Tape roll top left
    throw(c,halftone('tape_roll',300,'#0B1633','#FFFDF6'),255,700,-12,T,.18,'l',snd='paper',vol=.45)
    # Step badge top right
    cnt=int(clamp(pr(T,.6,2.2),0,1)*10)
    throw(c,once(('fs_tstep',cnt),lambda cnt=cnt:label(f'ITEM {cnt} / 10','AC',62,NAVY,YEL,41,30,16)),680,715,2,T,.35,'r',snd=None)
    # 3 big tins side by side (rightmost stays left of x=940)
    xs=[225,490,755]
    for i,x in enumerate(xs):
        throw(c,tin('#D9281E',196,242,dull=True,name='SLOW'),x,1075,h1(i,9)*3,T,.22+i*.15,'b',snd='paper',vol=.35)
        throw(c,tapedate('Jan 5',196),x,1010,h1(i,12)*6-2,T,.85+i*.55,'z',snd='paper',vol=.55)
    ev(2.55,'stamp',.6)
    hand(c,T,1.9,'sulat ang date ngayon!',490,1350,76,NAVY,-2)
    caption(c,T,'Masking tape, date ngayon. Idikit sa 10 items.',said=int(clamp((T-.2)/.42,0,8))+1)

def s12(c,T,D):
    """After 30 days: bundle grey + red tin, move cash to BEST SELLER (CASH SFX here)"""
    bg(c,T,'teal');newsprint(c,T,280,1320,.10,43,-4,'#9BF2E6');shake(c,T,[2.2])
    head(c,T,0,'30 DAYS?',66,368,185);strip(c,T,.35,'I-BUNDLE!',605,495,148,YEL,NAVY,f='AC',r=-3)
    # Left bundle: dull grey + bright red tin strapped together with tape & BUNDLE tag
    throw(c,tin('#D9281E',156,195,dull=True),215,990,-5,T,.18,'l',snd='paper',vol=.4)
    throw(c,tin('#D9281E',156,195),375,995,4,T,.32,'l',snd='paper',vol=.4)
    throw(c,tape(340,62),295,995,-3,T,.75,'z',snd='paper',vol=.5)
    throw(c,label('BUNDLE','AC',56,RED,PAPER,45,26,12),295,1150,-5,T,.95,'b',snd='stamp',vol=.5)
    # Coins jumping via curved arrow to BEST SELLER tin on right (center 760 -> right < 910)
    arrow(c,T,1.35,(445,895),(575,770),(710,875),YEL,13,40)
    throw(c,coin('₱',120,YEL),545,815,-8,T,1.55,'z',snd='coin',vol=.6)
    ev(2.15,'cash',.78)
    throw(c,tin('#128A3E',225,278,name='BEST'),755,1010,3,T,1.75,'r',snd='pop',vol=.55)
    throw(c,label('BEST SELLER','AC',42,YEL,NAVY,48,20,10),755,1215,2,T,2.05,'b',snd=None)
    ring(c,T,2.25,755,1010,165,180,YEL,11,3)
    caption(c,T,'After 30 days? I-bundle, ilipat sa best seller.',said=int(clamp((T-.2)/.42,0,8))+1)

def s13(c,T,D):
    """Bright moving store surrounded by 3 rotating circulation arrows"""
    bg(c,T,'green');rays(c,520,1010,'#1BA84F',.42,16,1300,T*3)
    head(c,T,0,'LAGING',66,368,195);strip(c,T,.30,'UMIIKOT',565,500,152,YEL,NAVY,f='FR',r=-3)
    throw(c,store(.7,640,640),515,990,-1,T,.12,'z',snd='win',vol=.45)
    # 3 curved circular arrows orbiting around the store (kept clear of x=940)
    arrow(c,T,.45,(360,640),(540,565),(720,645),YEL,14,40)
    arrow(c,T,.75,(825,840),(895,1025),(795,1215),YEL,14,40)
    arrow(c,T,1.05,(280,1265),(140,1055),(225,795),YEL,14,40)
    ev(.45,'swish',.35);ev(.75,'swish',.35);ev(1.05,'swish',.35)
    face(c,'ate',225,1325,.70,'happy',(.4,-.4),-2,T=T)
    caption(c,T,'Hindi kailangang puno. Kailangan, umiikot.',said=int(clamp((T-.2)/.42,0,5))+1)

def s14(c,T,D):
    """Lonely dusty tin sitting on monobloc chair — slow push-in"""
    bg(c,T,'purple');rays(c,520,1040,'#986BFF',.28,16,1300,T*1.8)
    head(c,T,0,'ANONG',66,368,195);strip(c,T,.30,'NAKATENGGA?',555,505,142,YEL,NAVY,f='FR',r=-3)
    push=lerp(.94,1.07,io(pr(T,0,D)))
    c.save();c.translate(505,980);c.scale(push,push);c.translate(-505,-980)
    throw(c,halftone('monobloc',420,'#1D0B4F','#F5F0FF'),505,985,-3,T,.15,'b',snd='paper',vol=.45)
    throw(c,tin('#D9281E',178,220,dull=True,name='?'),505,832,6,T,.52,'t',snd='snap',vol=.55)
    ring(c,T,.95,505,832,150,160,YEL,12,-5)
    c.restore()
    hand(c,T,1.3,'comment mo!',505,1418,76,YEL,-2)
    caption(c,T,'Anong paninda mo ang pinakamatagal nakatengga?',said=int(clamp((T-.2)/.38,0,6))+1)

def s15(c,T,D):
    """Follow end card"""
    bg(c,T,'red');rays(c,540,760,'#FF784E',.38,16,1300,T*3)
    follow(c,T)
    caption(c,T,'Follow for more business tips.',said=int(clamp((T-.15)/.35,0,5))+1)

SCENES=[
    (s01,4.5,"Puno ang estante. Pero puwede pa ring magsara ang tindahan. Bakit?"),
    (s02,4.5,"Nakakakaba kasi ang bakanteng estante. Parang mahina ang benta. Kaya pag may promo..."),
    (s03,4.0,"Boss! Two pesos off bawat isa. Basta... um, twenty pieces."),
    (s04,4.0,"Kinuha mo. Tipid ka ng forty pesos. Ang galing, 'di ba?"),
    (s05,3.0,"After one month... five lang ang nabenta."),
    (s06,5.5,"Fifteen pa ang nakatengga. Times twenty-eight pesos. Four hundred twenty pesos... natutulog sa estante."),
    (s07,4.0,"Nakatipid ka ng forty. Nakulong ang four hundred twenty."),
    (s08,4.0,"At 'yung best seller mo? Ubos na. Walang pang-restock."),
    (s09,6.0,"May maliit na study sa Cavite. Sampung may-ari ng sari-sari store. Pito sa kanila, ganito rin. Sabi ng isa..."),
    (s10,2.5,"Parang natutulog yung puhunan."),
    (s11,7.0,"Kaya subukan ang tape test. Kumuha ng masking tape. Isulat ang date ngayon. Idikit sa ten items na matagal nang hindi gumagalaw."),
    (s12,6.5,"After thirty days, nandiyan pa rin? I-bundle, o ibenta kahit maliit ang tubo. Tapos ang pera, ilipat sa best seller."),
    (s13,3.5,"Hindi kailangang laging puno. Kailangan, laging umiikot."),
    (s14,3.5,"Ikaw, anong paninda mo ang pinakamatagal nang nakatengga?"),
    (s15,3.0,"Follow for more business tips."),
]
