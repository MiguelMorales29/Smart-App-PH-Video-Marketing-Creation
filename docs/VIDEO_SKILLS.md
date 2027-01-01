# Video skills added Jan 2, 2027

Nine skill folders from seven open-source projects, copied into `.agents/skills/`. Read this page before you pick one. The source and exact version are in each folder's `UPSTREAM.md`.

## Pick by job

| Skill | Use it for | Use it when |
|---|---|---|
| `ui-perspective-shots` | Our real storefront and dashboard, tilted, with focus and a moving interface | **First choice** for any shot of the system |
| `cinetic` | Full Remotion films: joins, kinetic type, UI moves, a large motion library | The video is built in Remotion and needs smooth, connected scenes |
| `cinetic-studio` | Directing: the idea, the hook, the cuts, sound, reviewing a draft | Planning or improving a video in any renderer |
| `app-3d-video` (needs `motion-video`) | A real 3D iPhone with a mascot pressing the app | One 3D phone scene, or a short app promo |
| `motionmaxxing` | HTML and GSAP motion graphics, plus checks on a finished draft | A short launch or brand film. Its `references/` are good reading for any video |
| `rea-video` | Breaking down a reference video shot by shot | Studying a reference before we write our own idea |
| `video-short` | Turning a raw talking-head recording into a vertical Reel | Juan or a shop owner is on camera |
| `video-explainer` | Explaining one idea with drawn, motion or 3D scenes | An explainer with no app demo at its center |

Our own skills still come first for these: `paper-collage` (torn paper), `reel3d` (3D people and town), `smartapp-motion-kit` (posts from app screens), `taglish-captions` (words).

## What each one needs

| Skill | This Mac (2017 Intel, macOS 12) | Cloud (Linux) |
|---|---|---|
| `ui-perspective-shots` | Should work: Google Chrome, ffmpeg and `playwright-core`. Test one still first | Needs Chrome |
| `cinetic` | Node 22+. Write code and preview in Remotion Studio only. Remotion's own browser needs macOS 15+, so its `sheet`, `render` and `final` commands run in the cloud | Yes, final render here |
| `cinetic-studio` | Yes, mostly direction and small tools | Yes |
| `app-3d-video`, `motion-video` | Mac only. Needs Xcode command line tools and Python with numpy. Made for Apple silicon, so expect a slow render: try `stills` first | **No.** It uses Apple's SceneKit |
| `motionmaxxing` | Node 22+ and Chrome. Test one still first | Needs Chrome |
| `rea-video` | The program is not in this repo and must be installed. Short clips only. Its guide is in Chinese | Better here |
| `video-short`, `video-explainer` | Setup downloads about 1 GB. Too heavy to start with on this Mac | Better here |

"Should work" and "better here" come from each project's own requirements. Nothing was installed or rendered when these were added, so the first test on each machine still has to be done. Write the result in this table.

## Our rules win over these skills

If a skill says something else, follow this list, then `STYLE_GUIDE.md`.

1. **Proposal first.** No skill starts building before Juan approves the proposal in [VIDEO_PROPOSAL.md](VIDEO_PROPOSAL.md), even if the skill says to start right away.
2. **Ask before any install.** Name the package and its size, then wait. This covers `npm i`, `pip install`, `npx`, `brew` and every `setup.sh` in these folders.
3. **No paid services.** Don't use paid Gemini images, video, music or voice, or the ElevenLabs API. Juan records the voices himself.
4. **Use locked scripts word for word.** Skills that "write cleaner copy" don't touch them.
5. **Bold, readable type.** Some of these skills want thin or medium text and no big titles. Ours are bold, with white captions on a dark pill. No blue or mint highlights.
6. **Vertical, 1080x1920, 1080p final.** Many of these skills default to 1920x1080. Never render 4K.
7. **Show the real system.** Real screens from that video's own shop, with the labels "kita ng customer" and "hawak mo". Use sample shops only, never a real customer's account.
8. **No invented results, reviews or customers.** Example numbers are marked as samples.
9. **Stills before render, and Juan's yes before the final.** Nothing is posted by an agent.
10. **One main builder per video.** Pick one renderer and bring in the others as finished clips or as direction. Mixing engines in one timeline wastes tokens and breaks the look.

Paths inside these skills often say `~/.claude/skills/...`. Here they live in `.agents/skills/...`. For `app-3d-video`, run it with `MOTION_VIDEO_SKILL="$(git rev-parse --show-toplevel)/.agents/skills/motion-video"`.

## Licences

MIT: cinetic, app-3d-video, ui-perspective-shots, video-short, video-explainer. Apache 2.0: rea-video, motionmaxxing. `motionmaxxing` also carries GSAP, which has its own free licence that is not open source: read `motionmaxxing/NOTICE` before you reuse it outside our videos.
