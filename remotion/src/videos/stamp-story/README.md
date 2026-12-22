
## v3 (Dec 22)
- Demo shop screens recaptured at 3x (1170x2532) from a local run of the Smart App PH demo shop (Kapé Juan, sample data). `SHOT_RATIO = 2532/1170`.
- B11, B12, B14 use a split layout: real phone on the left, animated explainer on the right (`StampTable`, `BucketPanel`).
- Captions: centred, bottom at y 1525 (`CAPTION_BOTTOM`), speaker pill only for Bea and Ate Joy.
- No 14-days-free offer anywhere: L27 cut from the voice (vo.wav trimmed at 80.72 s), CommentCTA sub-line empty by default, `days14` cue removed. Total 82.76 s.
- 4K master: `npx remotion render <bundle> StampStory out.mp4 --scale=2 --crf=14` (2160x3840). Facebook Reels plays at up to 1080p, so the 4K file is the master for re-edits and other platforms.
