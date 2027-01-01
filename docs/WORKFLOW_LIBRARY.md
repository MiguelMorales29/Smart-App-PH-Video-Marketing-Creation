# Smart App PH — Workflow Library

> **Rule:** Every new Smart App PH video starts by picking **one style** from [STYLE_LIBRARY.md](STYLE_LIBRARY.md) and **one or more workflows** from this library (most videos combine **#2 Two-Gate Production Pipeline** with **#4 Procedural Python SFX** and **#5 Hybrid Asset-First**).
>
> **Originality & safety rule:** Use reference clips only to study pacing, easing, transitions, and composition grammar. All Smart App PH characters, shops, scripts, logos, and props must be original creations. Never download gated paid kits.

---

## Quick Picker

| # | Workflow | Good for | Runs on | Typical pairing |
|---|---|---|---|---|
| 1 | [Reference-Distilled Style Bible](#1-reference-distilled-style-bible) | Locking repeatable motion & easing rules before building a series | Mac (download + analysis) | One-time setup per new style |
| 2 | [Two-Gate Production Pipeline](#2-two-gate-production-pipeline) | Preventing wasted renders and keeping Taglish copy reviewed | Mac (gates + preview) → Cloud (final MP4) | **Default for every video** |
| 3 | [Automated Film QA & Starter-Kit Lock](#3-automated-film-qa--starter-kit-lock) | Catching regressions after your first winning cut & freezing a kit | Mac (`ffmpeg` checks) → Cloud (full QA) | Recurring series & explainers |
| 4 | [Procedural Python SFX Synthesis](#4-procedural-python-sfx-synthesis) | Free, beat-accurate paper/counter/whoosh WAVs with zero licensing risk | Mac (instant, stdlib Python) | Companion to Openverse |
| 5 | [Hybrid Asset-First / Audio-Locked Assembly](#5-hybrid-asset-first--audio-locked-assembly) | Authentic Taglish voiceover + real Smart App PH UI captures | Mac (record + preview) → Cloud (final MP4) | Promo, Story, Explainer |
| 6 | [Batch of Posts, No Voice](#6-batch-of-posts-no-voice) | Many posts in one run from real app screens | Cloud | Smart App motion kit looks (style 11) |

> **Paid MCP Autopilot: deferred.** Fully autonomous asset generation via paid MCPs (image cutouts + multi-take TTS voiceovers like Higgsfield, ElevenLabs, Fish Audio, Magnific, TopView) is **not active** in our toolkit right now. We stay on free, code-driven + recorded workflows. See [FUTURE_SETUP.md](FUTURE_SETUP.md) for status and notes.

---

## 1. Reference-Distilled Style Bible

Distill real motion-design principles from short reference clips so the AI doesn't guess or output stiff, linear animation.

- **Steps:**
  1. Collect **3–6 short reference clips** (even 3 seconds works) from Pinterest (`pin.it/`, `pinterest.com/pin/...`), X, or YouTube.
  2. Download locally using `yt-dlp` (into `watch-runs/` — git-ignored, never committed).
  3. Extract frames/scene cuts with `watch --engine local --no-whisper` (and `audio-scan` when Gemini quota is available for audio only).
  4. Inspect clips frame by frame (use parallel subagents for speed when analyzing multiple clips). Note color palettes, typography, layout rhythm, cut frequency, transitions, and **easing curves for both elements and the virtual camera**.
  5. Save the distilled rules into a Markdown style reference (or update [STYLE_GUIDE.md](../STYLE_GUIDE.md) / [STYLE_LIBRARY.md](STYLE_LIBRARY.md)) without copying third-party characters or assets.
- **Tools / skills:** `yt-dlp`, `watch` skill (`--engine local`), `audio-scan` *(optional, audio only)*, `shot-director`.
- **Runs on:** This Mac (download + frame extraction + analysis).
- **Best for:** One-time setup whenever launching a new visual style or recurring series.
- **Smart App PH starter prompt:**
  > I'm building a Smart App PH video style reference from these short clips in `watch-runs/`. Go through each clip frame by frame (use parallel agents if there are multiple clips) and distill only the generalized motion-design principles: layout rhythm, cut pacing, color contrast, typography hierarchy, textures, and transitions. Save the rules as Markdown so everything can be recreated strictly in code (Remotion). Keep these three non-negotiable rules:
  > 1. Every element motion must ease in and ease out properly (no robotic linear slides).
  > 2. The **virtual camera** must also ease in and ease out on every single move.
  > 3. Use smooth, motivated transitions between scenes (no slideshow cuts).
  >
  > Do **not** copy any characters, logos, brands, or text from the clips — Smart App PH videos use original Filipino shop worlds and `#0047FF` / `#2DE8B3` / `#0B1633` branding.

---

## 2. Two-Gate Production Pipeline

Our default workflow for every reel so nothing gets built before the Taglish script is approved, and nothing gets rendered in the cloud before stills + audio mix are approved.

- **Before step 1, Gate 0 — `proposal approved`:** fill in [VIDEO_PROPOSAL.md](VIDEO_PROPOSAL.md) with the idea and the tools for each scene, then stop until Juan approves it. Skip Gate 1 if the script is already locked.
- **Steps:**
  1. **Brief:** Define style (from [STYLE_LIBRARY.md](STYLE_LIBRARY.md)), topic, target length, aspect ratio (default `9:16`), and visual tweaks.
  2. **Gate 1 — `script approved`:** Agent returns the Taglish script, estimated word count & spoken duration, and a **Visual Plan table** (`Time | Line | What's on screen`), then **stops**. Do not build the composition until Juan replies `script approved`.
  3. **Build + self-critique:** Create the Remotion composition on its `video/<short-name>` branch, wire SFX `<Sequence>` tracks, and have the agent critique its own timing, spacing, label size, and empty gaps before showing a preview.
  4. **Gate 2 — `render approved`:** Present a **beat-by-beat still contact sheet** (or Studio preview screenshots) plus a mixed audio preview and concise beat-by-beat breakdown. **No final cloud MP4 render until approved.**
  5. **Render & learn:** Pull `video/<short-name>` on Linux cloud / Modal for the final MP4, save output to Google Drive (never git), and log feedback in [STYLE_GUIDE.md](../STYLE_GUIDE.md).
- **Tools / skills:** Remotion Studio (`npm run preview` at 720p), `ffmpeg`/`ffprobe`, `STYLE_GUIDE.md`, `video-shotcraft` / `shot-director`.
- **Runs on:** This Mac (Gates 1 & 2, Studio preview); **Linux cloud / Modal** (final MP4 export).
- **Best for:** Promo, Explainer, Story, Documentary — every Smart App PH video.
- **Smart App PH starter prompt:**
  > Make a 15-second 9:16 Smart App PH reel on branch `video/<short-name>` using **[Style Name from STYLE_LIBRARY.md]**.
  >
  > Details:
  > - Topic: *[e.g., manual notebook vs Smart App PH daily sales summary]*
  > - Audience: Filipino shop owners (natural Taglish copy, `#0047FF` blue, `#2DE8B3` mint, `#0B1633` dark or cream grid backdrop per style).
  > - SFX: pair Openverse licensed bed/hits with procedural WAVs from `tools/sfx/make_sfx.py`.
  >
  > Process (two gates — stop at each):
  > 1. Write the Taglish script, word-count duration estimate, and a `Time | Line | What's on screen` table first. **Stop and wait for `script approved` before writing composition code.**
  > 2. After approval, build the composition, run a self-critique pass for empty beats / tiny text / off-center layout, and deliver beat-by-beat preview stills plus a mixed audio preview. **No final MP4 render until I reply `render approved`.**

---

## 3. Automated Film QA & Starter-Kit Lock

Once a video hits our quality bar (`v1 → v4`), freeze its reusable pieces and capture the checks that fixed earlier bugs so future reels never silently regress.

- **Steps:**
  1. Iterate on the first cut until motion, lighting, readability, and pacing are solid.
  2. Document every problem spotted during review and how it was fixed inside the template folder or [STYLE_GUIDE.md](../STYLE_GUIDE.md).
  3. Freeze the approved structure as a reusable starter composition/template on `main` (merge only reusable parts — never per-video assets or MP4s).
  4. *(Planned later — see [FUTURE_SETUP.md](FUTURE_SETUP.md))* Run an automated **`qa_film.py`** check after our first 2–3 rendered videos to flag: (a) sudden frame jumps, (b) flicker/lighting shifts, (c) over-sharp/glitchy whip frames, and (d) camera smoothness beyond our reference limit.
- **Tools / skills:** Git (`main` vs `video/<short-name>`), `remotion/` templates, `ffmpeg`/`ffprobe`, `STYLE_GUIDE.md`.
- **Runs on:** This Mac (doc lock + basic `ffprobe`/`ffmpeg` inspection); **Linux cloud** (full post-render QA once `qa_film.py` is built).
- **Best for:** Recurring series, explainers, and documentary formats.
- **Smart App PH starter prompt:**
  > The latest cut on `video/<short-name>` hits our target quality. Turn its reusable parts into our default starter kit on `main` (no video files, no per-video brand assets):
  > 1. List every flaw we caught across earlier versions (`v1`–`v4`) and the exact fix for each.
  > 2. Extract reusable components/easings/tokens cleanly with typed props.
  > 3. Add the concise lessons learned to `STYLE_GUIDE.md` so the next video starts from this bar.

---

## 4. Procedural Python SFX Synthesis

Generate crisp, zero-license, beat-accurate motion SFX WAVs locally using pure Python (`stdlib` `wave` + `math` — zero extra packages) to complement Openverse music and organic foley.

- **Steps:**
  1. Run the helper script to generate the standard motion SFX pack into `assets/audio/sfx/`:
     ```bash
     python3 tools/sfx/make_sfx.py
     ```
     Outputs 44.1 kHz, 16-bit mono WAVs: `tear.wav`, `tick.wav`, `count.wav`, `whoosh.wav`, `zoom.wav`.
  2. Verify durations/levels with `~/bin/ffprobe` (or pass `--only tear,tick` / `--out-dir <path>` to customize).
  3. Import or copy needed clips into your Remotion composition and place each hit on its own `<Sequence from={frame}>` track synced to the exact visual beat (paper tear wipe, counter tick, card slide, zoom reveal).
  4. Use **Openverse** for background music beds and rich real-world ambience/foley; use `make_sfx.py` for clean geometric UI/paper hits.
- **Tools / skills:** `tools/sfx/make_sfx.py`, Python `3.14+` stdlib, `ffprobe`, Openverse, Remotion `<Sequence>` / `<Audio>`.
- **Runs on:** This Mac (instant, zero deps) and Linux cloud identically.
- **Best for:** Explainer, Promo, Documentary — especially **Paper-Grid Collage** and **Editorial Documentary**.
- **Smart App PH starter prompt:**
  > Run `python3 tools/sfx/make_sfx.py` to generate `tear.wav`, `tick.wav`, `count.wav`, `whoosh.wav`, and `zoom.wav` in `assets/audio/sfx/`. Wire each SFX on its own Remotion `<Sequence>` track aligned to the exact frame of each wipe, counter roll, card land, and camera push-in. Keep SFX balanced below the Taglish voiceover (`volume={0.25}`–`0.45`), and pair with one Openverse music bed faded smoothly under speech.

---

## 5. Hybrid Asset-First / Audio-Locked Assembly

Build videos around a **real human Taglish voiceover** and **real Smart App PH screenshots, photos, or product demos** instead of synthetic voices or stock placeholders.

- **Steps:**
  1. Record Taglish voiceover in **OBS Studio** (**mono mic** — see [TOOLS.md](TOOLS.md)) and drop the file into `assets/audio/` on the video's branch.
  2. Drop real app screen recordings, shop photos, or prepared cutout PNGs into `assets/broll/`.
  3. Inspect exact audio duration and key sentence/pause timestamps (via `ffprobe` / `watch --engine local` / `audio-scan` when quota resets).
  4. Build the Remotion composition so every visual cut, caption bar, highlight, and SFX `<Sequence>` locks directly to the real voiceover waveform and pauses (keeping dead-air gaps tight under `0.3s` where appropriate).
- **Tools / skills:** OBS Studio (mono mic), `ffprobe`, `ffmpeg`, `assets/audio/`, `assets/broll/`, Remotion, `video-shotcraft`, `pixelfx`, `audio-scan` *(optional)*.
- **Runs on:** This Mac (record + author + 720p Studio preview); **Linux cloud / Modal** (final 1080p MP4 render).
- **Best for:** Promo, Story, Explainer, Documentary — default whenever Juan or a shop owner records real Taglish audio.
- **Smart App PH starter prompt:**
  > Use **Hybrid Asset-First / Audio-Locked Assembly**. The real Taglish voiceover is at `assets/audio/<vo-file>.wav` and visuals/screenshots are in `assets/broll/`. Probe the audio duration and map every scene cut, Taglish caption chunk, and SFX beat strictly to the voiceover pacing. Do not invent or replace the voiceover. Keep captions inside the 9:16 safe zone and preview at 720p in Remotion Studio before handing off for cloud render.

---

## 6. Batch of Posts, No Voice

Added Dec 24, 2026, after 100 posts were made this way.

- **Steps:**
  1. **Gather:** download the raw recordings, make contact sheets, list which screens are clean to show. Mark every frame that has an old address or a QR code.
  2. **Map:** one table with post number, shop type, feature, format, hook, look, music. Mix so that no two neighbours share a look or a shop.
  3. **Cut-outs:** crop single dashboard cards for close-ups.
  4. **Build** each post as scenes, check it as a contact sheet, fix, then queue the renders three at a time.
  5. **Quality check** every file with `tools/motion-kit/qc.py --ban <old domain>`.
  6. **Captions and dates:** 6 to 8 posts a day over all platforms, at most 4 on the Facebook feed plus 1 story.
  7. **Deliver:** one Drive folder per day, a schedule sheet, captions beside the files. Juan schedules them himself.
  8. **Log** the batch in `docs/logs/`.
- **Tools / skills:** `smartapp-motion-kit`, `music-and-sfx`, `tools/motion-kit`, `tools/music`.
- **Runs on:** Linux cloud. Four CPU cores make about 25 seconds of finished 1080p video a minute.
- **Rules:** real app screens in every video, sample numbers labelled, rewards a small shop can really afford, no old address or QR anywhere.
