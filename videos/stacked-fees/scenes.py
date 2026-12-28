"""Stacked fees. Scenes 1 and 7 are finished examples: match their size, layers and polish in the scenes you add.
See brief.md for the scene table. Preview: python tools/paper-kit/stills.py videos/stacked-fees/scenes.py"""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','paper-kit'))
from paper import *

FEES=[('Commission 6%','60'),('Shipping program 5.5%','55'),('Payment fee 2.24%','22'),('Growth fee 1.5%','15'),('Per order fee','3')]

def _fee_slip(tag,name,amt,w=410,h=150,col=PAPER,ink=NAVY,seed=10):
    def d(q):
        q.drawRect(RC(0,0,18,h),P(RED))
        text(q,name,34,h*.42,'PJ',fit(name,'PJ',34,w-58),ink)
        text(q,amt,w-26,h*.84,'AC',66,RED,'r')
        if tag:text(q,tag,34,h*.80,'SM',24,'#5B6478')
    return once(('sf_slip',name,amt,w,h,col,seed),lambda:paper(w,h,col,seed,d,8,6,ss=1.5))

def _tag_card(main_txt,sub_txt,w=520,h=210,col=PAPER,ink=NAVY,accent=RED,seed=30,main_z=120):
    def d(q):
        q.drawRRect(rr(18,18,w-36,h-36,16),S(accent,5))
        text(q,sub_txt,w/2,64,'SM',fit(sub_txt,'SM',28,w-70),accent,'c')
        text(q,main_txt,w/2,h*.78,'AC',fit(main_txt,'AC',main_z,w-64),ink,'c')
    return once(('sf_tag',main_txt,sub_txt,w,h,col,seed),lambda:paper(w,h,col,seed,d,9,6,ss=1.5))

def _formula_card(w=860,h=700):
    def d(q):
        q.drawRect(RC(0,0,w,108),P(NAVY))
        text(q,'PRICE FORMULA · SAVE THIS',w/2,70,'AC',fit('PRICE FORMULA · SAVE THIS','AC',52,w-60),YEL,'c')
        # Block 1
        q.drawRRect(rr(44,148,w-88,210,16),P('#FFF4CC'))
        q.drawRRect(rr(44,148,w-88,210,16),S(NAVY,4))
        text(q,'STEP 1 · REAL FEE %',74,200,'SM',30,NAVY)
        text(q,'₱ na bawas ÷ benta = %',w/2,298,'AC',fit('₱ na bawas ÷ benta = %','AC',68,w-140),NAVY,'c')
        # Block 2
        q.drawRRect(rr(44,394,w-88,242,16),P('#E6F0FF'))
        q.drawRRect(rr(44,394,w-88,242,16),S('#0A35C9',4))
        text(q,'STEP 2 · TAMANG PRESYO',74,446,'SM',30,'#0A35C9')
        text(q,'(puhunan + tubo)',w/2,520,'AC',fit('(puhunan + tubo)','AC',62,w-140),NAVY,'c')
        text(q,'÷ (100% − %) = presyo',w/2,596,'AC',fit('÷ (100% − %) = presyo','AC',62,w-140),'#0A35C9','c')
        text(q,'Rates vary per app & category',w/2,674,'PJ',28,'#4B5563','c')
    return once('sf_formula_card',lambda:paper(w,h,PAPER,44,d,10,6,ss=1.5))

def _short_coupon(label_txt='₱845?',w=560,h=250):
    return once(('sf_short',label_txt,w,h),lambda:paper(w,h,'#CFE0FF',71,lambda q:(
        q.drawRect(RC(16,16,w-32,h-32),S('#0A35C9',5)),
        text(q,label_txt,w/2-20,h*.68,'AC',128,'#0A35C9','c'),
        text(q,'NATIRA PA?',40,h-30,'SM',24,'#0A35C9'),
    ),8,7,sides='trbl',ss=1.5))

