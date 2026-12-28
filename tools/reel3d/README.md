# reel3d

Frame-exact three.js Reel engine used for the Top 5 Reels (Dec 2026). Read `.agents/skills/reel3d/SKILL.md`.

Setup (cloud, Linux):
- `npm i playwright-core@1.49 three@0.160`, then fill `lib/` as `lib/README.txt` says.
- Chrome Headless Shell 131 (`chrome-headless-shell-linux64`) with `--use-angle=swiftshader --enable-unsafe-swiftshader`. Set its path in `snap.js`, `render.js`, `collect.js`, `vsnap.js`.
- `ln -s ../../assets/3d models` inside this folder, put clip frames in `clips/<name>/NNNN.jpg` and `clips/index.json` (frame counts), voices in `voices/`.
- `python3 -m http.server 8780` here, then use `snap.js`, `render.js`, `audio.py`.
- Sound effects: `tools/sfx/cc0`. Music: `music.py` (needs fluidsynth + FluidR3 soundfont + mido).

Files: `eng.js` (engine, characters, props, captions, DOM phones), `kit.js` (stalls, bakery, coffee cart, rooms), `viewer.html` + `vsnap.js` (picture sheet of any models).
The per-Reel scene files live on each video branch (`videos/<slug>/reel3d/rN.js`).
- `cover.js`: 4K thumbnails from a 3D frame plus title, sub chip and an app screen (see the skill).
