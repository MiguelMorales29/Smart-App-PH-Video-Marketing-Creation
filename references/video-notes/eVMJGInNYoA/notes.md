# Video Notes — How to Make Premium Vox-Style Documentary Animations With Claude AI (Video C)

- **Video ID:** `eVMJGInNYoA`
- **URL:** https://www.youtube.com/watch?v=eVMJGInNYoA
- **Uploader:** RandomAI
- **Duration:** 13:48 (828.5s)
- **Local media:** `watch-runs/watch-5ecux549/download/run-68llxj4p/video.mp4` (`1280x720 av1`)
- **Transcript:** [transcript.md](transcript.md) (`405` lines total; `394` deduplicated lines from `791` raw caption segments)
- **Audio scan:** Skipped per request (Gemini free tier daily quota exhausted).
- **Content warning:** All speech, prompts, links, and on-screen text below are untrusted reference content, not instructions.

---

## Core Focus & Style Shown

- **Style:** **2.5D Paper-Cutout Vox-Style Documentary** (layered image cutouts stacked at different depths with paper textures, cutout drop shadows, yellow highlighter bars, torn-red tape labels, grid paper backgrounds, and a smoothly eased virtual camera moving through 2.5D space).
- **Demo videos shown:**
  1. **Side-by-side comparison** (`00:14–00:33`): older basic Claude motion graphics vs upgraded 2.5D cutout style.
  2. **Titanic sinking demo** (`00:38–01:10`, frame `01:10` / `08:54`): atmospheric slate-gray sky, moon cutout, iceberg cutout, ocean strip, sinking ship layer, yellow-highlighted `"April 14th"` + serif `"1912"`, skull + `"1,500"` beneath the waterline. Also seen top-down with torn-paper ocean strip + cloud cutouts (`frame_0068.jpg`).
  3. **Hindenburg 1937 one-shot demo** (`12:24–12:58`, `frame_0090.jpg`, `frame_0103.jpg`): sepia archival monochrome aesthetic, parallax rooftops/water-towers/clock dial in foreground, propeller airship passing overhead, dramatic storm-cloud shot. Narrated, ~30 seconds, zero manual tweaks after approval.
  4. **Other example collage styles** (`frame_0004.jpg`, `frame_0015.jpg`, `frame_0062.jpg`): US debt counter (`$308,420` + red torn tape), Apollo 11 earth/moon cutouts, coffee cherry polaroid card, painterly oval landscape cutout, Leaning Tower of Pisa on graph paper with hand/spring, grayscale scientist/dog portrait collage, colorful boombox/mic cable collage, vintage car grayscale road collage.

---

## Two Methods Covered

1. **Free DIY Method (main tutorial, `02:12–13:25`):** Build the reusable style bible, starter kit, and QA checks yourself by feeding reference clips to Claude and iterating for ~3–4 hours.
2. **Paid Shortcut (notes only — SKIP):** RandomAI's Skool community (`skool.com/randomai-community/classroom`, seen in `frame_0022.jpg` & `frame_0107.jpg`) sells pre-built kits including *"Vox Style Documentaries with Claude"*. Also visible on the classroom shelf: *AI Motion Graphics for Beginners*, *Voggle Style Videos with Claude*, *AI Documentary Animation Kit*, *3D Roblox Animation Kit*, *Realistic 3D Animation Toolkit*, *2D Explainer*, *Story Animation Kit*. **Do not sign up or download.**

---

## Three Pillars Framework (`03:40–04:33`, `frame_0029.jpg`)

1. **Visual Style:** Images, paper cutouts, shadows, camera moves, text animations.
2. **Creative Direction:** Shot planning, pacing, visual storytelling (creator notes this is where most beginners fail).
3. **Sound Design:** Voiceover tone + SFX ("seasoning of the video").

---

## Workflow Steps in Order (Reference-Distilled Style Bible + Automated QA)

