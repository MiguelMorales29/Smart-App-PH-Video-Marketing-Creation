# Music maker

`music.py` writes an original instrumental in one of 12 kinds, at the exact length of the video.
It is made from notes and chords in code, played by FluidSynth with the FluidR3 GM sound font (MIT license), so there is no licence to clear and nothing to credit.

```python
from music import make
audio,beat = make('budots',30,seed=4,drop=3)   # kind, seconds, seed (same seed = same song), where the drop lands
```

| Kind | Good for |
|---|---|
| lofi, bossa | coffee shops, calm explainers |
| house, pop, happy | product reels |
| funk, boombap | food, burgers |
| synthwave | dark looks, launch feel |
| marimba, tropical | light, friendly tips |
| cine | big reveal, feature films |
| budots | fast Pinoy humour |

Needs `fluidsynth` and `/usr/share/sounds/sf2/FluidR3_GM.sf2` (Linux: `apt install fluidsynth fluid-soundfont-gm`).
Trending songs are still added inside the app when posting: keep our music low or mute it there.
