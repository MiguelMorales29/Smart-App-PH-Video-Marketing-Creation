# Parehong Resipe: build brief

- **Shop:** Kanto Smash Burgers (sample shop) vs Rina's Burger (made up)
- **Feature shown at first glance:** Counter QR ordering, then the orders board, then a stamp
- **Length:** about 45 s, 1080 x 1920, 30 fps
- **Style:** 3D low-poly diorama at dusk (sky navy to orange), built in code with @remotion/three. Start from frame/world.js: stalls, people with faces, signs as canvas textures, real screens as lit planes. Faces must read on a phone, so keep people bigger than SukiSpot's.
- **Look target:** `frame/sample-frame.jpg` (made from `frame/scene.html`; serve the repo root with `python3 -m http.server` and open `/videos/parehong-resipe/frame/scene.html`).

## Shots, one per voice block

Cut on the first word of each block. Timings come from the voice file, not from this table.

| Block | What we see | Camera |
| --- | --- | --- |
| 01 | Close-up, top-down: Nanay's handwritten recipe card (CaveatBrush font) on a table. It tears in two; halves fly out of frame. | Crane up and back from the card to a high view of both stalls at dusk. |
| 02 | Both stalls side by side, Kanto Smash lit with a line, Rina's dim. This is frame/sample-frame.jpg. | Slow push in toward the middle of the street. |
| 03 | Rina at her counter, phone on the counter buzzing with chat bubbles popping above it. | Push in on Rina with a slight tilt (worry). |
| 04 | A customer at Rina's counter, speech bubble, then he turns and walks away. | Locked medium shot. |
| 05 | Street between both stalls. | Whip pan from Rina's stall to Paolo's. |
| 06 | Over the shoulder: phone scans the blue QR stand, then real storefront ui/ks_home then ui/ks_menu then ui/neworders style basket. | Over the shoulder, then the phone fills the frame. |
| 07 | The orders billboard above Kanto Smash shows ui/ks_board_l; one card slides New to Preparing to Ready. | Rise from the counter up to the billboard. |
| 08 | Paolo taps Stamp on ui/ks_members; customer's ui/ks_stamp goes to 5 of 8. | Split screen: owner phone left, customer phone right. |
| 09 | Paolo walks across the street holding his phone. | Low angle tracking shot. |
| 10 | Rina looks at Paolo's phone, small smile. | Two-shot, slow orbit. |
| 11 | Both stalls lit now, warm. Big question on screen. | Pull back to the high view. |
| 12 | End card on navy: question, SMART APP keyword box in mint, ₱399 a month small. | Static, logo last. |

## Assets on this branch

- `remotion/public/parehong-resipe/ui/`: real Smart App PH screens (ks_home, ks_menu, ks_items, ks_board_l, ks_members, ks_stamp, neworders, pay, stampqr).
- `remotion/public/parehong-resipe/props/`: product photos and cutouts (c-kanto-smash_classic-smash, c-kanto-smash_kanto-overload, c-kanto-smash_smash-combo, c-kanto-smash_kanto-fries, hero_burger).
- Fonts: `tools/motion-kit/fonts/` (Archivo Expanded Black titles, Montserrat Black captions; both have the peso sign).
- Still needed from you: From your Drive folder "dashboard and storefront": a Kanto Smash storefront order clip (home, item, basket, checkout) and a dashboard orders board clip where one order moves to Ready. Put them in remotion/public/parehong-resipe/clips/ (git-ignored).

## Rules

- Brand: blue #0047FF, mint #2DE8B3, navy #0B1633. Keyword box mint with navy text, tilted about -3 degrees.
- Captions say the same words as the voice (see the On screen column of script.md), low and centred at x 452, Montserrat Black. Titles Archivo Expanded Black.
- Safe zones: nothing important in the top 270 px, the right side (x over 853) from y 1150 to 1520, or below y 1520.
- Real screens only, in thin-bezel iPhone frames. No phone or account numbers on screen. No QR that points to a live address.
- Taglish, mostly basic English. Rewards stay realistic.
- Sound effects land on objects (stamp, notification, order card). Music low under the voice, or none.
- Approval gates: first 4 to 6 stills for Juan's OK, then a 720p preview in Remotion Studio. No final render on the Mac: the cloud renders 1080p after Juan's OK. Never commit audio, clips or MP4s.
