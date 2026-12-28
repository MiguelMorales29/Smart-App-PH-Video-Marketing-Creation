"""Draws catalog.jpg: every cut-out, prop, person and mood in the kit with its name.  python tools/paper-kit/catalog.py [out.jpg]"""
import os,glob,sys
from paper import *
CELL=300
def items():
    for p in sorted(glob.glob(f'{CUTS}/*.png')):n=os.path.basename(p)[:-4];yield f"halftone('{n}')",lambda c,n=n:put(c,(lambda o:o)(halftone(n,200)),0,0,0,min(1,220/halftone(n,200).h))
    for k in WHO:yield f"face '{k}' happy",lambda c,k=k:face(c,k,0,-30,.42,'happy')
    for m in('worry','shock','shy','calm','talk','sleepy'):yield f"face 'ate' {m}",lambda c,m=m:face(c,'ate',0,-30,.42,m,T=.17)
    J=[('coin()',lambda:coin('₱45',190),1),('money()',lambda:once('m',lambda:bake(900,430,money())),.27),('receipt()',lambda:receipt([('Commission','60'),('Payment fee','22')],600,total=('BAWAS','155')),.36),('note()',lambda:note(['Trabaho','Oras','Sweldo'],'ISANG PAPEL',ticks=2),.36),
       ('bubble()',lambda:bubble('Boss, two pesos off bawat isa!'),.42),('bars()',lambda:bars([('Tipid','₱40',.12,YEL),('Natulog','₱420',.95,'#FF4A22')]),.28),('tin()',lambda:tin(),1.1),('tin(dull=True)',lambda:tin(dull=True),1.1),('store(1.0)',lambda:store(1.0),.25),('store(.25)',lambda:store(.25),.25),('store(.8,dusty=True)',lambda:store(.8,dusty=True),.25),('tape()',lambda:tape(),1),('tapedate()',lambda:tapedate('Jan 5'),1.2),('label()',lambda:label('YELLOW STRIP'),.22)]
    for n,f,s in J:yield n,lambda c,f=f,s=s:put(c,f(),0,0,-2,s)
I=list(items());cols=8;R=(len(I)+cols-1)//cols;s=skia.Surface(cols*CELL,R*(CELL+36));c=s.getCanvas();c.clear(C('#1746F2'))
for i,(n,f) in enumerate(I):
    x=i%cols*CELL;y=i//cols*(CELL+36);c.save();c.clipRect(RC(x,y,CELL,CELL+36));c.save();c.translate(x+CELL/2,y+CELL/2);f(c);c.restore();text(c,n,x+CELL/2,y+CELL+22,'SM',fit(n,'SM',20,CELL-16),WHITE,'c');c.restore()
o=sys.argv[1] if len(sys.argv)>1 else f'{HERE}/catalog.jpg';s.makeImageSnapshot().save(o,skia.kJPEG,86);print('ok',o,len(I),'pieces')
