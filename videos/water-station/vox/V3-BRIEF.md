# Water station Vox, variant 2, round 3: the full brief

This replaces the round 1 and round 2 notes. Goal: a finished **preview video with voice, movement and sound effects**, better than variant 1, not a copy of it. Background music is Juan's: add none.

## 1. Juan's verdict on round 2
**Liked:** the big tilted glossy 3D phones. Keep them, they are what makes this variant different.

**Ugly, must be gone:**
| Problem | Where | What to do now |
|---|---|---|
| Brown blob on every neck | `paper_rig.py` people | Delete those people. Use `public/v3/people` |
| Thin bent arms, twisted wrists, a limp hand, pen not really held | all 8 poses | Same. Never draw a person, arm or hand yourself |
| People are small stickers floating on top of a phone | scenes 1, 6, 8 | Person at least 560 px wide, waist hidden behind a table, counter or card |
| Label "hawak mo", "kita ng customer", mint color | scenes 6, 8 | Only `label-owner.png` and `label-customer.png` |
| Dots on faces, clothes, gallons, floors | everywhere | No dots or circle texture at all. Soft paper grain only |
| Phone screens almost empty (a wallpaper, one alert) and nothing moves | scenes 6, 8 | Real moving screens in `public/v3/recordings` and `public/v3/screens` |
| Yellow letters too thin | all | Archivo Expanded Black |
| Too many things in one picture | scenes 6, 8 | One main thing per moment. Maximum 3 big objects |
| Captions at y 1545 are under the Facebook page name | all | `VoiceCaption` already sits above y 1455 |

## 2. What you now have
Unzip `variant-2-pack.zip` into `film/public/`. It makes `film/public/v3/`. It is git-ignored: **the repo is public, so the voice, recordings and mp4 files never get committed.**

| Folder | What | Rules |
|---|---|---|
| `voice/voice-variant2.mp3` | Juan's narrator, male, 87.64 s | One file, starts at frame 0. Don't cut, speed up or move it |
| `../voice2-timing.json` (in git) | Start second of every word | Every entrance, tap and counter lands on its word |
| `recordings/REAL-*` | 7 real screen recordings of the AquaLinis sample shop | Use these first |
| `screens/` | 11 moving screens made from the real app captures: taps, scrolling, typing, counting | Use when no real recording fits |
| `people/*.webm` | 17 moving people with transparent background, 4 second loops: blinking, swaying, correct hands. `.png` = the same pose still | Cut flat at the waist: always cover the bottom edge. Never flip Ate Joy, her scarf and the thumbs are right as they are |
| `props/` | 42 cut-outs: gallons, groceries, QR sticker with web link, stall back and front, tickets, stamper, printer, phone-holding hands, tapping arms, labels | Real shadows are already in them |
| `sfx/` | 38 short sounds | Keep them 8 to 12 dB under the voice |
| `fonts/` | Archivo Expanded Black and Condensed Black | Load with `@font-face`, name the condensed one `Archivo V3` |

Code: `film/src/films/main/components/KitV3.tsx` has `HeldPhone`, `ScreenClip`, `Person`, `Prop`, `TapArm` and `VoiceCaption`. It was written without running it in this project: run `npm run check` first and fix what it finds. Look at `v3-sheets/people.jpg`, `props.jpg` and `screens.jpg` before you choose anything.

Two cautions in the clips:
- `screens/customer-install-as-app.mp4`: use it from clip frame 48 on (the home screen and the icon landing). For the page before it, use `REAL-customer-get-the-app.mp4`.
- `recordings/REAL-customer-order-status-live-top.mp4` is 1080x1211 and shows a pickup order: use it as a pulled-out card for "new, packed, ready", not for the delivery line.

## 3. Hard rules
1. The voice is the script. Captions word for word from the timing file. No extra claims, reviews, results or prices.
2. 1080x1920, 30 fps, 89.0 s (2670 frames). The last frame holds after the voice ends.
3. Important things stay inside x 60 to 1020 and y 230 to 1455, and left of x 905 below y 1060. Below that: table, floor or street, never plain color.
4. Main phone 560 to 700 px wide, tilted, thin frame. Never cover the part of the screen the voice is talking about.
5. Every scene: one moving app screen or one real action. Nothing is ever fully still for more than half a second.
6. Nothing covers a face. No hand is cut by the frame edge, unless it is a `TapArm` coming in from outside.
7. Every hand that holds a phone uses `HeldPhone` with `hold`. Its arm must end outside the picture or behind a table.
8. Yellow strip: 4 words or fewer, Archivo Expanded Black, torn paper edge, different place per scene.
9. Reward is **10 stamps = free tube ice**. Never ₱100 off. Price is ₱399 a month. Free trial is 7 days.
10. Never show an account number, a bank's name or a payment QR.
11. Shop link on screen: `aqualinis.webserbisyo.com`, already on the QR sticker.
12. Good Filipino look, warm and real. No mint, no neon, no fake app screens.

