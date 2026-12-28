---
name: paper-collage
description: Make 9:16 Reels in the torn paper look (the "30% cut" look) with tools/paper-kit - strong colour walls, halftone photo cut-outs, torn strips, receipts, tape, marker rings, rubber stamps and drawn faces. Use for business tips Reels, money math, comparisons and any video that asks for torn paper, collage, cut-out or Vox style.
---

# Torn paper Reels

Code: `tools/paper-kit/paper.py`. Every piece with its name: open `tools/paper-kit/catalog.jpg` first.
Finished examples to copy: the two scenes in each `videos/<name>/scenes.py`.

## How it works
1. One Python function per scene: `def s03(c, T, D)`. `c` = canvas 1080x1920, `T` = seconds since the scene started, `D` = its length.
2. Everything is drawn from `T` alone. The same function gives the preview still now and the moving video later, so write the movement now.
3. `SCENES=[(function, seconds, 'spoken words'), ...]` in order. Seconds are a guess until the voice is recorded.
4. Preview: `python tools/paper-kit/stills.py videos/<name>/scenes.py`, then `--motion`, then `--zones`.

## Pieces
| Need | Use |
|---|---|
| Wall | `bg(c,T,'red')` + always one more layer: `newsprint`, `rays` or a big object. Names: red teal navy blue purple yellow green kraft news pink |
| Headline | `head` (white, stamped) then `strip` (serif on a yellow torn strip) |
| Photo object | `halftone('register',430)`, thrown in with `throw(c,sprite,x,y,degrees,T,start,from)` |
| Paper objects | `receipt` `note` `money`+`torn_two` `coin` `bubble` `bars` `store` `tin` `tape` `tapedate` `paper` |
| Marks | `ring` `arrow` `cross` `hand` `rubber` |
| People | `face(c,'ate',x,y,size,'shock')`: head and shoulders only, so no arms or hands can go wrong |
| Words being said | `caption(c,T,'...',said=n)`: white only, unsaid words dimmed |
| Example numbers | `sample(c,T)` on every scene that shows sample pesos |
| Last scene | `follow(c,T)` |

`T` start times: headline at 0, main object by 0.4, second beat by 1.2, last hit by 60% of the scene.
Sounds: the pieces already ask for one (`paper`, `stamp`, `coin`, `pop`...). Extra: `ev(time,'cash',.6)`. Role names are in `BANK` in `tools/motion-kit/mk.py`, files in `tools/sfx/cc0`. They land in `previews/cues.json` for the mix.

## Rules from Juan
- No scene that is only a colour. Three layers or more: wall, middle object, front piece.
- One idea per scene, 5 words or fewer in the headline, readable in one second.
- A number on a torn strip uses the plain bold font, `strip(..., f='AC')`: the serif 4 looks like a 1.
- Captions white only. Yellow strips are fine. No blue or mint word highlights.
- Taglish, mostly easy English. No deep Tagalog.
- A visual change every 2 to 3 seconds. Long scene = a second beat inside it.
- Never the same wall colour twice in a row.
- Nothing important above y 230, below y 1640, or right of x 940 between y 1040 and 1640.
- Never a real banknote picture, brand logo or real app name. Money is `money()` or `coin()`.
- Respect owners: never make them look lazy, stupid or poor.
- Stills first. No video render without his OK.

## Missing an object?
1. Draw it with skia inside `bake()` (see `bottle()` in `videos/family-rules/scenes.py`).
2. `python tools/paper-kit/getcut.py <poly haven model name> <short name>` (CC0 photo cut-out).
3. Or a PNG with no background that Juan makes in Gemini: put it in `tools/paper-kit/cutouts/` and call `halftone('<name>',w)`.

## Setup
`python3 -m venv ~/.venvs/paper-kit && ~/.venvs/paper-kit/bin/pip install skia-python numpy pillow`
Then run every command with `~/.venvs/paper-kit/bin/python`. No browser, no Remotion, no FFmpeg for stills. Linux cloud also needs `apt install libegl1 libgl1`.