def _s01(c,T,D):
    """HOOK: the 1,000 coupon is torn, only a 45 coin is left"""
    bg(c,T,'red');newsprint(c,T,560,900,.07);shake(c,T,[.55,1.75])
    head(c,T,.02,'₱1,000 BENTA.',66,390,215);strip(c,T,1.55,'₱45 ANG NATIRA.',540,560,165,f='AC')
    a,b=once('bill',lambda:torn_two(900,430,money(),610,560,12));k=ou(pr(on(T,20),.95,.45));ev(.95,'paper',.95)
    put(c,halftone('box',400),905,1010,8+h1(math.floor(T*4),1)*.3)
    put(c,a,505-52*k,850-12*k,-4-4*k,.98);put(c,b,505+66*k,850+34*k,-4+11*k,.98)
    face(c,'girl',300,1240,.86,'shock' if T>1.7 else 'happy',(.7,.2) if T>1.7 else None,T=T)
    throw(c,coin('₱45',350),770,1285,-9,T,1.62,'z',snd='coin');ring(c,T,2.0,770,1288,215,205,WHITE,12);sample(c,T,.3)
    caption(c,T,"Ang natira sa'yo? Forty-five pesos.",said=int(clamp((T-1.4)/.32,0,5))+1)

s01=_s01

def s02(c,T,D):
    """Seller overwhelmed packing orders"""
    bg(c,T,'navy');newsprint(c,T,280,1320,.11,4,-4,'#8FA6FF')
    head(c,T,0,'PUYAT SA PACK',66,375,185)
    # 3 stacked boxes dropping from top on the right
    throw(c,halftone('box',400),725,1235,-5,T,.12,'t',snd='pop',vol=.45)
    throw(c,halftone('box',360),700,985,7,T,.38,'t',snd='pop',vol=.45)
    throw(c,halftone('box',310),680,765,-8,T,.64,'t',snd='pop',vol=.45)
    # Shaking alarm clock + tape roll
    clk_rot=10*math.sin(T*28) if T>.8 else 0
    ev(.85,'tick',.45);ev(1.15,'tick',.45);ev(1.45,'tick',.45)
    throw(c,halftone('alarm_clock',240,'#C9251A','#FFF5F2'),205,830,-10+clk_rot,T,.22,'l',snd='tick',vol=.4)
    throw(c,halftone('tape_roll',180),450,1360,14,T,.55,'b',snd='paper',vol=.35)
    # Shocked seller + speech bubble
    throw(c,bubble('Ang dami ko ngang order!',520,PAPER,NAVY,33,54,'l'),340,590,-3,T,.45,'l',snd='pop',vol=.5)
    face(c,'girl',235,1135,.86,'shock',(.6,-.1),-2,T=T)
    caption(c,T,'Ha? Eh... ang dami ko ngang order!',said=int(clamp((T-.2)/.32,0,7))+1)

def s03(c,T,D):
    """Whole ₱1,000 coupon with empty receipt printing down under it"""
    bg(c,T,'kraft');newsprint(c,T,260,1360,.09,7,3,NAVY)
    head(c,T,0,'TINGNAN ANG',66,365,180,NAVY);strip(c,T,.35,'RESIBO',580,500,155,YEL,NAVY,f='AC',r=-3)
    # Receipt prints out in stepped motion from beneath the coupon
    ev(.45,'key',.35);ev(.75,'key',.35);ev(1.05,'key',.35);ev(1.35,'key',.35)
    rk=ou(pr(on(T,7),.38,1.35))
    rec=receipt([('Order online','₱1,000'),('Commission','?'),('Shipping program','?'),('Other fees','?')],640,'RESIBO',None,19,74)
    c.save();c.clipRect(RC(0,875,W,600))
    put(c,rec,540,875+(rec.h/2)*rk-18*(1-rk),1.2,1)
    c.restore()
    # Whole ₱1,000 coupon taped on top acts as printer mouth
    cpn=once('sf_whole_1k',lambda:bake(800,340,money('₱1,000',800,340),ss=1.5,g=.45))
    throw(c,cpn,540,810,-1.5,T,.12,'t',snd='paper',vol=.55)
    throw(c,tape(180,54),260,655,-22,T,.30,'z',snd=None);throw(c,tape(180,54),810,640,18,T,.36,'z',snd=None)
    sample(c,T,.3)
    caption(c,T,"Tingnan natin ang resibo. Sample lang 'to, ha.",said=int(clamp((T-.2)/.36,0,8))+1)

