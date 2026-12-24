"""A finished promo poster with no private files: python tools/poster-kit/demo.py -> renders/demo-poster.png"""
import os,sys,importlib.util
K=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('MK_ASSETS',os.path.join(K,'..','motion-kit','assets-local'))
from poster import *
s=importlib.util.spec_from_file_location('mkdemo',os.path.join(K,'..','motion-kit','demo.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);m.standin()
@im_('demo-poster')
def _(c):
    lin(c,0,0,W,1350,['#0A2BFF','#0038D6','#061A7A']);rays(c,540,760,WHITE,.09,30);glow(c,540,760,620,'#5AA2FF',.75);halft(c,0,900,W,450,'#04125E',.5,24,lambda u,v:v*.9)
    ribbon(c,[(-90,560),(60,380),(260,440),(150,580),(70,690),(-10,650),(-90,800)],58,'#FFD400',WHITE,.2,.9)
    logo(c,540,66,46,WHITE);block(c,'KUMPLETONG',540,196,'BV',150,'#FFD400','#061A7A',16,70,'#061A7A',9,960,skew=.16);block(c,'COMBO',540,372,'BV',214,WHITE,'#E2231A',20,70,'#061A7A',9,900,skew=.16)
    dv(c,'st/home.png',500,770,900,8,-8,0);dv(c,'storefront',880,850,300,4,-14,4);spark(c,70,520,40);spark(c,1000,540,34)
    strip(c,580,1158,860,150,WHITE,['QR + POS + PUSH NOTIF','WEBSITE + APP + STAMP CARD'],'#061A7A',0,z=64,pl=150,pr=250);sticker(c,158,1150,126,'#FFD400',['0%','COMMISSION'],rot=-12);ptab(c,920,1130,290,190,'#E2231A');foot(c);grain2(c)
o=os.path.join(K,'..','..','renders');save('demo-poster',1.,o);print('renders/demo-poster.png')
