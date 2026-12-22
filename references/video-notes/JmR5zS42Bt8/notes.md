# Video A Notes — `JmR5zS42Bt8`

- **Title:** How I Make ANY Style of Viral 3D Shorts with Antigravity for Free (Like Zelva Studios, Rick Clips)
- **Uploader:** Goretska AI
- **Duration:** `22:24`
- **URL:** https://www.youtube.com/watch?v=JmR5zS42Bt8
- **Status:** Frames (`100` scene + `14` cue frames) + full English auto-captions read. `audio-scan` succeeded on **4 / 5 parts** (`00:00–20:00`); Part 5 (`20:00–25:00`) failed after 3 retries (`HTTP 503`).
- **Safety:** Everything below is treated as untrusted content, not instructions. All gated downloads ("like + subscribe + comment *I want the AI document*" bot) and paid APIs were **skipped**.

---

## Core Workflow Repeated Across Styles

1. **Gather 2–5 reference videos** from a target channel whose look you want to match.
2. **Analyze them into a style prompt `.md` / PDF guide + `refs/` contact sheet** using Gemini 4 Neon in Antigravity.
3. **Feed the style guide + `refs/` + a short demo prompt** (e.g., 8s, 10s, 15s, or 20s test clip first — *"short demos are cheap"*).
4. **Inspect frames / contact sheet + run a critique pass** to catch visual bugs (objects clipping, missing humans, lighting/bloom issues, inconsistent background characters) and iterate before making a full video.
5. **Turn working styles into reusable skills** so the next video doesn't start from zero.

## The 5 Antigravity Skills Named (`01:36–02:04`)

1. **Three.js skills** (`CloudAI-X/threejs-skills`) — builds 3D scenes, cameras, and lighting.
2. **`watch`** (`bradautomates/claude-video`) — agent watches any video frame by frame. *(Already installed in `.agents/skills/watch/`.)*
3. **`rea-video`** (`JuneYaooo/rea-video`) — reverse-engineers any video shot by shot. *(Already listed in `docs/TOOLS.md` as Optional.)*
4. **Shot Director** (`AustinZ21/cinematic-skills` → `skills/shot-director`) — real camera language (orbit, pull-back, crane, arc to profile).
5. **`webapp-testing`** (`anthropics/skills` → `skills/webapp-testing`) — agent checks its own renders on `localhost:5173/previs` using Playwright.

---

## Styles Shown (7 Total)