def s04(c,T,D):
    """First two big fee pieces tear off: -₱60 and -₱55"""
    bg(c,T,'teal');newsprint(c,T,280,1320,.10,9,-3,'#9CF2E7');shake(c,T,[.75,1.40])
    head(c,T,0,'−₱60',72,380,215);strip(c,T,.60,'−₱55',720,340,175,YEL,NAVY,f='AC',r=4)
    # Main ₱1,000 coupon left/top slightly shorter after 2 tears
    a,b=once('sf_bill_s04',lambda:torn_two(820,365,money('₱1,000',820,365),560,515,21))
    k1=ou(pr(on(T,18),.65,.42));k2=ou(pr(on(T,18),1.25,.42))
    put(c,a,470-18*k1,710-8*k1,-2-2*k1,.96);put(c,b,470+58*k2,735+48*k2,-2+12*k2,.94)
    # Falling torn fee slips staying clearly visible on screen
    ev(.68,'paper',.85);ev(1.28,'paper',.85);ev(1.58,'stamp',.5)
    p1=_fee_slip('6% FEE','Commission','−₱60',430,185,PAPER,NAVY,41)
    p2=_fee_slip('5.5% FEE','Shipping program','−₱55',440,185,YEL,NAVY,42)
    throw(c,p1,285,1125,-6,T,.68,'t',snd='paper',vol=.6)
    throw(c,p2,725,1235,5,T,1.28,'t',snd='paper',vol=.6)
    arrow(c,T,.88,(340,860),(290,940),(265,1015),YEL,10,34)
    arrow(c,T,1.46,(690,895),(735,990),(725,1115),YEL,10,34)
    sample(c,T,.25)
    caption(c,T,'Commission, ₱60. Shipping program, ₱55.',said=int(clamp((T-.2)/.55,0,5))+1)

def s05(c,T,D):
    """Three smaller fee pieces tear off; coupon is visibly shorter"""
    bg(c,T,'purple');newsprint(c,T,280,1320,.10,12,4,'#C9B3FF');shake(c,T,[.65,1.20,1.75])
    head(c,T,0,'−₱22  −₱15  −₱3',540,368,165,WHITE,'c')
    strip(c,T,.30,'3 PA NA BAWAS',540,488,112,YEL,NAVY,f='AC',r=-2)
    # Noticeably shorter coupon stub taped up top
    throw(c,_short_coupon('₱845',560,235),520,705,-2,T,.08,'t',snd='paper',vol=.45)
    throw(c,tape(160,48),290,598,-18,T,.22,'z',snd=None)
    # Three crisp torn fee slips fanned down clearly within safe zone
    s1=_fee_slip('2.24%','Payment fee','−₱22',430,170,PAPER,NAVY,51)
    s2=_fee_slip('1.5%','Growth fee','−₱15',430,170,'#FFE680',NAVY,52)
    s3=_fee_slip('FLAT FEE','Per order','−₱3',390,160,PAPER,NAVY,53)
    throw(c,s1,285,1010,-7,T,.60,'r',snd='paper',vol=.55)
    throw(c,s2,685,1125,6,T,1.15,'l',snd='paper',vol=.55)
    throw(c,s3,450,1325,-3,T,1.70,'b',snd='tick',vol=.6)
    ring(c,T,2.15,450,1325,220,96,YEL,10,-3)
    sample(c,T,.25)
    caption(c,T,'Payment ₱22. Growth ₱15. Per order ₱3 pa.',said=int(clamp((T-.2)/.42,0,8))+1)

