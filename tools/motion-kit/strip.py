import sys,subprocess as sp,io
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
# strip.py out.jpg folder N name [name ...]: N frames of each video in one picture, to check words and layout fast
out,d,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);L=sys.argv[4:]
def one(a):
    n,i=a;p=f'{d}/{n}.mp4';D=dur[n];t=D*(i+.5)/N
    b=sp.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',p,'-frames:v','1','-vf','scale=230:-1','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
dur={n:float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/{n}.mp4'],capture_output=True,text=True).stdout) for n in L}
J=[(n,i) for n in L for i in range(N)]
with T(4) as e:I=list(e.map(one,J))
w,h=I[0].size;S=Image.new('RGB',(w*N,h*len(L)))
for k,im in enumerate(I):S.paste(im,(k%N*w,k//N*h))
S.save(out,quality=80)
