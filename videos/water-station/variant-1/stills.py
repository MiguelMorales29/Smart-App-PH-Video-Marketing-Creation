"""python stills.py [scene numbers]   previews and one sheet.   add --zones to see what the Facebook app covers"""
import sys,os
from concurrent.futures import ProcessPoolExecutor
from scenes import *
OUT=os.path.join(HERE,'previews')
def one(i):
    fn,D,k=SCENES[i-1];s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);c.save();fn(c,D*k,D);c.restore()
    if '--zones' in sys.argv:
        for r in((0,0,W,230),(0,1460,W,460),(0,0,51,H),(1029,0,51,H),(915,1060,165,860)):c.drawRect(RC(*r),P('#FF0000',.28))
    s.makeImageSnapshot().save(f'{OUT}/scene-{i:02d}.jpg',skia.kJPEG,92);return i
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);w=[int(q) for q in sys.argv[1:] if q[0]!='-'] or range(1,len(SCENES)+1)
    with ProcessPoolExecutor(4) as e:print(list(e.map(one,w)))
