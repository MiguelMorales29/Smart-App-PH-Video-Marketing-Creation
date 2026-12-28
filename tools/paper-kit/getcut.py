"""Get one more photo cut-out with no background from Poly Haven (CC0, free for ads).  python tools/paper-kit/getcut.py plastic_crate_02 my_name
Names are in the address of each model page on polyhaven.com/models. Saves cutouts/<my_name>.png and adds a line to cutouts/SOURCES.md"""
import sys,os,subprocess,io
from PIL import Image
n=sys.argv[1];o=sys.argv[2] if len(sys.argv)>2 else n;D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'cutouts')
b=subprocess.run(['curl','-sfL','-m','60',f'https://cdn.polyhaven.com/asset_img/thumbs/{n}.png?width=1024&height=1024'],capture_output=True).stdout
if not b:sys.exit(f'not found: {n}')
m=Image.open(io.BytesIO(b)).convert('RGBA');m=m.crop(m.getbbox());m.thumbnail((820,820),Image.LANCZOS);m.quantize(256,method=Image.Quantize.FASTOCTREE).save(f'{D}/{o}.png',optimize=True)
open(f'{D}/SOURCES.md','a').write(f'| {o}.png | {n} |\n');print('saved',o,m.size)
