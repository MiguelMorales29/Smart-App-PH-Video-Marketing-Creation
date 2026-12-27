# 47 na MINE: build brief

- **Shop:** Tala Apparel (sample shop), owner Ate Mae
- **Feature shown at first glance:** Storefront with sizes, payment photo check, sold out for everyone else
- **Length:** about 30 s, 1080 x 1920, 30 fps
- **Style:** Fast social collage on navy: generic comment bubbles (no Facebook logo or UI), a polaroid product photo, a red counter, then a hard cut to clean white real storefront screens.
- **Look target:** `frame/sample-frame.jpg` (made from `frame/scene.html`; serve the repo root with `python3 -m http.server` and open `/videos/47-na-mine/frame/scene.html`).

## Shots, one per voice block

Cut on the first word of each block. Timings come from the voice file, not from this table.

| Block | What we see | Camera |
| --- | --- | --- |
| 01 | Comment flood over the blouse polaroid, counter 1 to 47 in 3 s. This is frame/sample-frame.jpg. | Fast zoom in on the counter. |
| 02 | Same, comments keep coming. | Shake on each new bubble. |
| 03 | Two bubbles with the same time stamp, zoomed. | Snap zoom. |
| 04 | Argument bubbles pile up. | Quick cuts. |
| 05 | Ate Mae holding her head (simple 2D cutout). | Punch in. |
| 06 | Everything freezes and goes white. | Hard cut. |
| 07 | Real Tala storefront: ui/ta_item, pick size M, add, checkout, payment photo. | Phone fills the frame. |
| 08 | Owner payment check (ui/pay style, Approve ₱180), then the item shows Sold out. | Split screen: customer left, owner right. |
| 09 | Comments change to "Na-order ko na po!". | Calm slow scroll. |
| 10 | End card, SMART APP keyword box. | Static. |

## Assets on this branch

- `remotion/public/47-na-mine/ui/`: real Smart App PH screens (ta_item, pay).
- `remotion/public/47-na-mine/props/`: product photos and cutouts (c-tala-apparel_terno-sleeve-blouse, c-tala-apparel_habi-print-midi-dress, c-tala-apparel_linen-button-down-indigo).
- Fonts: `tools/motion-kit/fonts/` (Archivo Expanded Black titles, Montserrat Black captions; both have the peso sign).
- Still needed from you: From "dashboard and storefront": Tala item with size choice, checkout with payment photo, the owner's payment check for that order, and the item showing Sold out.

## Rules

- Brand: blue #0047FF, mint #2DE8B3, navy #0B1633. Keyword box mint with navy text, tilted about -3 degrees.
- Captions say the same words as the voice (see the On screen column of script.md), low and centred at x 452, Montserrat Black. Titles Archivo Expanded Black.
- Safe zones: nothing important in the top 270 px, the right side (x over 853) from y 1150 to 1520, or below y 1520.
- Real screens only, in thin-bezel iPhone frames. No phone or account numbers on screen. No QR that points to a live address.
- Taglish, mostly basic English. Rewards stay realistic.
- Sound effects land on objects (stamp, notification, order card). Music low under the voice, or none.
- Approval gates: first 4 to 6 stills for Juan's OK, then a 720p preview in Remotion Studio. No final render on the Mac: the cloud renders 1080p after Juan's OK. Never commit audio, clips or MP4s.
