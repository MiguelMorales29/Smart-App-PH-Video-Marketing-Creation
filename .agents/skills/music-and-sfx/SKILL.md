---
name: music-and-sfx
description: Choose, make and place background music and sound effects for Smart App PH videos with free, licence-safe sources. Use when a video has no voice-over, sounds empty, sounds cluttered, or needs a music bed of an exact length.
---

# Music and sound effects

## Sources, in this order

1. `tools/music/music.py`: original instrumentals, 12 kinds, exact length. No licence to clear.
2. `tools/sfx/cc0/`: 69 CC0 effects picked for app videos.
3. `tools/sfx/make_sfx.py`: simple effects made from code.
4. SoundKit (https://github.com/soundza/soundkit): 225 CC0 effects and 25 beds, if the 69 are not enough.
5. Openverse: check each file's licence.

## Placement

- Put the sound's hit on the frame of contact. A whoosh starts early and peaks at the cut.
- One main sound per moment. If a title, a card and a number land together, only one of them gets a sound.
- Same action, same sound: taps always sound alike within one video.
- Leave quiet gaps. Three seconds with only music makes the next hit stronger.
- Use the cash sound once per video, at the sale.

## Levels

- Final mix about -14 LUFS, peak under -1 dB (`qc.py` prints both).
- Effects 4 to 8 dB above the bed. Duck the bed about 30% under each effect.
- Under a voice, keep the bed 18 to 20 dB below the voice.
- Listen on a phone speaker: bass below 100 Hz disappears there, so the tune has to carry the mood.

## Match by shop

| Shop | Music | Effects |
|---|---|---|
| Burger, grill | funk, boombap, budots | stamp, pop, cash |
| Coffee | lofi, bossa | soft tap, paper |
| Water station | tropical, marimba | drop, bubble |
| Clothes, ukay | house, pop | camera, whoosh |
| Bakery, home kitchen | happy, marimba | pop, bell |
| Feature film | cine, synthwave | whoosh, riser, impact |
