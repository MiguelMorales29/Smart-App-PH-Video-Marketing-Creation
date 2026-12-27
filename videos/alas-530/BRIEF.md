# Alas-5:30: build brief

- **Shop:** Lola Remy's Bakery (sample shop)
- **Feature shown at first glance:** News sent as push notifications to members (only reaches customers who installed the shop app)
- **Length:** about 35 s, 1080 x 1920, 30 fps
- **Style:** 3D low-poly town before sunrise, built with @remotion/three from frame/world.js. The light is the story: cold blue night at the start, warm orange sunrise at the end. Mint rings spread from the bakery when news is sent; windows light up house by house.
- **Look target:** `frame/sample-frame.jpg` (made from `frame/scene.html`; serve the repo root with `python3 -m http.server` and open `/videos/alas-530/frame/scene.html`).

## Shots, one per voice block

Cut on the first word of each block. Timings come from the voice file, not from this table.

| Block | What we see | Camera |
| --- | --- | --- |
| 01 | High aerial of the dark town, big clock 5:30. | Slow orbit. |
| 02 | Same, windows dark. | Orbit continues. |
| 03 | Inside the bakery: tray of pandesal comes out of the oven (props/c-lola-remy_classic-pandesal). | Fast drop from aerial into an oven close-up; blue to warm orange. |
| 04 | Lola Remy's Write news screen (ui/news style), finger taps Send. | Phone fills the frame. |
| 05 | Mint ring spreads; windows light up one by one with soft chimes. This is frame/sample-frame.jpg. | Back to high aerial. |
| 06 | Inside a house: lock screen notification, Dad taps it. | Over the shoulder in a dim room. |
| 07 | Lola Remy storefront (ui/lr_home), pickup time 6:00. | Phone fills the frame. |
| 08 | Orders stack up on the bakery board while the sky turns orange. | Crane down toward the bakery. |
| 09 | A small line at the bakery at sunrise; Lola Remy smiles. | Low angle, warm. |
| 10 | End card over the sunrise town, SMART APP keyword box. | Static. |

## Assets on this branch

- `remotion/public/alas-530/ui/`: real Smart App PH screens (lr_home, lr_cal, news, getapp).
- `remotion/public/alas-530/props/`: product photos and cutouts (c-lola-remy_classic-pandesal, c-lola-remy_ube-cheese-pandesal, c-lola-remy_pasalubong-box).
- Fonts: `tools/motion-kit/fonts/` (Archivo Expanded Black titles, Montserrat Black captions; both have the peso sign).
- Still needed from you: From "dashboard and storefront": Lola Remy Write news (Everyone, Now), a customer order with a pickup time, and the Get the app screen.

## Rules

- Brand: blue #0047FF, mint #2DE8B3, navy #0B1633. Keyword box mint with navy text, tilted about -3 degrees.
- Captions say the same words as the voice (see the On screen column of script.md), low and centred at x 452, Montserrat Black. Titles Archivo Expanded Black.
- Safe zones: nothing important in the top 270 px, the right side (x over 853) from y 1150 to 1520, or below y 1520.
- Real screens only, in thin-bezel iPhone frames. No phone or account numbers on screen. No QR that points to a live address.
- Taglish, mostly basic English. Rewards stay realistic.
- Sound effects land on objects (stamp, notification, order card). Music low under the voice, or none.
- Approval gates: first 4 to 6 stills for Juan's OK, then a 720p preview in Remotion Studio. No final render on the Mac: the cloud renders 1080p after Juan's OK. Never commit audio, clips or MP4s.
