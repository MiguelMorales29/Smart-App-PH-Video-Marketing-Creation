"""Preview stills for a paper Reel. No render, no browser.
  python tools/paper-kit/stills.py videos/<name>/scenes.py            all scenes + one contact sheet
  python tools/paper-kit/stills.py videos/<name>/scenes.py 3 7        only scenes 3 and 7
  python tools/paper-kit/stills.py videos/<name>/scenes.py --motion   three moments per scene, to judge the movement
  add --zones to draw the Facebook button areas in red (for checking only)

scenes.py holds the scene functions and a list:
  SCENES=[(function, seconds, 'spoken words for this scene'), ...]
Pictures go to videos/<name>/previews/. That folder also gets cues.json: every sound a scene asks for, with its time.
"""
import sys,os,json,importlib.util
H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H_)
from paper import W,H,P,S,RC,mk,skia
def frame(fn,T,D,zones=False):
    s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);c.save();fn(c,T,D);c.restore()
    if zones:
        for x,y,w,h in((0,0,W,230),(0,1640,W,280),(940,1040,140,600)):c.drawRect(RC(x,y,w,h),P('#FF0000',.28))
    return s.makeImageSnapshot()
def main():
    a=[q for q in sys.argv[1:] if q[:2]!='--'];zones='--zones' in sys.argv;motion='--motion' in sys.argv;src=os.path.abspath(a[0]);want=[int(q) for q in a[1:]]
    sp=importlib.util.spec_from_file_location('scenes',src);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);out=os.path.join(os.path.dirname(src),'previews');os.makedirs(out,exist_ok=True)
    cues=[];t0=0;shots=[]
    for i,(fn,D,say) in enumerate(m.SCENES,1):
        mk.EV.clear();mk.ON[0]=True;mk.ON[1]=t0;z=skia.Surface(8,8).getCanvas();z.scale(.007,.007);fn(z,D,D);mk.ON[0]=False;cues+=[dict(scene=i,t=t,sound=n,volume=v) for t,n,v in sorted(mk.EV)];t0+=D
        if want and i not in want:continue
        for k in((.18,.45,.92) if motion else (.92,)):shots.append((i,k,frame(fn,D*k,D,zones)))
        if not motion:shots[-1][2].save(f'{out}/scene-{i:02d}.jpg',skia.kJPEG,90)
        print('scene',i,'ok',f'{D}s',say[:50])
    if not want:json.dump(cues,open(f'{out}/cues.json','w'),indent=1)
    n=3 if motion else 5;cols=n*(2 if motion else 1);w=300;h=533;R=(len(shots)+cols-1)//cols;s=skia.Surface(cols*(w+14)+14,R*(h+50)+14);c=s.getCanvas();c.clear(0xFF20242E)
    for j,(i,k,im) in enumerate(shots):x=14+j%cols*(w+14);y=14+j//cols*(h+50);c.drawImageRect(im,RC(x,y,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));mk.text(c,f'{i:02d}'+(f'  {k:.0%}' if motion else ''),x,y+h+34,'MB',26,'#FFFFFF')
    p=f'{out}/'+('motion-sheet.jpg' if motion else 'contact-sheet.jpg');s.makeImageSnapshot().save(p,skia.kJPEG,88);print('sheet:',p,'| total',round(t0,1),'s')
main()