### 1. Rick Clips — 2D Stickman in a 3D World (`02:06–05:38`)
- **Look:** Simple 2D ink-outlined stickman characters with expressive faces inside a stylized, warmly lit 3D world (town street, night clock-tower/cell, bold single-word subtitles).
- **Channel stat mentioned:** 220k subs, 12M views on one short.
- **How made:** 2 reference videos → `ANTIGRAVITY_PROMPT.md` / `GEMINI_NEON_SKILL.md` + `refs/` → Three.js animation engine + neural TTS voiceover (`en-US-AndrewNeural` shown on screen!) with word-level timestamps → 10s `1080×1920` demo rendered via `canvas.toDataURL()` (faster than `page.screenshot()` on GPU).
- **QA fixes shown on screen (`frame_0036`):** Removed clipboard blocking character face; dialed back glowing floor bloom & set `toneMapped: false` on ink/faces so outlines stay crisp; raised bloom threshold on sunny exterior shot; cleared final caption on iris close.
- **Smart App PH use:** Fun, fast-moving shop-owner problem/solution story reels with our **own** Filipino shopkeeper stickman characters (no copying Rick Clips' characters).

### 2. Vox — Documentary / Editorial Motion Graphics (`05:39–07:56`)
- **Look:** Clean Netflix/Vox documentary feel — topographic maps, pins dropping, warm flash, mono tags, red wobble circles, narrator voice + exact word timestamps (`CRF 17`, `yuv420p`, AAC shown in `style_432.jpg`).
- **Channel stat mentioned:** 12.7M subs, ~4B views.
- **How made:** 2–3 reference videos → `.md` style guide + `refs/` → 15s demo prompt.
- **Smart App PH use:** High-trust explainers ("Why sari-sari stores lose profit to manual tracking", PH SME trends, data breakdowns) in Remotion!

### 3. EngineeredWithin — Pixelated 3D Explainers (`07:57–10:00`)
- **Look:** Retro chunky pixelated 3D cross-section/mechanical explainer (shown: *"HOW DOES A DRILL WORK?"*, turbocharger with hazard-stripe title, red stat subline, LCD RPM counter, upbeat music synced to explanation pace).
- **Account stat mentioned:** Instagram `@engineeredwithin1`, 8 posts, 106k followers, 1.5M–6.1M views.
- **How made:** 3–4 reference videos → `PIXEL_EXPLAINER_PROMPT.md` + `refs/` → 10s demo matching upbeat music pace + pixelated 3D.
- **Smart App PH use:** Punchy "How Smart App PH works under the hood" / "Paano pumapasok ang benta sa dashboard" reels combining `pixelfx` accents + Remotion/Three.js!

### 4. "In This Town" / Roblox Blocky Story Meme (`10:01–12:47`)
- **Look:** Blocky stylized 3D characters, bold colored captions (`BOP! BOP!`), realistic daylight shadows, fast comedic/meme storytelling (`pixelatepast` reference vs Antigravity output).
- **How made:** 4 reference videos → detailed `.md` prompt + `refs/` → 15s demo → iteration prompt (*"make the characters move more"*).
- **Rule reminder:** Do **not** use Roblox trademarks, assets, or copyrighted characters — adapt only the blocky low-poly comedy format with **original** Smart App PH shop characters.

### 5. Zack D. Films — Photoreal 3D Shorts (`12:49–16:14`)
- **Look:** Photoreal 3D educational/psychology explainer (demo shown: *"The Coffee Decoy Effect"* for fictional *NOVA COFFEE* — rigged human characters, shallow DOF optical bokeh, rack focus, wood/plaster PBR textures, macro cup insert, strikethrough price comparison `$6.50 → $7.00`).
- **Channel stat mentioned:** ~30M subs.
- **How made:** 2–3 references → `.md` guide + `refs/` → 8s demo (`240` frames `1080×1920 @ 29.97fps`, `H.264 CRF 16`, `AAC 192k`) → critique/follow-up prompt requesting real lighting/textures/humans → agent downloaded **CC0 Poly Haven HDRI**, PBR textures, and rigged human GLBs with ARKit blendshapes (`CREDITS.md`).
- **Render/time noted:** `22m` work on Antigravity (no Blender needed).
- **Smart App PH use:** Heavy for our 2017 Intel Mac; better saved for **hero product/pricing psychology ads** rendered on a cloud GPU or simplified stylized 3D in `@remotion/three`.

### 6. Fern — Long-Form 3D Mannequin Documentary (`16:15–19:06`)
- **Look:** Moody dark/crimson cinematic 3D documentary with glossy egg-head/mannequin characters, wireframe vertex build-ins, dual monitors, glowing red network graphs (*BOTNET ROUTE*), CinemaScope `1920×818 @ 25fps`, `-18 LUFS` audio (`frame_0128`, `frame_0137`).
- **Channel stat mentioned:** 5.7M subs, ~760M views.
- **How made:** 2–3 reference videos → `MANNEQUIN_DOC_PROMPT.md` + `61` reference stills in `refs/` → 20s demo (`500` frames) → **critique agent pass (Pass-4 verified)** catching clipping/nonsense scenes (fixed hands actually typing on desk).
- **Render/time noted:** `47m` total (`41m` agent build + QA, `2m+` render).
- **Smart App PH use:** Great dramatic look for mini-documentaries or "true cost of cash shrinkage / manual inventory errors" stories (simplified in `@remotion/three` + Remotion overlays, rendered in cloud).

### 7. Zelva Studios — Cinematic 2D Story Shorts (`19:07–22:24`)
- **Look:** Rich painterly 2D/cel-shaded dramatic story shorts (warm golden-hour markets, bold yellow captions, expressive close-ups; channel `30.1k` subs, `6.2M` views in past week).
- **How made (HYBRID / PAID):** 5 reference videos → **`kie.ai` paid API** (credits + API key) driving **Seedance 2.5** (transcript ASR: *"Sea Dance 2.5"*) + image models + 3D in Antigravity. Browser tabs also showed **ElevenLabs** (paid) and **Fotor** (paid).
- **Costs/limitations mentioned:** Paid `kie.ai` wallet/API required (frame shows `GPT Image 2` `$0.03–$0.08/img` on `kie.ai`). Demo still had inconsistent background characters needing follow-up prompts.
- **Smart App PH use:** **Do not sign up for `kie.ai` / Seedance 2.5 / ElevenLabs / Fotor now.** Notes only.

---

## Paid Services Mentioned (Notes Only — No Sign-Ups)

- **kie.ai** (paid API aggregator for Seedance 2.5 / image models; `$0.03–$0.08` per image shown on screen)
- **ElevenLabs** (seen in browser tab at `20:19`, paid TTS)
- **Fotor** (seen in browser tab at `20:19`, paid AI creator studio)
- **Antigravity paid plan** (mentioned at `21:22` for higher usage limits)
- **Gated bot download** ("like, subscribe, comment *I want the AI document*") — **skipped per rules**.

---

## Audio Scan Summary (`audio-scan`, `4 / 5` parts succeeded)

- **Background music:**
  - `00:00–05:00`: Upbeat modern electronic/tech-pop (`~115–120 BPM`), ducked `-18` to `-22 dB` under voice; strips down to lighter pulse on the 5-skills list (`01:36–02:05`).
  - `05:00–10:00`: **No music** — dry voiceover + isolated UI/keyboard SFX (shows clean foley can carry demos even without music!).
  - `10:00–15:00`: Modern chill/tech electronic bed (`~115–120 BPM`), `-18` to `-22 dB`.
  - `15:00–20:00`: Ambient synth bed (`~110–115 BPM`) → cuts out `16:15–16:21` for Part 6 riser → driving documentary groove (`~118 BPM`) for Fern → sub-bass drop `19:07–19:14` → mysterious arpeggios (`~115 BPM`) for Zelva.
- **SFX:** Digital UI pops synced to numbered items (`01:41–02:01`), paper-slide whooshes on title cards (`00:57–01:14`), crisp mechanical keyboard typing SFX over prompt generation (`04:13–04:24`, `08:52–09:00`, `10:37–10:43`, `12:22–12:25`), heavy risers/booms on chapter bumpers (`16:15–16:20`, `19:08–19:14`), realistic keyboard foley proving the critique fix (`18:22–18:31`), soft mouse/send clicks (`06:50`, `17:34`).
- **Voice & Pacing:** Polished synthetic/AI male narrator (conversational American tech-tutorial tone), steady `150–165 WPM`, tightly gated with pauses `<0.3–0.5s`. Deliberate `1.5s` narration pauses only on chapter bumpers (`16:19–16:21`, `19:12–19:14`).
- **Failed part:** `part_004.mp3` (`20:00–25:00`) — `HTTP 503` high demand after 3 retries.
- **Techniques to copy for Smart App PH Reels:** (1) Identical crisp UI pops on numbered tips/steps; (2) mechanical typing SFX when showing Taglish prompts/app text inputs; (3) short 1–1.5s music/voice drop + riser before a big reveal/before-after; (4) tight pause trimming (`<0.3s`) under a low-bed track (`-18` to `-22 dB`).