def s06(c,T,D):
    """Full 5-row receipt totaling ₱155"""
    bg(c,T,'yellow');rays(c,540,940,'#FFE680',.55,18,1400,T*2.5);shake(c,T,[1.62])
    head(c,T,0,'₱155',72,375,225,NAVY);strip(c,T,.35,'BAWAS NA AGAD',615,425,120,NAVY,YEL,f='AC',r=-3)
    rec=receipt(FEES,730,'SAMPLE ORDER ₱1,000',('BAWAS','₱155'),29,74)
    throw(c,rec,515,980,-1.2,T,.18,'b',snd='stamp',vol=.7)
    ring(c,T,1.55,705,1232,155,82,RED,13,-4)
    ev(1.62,'boom',.55)
    # Small readable published-rates note above caption
    throw(c,once('sf_ratetag',lambda:paper(850,74,NAVY,66,lambda q:text(q,'Rates: 2026 published rates. Iba-iba per app at category.',425,48,'PJ',fit('Rates: 2026 published rates. Iba-iba per app at category.','PJ',27,800),PAPER,'c'),6,4)),510,1418,.4,T,1.85,'b',snd=None)
    sample(c,T,.25)
    caption(c,T,'Pero pag pinagsama... ₱155 bawas.',said=int(clamp((T-.2)/.45,0,5))+1)

def s07(c,T,D):
    """STRONGEST CONTRAST: same 1,000, what is taken away and what stays"""
    bg(c,T,'navy');newsprint(c,T,300,1300,.10,3,5,'#8FA6FF')
    head(c,T,0,'₱1,000 PASOK.',66,360,190);strip(c,T,.35,'SAAN NAPUNTA?',560,500,140)
    parts=[('PUHUNAN','₱800',800,'#1746F2',PAPER),('BAWAS NG APP','₱155',155,'#FF4A22',PAPER),('SA IYO','₱45',45,YEL,NAVY)];y=640;HH=800
    for i,(n,v,k,col,ink) in enumerate(parts):
        h=[300,205,150][i]
        def d(q,h=h,n=n,v=v,ink=ink,i=i):z=[170,130,110][i];text(q,n,46,h*.5+z*.20,'AC',[80,70,84][i],ink);text(q,v,834,h*.5+z*.36,'AC',z,ink,'r')
        o=once(('part',i),lambda:paper(880,h,col,60+i,d,9,6));gap=[0,18,40][i]*ou(pr(T,1.6,.4));throw(c,o,520+[0,18,-14][i],y+h/2+gap,[-.6,1.2,-2][i],T,.5+i*.35,'r');y+=h+6
    ring(c,T,2.0,510,y-42,482,112,WHITE,12,-1);hand(c,T,2.3,'wala pa ang packaging!',560,y+128,84);sample(c,T,.3)
    caption(c,T,'Forty-five na lang ang sa iyo.',said=int(clamp(T/.4,0,6))+1)

def s08(c,T,D):
    """Apps bring buyers — box surrounded by 3 happy faces"""
    bg(c,T,'green');rays(c,540,1040,'#1BA84F',.42,16,1300,-T*2.2)
    head(c,T,0,'DALA NILA',66,365,195);strip(c,T,.35,'ANG BUYERS',560,505,145,YEL,NAVY,f='FR',r=-3)
    # 3 happy faces popping in an arc above the parcel box (clear of right icon rail)
    if T>.25:ev(.30,'pop',.45);face(c,'kuya',215,790,.64,'happy',(.4,.5),-4,T=T)
    if T>.55:ev(.60,'pop',.45);face(c,'girl',535,715,.68,'happy',(0,.6),0,T=T)
    if T>.85:ev(.90,'pop',.45);face(c,'ate',845,790,.64,'happy',(-.4,.5),4,T=T)
    throw(c,halftone('box',380),520,1085,-2,T,.20,'b',snd='paper',vol=.5)
    hand(c,T,1.45,'helpful sila!',520,1412,82,YEL,-2)
    caption(c,T,'Hindi kalaban ang apps. Dala nila ang buyers.',said=int(clamp((T-.2)/.36,0,8))+1)

