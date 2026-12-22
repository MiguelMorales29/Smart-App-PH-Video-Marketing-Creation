# StampStory (`"Ang 2 Libreng Stamp"`) — Scaffold Self-Check & Cloud Handoff Notes

## Composition Summary
- **ID:** `StampStory` (registered in `remotion/src/Root.tsx`)
- **Format:** `1080×1920` (9:16), `30 fps`
- **Duration:** `calculateMetadata` from `data/timings.json` (fallback `2790` frames / `93.0 s`; hard max `3600` frames / `120 s`)
- **Styles:** #9 Paper-Grid Collage (research beats), #10 2.5D Sepia Archival (2006 study), 2D PNG cutout puppets on 2.5D plates (shop skit)
- **Workflows:** #2 (Two-Gate), #4 (Procedural SFX via `tools/sfx/make_sfx.py`), #5 (Audio-locked `timings.json` — voice from Gemini TTS WAVs, not OBS)
- **Safe-zone guide:** `SafeZoneOverlay` renders **only** when `getRemotionEnvironment().isStudio === true && showSafeZone === true` — guaranteed absent in final renders.

---

## Self-Check Status (`facebook` & `tiktok` Safe Zones)

> **Environment note:** Remotion Studio built `StampStory` cleanly (`Server ready - Local: http://localhost:3000`, `Built in 259159ms`). Automated headless/browser screenshot inspection could not run in this session (`chrome_devtools` MCP timed out waiting for Chrome remote debugging at `chrome://inspect/#remote-debugging`, and Playwright MCP failed with `TypeError: Cannot read properties of undefined (reading 'checkUrlAndNavigate')`). A **thorough geometry, safe-zone, pacing, easing, caption, and TypeScript audit** was completed instead. Please do one quick visual sweep in Chrome (`npm run preview`) with `showSafeZone: true` on `facebook` then `tiktok` before rendering.

### Defects Found & Fixed
1. **B01 / B15 `HookSlapScene` hand cutout overlap:** Moved hand cutout from `left: 20, top: 410` (crossed TikTok left edge `119` and touched top of `LIBRE?`) to upper-right card corner (`right: 40, top: 280`, clear of `LIBRE?` and right `ICONS` rail).
2. **B05 `TwoCardsScene` unscaled flex-box overflow:** Scaled `PaperStampCard` (`0.72`) still reserved full unscaled CSS height (`466 + 400 px`) in flex flow, pushing Card B toward `CaptionTrack` and past TikTok's `y=1056`. Wrapped both cards in fixed-height containers (`290 px` / `255 px`) at `scale(0.60)` with `paddingRight: 80` so both cards + `8 = 8` badge fit cleanly inside `SAFE` and above `y=1056`.
3. **B06 `BarCompareScene` right-rail encroachment:** Narrowed `BarCompare` (`barMaxHeight: 280`, column `width: 240`, `gap: 52`) and shifted `SafeStage` left (`paddingRight: 100`) so bars stay clear of both Facebook (`860`) and TikTok (`842`) icon rails.
4. **B07 `EndowedProgressScene` brittle absolute runner positioning:** Replaced absolute `top: 230` placement with a clean stacked runner lane directly atop the progress track (`trackWidth: 650`, `scale(0.55)`, `paddingRight: 96`) so Bea's feet ride the bar consistently at any preview scale.
5. **B09 / B13 `ShopSkitScene` & `SkitCallbackScene` framing:** Scaled puppets to `0.76` (clear of push banner & right icon rail) and raised `B13` push notification cleanly to `top: SAFE.top + 104, width: 680`. Counter-flipped `PuppetRig` torso placeholder text when `flipX={true}` (note: other placeholder sub-part labels inside `head`/`eyes`/`mouth`/`arms` will mirror only during placeholder mode; real PNG artwork should mirror cleanly).
6. **B10 `ThreeCardsScene` rotated card overflow:** `680 px` card rotated `±3°` poked past `iconRail.x = 860`. Reduced card `width: 600` with `paddingRight: 110`.
7. **B14 `CommentCTA` width & vertical headroom:** Narrowed bubble from `720 px` to `650 px`, tightened vertical spacing/type sizes slightly, shrank logo placeholder to `320×90`, and applied `paddingRight: 100` so the entire CTA stack sits strictly inside `SAFE` and clears both icon rails.
8. **`CaptionTrack` horizontal clearance vs TikTok rail:** Trimmed width from `772 px` to `756 px` (`x = 72..828`) so captions clear Facebook (`860`) and TikTok (`842`) right icon rails. *(Note: `bottom` remains anchored at `y = 1248` per spec; if exporting a dedicated TikTok cut, raise the anchor to `y = 1056`.)*
9. **Pacing & zero-static-frame polish (`B03`, `B04`, `B11`, `B12`):** Added animated `PREVIEW → REWINDING` label transition in `B03`, stretched `B04` 300-dot fill across frames `30..185`, and added subtle eased Ken Burns scale (`1.0 → 1.045`) on every screen in `B11`/`B12` so no frame sits static over `3 s`.

### Verified Checks (Passed)
- **Beats:** 15 contiguous beats (`B01`–`B15`), `0.0 → 93.0 s` (`2790` frames @ `30 fps`).
- **SFX:** All 9 procedural WAVs generated (`stamp`, `whoosh`, `tick`, `count`, `ding`, `tear`, `pop`, `typing`, `zoom`) in `remotion/public/stamp-story/sfx/`; zero missing SFX references in `timings.json`.
- **Caption chunks:** Max `3` words per chunk, max `21` characters, `0` chunks over `3` words across all `18` placeholder lines.
- **Determinism & easing:** Zero `Math.random()`, zero `Date.now()`, zero `Easing.linear` in `src/videos/stamp-story/`.
- **TypeScript:** `npm run typecheck` (`tsc --noEmit`) passed with `0` errors.

---

## Cloud Handoff Checklist (for Claude's Cloud Side)
1. Drop real Gemini TTS `vo.wav` (+ optional Openverse `music.wav`) in `remotion/public/stamp-story/audio/` and `wash.mp4` / `handoff.mp4` in `remotion/public/stamp-story/clips/` (both git-ignored).
2. Drop final RGBA cutouts, plates, and real Smart App PH UI captures in `remotion/public/stamp-story/{plates,cutouts,ui}/` (see `remotion/public/stamp-story/README.md`).
3. Validate cutout PNGs with `python3 tools/assets/check_alpha.py` (run in a Python venv or Linux cloud with `pillow` + `numpy`).
4. Register every added file in `remotion/src/videos/stamp-story/data/availableAssets.ts` (`AVAILABLE_ASSETS` Set) and update `data/timings.json` (`audio.vo`, `audio.music`, exact Gemini TTS word timestamps, and beat start/end times).
5. Double-check Studio preview with `showSafeZone: true` on `facebook` and `tiktok` (and remember `SafeZoneOverlay` auto-hides in headless renders).
6. Render final MP4 on Linux cloud / Modal (`npx remotion render StampStory ...`), upload MP4 to Google Drive — never commit MP4s.

