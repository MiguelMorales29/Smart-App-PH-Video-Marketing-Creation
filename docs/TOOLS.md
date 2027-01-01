# Video Toolkit — Smart App PH

Tools used to make Smart App PH marketing videos (9:16 Reels, TikToks, YouTube Shorts, explainers, and promos for Filipino shop owners).

> **Machine notes:**
> - **This Mac:** 2017 Intel MacBook Air (8 GB RAM, no Apple Silicon, no Homebrew required). Node.js is at `/usr/local/bin/node`; `ffmpeg`, `ffprobe`, and `yt-dlp` are in `~/bin`. Keep local previews at **720p** and avoid heavy 4K renders.
> - **Cloud machine (Linux, e.g., Claude's environment or Modal):** Use for full 1080p/4K renders, heavy FFmpeg jobs, and batch reference analysis.

---

## Core (every video)

Use these tools by default.

| Tool | What it does | Catch | On this Mac (2017 Intel) | On a Linux cloud machine |
|---|---|---|---|---|
| **FFmpeg** | Cuts, crops, converts, mixes audio, and burns in captions without opening a GUI editor. | Command-line flags can be unforgiving; test filter commands on a short clip first. | Installed at `~/bin/ffmpeg` (static 9.1 Intel build). Use for quick trims, checks, and audio prep. | Install via `apt-get install -y ffmpeg` or static Linux binary; use for full batch exports and re-encoding. |
| **ffprobe** | Reads video/audio metadata (resolution, fps, codec, duration, channels) to verify exports. | Read-only inspector; pair with FFmpeg to fix issues. | Installed at `~/bin/ffprobe` (static 9.1 Intel build). | Bundled with FFmpeg on Linux (`apt-get install -y ffmpeg`). |
| **Python** | Glue scripting for pipelines, caption formatting, transcript cleanup, and running the `watch` skill. | Keep scripts simple and standard-library where possible so they work identically everywhere. | Use `python3` directly (already installed). | `python3` is preinstalled in Linux containers; run automated pipelines directly. |
| **yt-dlp** | Downloads public reference videos, thumbnails, metadata, and subtitles for research — including **YouTube**, **Pinterest (`pin.it/`, `pinterest.com/pin/...`)**, and **X** clips. | YouTube breaks extractors regularly—update periodically. Needs a JS runtime (`--js-runtimes node` in `~/.config/yt-dlp/config`). Image-only Pinterest pins won't download. | Installed at `~/bin/yt-dlp` (standalone macOS binary, `2026.12.12`). | Install latest binary or `pipx install yt-dlp`; update weekly and test on a short clip before batch jobs. |
| **`watch` skill** (`.agents/skills/watch/`) | Lets AI agents watch a video (picture + sound) to review drafts, study hooks/pacing, and check Taglish captions. | `gemini` engine requires `GEMINI_API_KEY` (and may hit temporary HTTP 503 spikes). `local` engine extracts frames + captions only (can't hear music/tone directly). | Primary: `--engine gemini` (heavy work runs on Google's servers). Fallback: `--engine local --no-whisper` using `~/bin/ffmpeg` + `~/bin/yt-dlp`. | Same CLI: `--engine gemini` when `GEMINI_API_KEY` is configured and egress is allowed; `--engine local --no-whisper` with Linux `ffmpeg`/`yt-dlp` otherwise. |
| **Remotion + Remocn** (`remotion/`) | Reusable React video templates (`SmartAppReel` 9:16 `1080×1920`) with editable brand colors/text props. **Remocn** (`components.json` registry `@remocn`) adds MIT-licensed motion components (`soft-blur-in` installed cleanly and passes `tsc --noEmit`). Pairs with **`video-shotcraft`** (UI/promo shot recipes), **`shot-director`** (cinematic camera/story blocking), and **`threejs`** (`.agents/skills/threejs/`, 18 Markdown skills for `@remotion/three` + `@react-three/rapier`). | Remotion is free only for individuals and companies with ≤3 members. Render caches eat disk space—clean up `remotion/out/` and `.remotion/` periodically. Remocn registry items use `@/` path aliases (already configured in `remotion/tsconfig.json`). On **macOS 12.7.6 (Monterey)**, Remotion's downloaded Chrome Headless Shell v158 fails to launch (`_kVTCompressionPropertyKey_ReferenceBufferCount` requires macOS 15+); **Remotion Studio** runs fine in your regular browser, and headless renders run on Linux cloud/Modal. | Use Node at `/usr/local/bin/node`. Preview in Remotion Studio (`npm run preview`) at **720p** in your browser. Add Remocn components with `npx shadcn@latest add @remocn/<name>`. Do **not** run heavy 4K (or macOS 15+-dependent headless) renders locally. | Install deps with `npm ci` in `remotion/`; render full `1080×1920` exports (`npm run render:1080p`) via headless Chromium + FFmpeg. |
| **Openverse** | Free library of open-licensed music and sound effects. | Double-check each track's specific Creative Commons license (some require attribution). | Browse in the browser and save tracks to `assets/audio/` (not committed if huge). Not installed as a package. | Download directly by URL/API inside cloud render scripts when building automated audio mixes. |
| **Python procedural SFX** (`tools/sfx/make_sfx.py`) | Zero-dependency companion to Openverse using Python stdlib (`wave` + `math`) to synthesize crisp beat-accurate WAVs (`tear`, `tick`, `count`, `whoosh`, `zoom`) into `assets/audio/sfx/`. | Best for clean motion/UI/paper hits—pair with Openverse for music beds and rich real-world foley. | Run `python3 tools/sfx/make_sfx.py` directly on this Mac (instant, 0 extra packages). | Runs identically in Linux cloud containers (`python3 tools/sfx/make_sfx.py`). |
| **Motion kit** (`tools/motion-kit/`) | Our own engine for no-voice reels, loops, long feature videos, posters, carousels and stories from real app screens: 19 looks, 3D devices, close-up zooms, 11 transitions, sound placement. Added Dec 24, 2026. | Python only. Your recordings stay in `assets-local/`, which git ignores. | Contact sheets and short tests work (`pip install skia-python numpy`). Not yet tested on this Mac. | Full 1080p renders, three at a time on four cores. |
| **Poster kit** (`tools/poster-kit/`) | Promo posters with real 3D devices and props, block lettering, stickers, ribbons and price tabs. Added Dec 24, 2026. | The 3D part needs `pip install bpy` (Blender as a Python module, about 1 GB). | 2D part and demo work. Do not install `bpy` here. | Full kit, about 4 minutes per 3D picture. |
| **Music maker** (`tools/music/music.py`) | Writes original background music in 12 kinds at the exact length of the video. Added Dec 24, 2026. | Instrumental only. Needs FluidSynth and the FluidR3 GM sound font (MIT). | Not set up; make music in the cloud. | `apt install fluidsynth fluid-soundfont-gm` |
| **CC0 sound pack** (`tools/sfx/cc0/`) | 69 ready sound effects from SoundKit by Soundza, public domain. Added Dec 24, 2026. | Pick by role, see `music-and-sfx` skill. | Works. | Works. |
| **Quality check** (`tools/motion-kit/qc.py`) | Prints size, length, loudness, black or frozen parts, and reads every QR code left in a video. Added Dec 24, 2026. | QR reading needs OpenCV and zbar. | Works without the QR part. | Works. |
| **OBS Studio** | Free open-source app for recording app demos, screen walkthroughs, and voiceovers (`Screen + camera`, `Camera + phone`, `Screen only`). | Slight learning curve. **Always record your mic in mono** (or enable *Downmix to Mono* in Advanced Audio Mixer) so headphone listeners don't hear voice only in the left ear. Do a 5-second test recording first. | **Not installed yet.** When ready, install Intel macOS build from `obsproject.com` and record simple 720p/1080p footage locally. | Not applicable (recording happens on your Mac or phone). |
| **Modal** | Cloud compute (~ \$30/month free tier) for offloading heavy video renders so the laptop doesn't freeze. | Requires creating an account and configuring a token outside the repo; keep secrets out of git. | **Not installed / no account created yet.** Trigger remote jobs from the CLI on this Mac when ready; zero local CPU/RAM strain. | Run headless Remotion / FFmpeg render workers inside Modal Linux containers for fast 1080p/4K exports. |
| **`STYLE_GUIDE.md`** | Living learning-pass doc storing brand voice, Taglish caption rules, safe zones, and feedback from every finished video. | Only helps if we actually update it after every completed edit. | Edit directly in the repo root after reviewing each reel. | Agents read it automatically before generating scripts, captions, or compositions. |

### Remocn Installation Note

Remocn (`Remocn/remocn`) installed cleanly on this Mac using its official shadcn registry setup:
- Registry configured in `remotion/components.json` (`"@remocn": "https://remocn.dev/r/{name}.json"`).
- Path alias `"@/*": ["./src/*"]` configured in `remotion/tsconfig.json`.
- Verified with `npx shadcn@latest add @remocn/soft-blur-in --yes`, which added 5 MIT-licensed TypeScript files under `remotion/src/lib/remocn/` and `remotion/src/components/remocn/soft-blur-in/` with zero extra npm dependencies and passed `npm run typecheck`.
- *(Note: the older `@remocn/blur-reveal` name shown in some docs returns `not_found`; browse `https://remocn.dev/r/registry.json` or `https://remocn.dev/docs` for current component names.)*

---

> **Added Jan 2, 2027:** nine video skills (cinetic, cinetic-studio, app-3d-video, motion-video, ui-perspective-shots, rea-video, motionmaxxing, video-short, video-explainer). What each one is for and where it runs: [VIDEO_SKILLS.md](VIDEO_SKILLS.md).

## Optional (use only when it gives a better video; Remotion is the fallback)

None of these are installed right now. Before using any optional tool, test it on a short clip on that machine, never run it on the only copy of a project, and fall back to Remotion and FFmpeg if it fails.

| Tool | What it does | Catch | On this Mac (2017 Intel) | On a Linux cloud machine |
|---|---|---|---|---|
| **Scarlet** (`forwardfuture.com/scarlet`) | Open-source AI desktop video editor for cutting silences, filler words, and retakes, adding captions, and exporting timelines. | Still **pre-alpha**; check audio cut points manually and use its built-in caption helper. | Test Intel macOS release carefully on a throwaway clip; likely sluggish on 8 GB RAM. | Better suited to cloud/headless tooling only if CLI mode matures; otherwise use FFmpeg + Python. |
| **Vibe Edit** | Open-source MCP 2 + skill-based competitor to Scarlet for agent-driven talking-head editing. | Early, fast-moving project; main real cost is still AI subscription usage. | Run skill/MCP layer only if lightweight; fall back to Remotion/FFmpeg if desktop app is heavy. | Promising once stable as an agent-driven editing skill in Linux containers. |
| **ArtCraft** (`getartcraft.com/apps`, `github.com/storytold`) | Suite of 17 open-source Adobe-style apps (PhotoCraft, FilmCraft, EffectCraft, AniCraft) controllable by AI via CLI/JSON/MCP. | Early-stage and changing quickly; test on real footage/stills before trusting it on a deadline. | Test single lightweight apps (e.g., PhotoCraft CLI for thumbnails) on copies first. | Run CLI/headless modes on Linux when supported for scripted thumbnail grading and layering. |
| **HyperFrames** (by HeyGen) | Renders HTML/CSS/JS motion graphics and transparent overlays up to 4K, with ~448 ready-made elements and HyperFrames Studio. | Needs Node.js and strong hardware (or Modal) for 4K renders. **Turn usage tracking off** so data stays local. Better for one-offs than reusable templates. | Author/preview simple HTML overlays only at low resolution; offload 4K renders to cloud/Modal. | Great fit on Linux cloud/Modal with Node + headless Chromium and telemetry disabled. |
| **`rea-video`** (`github.com/JuneYaooo/rea-video`) | Breaks a reference video shot-by-shot (cuts, text, captions, pacing, audio) into a blueprint for Remotion or HyperFrames. | Automatic labels can be wrong—always verify actual frames with an agent (`watch` skill). Never clone another creator 1:1; remix with Smart App PH branding. | Run only on short clips (<2 min) via local `ffmpeg`; inspect frames manually. | Ideal for batch-analyzing longer reference reels into JSON blueprints on cloud CPUs. |

---

## Skip (not in our active toolkit)

Detailed tracking and "what would make us add it" triggers live in [FUTURE_SETUP.md](FUTURE_SETUP.md).

| Tool | What it does | Catch / Why skipped | On this Mac (2017 Intel) | On a Linux cloud machine |
|---|---|---|---|---|
| **Instagram Edits** (Meta) | Free desktop + mobile editor with watermark-free 4K export and built-in MCP automation server. | Runs only on **Apple Silicon Macs**, requires an Instagram account, not open source. | Cannot run on Intel macOS. | Not available on Linux. |
| **Tesseract** (by Mirage) | GPU-accelerated 3D motion engine for rotating phone mockups and extruded 3D titles. | Needs a strong GPU and is **not open source** (free only under \$1M/yr revenue). Defaults to 1080p; hair cutouts can blur. | Too heavy for integrated Intel graphics. | Only usable on a dedicated cloud GPU machine. |
| **Blender MCP** (`github.com/ahujasid/mcp-for-blender`) | AI-controlled Blender for physics-driven 3D models and animations. | Complex setup and heavy GPU/RAM demands. | Too heavy for the 2017 Intel MacBook Air. | Only usable on a cloud GPU machine. |
| **Local WhisperX** | Local transcription with word-level timestamps for jump cuts and caption sync. | Needs ~8 GB RAM and ~1.5 GB of models; untested on Intel Macs; Gemini already handles Taglish audio well. | Skipped on this Mac (see `AGENTS.md`). | Possible on a stronger Linux/GPU cloud machine if we stop relying on Gemini for audio. |
| **T3 Code** (`github.com/pingdotgg/t3code`) | Desktop/mobile control plane combining Claude Code, Codex, Antigravity, OpenCode, and Grok Build. | Still in **beta**; scheduled tasks require the computer awake and app open. Not needed yet. | Unnecessary overhead right now. | Desktop-oriented app; not needed in headless cloud workflows. |
| **Composio & auto-posting** | API connector and automated posting/scheduling across social platforms (replaces paid schedulers). | Official X API costs per post; risk of mistakes/reach issues without human review. We keep posting through Claude with explicit approval. | Not set up. | Not set up; revisit only if daily multi-platform posting becomes a bottleneck (always with approval). |

