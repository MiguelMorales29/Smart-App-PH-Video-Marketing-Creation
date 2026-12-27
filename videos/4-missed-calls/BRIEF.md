# 4 Missed Calls: build brief

- **Shop:** AquaLinis Water Refilling (sample shop), owner Kuya Nonoy, customer Aling Bebs
- **Feature shown at first glance:** Online orders with delivery time slots, Order again, stamp card
- **Length:** about 35 s, 1080 x 1920, 30 fps
- **Style:** Torn paper collage (the Punit look): brand blue, cream paper and mint strips with halftone dots, cut-out water containers, plus point-of-view shots from the tricycle handlebar.
- **Look target:** `frame/sample-frame.jpg` (made from `frame/scene.html`; serve the repo root with `python3 -m http.server` and open `/videos/4-missed-calls/frame/scene.html`).

## Shots, one per voice block

Cut on the first word of each block. Timings come from the voice file, not from this table.

| Block | What we see | Camera |
| --- | --- | --- |
| 01 | Handlebar point of view on the road, phone buzzing in a pocket; Recents list with 4 missed calls (no real numbers). This is frame/sample-frame.jpg. | Handlebar POV with small road shake. |
| 02 | −₱240 stamp slams on torn paper. | Hit on the word galon. |
| 03 | Aling Bebs on her phone, giving up. | Torn-paper wipe to split screen. |
| 04 | Kuya Nonoy driving, small. | Wide, side view. |
| 05 | Paper tears open to white. | Tear transition. |
| 06 | Real AquaLinis storefront (ui/aq_home), Order again, 2 gallons, 3 to 4 PM slot. | Flat lay of the phone on torn paper. |
| 07 | At a stop: Kuya Nonoy checks his orders board, 6 deliveries. | Over the shoulder. |
| 08 | Kuya Nonoy nods, drives off. | Pull back from tricycle to the station. |
| 09 | Stamp card moving toward free tube ice (props/c-aqualinis_tube-ice). | Phone fills the frame. |
| 10 | End card on brand blue, SMART APP keyword box. | Static. |

## Assets on this branch

- `remotion/public/4-missed-calls/ui/`: real Smart App PH screens (aq_home, status, stampqr).
- `remotion/public/4-missed-calls/props/`: product photos and cutouts (c-aqualinis_round-container, c-aqualinis_tube-ice, c-aqualinis_refill-purified, c-aqua_mascot, grain).
- Fonts: `tools/motion-kit/fonts/` (Archivo Expanded Black titles, Montserrat Black captions; both have the peso sign).
- Still needed from you: From "dashboard and storefront": AquaLinis Order again with a delivery slot, the owner's delivery list, Out for delivery status, and the stamp card. Line 09 says 10 stamps like the sample shop; your water posters say 6, so change both if you want them to match.

## Rules

- Brand: blue #0047FF, mint #2DE8B3, navy #0B1633. Keyword box mint with navy text, tilted about -3 degrees.
- Captions say the same words as the voice (see the On screen column of script.md), low and centred at x 452, Montserrat Black. Titles Archivo Expanded Black.
- Safe zones: nothing important in the top 270 px, the right side (x over 853) from y 1150 to 1520, or below y 1520.
- Real screens only, in thin-bezel iPhone frames. No phone or account numbers on screen. No QR that points to a live address.
- Taglish, mostly basic English. Rewards stay realistic.
- Sound effects land on objects (stamp, notification, order card). Music low under the voice, or none.
- Approval gates: first 4 to 6 stills for Juan's OK, then a 720p preview in Remotion Studio. No final render on the Mac: the cloud renders 1080p after Juan's OK. Never commit audio, clips or MP4s.
