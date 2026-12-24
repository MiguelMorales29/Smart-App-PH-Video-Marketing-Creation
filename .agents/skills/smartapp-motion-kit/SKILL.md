---
name: smartapp-motion-kit
description: Make Smart App PH reels, loops, feature films, posters, carousels and stories from real storefront and dashboard screens with tools/motion-kit. Use for any no-voice or text-led promo, feature explainer, or batch of posts, and when a video looks like a slideshow and needs better motion.
---

# Smart App motion kit

Read `tools/motion-kit/README.md` for the code. This page is how to use it well.

## Order of work

1. **One line per video:** who it is for, the one thing it shows, the last frame. If the line needs "and", make two videos.
2. **Pick real screens.** A recording beats a screenshot, a screenshot beats a drawing. Cut out single cards for close-ups.
3. **Write scenes** as short lines of on-screen text, five words or fewer each.
4. **Contact sheet** with `sheet()`. Fix overlaps, small text and empty frames there. Do not render before this.
5. **Render**, then run `qc.py`. Watch the first 3 seconds and every transition.
6. **Log** it in `docs/CHANGELOG.md`, and new lessons in `STYLE_GUIDE.md`.

## Rules that made the difference

- The product is on screen in the first 3 seconds.
- Show storefront and dashboard together at least once, so the viewer sees what the monthly price covers.
- One shot says one thing. Then change the size of the shot: whole screen, then window, then close-up.
- Something turns into something else (a button into an order, a card into the dashboard). Fades look cheap.
- When the shot holds, keep one small thing alive: a counter, a cursor, a pulse.
- Stagger rows and cards by a beat. Never move everything at once.
- About 8 scene changes a minute for explainers, faster only in the hook.
- Different looks across a batch: never the same look, music and first shot twice in a row.
- Text ends on the frame long enough to read twice.
- Sample numbers carry the label "Demo shop, sample na numbers".

## Before anything is posted

- `qc.py file.mp4 --ban <old domain>` finds QR codes that still open an old address, even small ones inside a recording.
- No customer names, phone numbers or real orders on screen.
- Wording must match what the app really does today.

## Which tool when

| Need | Use |
|---|---|
| Many posts from app screens, no voice | this kit |
| One interface morph or chart move in HTML | `motion-effects` |
| Characters or a 3D world | `threejs`, `shot-director`, Remotion |
| Shot planning for a story | `video-shotcraft`, `shot-director` |
| Pixel art moments | `pixelfx` |
