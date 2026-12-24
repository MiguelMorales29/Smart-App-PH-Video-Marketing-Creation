# Motion kit

Makes Smart App PH reels, loops, feature films, posters, carousels and stories from real app screens.
Python and Skia only: no browser, no After Effects, no paid service. Runs on Linux, and small previews run on the Mac.

First used on Dec 24, 2026 for the 100 system posts (no voice-over).

## Install

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install skia-python numpy                         # drawing and sound
pip install opencv-python-headless pyzbar             # only for the QR check (needs the zbar library)
# FFmpeg must be on the path. For music: FluidSynth and the FluidR3 GM sound font (Linux: apt install fluidsynth fluid-soundfont-gm)
```

## Try it

```bash
python tools/motion-kit/demo.py --sheet     # contact sheet in seconds
python tools/motion-kit/demo.py             # 9 second reel with music and sounds, about 1 minute
```

## Files

| File | What it does |
|---|---|
| `mk.py` | The engine: easing, text, 19 looks, animated backgrounds, 3D phone, tablet and laptop, zoom into a screen, counters, 11 transitions, sound, export |
| `scenes.py` | Ready scene parts: title, device, cards, storefront beside dashboard, steps, price card |
| `stills.py` | The same looks for pictures: posters (1080x1350), carousel slides, stories (1080x1920) |
| `demo.py` | A small working example to copy |
| `qc.py` | Checks a finished file: size, loudness, black or frozen parts, and any QR code that can still be read |
| `patch_ending.py` | Redraws only the last scene of a finished video. For small fixes on the closing card |
| `fonts/` | 22 open fonts, see `fonts/SOURCES.md` |
| `assets-local/` | Your recordings and screens. Git ignores it. Never commit it |

## Make a video

A scene is a function `(c, u, D, s)`: canvas, seconds since the scene started, its length, its look.
A video is a list of scenes. Each scene end snaps to the beat of the music.

```python
from scenes import *

def hook(c,u,D,s):
    title(c,u,s,['HINDI LANG','*QR MENU*'],230,130)              # *word* gets the accent colour
    dev3(c,u,'st/home.png',540,1000,980,8,-8,0,.1,'b')           # file, x, y, width, tilt, turn, roll, start, from where

def zoom(c,u,D,s):
    # start on the whole screen, then push in to a part of it: (time, (window x,y,w,h), (centre x %, centre y %, width %))
    screen(c,u,'st/home.png',[(0,(70,640,940,588),(50,50,100)),(.8,(60,560,960,980),(84,50,31))],s,
           marks=[(1.6,3.2,(71,34,98,42),'Benta ngayon')])       # from, to, box in %, label

V('v1','night','house',[(3,hook),(4,zoom,'cream','whip')],seed=1) # id, look, music, scenes with optional look and transition
render('v1','renders')
```

- **Recordings:** put mp4 files in `assets-local/clips/` and use `name@12.5` for the clip from second 12.5, `name@12.5x1.4` for 1.4 times speed.
- **Check first:** `sheet([('v1',[.5,1.5,3])],'look.jpg')` draws chosen moments in seconds. Look at it before any full render.
- **Loops:** `V(...,loop=True)` blends the end into the start.
- **Safe zone:** keep text between y 180 and 1560, and away from the right 130 px below y 900 (Reels buttons).

## Looks

`night cream blue mint swiss brutal blueprint sunset noir paper pixel neon violet white` for the brand, and `kanto kape aqua tala lola` for the five demo shops.

## Transitions

`whip push zoom fade circle slats grid pixel ripple glitch tear`

## Music

`lofi house funk pop happy synthwave bossa marimba cine boombap budots tropical`, see `tools/music/README.md`.
