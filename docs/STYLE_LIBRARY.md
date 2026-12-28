# Smart App PH — Style Library

> **Rule:** Every new Smart App PH video starts by picking **one** style from this library. Follow our brand colors (`#0047FF` primary blue, `#2DE8B3` mint accent, `#0B1633` dark background, `#13214A` surface, `#F8FAFC` text) and Taglish copy rules in [STYLE_GUIDE.md](../STYLE_GUIDE.md).
>
> **Originality rule:** All characters, shops, props, and worlds in our videos must be **original Smart App PH creations** (e.g., Ate Lorna's sari-sari store, Kuya Ben's cafe counter, original mascot/shopkeeper rigs). Never copy third-party channel characters, logos, or game assets.

---

## Quick Picker

| # | Style | Best method | Runs locally? | Best for |
|---|---|---|---|---|
| 1 | [Illustrated 2D Characters in 3D World](#1-illustrated-2d-characters-in-3d-world) | `three.js` via `@remotion/three` | Studio preview (render in cloud) | Story / Promo |
| 2 | [Editorial Documentary](#2-editorial-documentary) | Remotion (+ ShotCraft & Remocn) | Studio preview (render in cloud) | Explainer / Documentary |
| 3 | [Pixelated 3D Mechanical Explainer](#3-pixelated-3d-mechanical-explainer) | Hybrid (`three.js` + `pixelfx` + Remotion) | `pixelfx` local; 3D render in cloud | Explainer / Promo |
| 4 | [Blocky Low-Poly Comedy](#4-blocky-low-poly-comedy) | `three.js` via `@remotion/three` | Studio preview (render in cloud) | Story / Promo |
| 5 | [Stylized Photoreal 3D Hero](#5-stylized-photoreal-3d-hero) | `three.js` via `@remotion/three` *(Blender GPU later)* | Cloud GPU / Modal only | Hero Promo / Explainer |
| 6 | [Moody 3D Mannequin Documentary](#6-moody-3d-mannequin-documentary) | Hybrid (`three.js` + Remotion overlays) | Studio preview (render in cloud) | Documentary / Story |
| 7 | [Painterly 2D Story Short](#7-painterly-2d-story-short) | Remotion + Lemo-Opuscar 2D refs *(paid gen optional later)* | Studio preview (render in cloud) | Story |
| 8 | [Voxel Shop Series (Reusable World)](#8-voxel-shop-series-reusable-world) | `three.js` via `@remotion/three` | Studio preview (render in cloud) | Story |
| 9 | [Paper-Grid Collage Explainer](#9-paper-grid-collage-explainer) | Remotion (+ Python procedural SFX) | Studio preview + local SFX (render in cloud) | Explainer / Promo |
| 10 | [2.5D Sepia Archival Documentary](#10-25d-sepia-archival-documentary) | Remotion (2.5D parallax layers) | Studio preview (render in cloud) | Documentary / Story |
| 11 | [Real App Motion Kit looks](#11-real-app-motion-kit-looks) | `tools/motion-kit` (Python + Skia) | Previews local; full render in cloud | No-voice promos, feature explainers, post batches |
| 12 | [Pinoy Ad Posters](#12-pinoy-ad-posters) | `tools/poster-kit` (Skia + Blender) | 2D local; 3D in cloud | Feature posters for FB and IG |
| 13 | [Torn Paper Editorial](#13-torn-paper-editorial) | `tools/paper-kit` (Python + Skia) | Stills & motion sheets locally | Business tips Reels, money math, comparisons |

---

## 1. Illustrated 2D Characters in 3D World

- **Look:** Expressive flat 2D ink-outlined characters (`toneMapped: false` so outlines stay razor crisp) placed inside a warmly lit, stylized 3D Filipino neighborhood or shop interior. Bold single-word or short-phrase Taglish captions.
- **Best method:** `three.js` via `@remotion/three` (with `@react-three/rapier` only if props drop/bounce).
- **Skills to load:** `threejs` (`threejs-react-three-fiber`, `threejs-lighting`, `threejs-materials`), `shot-director`, `react-three-rapier` *(if physics needed)*.
- **Runs on:** Author and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** Story reels and relatable promo skits (rush-hour chaos, lost notebook, end-of-day cash count).
- **Starter brief:**
  > Make a 15-second 9:16 reel in the **Illustrated 2D Characters in 3D World** style for Smart App PH. Original setting: a sunlit neighborhood sari-sari store counter in `#0047FF` blue and warm wood. Original character: Ate Nena, a 2D ink-outlined shop owner juggling sticky notes while three customers queue. Quick cut to her tapping one phone screen as sales total up cleanly (`₱4,850`). Bold Taglish captions at bottom safe zone, crisp UI pop SFX on each recorded sale, CTA: *"Message us to start."*

---

## 2. Editorial Documentary

- **Look:** Crisp magazine-style documentary graphics — clean maps with dropping pins, mono-spaced data tags, hand-drawn mint wobble circles, bold kinetic numbers, warm flash transitions, tight narrated pacing.
- **Best method:** Remotion (+ `video-shotcraft` recipe cards and Remocn motion components).
- **Skills to load:** `video-shotcraft`, `lemo-opuscar` *(documentary/data `STYLE.md` refs only)*.
- **Runs on:** Author and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** High-trust explainers, industry data stories, "Why small shops lose track of profit" breakdowns.
- **Starter brief:**
  > Make a 25-second 9:16 **Editorial Documentary** explainer for Smart App PH. Topic: *"Saan napupunta ang kita ng maliit na tindahan?"* Use dark slate `#0B1633`, blue `#0047FF` cards, and mint `#2DE8B3` highlight bars/circles. Animate three common leaks (unrecorded credit, missed restocks, manual math errors) with mono labels, crisp UI ticks on each item, and a final hero total card showing live daily tracking. Calm, confident Taglish narration, pauses trimmed under 0.3s.

---

## 3. Pixelated 3D Mechanical Explainer

- **Look:** Chunky retro-pixelated 3D cutaway diagrams showing how something works step-by-step — crisp pixel accents, hazard/mint stat banners, digital counter readouts, upbeat music synced to visual steps.
- **Best method:** Hybrid — `three.js` via `@remotion/three` + `pixelfx` overlays + Remotion typography/captions.
- **Skills to load:** `pixelfx`, `threejs` (`threejs-geometry`, `threejs-materials`, `threejs-animation`).
- **Runs on:** `pixelfx` MP4/GIF/sprite exports run locally on this Mac; 3D Remotion composition renders in Linux cloud / Modal.
- **Best Smart App PH videos:** Fast feature explainers and playful promo hooks ("Paano pumapasok ang benta sa dashboard sa isang tap").
- **Starter brief:**
  > Make a 15-second 9:16 **Pixelated 3D Mechanical Explainer** for Smart App PH. Show an original blocky cash-register drawer morphing into a clean phone dashboard as a customer taps a drink purchase. Layer `pixelfx` `spawn/coin-drop` recolored to `#0047FF` / `#2DE8B3` at the checkout beat. Include a digital sales counter ticking up to `₱12,480`, upbeat electronic bed, and snappy Taglish captions.

---

## 4. Blocky Low-Poly Comedy

- **Look:** Bright daylight blocky 3D shop scenes, expressive low-poly original shopkeeper & customer characters, punchy oversized comedy captions (`WAIT LANG!`, `SOLVED!`), snappy camera cuts.
- **Best method:** `three.js` via `@remotion/three`.
- **Skills to load:** `threejs` (`threejs-react-three-fiber`, `threejs-lighting`, `threejs-animation`), `shot-director`.
- **Runs on:** Author and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** Funny relatable POV reels and short comedic promos built to earn shares/comments from Filipino shop owners.
- **Starter brief:**
  > Make a 15-second 9:16 **Blocky Low-Poly Comedy** reel for Smart App PH. Original characters: Kuya Rico behind a sunny neighborhood milk-tea kiosk and a customer asking for the receipt from Tuesday. Show Kuya Rico frantically flipping a giant paper notebook until a teammate slides over a phone running Smart App PH. Punchy comedic pop captions, fast whip-pan camera moves, warm daylight shadows, clean CTA outro.

---

## 5. Stylized Photoreal 3D Hero

- **Look:** Clean studio-lit 3D macro close-ups, realistic wood/ceramic/glass PBR materials, soft shallow depth-of-field bokeh, rack focus between prices/objects, smooth slow camera glides.
- **Best method:** Simplified `three.js` via `@remotion/three` *(full Blender photoreal path deferred to cloud GPU — see `docs/FUTURE_SETUP.md`)*.
- **Skills to load:** `threejs` (`threejs-lighting`, `threejs-materials`, `threejs-textures`, `threejs-postprocessing`), `shot-director`.
- **Runs on:** **Cloud GPU / Modal only** (too heavy for the 2017 Intel MacBook Air; keep scene simple and test one 5-second shot first).
- **Best Smart App PH videos:** Flagship brand promos, pricing-psychology explainers (e.g., menu bundle comparison), product launch hooks.
- **Starter brief:**
  > Make a 10-second 9:16 **Stylized Photoreal 3D Hero** shot for Smart App PH (cloud render). Original cafe counter with a ceramic mug, paper receipt, and glowing smartphone resting on warm wood. Rack focus from an old faded receipt (`Manual: ₱???`) to the crisp blue/mint phone summary (`Auto-saved: ₱8,240`). Subtle rim lighting, slow push-in camera, clean Taglish headline card at end.

---

## 6. Moody 3D Mannequin Documentary

- **Look:** High-contrast dark slate (`#0B1633`) and blue/mint (or crimson alert) mood, clean matte/glossy abstract mannequin figures, subtle wireframe build-ins, glowing flow lines connecting shop stations to a dashboard.
- **Best method:** Hybrid — `three.js` via `@remotion/three` + Remotion typography, callouts, and UI cards.
- **Skills to load:** `threejs` (`threejs-lighting`, `threejs-shaders`, `threejs-materials`), `shot-director`, `video-shotcraft`.
- **Runs on:** Author and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** Dramatic mini-documentaries and problem-awareness stories ("The hidden cost of unrecorded stock shrinkage").
- **Starter brief:**
  > Make a 20-second 9:16 **Moody 3D Mannequin Documentary** reel for Smart App PH. Dark `#0B1633` studio scene with an abstract matte-white shopkeeper mannequin at a counter as glowing mint lines trace missing inventory items flying out of stock into thin air, then snapping cleanly back onto a blue `#0047FF` phone screen. Run a visual QA critique pass for clipping hands/props before final render. Serious, calm Taglish narration with one 1.5s silence/riser drop before the reveal.

---

## 7. Painterly 2D Story Short

- **Look:** Warm golden-hour illustrated 2D storytelling — painterly textures, expressive close-up framing, soft paper grain, bold readable yellow Taglish captions at bottom safe zone.
- **Best method:** Remotion + `lemo-opuscar` 2D style `.md` references *(optional paid AI image/video generation is deferred in `docs/FUTURE_SETUP.md`)*.
- **Skills to load:** `lemo-opuscar` *(docs only, never redistribute)*, `video-shotcraft`, `shot-director`.
- **Runs on:** Author and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** Emotional founder stories, customer-win testimonials, evening closing-time narratives.
- **Starter brief:**
  > Make a 20-second 9:16 **Painterly 2D Story Short** for Smart App PH. Golden-hour scene inside an original neighborhood bakery closing up: warm lantern light, gentle camera push-in, clean layered 2D illustration cards with parallax depth. Tell a short Taglish story about finishing inventory in 2 minutes instead of 2 hours so the owner gets home early for dinner. Subtle warm ambient bed, zero clutter.

---

## 8. Voxel Shop Series (Reusable World)

- **Look:** Consistent miniature voxel/blocky 3D neighborhood shop set that we reuse across multiple episodes — different camera angles, same warm lighting, fast story blocking, playful prop drops.
- **Best method:** `three.js` via `@remotion/three` (+ `@react-three/rapier` for coin/box/receipt drops).
- **Skills to load:** `threejs` (`threejs-geometry`, `threejs-lighting`, `threejs-react-three-fiber`), `react-three-rapier`, `shot-director`.
- **Runs on:** Author and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** Episodic social series set inside one recurring original Smart App PH corner store / cafe (fast to iterate per episode without rebuilding the world).
- **Starter brief:**
  > Build Episode 1 (15s, 9:16) of a **Voxel Shop Series** for Smart App PH. Original reusable voxel corner store ("Tindahan ni Tita Luz") with blue awning `#0047FF`, mint signage `#2DE8B3`, and stacked shelf props. Camera orbits in from the street to the counter as Rapier-simulated gold coins drop neatly onto the mat during a morning rush. Leave world geometry modular so Episode 2 reuses the same set with a new camera angle and Taglish hook.

---

## 9. Paper-Grid Collage Explainer

- **Look:** Warm cream graph/grid paper backdrop, torn-paper edge wipes, colorful cutout stickers with crisp ripped white borders, stacked coin/product pictograms, ink-dot fill jars, rolling counters, bold condensed headers paired with italic serif highlight words under yellow marker bars, split-screen `THEN vs NOW` comparisons.
- **Best method:** Remotion (`paper-grid` SVG/canvas texture, torn-edge masks, cutout PNG layers, `<Sequence>` tracks powered by `tools/sfx/make_sfx.py` + optional `pixelfx` accents).
- **Skills to load:** `video-shotcraft`, `pixelfx` *(optional accents)*, `tools/sfx/make_sfx.py` (`tear`, `tick`, `count`, `whoosh`, `zoom`), Workflow #2 + #4 in [WORKFLOW_LIBRARY.md](WORKFLOW_LIBRARY.md).
- **Runs on:** Author, synthesize SFX, and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** Side-by-side comparisons (*"Dati vs Ngayon"*, *"Manual Notebook vs Smart App PH"*), pricing/profit breakdowns, fast Taglish explainers built to stop the scroll.
- **Starter brief:**
  > Make a 15-second 9:16 **Paper-Grid Collage Explainer** for Smart App PH. Warm cream graph-paper canvas with blue `#0047FF` labels and mint `#2DE8B3` highlighter marker bars. Split-screen **NOON vs NGAYON** divided by a vertical torn-paper wipe (`tear.wav`): left side shows a messy original paper notebook and scribbled credit tally (`???` unrecorded), right side slides in a clean Smart App PH phone dashboard with rolling dot-jar counter ticking smoothly to `₱4,850` (`count.wav`, `tick.wav`). End with 3 torn-paper benefit cards popping in word-by-word (*"MABILIS"*, *"WALANG MALI"*, *"LIVE KITA"*). Follow Workflow #2 (two-gate approval).

---

## 10. 2.5D Sepia Archival Documentary

- **Look:** Monochrome, sepia, or muted archival cutout plates stacked at distinct Z-depths for true 2.5D parallax, drifting sky haze/clouds, smoothly eased virtual camera glides (ease-in/out on every move), yellow highlighter date tags, serif titles, and subtle prop/figure micro-motion.
- **Best method:** Remotion (CSS 3D perspective / layered parallax plates) or `@remotion/three` flat cutout planes, paired with eased camera curves and atmospheric sound design.
- **Skills to load:** `shot-director` *(camera easing & story blocking)*, `lemo-opuscar` *(archival/documentary `STYLE.md` refs only — never redistribute)*, Workflow #1 + #2 + #5 in [WORKFLOW_LIBRARY.md](WORKFLOW_LIBRARY.md).
- **Runs on:** Author and preview at 720p in Remotion Studio on this Mac; render final MP4 in Linux cloud / Modal.
- **Best Smart App PH videos:** Emotional brand-origin mini-docs, small-business history reels (*"Paano nagsimula ang sari-sari store..."*), milestone stories, and thoughtful founder narratives.
- **Starter brief:**
  > Make a 25-second 9:16 **2.5D Sepia Archival Documentary** reel for Smart App PH. Original story: *"From handwritten ledger to pocket counter"* inside a classic Filipino neighborhood corner store across three decades. Layer sepia foreground counter, mid-ground shopkeeper silhouette, and distant barangay street plates at separate Z-depths with gentle eased camera push-in (`ease-in/out` on both layers and camera). Highlight key years (*"1998"*, *"2015"*, *"2026"*) with subtle mint `#2DE8B3` marker sweeps before shifting into crisp `#0047FF` full color on the modern Smart App PH closing shot. Calm Taglish narration recorded in mono (Workflow #5).

---

## 11. Real App Motion Kit Looks

Added Dec 24, 2026. These start from real storefront and dashboard screens, not from characters. All live in `ST` inside `tools/motion-kit/mk.py`.

| Look | What it feels like | Best for |
|---|---|---|
| `night` | Navy with moving blue and mint light | Launch feel, main promo |
| `cream` | Warm paper, thick black frames, yellow marker | Friendly explainers |
| `blue` | Flat brand blue, yellow numbers | Price and end cards |
| `mint` | Bright mint, navy text | Rewards and loyalty |
| `swiss` | White, huge type, one accent | Serious feature points |
| `brutal` | Yellow, hard shadows, heavy borders | Loud hooks |
| `blueprint` | Blue grid with thin lines | How it works, setup steps |
| `sunset` | Pink to orange | Evening rush, food |
| `noir` | Black with one light | Big reveal |
| `paper` | Torn paper and handwriting | Before and after |
| `pixel` | 8-bit | Stamps, fun loops |
| `neon` | Synthwave floor | Night shops |
| `violet` | Purple glow | Push notifications |
| `white` | Plain and clean | Close-ups of the dashboard |
| `kanto` `kape` `aqua` `tala` `lola` | The five demo shops' own colours | Shop-specific posts |

- **Best method:** `tools/motion-kit`, with the skill `smartapp-motion-kit`.
- **Runs on:** contact sheets anywhere; full renders in the cloud.
- **Starter brief:**
  > Make a 25-second 9:16 reel with the motion kit for a coffee shop. One point: customers get a notification when a new drink is out. Show the dashboard message being written, the phone receiving it, then storefront beside dashboard with the monthly price. Look `kape`, music `lofi`, no voice.

---

## 12. Pinoy Ad Posters

Added Dec 24, 2026. Big food and telco ad energy, with formats every Filipino knows.

| Format | Sells | Hook |
|---|---|---|
| Combo tray | Whole system | Kumpletong combo |
| Long receipt from an old register | One price | Isang bayad, lahat kasama |
| Table sign, burger and phone | QR orders | Scan. Order. Tapos! |
| Megaphone and notifications | Push notif | Isang send, balik ang suki! |
| Two phones | Website and app | May website ka na, may app ka pa! |
| Old register beside phone | POS | May POS ka na sa phone mo! |
| Giant 0% | No commission | Walang kaltas ang benta mo |
| Rubber stamp on a card | Loyalty | Balik nang balik ang suki mo |
| Sachets | Whole system | Hindi tingi, buo na |
| Jeepney route board | Feature list | Byaheng asenso |
| Bio-data form | Feature list | Bio-data ng shop |
| Tabloid front page | POS and inventory | Notebook, nagretiro na! |
| Congratulations tarpaulin | Regulars list | Suki of the month |
| Magazine cover | Clothing store | May sariling store na ang brand mo |
| Liga line-up | Five features | Starting five ng shop mo |

- **Skill:** `promo-poster`.

---

## 13. Torn Paper Editorial

Added Dec 29, 2026. The "30% cut" torn-paper collage look for business tips Reels, money math, and side-by-side comparisons.

- **Look:** Bold paper colour walls with `newsprint` or `rays` texture, two-ink halftone CC0 photo cut-outs, torn yellow headline strips, thermal receipts, ruled pad notes, marker rings, rubber stamps, and 4 original head-and-shoulders drawn characters (`ate`, `kuya`, `pinsan`, `girl`).
- **Best method:** `tools/paper-kit` (Python + Skia on top of `tools/motion-kit/mk.py`), using skill `paper-collage`. See `tools/paper-kit/catalog.jpg` for every piece and its name.
- **Runs on:** Stills and motion sheets run locally with `~/.venvs/paper-kit/bin/python tools/paper-kit/stills.py videos/<name>/scenes.py` (no browser, Remotion, or FFmpeg needed for previews).
- **Key rules:** 3+ layers per scene (never a flat single colour), `sample()` tag on example pesos, `strip(..., f='AC')` for digits (serif 4 looks like 1), white-only captions, no brand logos or real banknotes.
