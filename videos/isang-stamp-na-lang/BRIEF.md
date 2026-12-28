# Isang Stamp na Lang: build brief

- **Shop:** Kapé Juan Coffee (sample shop), owner Kuya Jun (male voice; Ate Joy is not in this Reel), customer Bea
- **Feature shown at first glance:** Digital stamp card, plus news sent only to the "Almost there" members
- **Length:** about 35 s, 1080 x 1920, 30 fps
- **Style:** Tabletop paper look: wooden table, top-down locked camera like a cooking video, paper cards that move like stop-motion (2-3 frames per pose), hands entering frame, real app screens in a phone lying on the table.
- **Look target:** `frame/sample-frame.jpg` (made from `frame/scene.html`; serve the repo root with `python3 -m http.server` and open `/videos/isang-stamp-na-lang/frame/scene.html`).

## Shots, one per voice block

Cut on the first word of each block. Timings come from the voice file, not from this table.

| Block | What we see | Camera |
| --- | --- | --- |
| 01 | A wallet drops on the table; 14 paper stamp cards slide out, each 9 of 10. This is frame/sample-frame.jpg. | Locked top-down. |
| 02 | Cards settle; each empty last circle pulses red once. | Slow zoom in. |
| 03 | A hand lifts a soggy, crumpled card. | Top-down, hand enters from bottom. |
| 04 | Hands flip through cards from different shops. | Top-down, quick cuts on the beat. |
| 05 | Cards fade to grey. | Slow zoom out. |
| 06 | Kuya Jun's tablet slides onto the table (ui/kj_new_ipad), his face cutout at the edge. Kuya Jun is a new male owner: make one cutout in the same drawn style as Bea (assets/library rules). | Top-down. |
| 07 | Members filter Almost there 4 (use stamp-story ui/kj_owner_almost.png if you merge it, else your recording). | Snap zoom into the tablet. |
| 08 | Write news, Who gets it: Almost there. | Phone fills the frame. |
| 09 | Typing the news text. | Close on the text field. |
| 10 | Bea's phone on the table lights up; ui/kj_stamp shows the card. | Top-down, phone glow. |
| 11 | Macro: the 10th stamp lands, reward ready, Suki Tumbler (props/c-kape-juan_prize). | Slow macro push. |
| 12 | End card on the wooden table, SMART APP keyword box. | Static. |

## Assets on this branch

- `remotion/public/isang-stamp-na-lang/ui/`: real Smart App PH screens (kj_stamp, kj_new_ipad, members, news).
- `remotion/public/isang-stamp-na-lang/props/`: product photos and cutouts (c-kape-juan_prize, c-kape-juan_iced-barako-muscovado, c-kape-juan_spanish-latte, bea_smile, bea_laugh, bea_worried, grain).
- Fonts: `tools/motion-kit/fonts/` (Archivo Expanded Black titles, Montserrat Black captions; both have the peso sign).
- Still needed from you: From "dashboard and storefront": Kapé Juan dashboard Members with the Almost there filter, Write news to Almost there, and the customer stamp card at 9 and 10 of 10. The stamp-story branch already has kj_owner_almost.png and kj_member_9of10.png you can copy from.

## Rules

- Brand: blue #0047FF, mint #2DE8B3, navy #0B1633. Keyword box mint with navy text, tilted about -3 degrees.
- Captions say the same words as the voice (see the On screen column of script.md), low and centred at x 452, Montserrat Black. Titles Archivo Expanded Black.
- Safe zones: nothing important in the top 270 px, the right side (x over 853) from y 1150 to 1520, or below y 1520.
- Real screens only, in thin-bezel iPhone frames. No phone or account numbers on screen. No QR that points to a live address.
- Taglish, mostly basic English. Rewards stay realistic.
- Sound effects land on objects (stamp, notification, order card). Music low under the voice, or none.
- Approval gates: first 4 to 6 stills for Juan's OK, then a 720p preview in Remotion Studio. No final render on the Mac: the cloud renders 1080p after Juan's OK. Never commit audio, clips or MP4s.