def s09(c,T,D):
    """The missing piece is pricing math — giant chalkboard"""
    bg(c,T,'red');newsprint(c,T,280,1320,.10,14,-5,INK)
    head(c,T,0,'ANG KULANG:',66,352,180);strip(c,T,.32,'MATH',560,488,150,YEL,NAVY,f='AC',r=-3)
    throw(c,halftone('chalkboard',580,'#1E1B18','#F4EFE6'),540,1115,-2,T,.18,'b',snd='paper',vol=.55)
    # Dark slate overlay card sitting inside the chalkboard frame
    def board(q):
        q.drawRect(RC(0,0,410,380),P('#1C2621'))
        q.drawRect(RC(14,14,382,352),S('#FBF8F0',3,.35))
        text(q,'PRESYO',205,160,'CB',100,WHITE,'c')
        text(q,'=  ?',205,292,'CB',136,YEL,'c')
    throw(c,once('sf_chalk_in2',lambda:bake(410,380,board,ss=1.5,g=.45,sh=.15,pad=20)),540,1085,-2,T,.38,'z',snd='swish',vol=.4)
    ring(c,T,1.05,595,1190,82,78,YEL,11,-6)
    caption(c,T,"Ang kulang, 'yung math bago mag-presyo.",said=int(clamp((T-.2)/.36,0,6))+1)

def s10(c,T,D):
    """Last 5 payouts: 4 back card corners peeking behind 1 big front card with clear 15.5%"""
    bg(c,T,'blue');newsprint(c,T,260,1340,.11,17,4,'#8CB0FF')
    head(c,T,0,'LAST 5 PAYOUTS',540,370,175,WHITE,'c')
    throw(c,halftone('clipboard',640,'#092070','#EEF3FF'),510,1035,-2,T,.10,'b',snd='paper',vol=.5)
    # 4 back payout card corners peeking cleanly around the top of the front card
    backs=[
        (285,855,-16,1,56),
        (415,815,-6,2,66),
        (595,815,6,3,68),
        (735,855,16,4,204),
    ]
    for i,(bx,by,ang,num,cx) in enumerate(backs):
        def mk_back(num=num,cx=cx):
            def d(q):
                q.drawPath(tornrect(0,0,260,320,90+num,6,'tb'),P('#F4EEDB'))
                q.drawRect(RC(0,0,260,16),P('#CBD5E1'))
                q.drawCircle(cx,68,34,P(YEL))
                q.drawCircle(cx,68,34,S(NAVY,3))
                text(q,f'#{num}',cx,83,'AC',40,NAVY,'c')
                for li in range(3):q.drawLine(36,136+li*38,224,136+li*38,S('#94A3B8',5))
            return bake(260,320,d,ss=1.5,g=.4)
        t0=.30+i*.22
        throw(c,once(('sf_backcard2',num),mk_back),bx,by,ang,T,t0,'t',.96,snd='tick' if i%2==0 else 'paper',vol=.32)
    # One big front payout card with unmistakable 15.5%
    def mk_front():
        w,h=580,455
        def d(q):
            q.drawPath(tornrect(0,0,w,h,99,7,'tb'),P('#FFFDF6'))
            q.drawRect(RC(0,0,w,92),P(NAVY))
            text(q,'PAYOUT #5',40,66,'AC',56,WHITE)
            q.drawRRect(rr(w-170,22,138,48,10),P(YEL))
            text(q,'5 OF 5',w-101,57,'AC',36,NAVY,'c')
            text(q,'TOTAL BAWAS RATE',w/2,158,'SM',30,'#475569','c')
            text(q,'15.5%',w/2,326,'AC',176,RED,'c')
            for di in range(18):q.drawLine(40+di*28,376,56+di*28,376,S('#94A3B8',3))
            text(q,'last 5 payouts average',w/2,422,'PJ',30,'#64748B','c')
        return bake(w,h,d,ss=1.5,g=.4)
    throw(c,once('sf_front_payout5',mk_front),515,1125,-1.5,T,1.18,'b',1.0,snd='stamp',vol=.65)
    throw(c,tape(180,50),515,896,2,T,1.42,'z',snd=None)
    ring(c,T,1.65,515,1170,234,106,YEL,11,-2,.4)
    caption(c,T,'Kunin ang last 5 payouts mo mamaya.',said=int(clamp((T-.2)/.36,0,7))+1)

