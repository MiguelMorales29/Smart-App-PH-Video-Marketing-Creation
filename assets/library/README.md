# Smart App PH — Shared Asset Library

Reusable plates, cutouts, textures, props, and original character rigs shared across videos. This folder sits on `video/stamp-story` now and will merge cleanly to `main` when ready.

## Structure

- `clouds/` — sky/cloud cutout PNGs (RGBA)
- `steam/` — drifting cafe/street steam wisps (RGBA)
- `paper/` — cream graph paper, torn edges, paper grain, card stock
- `stamps/` — ink stamps, red stamp marks, splatter overlays (RGBA)
- `icons/` — simple original UI/shop icons (SVG/PNG)
- `textures/` — subtle halftone, grain, sepia overlays
- `props/` — coffee cups, cash register, loyalty cards, coins (RGBA)
- `characters/bea/` — original character **Bea** PNG puppet parts (`head`, `mouth_closed/A/E/O/MB`, `eyes_open/closed`, `torso`, `arm_left`, `arm_right`)
- `characters/joy/` — original character **Ate Joy** PNG puppet parts (same rig layout)
- `prompts/` — saved generation prompts (`.md` / `.txt`) for reproducibility

## Rules

1. **Original assets only** — no real people's faces without written consent, no third-party brands, logos, or game/channel characters.
2. **Real transparency check** — before committing any cutout PNG, run:
   ```bash
   python3 tools/assets/check_alpha.py assets/library/props/*.png
   ```
3. **Green/magenta keying** — if a cutout arrives on a flat `#00FF00` (or `#FF00FF`) backdrop:
   ```bash
   python3 tools/assets/key_green.py input.png output.png
   python3 tools/assets/key_green.py --key magenta input.png output.png
   ```
4. **2 MB rule** — Git `.gitignore` cannot filter purely by byte size, so before committing run `find assets/library -type f -size +2M`. Move any file over 2 MB to **Google Drive** and list the Drive link in [INDEX.md](INDEX.md) instead of committing it.
5. **Log every asset** in [INDEX.md](INDEX.md) with source/prompt file, licence, size, tags, and videos using it.