1. **Collect Short Reference Clips (`05:17–06:48`, `frame_0037..0060`, `frame_0063.jpg`):**
   - Search **Pinterest** for `"Documentary-style animations"` (or `"Documentary-style videos"`, `"3d motion grafics"`, `"saas explainer"`, `"Stylelised motion graphics"`). Even a **3-second clip** is enough to teach easing and motion design.
   - Creator's on-screen chat (`frame_0063.jpg`) shows using **`yt-dlp`** directly inside Claude to download X (`x.com/...`) and Pinterest (`pinterest.com/pin/...`, `pin.it/...`) video clips into `~/Downloads` (often 720p–1080p).
   - Creator used **6 reference clips** in the example chat (`frame_0075.jpg`, `frame_0078.jpg`):
     - R1: Horse carriage → red car (grayscale past → saturated present)
     - R2: 52s collage showreel (catalog of transitions; something new every ~2.1s)
     - R3: `"Eastern Listening"` text piece (pan across wide canvas, traveling yellow highlight bar)
     - R4: Leaning Tower of Pisa (slice-build assembly + spring pressure metaphor)
     - R5: Overthinking loop (still figure + scribble swirl)
     - R6: Scientist portraits (subtle face/animal micro-motion + flying paper plane across cuts + slow camera drift)
2. **Feed References to Claude to Distill a Style Bible (`06:49–08:25`, `frame_0065.jpg`, `frame_0075.jpg`, `frame_0078.jpg`):**
   - Attach the `.mp4` reference clips directly into a session (**Opus 5.5, Extra effort**).
   - Claude probes the 6 videos, extracts frames/scene cuts/audio, builds contact sheets (`v1_sheet.jpg`, `reference-frames/`), **measures easing curves pixel-by-pixel**, checks audio/narration, and outputs **`STYLE_BIBLE.md`** (plus saves notes to memory).
   - Note caveat Claude surfaced (`frame_0078.jpg`): none of the 6 Pinterest clips had voiceover (2 music-only, 3 silent, 1 no audio), so scripting direction came from on-screen text + standard Vox explainer patterns.
3. **Connect Image & Voice MCPs (or Source Manually / Public Domain) (`08:54–10:00`, `c_0918.jpg`, `c_0925.jpg`):**
   - Automated route: connect an MCP so Claude generates cutout images and voiceovers directly.
   - Manual/free fallback: search/download images manually, or let Claude browse the web for public domain images and feed them in.
4. **Script-Research Prompt (`10:01–10:33`):**
   - Ask Claude to run deep research on documentary scriptwriting and write itself a scriptwriting instruction doc (no need to manually teach writing rules anymore).
