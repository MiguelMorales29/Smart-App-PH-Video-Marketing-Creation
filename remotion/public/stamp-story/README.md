# `remotion/public/stamp-story/` — Asset Manifest

Every missing file automatically renders as a labelled brand-colored placeholder box in Remotion Studio so the composition previews cleanly before real art and audio arrive.

> **Git rules:** `clips/` and `audio/` are git-ignored (large media goes on Google Drive). Never commit media over 5 MB.

## Expected Filenames

### `plates/` (2.5D parallax background & midground plates)
- `carwash_sky_sepia.png` — B04 sepia sky backdrop (z = 4.0)
- `carwash_street_sepia.png` — B04 vintage 2006 car wash street midground (z = 2.0)
- `carwash_sign_sepia.png` — B04 foreground car wash sign / curb (z = 1.15)
- `coffee_sky_color.png` — B08–B13 sunlit Filipino street sky (z = 4.0)
- `coffee_cart_mid.png` — B08–B13 original coffee cart counter & awning (z = 1.6)
- `coffee_street_fg.png` — B08–B13 foreground curb/cups framing layer (z = 1.1)

### `cutouts/` (RGBA PNGs — validate with `tools/assets/check_alpha.py`)
- `hand_card_slam.png` — B01 / B15 hand slapping the 2-stamp loyalty card
- `cloud_01.png`, `cloud_02.png` — optional drifting sky clouds
- `steam_01.png` — drifting coffee steam wisp for B08–B13
- `bea/` — puppet parts: `head.png`, `mouth_closed.png`, `mouth_A.png`, `mouth_E.png`, `mouth_O.png`, `mouth_MB.png`, `eyes_open.png`, `eyes_closed.png`, `torso.png`, `arm_left.png`, `arm_right.png`
- `joy/` — puppet parts (Ate Joy, same filenames as `bea/`)
- `smartapp_logo.png` — B14 logo lockup

### `ui/` (REAL Smart App PH screenshots for `PhoneFrame`)
- `stamp_card.png` — B11 real customer stamp card screen
- `welcome_stamp.png` — B11 welcome stamp screen
- `push_9_of_10.png` — B11 push notification `"+1 stamp, 9 of 10"`
- `owner_dashboard.png` — B12 owner dashboard screen
- `members_almost.png` — B12 Members filter: Almost
- `members_quiet.png` — B12 Members filter: Quiet
- `push_free_latte.png` — B13 push notification `"Your free Iced Latte is ready"`

### `clips/` *(git-ignored — drop locally / on cloud before render)*
- `wash.mp4` — B09 1.5 s B-roll match-cut (washing / cleaning cup or cart moment)
- `handoff.mp4` — B13 1.5 s B-roll match-cut (handing over iced latte)

### `audio/` *(git-ignored — Gemini TTS WAVs + music bed)*
- `vo.wav` — full narration + skit mix (or per-line stem joined to match `data/timings.json`)
- `music.wav` — optional licensed Openverse music bed (0.12 under speech, 0.30 in gaps)

### `sfx/` *(generated with `python3 tools/sfx/make_sfx.py --out-dir remotion/public/stamp-story/sfx`)*
- `stamp.wav`, `whoosh.wav`, `tick.wav`, `count.wav`, `ding.wav`, `tear.wav`, `pop.wav`, `typing.wav`, `zoom.wav`


## Filled in Dec 22 (cloud build)
- Cutouts come from Gemini sheets on flat #00FF00 (magenta for effects), keyed with `tools/assets/key_and_check.py` and split with `tools/assets/slice_sheet.py`. All 57 pass `check_alpha.py`.
- `cutouts/bea/` and `cutouts/joy/`: `pose_*` (4 turnaround poses), `face_*` (6 expressions), `head_mouth_*` (5 lip shapes: closed, A, E, O, MB). The scene swaps whole heads for lip sync instead of layered puppet parts.
- `cutouts/props/`: clean and soggy Tasa ni Joy paper cards (10 circles), rubber stamp, 3 red cup stamp marks.
- `cutouts/fx/`: steam_01-05, cloud_01-04, confetti_01-06, sparkle_01-04 (reusable).
- `plates/street_golden.jpg`, `plates/carwash_sepia.jpg`.
- `clips/wash.mp4`, `clips/handoff.mp4` and `audio/vo.wav` are git-ignored; originals are in Drive "04 Stamp Story" (voices: Gemini TTS Sadaltager narrator, Laomedeia Bea, Sulafat Ate Joy).
- Fonts load from `remotion/public/fonts` (OFL) so renders don't need network access.
- `ui/kj_*.png`: real screens from the public demo shop Kapé Juan Coffee (smartapp-demo-storefront / -dashboard preview builds, `?clean=1`, `?as=guest|member|member-pending|member-ready`, dashboard `/members?filter=almost|quiet` after `/login?sample=kape-juan`). Captured at 500px wide, scrollbar cropped.