def s11(c,T,D):
    """3-step formula note: BAWAS ÷ BENTA = TOTOONG %"""
    bg(c,T,'yellow');newsprint(c,T,280,1320,.08,21,-3,NAVY)
    head(c,T,0,'BAWAS ÷ BENTA',66,365,165,NAVY)
    strip(c,T,.35,'= TOTOONG %',540,505,132,NAVY,YEL,f='AC',r=-2)
    tk=int(clamp((T-.75)/.65,0,3))
    ev(.85,'tick',.45);ev(1.50,'tick',.45);ev(2.15,'tick',.45);ev(2.55,'ok',.45)
    nd=note(['1. Total ng bawas','2. Hatiin sa total benta','3. Isulat ang %'],'3 SIMPLE STEPS',800,'#FFF6C9',ticks=tk,seed=24,z=58,lh=128)
    throw(c,nd,520,1035,-1.5,T,.20,'b',snd='paper',vol=.5)
    throw(c,tape(200,56),235,705,-14,T,.45,'z',snd=None);throw(c,tape(200,56),805,695,12,T,.52,'z',snd=None)
    caption(c,T,'Total bawas ÷ total benta = totoong % mo.',said=int(clamp((T-.2)/.40,0,8))+1)

def s12(c,T,D):
    """Repricing payoff: ₱1,000 crossed out, ₱1,065 slams in (CASH SFX ONLY HERE)"""
    bg(c,T,'teal');newsprint(c,T,280,1320,.10,27,-4,'#9DF2E6');shake(c,T,[1.65])
    head(c,T,0,'₱1,000?',72,362,185);strip(c,T,1.45,'₱1,065',590,505,155,YEL,NAVY,f='AC',r=-2)
    # Old price tag struck through
    throw(c,_tag_card('₱1,000','OLD PRICE',430,180,'#F5F0E6',NAVY,RED,91,106),275,755,-5,T,.18,'l',snd='paper',vol=.45)
    cross(c,T,.75,275,755,360,135,RED,22)
    # Upgraded ₱1,065 price tag (bigger, cash sound ONLY here!)
    ev(1.62,'cash',.78)
    throw(c,_tag_card('₱1,065','NEW SAMPLE PRICE',670,260,YEL,NAVY,'#0A35C9',92,158),555,1010,-2,T,1.48,'z',snd='swish',vol=.55)
    throw(c,tape(180,52),320,880,-16,T,1.72,'z',snd=None)
    # Math proof line
    math_bar=once('sf_s12_math',lambda:paper(780,92,PAPER,95,lambda q:text(q,'₱1,065 − ₱165 − ₱800 = ₱100',390,60,'AC',fit('₱1,065 − ₱165 − ₱800 = ₱100','AC',52,730),NAVY,'c'),8,5))
    throw(c,math_bar,540,1225,1,T,2.15,'b',snd='paper',vol=.4)
    face(c,'girl',210,1385,.54,'happy',(.5,-.2),-3,T=T)
    hand(c,T,2.55,'₱100 tubo na!',620,1385,74,YEL,-2)
    sample(c,T,.25)
    caption(c,T,'Para sa ₱100 tubo: dapat ₱1,065 ang presyo.',said=int(clamp((T-.2)/.42,0,8))+1)