## 4. Shot list, timed to the voice
S = start second. Beat the staging if you can, keep the screen and the timing.

| # | S | Line | Picture and movement | Files |
|---|---|---|---|---|
| 1 | 0.0 | May water station business ka ba? | Camera flies through the open stall toward Ate Joy, gallons slide in from both sides and bump | stall back, `ate-talking-wave`, stall counter in front, `product-gallon` x2 |
| 2 | 1.8 | Manual pa rin ba ang workflow mo? | From above: giant order page, the pencil scribbles and crosses out, the old phone rings and shakes. Ate Joy worried behind it | `notebook-orders-page`, `pencil`, `old-red-telephone`, `ate-worried-hand-up` |
| 3 | 3.84 | Sa Smart App PH, hindi mo na kailangang isulat ang sales mo sa notebook. | The page tears in the middle and a 3D phone punches through the hole, paper flies past the camera | `HeldPhone` + `screens/owner-pos-ring-up` |
| 4 | 8.28 | May POS and sales dashboard ka na, kaya automatic na ang computation. | Phone swings to the side, items tap in, ₱390 jumps off the glass. On "automatic" a tablet slides in and its sales scroll, a big number counts up | `owner-pos-ring-up`, `REAL-owner-home-and-sales-tablet`, `ate-both-hands-up-excited` |
| 5 | 12.94 | I-print mo ang QR mo, at idikit sa bawat galon. | Poster comes out of the printer. Cut: three gallons in a row, stickers slap on one by one with a thump | `printer-back`, `qr-poster-print`, `printer-front`, `qr-sticker-with-web-link`, `product-gallon` |
| 6 | 16.12 | Pag naubos ang tubig, scan lang, order na. | Very close on the gallon while the water drops. The phone comes in front of it, scans, the shop opens, "5-Gallon Refill added" | `product-jug`, `HeldPhone` girl + `screens/customer-scan-then-shop-opens`, `or-visit-web-link-strip` |
| 7 | 19.24 | Hindi na need tumawag ng customers mo every time na mag-oorder. | Old phone gets knocked out of the picture by the 3D phone. She picks the item, it goes in the basket | `old-red-telephone`, `girl-thumb-to-left`, `screens/customer-pick-item-add-to-basket` |
| 8 | 23.04 | Pwede rin nilang i-install ang water station mo as an app. | Camera dives into the phone. The AquaLinis icon lands, other icons move, a finger taps it | `REAL-customer-get-the-app`, `screens/customer-install-as-app`, `TapArm` girl |
| 9 | 26.16 | Naka-save na ang address nila, kaya isang tap lang ang next order. | Saved address row lifts off the glass as a paper tag. One tap on "isang tap", check mark | `screens/customer-saved-address-one-tap-order`, `TapArm` |
| 10 | 30.0 | Flexible din ang payment. GCash, Maya, bank transfer, or COD. | Each ticket rips out of the screen on its own word and flies at the camera | `screens/customer-payment-options`, the 4 `ticket-*` |
| 11 | 35.06 | Diretso sa 'yo ang bayad, at ise-send lang nila ang receipt. | Split: her phone sends the photo, it flies across, lands in the owner's phone, "Payment approved" | `REAL-customer-send-receipt-photo`, `REAL-owner-check-payment-photo`, `coin-peso`, `receipt-280`, both labels |
| 12 | 38.28 | May bagong order? May notification ka agad. | Dark phone on the counter wakes and shakes, the alert bursts out big. Then the orders board scrolls | `RebuiltLockScreen`, `bell`, `ate-shocked-hands-up` then `REAL-owner-orders-board` |
| 13 | 41.04 | On the way na ang delivery? Makikita rin 'yan ng customers mo. | Street. Kuya rides in from the right going left, the camera rides beside him, the customer's phone stands in front | `kuya-motorcycle-riding-left`, `assets/customer/09-order-on-the-way.jpg`, `label-customer` |
| 14 | 44.3 | Gusto mo pang palakihin ang benta mo? Gawin mong tindahan ang water station mo. | The red stall flips like a page into the blue store | both stalls, `ate-thumb-to-right`, `ate-both-hands-up-excited` |
| 15 | 49.12 | Tube ice, bigas, itlog, pati homemade leche flan, pwede mong idagdag sa menu mo anytime. | Each product drops on the counter on its word, real size against each other, then flies into the phone's product list | `product-ice`, `-bigas`, `-itlog`, `-flan`, `screens/owner-add-groceries-to-menu` |
| 16 | 55.26 | Kaya sa isang delivery, mas marami silang mabibili sa 'yo. | Customer scrolls down to Groceries while Kuya points at it | `screens/customer-menu-with-groceries-scroll`, `kuya-thumb-to-right` |
| 17 | 58.44 | Para bumalik ang customers mo, may digital stamp card ka rin. | Customer walks back in, the phone with the card rises in front | `girl-waving`, `HeldPhone` + `screens/customer-stamp-card-fills` |
| 18 | 61.96 | Every order, may stamp. Pag napuno, may free tube ice. | Stamper hits the glass in rhythm, 10 circles fill, the ice bag drops, small confetti | `stamper`, big paper card with 10 circles, `product-ice` |
| 19 | 65.88 | Pwede mo rin silang i-notify: "Suki, paubos na ba ang tubig niyo?" | Owner types and sends. The message flies out and lands on the customer's phone on a kitchen table beside an almost empty gallon | `screens/owner-write-suki-message`, `RebuiltLockScreen`, `product-jug`, `girl-thumb-to-left` |
| 20 | 69.6 | For only ₱399 a month, may POS ka na, plus sarili mong website at app. | Giant ₱399 stands like a building, camera looks up. Tablet and phone swing in on their own words | `REAL-owner-home-and-sales-tablet`, `screens/customer-full-shop-scroll` |
| 21 | 75.14 | Gusto mo ng ganitong system para sa water station mo? | Ate Joy behind the counter, the phone held out big to us | `ate-hands-on-hips-happy`, `HeldPhone` ate |
| 22 | 77.92 | I-comment ang SMART APP o i-message kami, at ipapakita namin kung paano. | Big comment bar, SMART APP typed letter by letter, done by 79.3 | comment bar, key sounds |
| 23 | 82.24 | May 7 days Free Trial, para makita mo muna ang website at app mo bago ka magbayad. | Badge slams in, shop scrolls behind, SMART APP bar comes back and holds to the end | `free-trial-badge`, `customer-full-shop-scroll`, `ate-thumb-to-right` |

