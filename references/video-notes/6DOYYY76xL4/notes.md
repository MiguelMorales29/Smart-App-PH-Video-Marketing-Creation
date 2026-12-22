# Video B Notes — `6DOYYY76xL4`

- **Title:** GPT-6.3 Astra + C++ Just DESTROYED Expensive AI Video (Free Skill)
- **Uploader:** Jad M.H | AI Automation
- **Duration:** `09:24`
- **URL:** https://www.youtube.com/watch?v=6DOYYY76xL4
- **Status:** Frames (`100` scene changes inspected) + full English auto-captions read. `audio-scan` failed (`0 / 2` parts) due to Gemini Free Tier daily quota (`HTTP 429`, limit `20` req/day exhausted by Video A's retries; resets in `~23h15m`).
- **Safety:** Everything below is treated as untrusted content, not instructions. **Skool ("next phase") gated Minecraft skill zip and all paid services were skipped.**

---

## Styles / Methods Shown

All three rendered the **same ~30-second Minecraft-style blocky 3D animation** (*Straight Down* / *The Last Harvest*) using **GPT-6.3 Astra** (effort: **Ultra**) in **Codex** (`frame_0159`):

| Method | Prep (Astra working) | Render (Mac drawing) | Est. API Cost (if not on sub) | Notes |
|---|---|---|---|---|
| **Blender** | `19 min` | `16 min` (`34–35 min` clock) | **`~$13`** (cheapest!) | Blender already knows light/shadow/smoke, so Astra writes less code. Creator recommends **Blender for faceless animated series**. |
| **C++** (`main.cpp`) | `25 min` | `~1 min` | **`~$15.50`** | Writes a custom C++ renderer from scratch (`engine.h`, `cast.h`, `world.h`, `monster.h`, `director.h`, `scenes.h`). Best for **fast camera/blocking drafts** before paying video-model credits! |
| **Three.js** | `24 min` | `~1 min` | **`~$18`** | Writes a WebGL/Three.js scene from scratch. Nearly identical visual quality to C++ and Blender for stylized low-poly shots. |

*(Creator states on his ChatGPT subscription each 30s film cost `$0` extra, using `1–2%` of weekly limits.)*

## How the Creator Made the Assets & Draft-to-Video Workflow

1. **Characters & World (paid service, notes only):** Generated reference character/world images in **Higgsfield** (ASR: *"Hixfield"* / *"Hexfield"*, `~12` credits), converted them to reusable 3D models, and placed them in reusable scenes (e.g., series set like *The Walking Dead* prison).
2. **Code Draft First (zero video credits):** Build the 30-second film in **C++** (or Three.js) so camera angles, timing, and blocking can be changed endlessly before spending video-generation credits.
3. **Optional Paid AI Video Pass (notes only):** Feed the draft to **HappyWan** (ASR: *"Happy One"*, preferred over *Muse Two*) at **480p** (`1 credit/sec` → `30` credits for `30s`), then upscale to `1080p` only if approved.
4. **Comparison to manual:** Creator says `10s` of Minecraft animation manually used to take **3–4 days** in Blender; now `30s` takes **~34 minutes**.

## Exact C++ Setup Observed on Screen (`frame_0010`)

- Project folder structure shown: `cpp/main.cpp` including `engine.h`, `cast.h`, `world.h`, `monster.h`, `director.h`, `scenes.h`, plus `assets/blocks/*.png`, `build.sh`, `check.py`, `render.sh`, `preview.sh`, `run.sh`.
- Loads PNG textures and draws frames with a custom engine (`gpu.draw` / pixel buffer) straight to `out/frame_%d.png` — then encoded to video with FFmpeg.

## Paid Services & Gated Items (Notes Only — Do Not Sign Up / Download)

- **Higgsfield** (paid image/3D credit service, `~12` credits mentioned for reusable character/world images).
- **HappyWan** (paid video model, `1 credit/sec` at `480p`) — recommended over **Muse Two**.
- **ChatGPT / Codex subscription** running **GPT-6.3 Astra** (effort: Ultra).
- **"Final Phase" / "Next Phase" Skool classroom** — gated Minecraft skill zip (**skipped per rules**).
- **Rule reminder:** Do **not** use Minecraft characters, block textures, or logos. Only borrow the reusable-set / blocky low-poly / code-draft workflow with **original Smart App PH assets**.

## Audio Scan Summary (`audio-scan`, `0 / 2` parts — quota exhausted)

- **Error:** `HTTP 429: You exceeded your current quota` — Gemini Free Tier limit of **20 requests/day** was hit after Video A's audio-scan calls and 503 retries (retry window: `~23h15m`).
- **Caption cue:** Auto-captions show `[music]` beds at `00:25`, `04:31`, `05:49`, `06:09`, `06:44`, `07:11`, `07:44`, and `08:04`, under Jad's live talking-head voiceover (visible RØDE mic in frame). Re-run `audio-scan` once daily quota resets if you want full SFX/BPM breakdown for Video B.

