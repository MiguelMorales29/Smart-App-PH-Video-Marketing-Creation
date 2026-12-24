# Poster kit

Promo posters for Facebook and Instagram in the style of big food and telco ads: one loud headline, one real-looking 3D hero, a price tab and a sticker, no empty corners.
Added Dec 24, 2026. First used for 20 posters.

```bash
python tools/poster-kit/demo.py                       # finished poster in seconds, needs no private files
pip install bpy                                        # only for the 3D part: Blender as a Python module
python tools/poster-kit/polyhaven.py Megaphone_01 CashRegister_01 studio_small_08   # CC0 models and light
```

| File | What it does |
|---|---|
| `poster.py` | Block-letter headlines, satin ribbons, torn price tabs, peel stickers, bursts, halftone, neon, paper grain, footer |
| `art.py` | Feature icons, burst, and a look-alike QR that no phone can open, for samples |
| `scene3d.py` | Phone, tablet and laptop with your real screens, table sign, food tray, bendable paper, sachets, CC0 models, studio light |
| `polyhaven.py` | Downloads CC0 models and lights by name from Poly Haven |
| `demo.py` | A complete poster to copy |

## A 3D hero

```python
from scene3d import *
reset(st=.6,rot=40); ground()                                   # studio light, floor that only catches shadows
laptop('st/home.png',(-.4,.6,0),(0,0,7),1.0)
phone('shots/storefront.png',(1.5,-.4,0),(80,0,-15),1.2)        # always stands on the floor
cut('cut/burger.png',(-.3,-1,0),1.3)                            # photo cut-out that casts its own shadow
light(); cam((0,-8.6,3),(0,0,1),61); shot('combo',1240,1080,34) # 34 samples is enough with the denoiser
```

Look first with `shot(name,w,h,14,.28)`: 10 seconds. Finals take about 4 minutes each on four busy cores.

The picture has a clear background, so `hero(c,'combo',540,800,1110)` drops it on any poster.
