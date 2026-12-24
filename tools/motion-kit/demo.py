"""Try the kit with no private files: draws two stand-in screens, then a 9 second reel with music and sounds.
python tools/motion-kit/demo.py            -> renders/demo.mp4
python tools/motion-kit/demo.py --sheet    -> renders/demo.jpg (contact sheet only, takes seconds)"""
import os,sys
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets-local');os.environ.setdefault('MK_ASSETS',A)
from mk import *
def standin():
    for d in('shots','st'):os.makedirs(f'{HERE}/{d}',exist_ok=True)
    def save(p,w,h,fn):
        if os.path.exists(f'{HERE}/{p}'):return
        z=skia.Surface(w,h);fn(z.getCanvas(),w,h);open(f'{HERE}/{p}','wb').write(bytes(z.makeImageSnapshot().encodeToData()))
    def phone(c,w,h):
        c.clear(C('#1A0B08'));text(c,'Your shop',80,330,'BG',96,WHITE)
        for i in range(6):x=70+(i%2)*600;y=460+(i//2)*700;box(c,x,y,560,640,50,'#2A1713');box(c,x+40,y+40,480,360,36,('#E2231A','#FFB52E','#7A4A28')[i%3]);box(c,x+40,y+440,300,44,20,'#F6F1E6');box(c,x+40,y+520,160,44,20,'#8C6A5C')
    def laptop(c,w,h):
        c.clear(C('#F6F4EF'));box(c,0,0,500,h,0,'#EDE8E1');box(c,30,150,440,86,24,BLUE);text(c,'Good morning',560,220,'BG',72,NAVY)
        for i in range(3):box(c,560+i*770,290,730,160,36,WHITE)
        box(c,560,500,1420,1200,40,WHITE);box(c,2040,500,790,1200,40,WHITE);text(c,'₱24,100',2090,730,'BG',120,NAVY)
        for i in range(6):box(c,620,640+i*165,1300,130,30,'#F1F5FF');c.drawCircle(700,705+i*165,42,P(('#FFC9D6','#C9F2C7','#BFE3FF')[i%3]));box(c,780,680+i*165,340,34,16,'#C9D2E6');box(c,1640,665+i*165,240,80,26,'#DCE6FF')
    save('shots/storefront.png',1320,2868,phone);save('st/home.png',2880,1800,laptop)
def hook(c,u,D,s):
    title(c,u,s,['ISANG SYSTEM.','*SHOP MO.*'],230,130);dev3(c,u,'st/home.png',540,920,860,8,-8,0,.1,'b');dev3(c,u,'storefront',840,1230,330,4,-14,4,.4,'r')
def look(c,u,D,s):
    title(c,u,s,['BENTA MO,','*NAKALISTA*'],230,130);screen(c,u,'st/home.png',[(0,(70,640,940,588),(50,50,100)),(.8,(60,560,960,980),(84,50,31))],s,marks=[(1.6,3.2,(71.5,34,98,42),'Ngayong araw')]);cap(c,u,s,[(1.2,'Sample na *numbers*')],1650)
def end(c,u,D,s):
    title(c,u,s,['TARA NA'],260,170);count(c,u,.3,.8,0,399,peso,540,1000,'AEB',300,s['acc']);sub(c,u,s,'a month',1110,.9,64,s['ink'],'MB',al='c');logo(c,540,1700,44,s['ink'])
if __name__=='__main__':
    standin();V('demo','night','house',[(3,hook),(3.6,look,'cream','whip'),(3,end,'blue','circle')],seed=3);out=os.path.join(KIT,'..','..','renders');os.makedirs(out,exist_ok=True)
    if '--sheet' in sys.argv:sheet([('demo',[.5,1.5,2.6,3.2,4.5,6,7,9])],f'{out}/demo.jpg');print('renders/demo.jpg')
    else:print('seconds:',round(render('demo',out),1))