def s13(c,T,D):
    """Screenshot card: clean formula held still > 2 seconds"""
    bg(c,T,'kraft');newsprint(c,T,260,1360,.08,33,3,NAVY)
    head(c,T,0,"I-SAVE MO ’TO",540,375,185,NAVY,'c')
    # Lands cleanly by T=0.38s and holds rock-steady for the rest of the 3s scene
    throw(c,_formula_card(860,700),540,955,-0.8,T,.04,'b',snd='page',vol=.5)
    throw(c,tape(210,58),190,605,-20,T,.28,'z',snd=None)
    throw(c,tape(210,58),875,600,18,T,.34,'z',snd=None)
    hand(c,T,.65,'screenshot mo!',700,1378,76,NAVY,-3)
    caption(c,T,"I-save mo 'to bago ka mag-presyo ulit.",said=int(clamp((T-.15)/.32,0,7))+1)

def s14(c,T,D):
    """Viewer question with big empty __% coin"""
    bg(c,T,'purple');rays(c,540,1000,'#986BFF',.28,16,1300,T*2)
    head(c,T,0,'ILANG PERCENT',66,368,175);strip(c,T,.35,'ANG SA IYO?',555,505,142,YEL,NAVY,f='FR',r=-3)
    face(c,'girl',305,1085,.92,'happy',(0,0),0,T=T)
    # Big coin kept left of x=940 (center 700, radius 205 -> right edge 905)
    bob=math.sin(T*4.5)*10 if T>.6 else 0
    throw(c,coin('__%',410,YEL),700,945+bob,8*math.sin(T*2.5),T,.45,'z',snd='snap',vol=.55)
    hand(c,T,1.15,'comment sa baba!',715,1275,68,YEL,-3)
    caption(c,T,'Ikaw, ilang percent ang bawas sa last payout mo?',said=int(clamp((T-.2)/.32,0,9))+1)

def s15(c,T,D):
    """Follow end card"""
    bg(c,T,'red');rays(c,540,760,'#FF784E',.38,16,1300,T*3)
    follow(c,T)
    caption(c,T,'Follow for more business tips.',said=int(clamp((T-.15)/.35,0,5))+1)

SCENES=[
    (s01,5.0,"Nakabenta ka ng one thousand pesos online. Ang natira sa'yo? Forty-five pesos."),
    (s02,3.0,"Ha? Eh... ang dami ko ngang order!"),
    (s03,3.5,"Tingnan natin ang resibo. Sample lang 'to, ha."),
    (s04,4.5,"Commission, sixty pesos. Shipping program, fifty-five."),
    (s05,5.0,"Payment fee, twenty-two. Growth fee, fifteen. At bawat order, three pesos pa."),
    (s06,4.5,"Isa-isa, ang liit tingnan. Pero pag pinagsama... one hundred fifty-five pesos."),
    (s07,6.0,"Eight hundred ang puhunan mo. Kaya forty-five na lang. Wala pa diyan ang packaging, at ang puyat mo."),
    (s08,4.0,"Hindi kalaban ang apps. Sila ang nagdadala ng buyers."),
    (s09,3.0,"Ang kulang, 'yung math bago mag-presyo."),
    (s10,4.0,"Kaya mamaya, kunin ang last five payouts mo."),
    (s11,5.0,"Lahat ng bawas, divided by lahat ng benta. Ayan ang totoong percent mo."),
    (s12,6.5,"Sa sample natin, fifteen point five percent. Kung gusto mo ng one hundred pesos na tubo... dapat mga one thousand sixty-five ang presyo."),
    (s13,3.0,"I-save mo 'to bago ka mag-presyo ulit."),
    (s14,3.5,"Ikaw, ilang percent ang bawas sa last payout mo?"),
    (s15,3.0,"Follow for more business tips."),
]
