# Previews, round 2

> **Old round.** `V3-BRIEF.md` replaces this. Where the two differ, follow V3-BRIEF.md.

Juan's verdict on round 1 (Jan 2): needs improvement. Make the scenes more engaging, and bring back the torn paper characters, now with real arms and hands.

## What was weak in round 1
1. **The torn paper look got lost.** Everything was redrawn as clean flat shapes. No grain, no halftone, no real tears. Zigzag edges look fake.
2. **All 10 scenes use one layout:** yellow box on top, two phones, caption, empty bottom. Nothing surprises.
3. **The bottom fifth is empty color.** It should stay free of important things, but never look empty.
4. **The system is too small.** Phones fill about a third of the width and nobody can read them.
5. **Only one character, in 2 scenes,** with tube arms and balls for hands. The rider has no face.
6. **Nothing happens.** Objects float beside each other. No one touches, reacts or hands anything over.
7. **The captions are not the script.** Several were shortened. Captions are word for word, one short piece at a time.
8. Small mistakes: scene 4 has a white strip at the bottom of the phone. Scene 5 mixes ₱390 with a ₱260 pickup order. Scene 6 has a toy car in place of a motorcycle. Scene 8 has a brown block that stops halfway. Scene 10 has a "CLOSED · DONE!" sign that means nothing.

## The look
Mix two worlds and keep them clearly different:
- **Paper world** = people, manual work, products, the street. Grain, halftone dots, white cut edge, soft shadow, real torn fibers.
- **Glossy world** = the phones and laptop only. Clean glass, light reflection, thin frame. They look expensive because everything around them is paper.

How to get it: draw paper pieces and people with `tools/paper-kit` (Python and Skia), save them as transparent PNGs in `vox/assets/paper/`, and place them in `cinetic`. Save each movable part alone (head, upper arm, forearm, hand, held object) so it can move later. Do not redraw them as plain SVG shapes.

See `ref/torn-paper-look.jpg`, `ref/torn-paper-scenes.jpg` and `tools/paper-kit/catalog.jpg`.

## Characters
See `ref/characters-v2.jpg`. Top rows: keep this face, grain and color. Bottom row: how arms and hands should work. Hand shapes in code: `ref/hands/vec.py`, functions `hand`, `limb` and `ik`. Use them for the shapes only, then add the paper grain and dots.

| Who | Look | Role |
|---|---|---|
| Ate Joy | `ate`: red dotted scarf, green shirt, white apron | Station owner |
| Kuya | `kuya`: blue cap, moustache, striped shirt | Delivery rider |
| Customer | `girl`: long hair, pink shirt | Customer at home |

- From the hips up, or full body when there is room. Head about one quarter of the visible body.
- Each arm: sleeve, upper arm, elbow, forearm, wrist, hand. It starts at the shoulder corner. Both arms always visible.
- Each hand: palm, thumb and 4 fingers, about as big as the chin to the eyebrows. Hands really hold things: fingers wrap around the pen, phone or gallon.
- One clear feeling per scene, shown by eyebrows, eyes, mouth and pose together. People look at the thing that matters.
- Ate Joy is hardworking and smart. Never lazy, silly or poor.

## Layout
- 1080x1920. Important things stay between y 230 and y 1640, and left of x 940 between y 1040 and 1640.
- Below y 1640: floor, counter, street, shelf, water or torn paper layers. Never plain color.
- At least 4 depths: wall, place, main action, something big and close to the camera that is cut by the edge.
- The hero takes 60% or more of the picture. On app scenes the main phone is at least 620 px wide, thin frame, and the part being talked about is enlarged or pulled out of the screen.
- Every scene has a different camera: from above, very close, low angle, over the shoulder, split, wide.
- Yellow strip: black Inter ExtraBold on bright yellow, real torn edges, 5 words or fewer, 2 lines at most. Move it around. It does not always sit on top.
- Caption: white, centered, dark pill, near y 1545, 3 to 7 words.
- Labels: icon + "Owner" and icon + "Customer". Never "hawak mo" or "kita ng customer".

## Scenes: a starting point, beat it if you can
| # | Caption (exact words) | Main action | Camera |
|---|---|---|---|
| 1 | Manual pa rin ba ang workflow mo? | Ate Joy buried behind a giant order notebook, pen in one hand, phone ringing in the other, eyes on us. Loose order slips fly. A real gallon crashes on the page and water splashes on the ink | From the desk, low and close |
| 2 | May POS and sales dashboard ka na | The notebook page rips open and a glossy phone bursts through the hole. Her finger taps an item, ₱390 jumps off the screen in huge numbers. Her shocked happy face is behind it | Straight on, very close |
| 3 | scan lang, order na. | The almost empty gallon is huge in front, QR sticker on it. The customer leans in and scans it. The shop page flies out of her phone | Over her shoulder |
| 4 | kaya isang tap lang ang next order. | A giant home screen like a wall. The AquaLinis icon lands and pushes the others away, her real hand comes in and taps. The saved address pops out as a paper tag | Phone tilted, very close |
| 5 | Diretso sa 'yo ang bayad | Four torn tickets (GCash, Maya, bank transfer, COD) fly from the customer's phone into Ate Joy's open hands | Diagonal, left to right |
| 6 | May notification ka agad. | Paper torn down the middle. Left: Ate Joy jumps as the new order alert leaves her screen, big. Right: the customer smiles at "On the way". Kuya on a real motorcycle with gallons breaks through the tear toward us | Split, low angle |
| 7 | Gawin mong tindahan ang water station mo. | The station opens like a pop-up book into a full store. Ate Joy places tube ice, bigas, itlog and leche flan on the counter. The phone shows the same 4 items | Wide, full of detail |
| 8 | "Suki, paubos na ba ang tubig niyo?" | Kitchen table. The gallon has a little water left. The phone beside it lights up with the big message, the customer reaches for it. The full stamp card leans on the gallon with a bag of tube ice | Close, table height |
| 9 | For only ₱399 a month | ₱399 as giant paper numbers standing like a wall. Laptop and phone in front, Ate Joy leans on the 9 with arms crossed, proud | Low angle, hero shot |
| 10 | I-comment ang SMART APP | Ate Joy holds the phone out to us, her thumb typing SMART APP in a big comment box. The notebook from scene 1 is closed under the gallon. "7 days Free Trial" tag | Very close, phone toward us |

## Assets
- `assets/products/gallon-cutout.png`: the real 5-gallon bottle with no background. Use it in place of the drawn cartoon gallon. Halftone it for the paper world.
- Exact alert words, the payment step and the icon rules are in `PROPOSAL.md`, part "Rebuilt phone screens".
- App screens: the real pictures in `assets/customer` and `assets/dashboard`. Never invent app screens, prices, reviews or results. Made-up names on the notebook are fine.

## Check before showing Juan
Open every picture at full size and score 1 to 5: stops the scroll, one clear idea in one second, the system is readable, character and hands look right, no empty area, different from the other scenes. Anything under 4 gets redone.
