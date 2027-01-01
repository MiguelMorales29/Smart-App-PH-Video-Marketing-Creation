# Changelog

Newest first. One line per change: what, why, where. Add to it in the same commit as the change.

## 2027-01-02

- **Added** nine skills from seven open-source projects Juan picked: `cinetic`, `cinetic-studio`, `app-3d-video`, `motion-video`, `ui-perspective-shots`, `rea-video` (guide only), `motionmaxxing`, `video-short`, `video-explainer`. Code was read before adding; nothing was installed or rendered yet.
- **Added** `docs/VIDEO_SKILLS.md`: which skill for which job, what runs on the Mac or the cloud, and our rules that win over theirs.
- **Added** `docs/VIDEO_PROPOSAL.md` and Gate 0 in `AGENTS.md`: every video starts with an idea and tools proposal that Juan approves.

## 2026-12-29

- **Added** skill `paper-collage`, `tools/paper-kit/`, and Style 13 ("Torn Paper Editorial"): Python + Skia torn-paper collage kit (19 CC0 halftone photo cut-outs, 4 drawn characters, receipts, coupons, notes, and still/motion-sheet previewer).

## 2026-12-28

- **Added** skill `reel3d` and `tools/reel3d/`: frame-exact three.js story Reels (characters, props, cameras, word-timed captions, real app screens in thin device frames, SFX and music mix, 4K covers). Built for the top 5 Reels; lessons from Juan's notes are in the skill.
- **Added** `assets/3d/`: CC0 and MIT 3D model packs (KayKit City, Restaurant, Furniture; Kenney Racing and City; Quaternius animals and furniture) with licences, `CATALOG.md` and picture sheets.

## 2026-12-25

- **Added** skill `taglish-captions`: English-first Taglish for titles, on-screen words and captions, with a caption shape and hashtags per shop and feature.
- **Added** `tools/motion-kit/strip.py`: frames of many videos in one picture, to check words and layout.

## 2026-12-24

- **Added** `tools/motion-kit/patch_ending.py`: redraws only the closing card of a finished video, keeps the rest and the sound.
- **Changed** `hero()` in `tools/poster-kit/poster.py`: new `fe` option fades the sides of a 3D picture when its shadow is cut by the frame.
- **Logged** lessons from the 120 post batch in both files under `docs/logs/`.
- **Added** `tools/poster-kit/` and skill `promo-poster`: ad-style posters with 3D heroes made in Blender from Python, CC0 Poly Haven models, block lettering, stickers and price tabs. Log: `docs/logs/2026-12-24-posters.md`.
- **Added** 25 more display fonts, all with a ₱ sign. `tools/motion-kit/fonts/make_fonts.py` draws the sign when a font has none.
- **Added** `tools/motion-kit/`: our own engine for no-voice reels, loops, long feature videos, posters, carousels and stories from real app screens.
- **Added** `tools/music/`: original background music in 12 kinds at any length.
- **Added** `tools/sfx/cc0/`: 69 public domain sound effects, with placement rules.
- **Added** `tools/motion-kit/qc.py`: checks size, loudness, frozen parts and leftover QR codes.
- **Added** skills `smartapp-motion-kit`, `music-and-sfx`, and `motion-effects` (MIT, copied from charlie947/motion-graphics-skills).
- **Added** style 11 and workflow 6 (batch of posts, no voice).
- **Fixed** brand colours in the docs and Remotion templates: blue `#0047FF`, mint `#2DE8B3`, navy `#0B1633`. They were teal and amber by mistake.
- **Added** seven checked tools to `docs/FUTURE_SETUP.md` with licence and when to use them.
- **Added** this changelog, `docs/logs/`, and the "Where things are" table in `AGENTS.md`.

## 2026-12-22 and before

- Sound effect maker `tools/sfx/make_sfx.py`, workflow library, style library with 10 styles.
- Skills: `watch`, `audio-scan`, `threejs`, `react-three-rapier`, `shot-director`, `video-shotcraft`, `lemo-opuscar`, `pixelfx`.
- Rule: one branch per video, `main` holds the toolkit only.