## 5. Movement
- Enter fast, settle softly: 8 to 12 frames in, a small overshoot, then a slow drift. Leave faster than you came.
- One camera that always moves a little: push, slide, dive, whip. No two scenes in a row with the same move or the same layout.
- Joins: paper tear, camera dive into a phone, something passing close to the lens. No plain fades.
- Depth: something big and soft in front, the action, the place behind. Move them at different speeds.
- Every tap = the arm presses, the screen reacts, a ring, a sound, all on the same frame.

## 6. Sound
Voice first. One clear sound per action, on its frame: pencil, ring, paper, pop, tap, stamp, coin, printer, glug, motor, notif, key. Whole mix about -15 LUFS, peaks under -1.5 dB. No music.

## 7. Which skills do what
Read these `SKILL.md` files before building: `cinetic` (main builder, camera, joins), `ui-perspective-shots` (phone angles), `motion-effects` (entrances, easing), `shot-director` (one idea per shot), `music-and-sfx` (only the effects part), `taglish-captions`. Skip `app-3d-video`, `reel3d`, Blender and any new package: this Mac is a MacBook Air 2017.

## 8. Check list before Juan sees anything
Open pictures at full size, 3 per scene (start, middle, end):
- neck, elbows, wrists and thumbs look human, and no waist edge is showing
- hand and phone stay together while the phone tilts
- the word being said matches what is on screen
- nothing over a face, the caption or the yellow strip
- screen readable when the picture is shrunk to 270x480
- no dots, no mint, no "hawak mo", no ₱100 off, no empty phone
- scene does not look like the one before it
Anything that fails gets fixed and looked at again. Report honestly what still looks weak.
