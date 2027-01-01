"""python still.py 3.2 8.1 ... looks at moments of the film. --zones shows what the Facebook app covers. Makes /tmp/film.jpg (4 in a row)"""
import sys,render
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
def one(t):return render.still(t,f'/tmp/f_{t:.2f}.jpg','--zones' in sys.argv) and f'/tmp/f_{t:.2f}.jpg'
if __name__=='__main__':
    L=[float(q) for q in sys.argv[1:] if q[0]!='-'];
    with ProcessPoolExecutor(4) as e:F=list(e.map(one,L))
    n=5;w,h=400,711;o=Image.new('RGB',(n*(w+6),((len(F)+n-1)//n)*(h+6)))
    for i,f in enumerate(F):o.paste(Image.open(f).resize((w,h)),(i%n*(w+6),i//n*(h+6)))
    o.save('/tmp/film.jpg',quality=90)
