"""Checks a finished video or picture before it is posted.
python tools/motion-kit/qc.py renders/*.mp4 [--ban old-domain.com]
 - size, length, frame rate, loudness (target about -14 LUFS, peak under -1)
 - black or frozen stretches
 - every QR code that can still be read in it, and a warning when one holds a banned address
Needs ffmpeg. QR reading needs: pip install opencv-python-headless pyzbar (and the zbar library)."""
import sys,subprocess,re,os,json,glob
a=sys.argv[1:];ban=[a[i+1] for i,x in enumerate(a) if x=='--ban'];F=[x for i,x in enumerate(a) if x!='--ban' and (i==0 or a[i-1]!='--ban')]
def run(*c):r=subprocess.run(c,capture_output=True,text=True,errors='ignore');return r.stdout+r.stderr
def qr(f):
    try:
        import cv2;from pyzbar.pyzbar import decode,ZBarSymbol
    except Exception:return ['(QR check skipped: opencv or pyzbar missing)']
    S=set()
    if f.endswith(('.png','.jpg')):fr=[cv2.imread(f,0)]
    else:
        import numpy as np
        w,h=map(int,run('ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f).strip().split(',')[:2])
        p=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-i',f,'-vf','fps=3','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
        def frames():
            while len(b:=p.stdout.read(w*h))==w*h:yield np.frombuffer(b,np.uint8).reshape(h,w)
        fr=frames()
    for m in fr:
        for d in decode(m,symbols=[ZBarSymbol.QRCODE]):S.add(d.data.decode(errors='ignore'))
    return sorted(S)
bad=0
for f in F:
    o=[]
    if f.endswith('.mp4'):
        j=json.loads(run('ffprobe','-v','error','-show_entries','stream=width,height,r_frame_rate:format=duration,size','-of','json',f));s=j['streams'][0];o.append(f"{s['width']}x{s['height']} {s['r_frame_rate']} {float(j['format']['duration']):.1f}s {int(j['format']['size'])/1e6:.1f}MB")
        t=run('ffmpeg','-hide_banner','-nostats','-i',f,'-vf','blackdetect=d=0.4:pix_th=0.04,freezedetect=n=0.0005:d=2.5','-af','ebur128=peak=true','-f','null','-');I=re.findall(r'I:\s+(-?[\d.]+) LUFS',t);pk=re.findall(r'Peak:\s+(-?[\d.]+)',t);o.append(f"{I[-1] if I else '?'} LUFS peak {pk[-1] if pk else '?'}")
        for k,n in(('black_start','black'),('freeze_start','frozen')):
            h=re.findall(k+r'[:=]\s*([\d.]+)',t)
            if h:o.append(f'{n} at {", ".join(h[:4])}')
    q=qr(f)
    if q:o.append('QR: '+' | '.join(q))
    if any(b in x for b in ban for x in q):o.append('!! BANNED ADDRESS');bad+=1
    print(os.path.basename(f),'|',' | '.join(o))
sys.exit(1 if bad else 0)
