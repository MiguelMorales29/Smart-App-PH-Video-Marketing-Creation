---
name: promo-poster
description: Design a high-engagement promo poster for Facebook or Instagram that sells one Smart App PH feature at a glance, with a real-looking 3D hero, strong lettering and a clear price. Use for any still ad, sale poster, feature poster or when a poster looks empty, generic or AI-made.
---

# Promo poster

Code: `tools/poster-kit/README.md`.

## Before drawing

Write these four lines. If one is missing, the poster is not ready.

1. **Feature:** one only. QR orders, push notif, website and app, POS, basic inventory, stamp card, no commission.
2. **What the owner gets, in five words or fewer.** "Walang kaltas ang benta mo", not "0% commission platform".
3. **The picture that proves it:** a thing everyone knows (food tray, receipt, megaphone, cash register, water gallon) beside the real app screen.
4. **The familiar format,** if any: tabloid, bio-data form, jeepney board, tarpaulin, sachets, liga poster. People stop for things they already know.

## Layout that works at 1080x1350

| Zone | Height | What goes there |
|---|---|---|
| Top | 0 to 90 | Small logo, or logo left and one line right |
| Headline | 90 to 400 | Two lines, edge to edge, two colours, block shadow |
| Hero | 420 to 1080 | One group of objects, touching or overlapping, bleeding a little past the edge |
| Offer | 1080 to 1240 | White or dark strip with one plain sentence, price tab on the right, sticker on the left |
| Foot | 1270 to 1340 | "Demo shop" note and Comment SMART APP |

## Rules

- A shop owner must understand it in two seconds with the sound of a jeep in the background.
- Two main colours and one accent. Take them from the shop, not from a gradient picker.
- One display font for the headline. One condensed font for labels. Plus Jakarta Sans for sentences.
- Overlap things: sticker over strip, hero over headline shadow, price over hero. Empty corners get rays, halftone or a ribbon, not random icons.
- Real photos and real screens. Shadows fall one way.
- Fine paper grain over everything ties photo, 3D and type together.
- Price is the second biggest thing. "₱399 a month" always together.
- No invented quotes, ratings or customer counts. Sample numbers are labelled.
- A sample QR must not open anything. Use `fakeqr`.
- Never use another brand's name, logo or slogan. Study their structure only.

## Check

1. Shrink it to 270 px wide. Headline, feature and price still read.
2. Cover the headline. The picture still says which feature it is.
3. Spelling, ₱ signs, no text under a sticker.
4. `tools/motion-kit/qc.py poster.png --ban <old domain>`
