"""Downloads CC0 models and studio lights from Poly Haven by name.
python tools/poster-kit/polyhaven.py CashRegister_01 Megaphone_01 studio_small_08"""
import json,urllib.request as u,sys,os
from concurrent.futures import ThreadPoolExecutor as Ex
D=os.path.join(os.path.abspath(os.environ.get('MK_ASSETS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motion-kit','assets-local'))),'ph');os.makedirs(D,exist_ok=True)
H={'User-Agent':'poster-kit/1.0'}
def get(x):return u.urlopen(u.Request(x,headers=H),timeout=40).read()
def one(n):
    try:
        j=json.loads(get(f'https://api.polyhaven.com/files/{n}'))
        if 'hdri' in j:
            f=j['hdri']['2k']['hdr'];open(f'{D}/{n}.hdr','wb').write(get(f['url']));return n,'hdr'
        k='gltf';r='1k' if n not in BIG else '2k';g=j[k][r]['gltf'];d=f'{D}/{n}';os.makedirs(d,exist_ok=True)
        open(f'{d}/{n}.gltf','wb').write(get(g['url']))
        for p,i in g['include'].items():
            os.makedirs(os.path.dirname(f'{d}/{p}'),exist_ok=True);open(f'{d}/{p}','wb').write(get(i['url']))
        return n,sum(i['size'] for i in g['include'].values())//1000
    except Exception as e:return n,'ERR '+str(e)[:90]
BIG=set('CashRegister_01 WoodenTable_01 standing_chalkboard_01'.split())
with Ex(8) as e:
    for r in e.map(one,sys.argv[1:]):print(*r)