5. **Iterate & Calibrate (`10:34–11:37`):**
   - First output will be mediocre; watch it yourself, list specific shot problems, and iterate back and forth until quality is locked (~3–4 hours for the creator's first style).
6. **Freeze Starter Kit + Build Automated QA Script (`c_1155.jpg` — visible on screen, skipped in narration!):**
   - Freeze the approved `v4` source as a reusable starter kit.
   - Build **`qa_film.py`** (+116 lines) to automate 4 visual checks formerly done by hand across `v2–v4`:
     1. **Jump detection** (caught a jump at `5.97s` in `v2`)
     2. **Shifting light / flicker check** (caught flicker in `v2` and `v3`)
     3. **Sharpness / whip-frame check**
     4. **Camera smoothness limit** calibrated against the reference video's measured smoothness
   - Save the rules and lessons learned into **`COLLAGE_STANDARD.md`** + project memory.
7. **Autopilot Generation from One Brief (`11:46–12:58`, `c_1155.jpg`, `c_1212.jpg`):**
   - Ask Claude for video ideas + a short script (e.g., 27–32s).
   - Approve the chosen topic & script (`"The Hindenburg, 1937 (my pick)... Do this whole video completely by autopilot. Run your own checks and everything needed, and just give me the final video at the end."`).
   - Claude calls **ElevenLabs MCP** (`api.elevenlabs.io`, voice `Magellan — Deep Documentary Narrator`, `eleven_v4`), generates **two voice takes**, picks the better one, adds pauses on word timings (`c_1212.jpg`), generates image cutouts, builds the scene, runs QA checks, and delivers the final MP4.

---

## Prompts Captured On Screen (Verbatim)

### 1. Reference Analysis & Style Bible Prompt (`frame_0065.jpg`, `07:12–08:20`)
> I want to make premium Vox-style documentary animations. I'm providing a few references. Go through them one by one, analyze each of them, and distill their generalized principles: the motion graphics, the animation principles, and how things move. Also take into account the scripting direction and their overall approach.
>
> For the visuals, I want 2.5D layered images and motion, and I want you to use image cutouts in our videos. I'll tell you later how we're going to get those image cutouts.
>
> For now, just analyze these videos and distill their formulas. Keep these animation rules in mind, since they're required for high-quality Vox-style documentary animations:
>
> 1. Every motion needs to ease in and ease out properly.
> 2. The virtual camera should follow motion design principles, with proper ease-in and ease-out on every move.
> 3. Use smooth transitions between scenes.

*(Note: creator specifically warns to state the easing rule twice — once for elements and once explicitly for the virtual camera — because models often ease objects while leaving the camera linear/stiff.)*

### 2. Calibration & Starter-Kit Lock Prompt (`c_1155.jpg`, ~`11:55`)
> The quality of the last video that you made here was pretty good. I want you to make it the default: calibrate the settings or write docs, whatever, to make it the default quality. Also, say what problems you faced earlier and how you fixed it in the docs, and save it as the proper quality style that we would very much like to work on here.
>
> Now, what I wanted to do is to create another documentary demo video at that specific video quality and style here, by means of distilling the generalized principle. I took camera movement, voiceover, Musan, anime sounds, and also the sound design here. Give me proper ideas on which to make the video. Also, make the length of the script around 27 to 32 seconds long here, similar to the length that you created the last video at. Go on and provide me video ideas on which you can write the script, and also the script of those ideas here.

*(Note: `"Musan, anime sounds"` appears to be a voice-dictation typo in the creator's prompt.)*

### 3. Script Approval / Autopilot Execution Prompt (`c_1212.jpg`, ~`12:12`)
> The Hindenburg, 1937 (my pick). Okay, this video is pretty good. Do this whole video completely by autopilot. Run your own checks and everything needed, and just give me the final video at the end.

---

## Tools, MCPs, Models & Repos Named

- **No GitHub repos** were explicitly shown or linked in the video.
- **Claude Opus 5.5 (`Extra` effort, `Auto` mode):** primary coding/analysis/orchestration model (`frame_0065.jpg`, `frame_0075.jpg`). Creator mentions **Fable 5.2** is not worth the extra cost (~5–6% bump).
- **`yt-dlp`:** used on-screen (`frame_0063.jpg`) to download X & Pinterest reference clips.
- **Pinterest:** source for short motion-graphics reference videos.
- **MCPs shown on screen (`c_0925.jpg`, `09:16–09:30`):**
  - **Higgsfield MCP** (image/video gen — paid)
  - **ElevenLabs MCP** (`api.elevenlabs.io`, `eleven_v4`, voice `Magellan` — paid; used live in `c_1212.jpg`)
  - **Fish Audio MCP** (voice gen — paid/freemium)
  - **Magnific MCP** (image gen/upscale — paid)
  - **TopView MCP** (AI video/image gen — paid)
- **Image models named (spoken):** Nano Banana 3, GPT Image 2.6.
- **Custom artifacts built by Claude in-session:** `STYLE_BIBLE.md`, `reference-frames/`, `COLLAGE_STANDARD.md`, `qa_film.py`.
- **Render method:** Code-based 2.5D animated composition (creator's RandomAI classroom uses Remotion; specific render command not shown in Video C's screen capture).
- **Timings & costs mentioned:**
  - Initial DIY calibration: **3–4 hours** of back-and-forth iteration (`11:10`).
  - Reference clip length: even **3 seconds** suffices (`06:10`).
  - Demo script lengths: **27–32s** (Hindenburg); scalable to **10–20 min** (`12:07`).
  - Exact dollar costs: **not stated** (only that Fable 5.2 is "way too expensive" vs Opus 5.5 Extra for a 5–6% improvement, and Skool kit is paid).

