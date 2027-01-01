# Proposal: Kung may water station ako ngayong 2027 (3 tips)

Status: **waiting for Juan** (draft by Claude, Jan 2, 2027)

## The idea
- **In one sentence:** one small 3D street with three water stations, where the two cheaper ones keep changing their price signs while ours gets faster, fuller and busier.
- **Who it is for:** water station owners with a cheaper competitor nearby.
- **First 2 seconds:** the camera drops into the street as the signs flip to ₱25 and ₱20. The owner in the middle looks at both, then at us.
- **What makes it different:** the same street stays from start to end, so the viewer sees the shop change with each tip.
- **Script:** locked, `script-LOCKED.txt`, about 2 minutes.

## Tools we will use
| Tool or skill | What it makes in this video | Scenes | Why this one | Runs on |
|---|---|---|---|---|
| `reel3d` (`tools/reel3d`) | The street, the owner, the delivery, the shelves | All | Juan likes the 3D look, and we already have the people and town models | Preview on this Mac, final in cloud |
| `ui-perspective-shots` | Real storefront and dashboard, tilted and moving | 4, 5, 6, 7 | The system must look real | Test on this Mac first |
| `app-3d-video` | One 3D iPhone shot: scan, tap, order done | 4 | The QR order is the most important moment | **This Mac only**, try stills first |
| `cinetic-studio` | Direction only: hook, cuts, pace | Review | No new engine | Anywhere |
| `taglish-captions`, `music-and-sfx` | Captions, street and water sounds | All | Our own rules | Anywhere |

- **Main builder:** `tools/reel3d`. The other clips go in as finished files.
- **Considered, not used:** `cinetic` Remotion kit (second engine), `paper-collage` (kept for the Vox video, so the two don't look the same).
- **Needs an install?** `playwright-core`, and Xcode command line tools for `app-3d-video`. Ask Juan first. Backup for the iPhone: the phone inside `reel3d`.
- **Costs money?** No.

## Scenes
| # | Script part | What is on screen | System screen | Tool |
|---|---|---|---|---|
| 1 | Hook | The street, our station in the middle, big "2027" on its sign | none yet | reel3d |
| 2 | ₱25, ₱20, hindi ako sasabay | Both signs flip lower. The owner shakes their head, both hands up | none | reel3d |
| 3 | Kuryente, due, ₱9,000 | Bills land on the counter. ₱5 x 60 gallons x 30 days = ₱9,000 | none | reel3d |
| 4 | Una: QR and delivery | QR on each gallon, the scan, then the delivery leaves | Storefront, order, payment ("kita ng customer") | app-3d-video, ui shots |
| 5 | Orders in one place | Chat bubbles and a ringing phone clear away into one list | Orders board, sales, members ("hawak mo") | ui shots |
| 6 | Pangalawa: more products | Shelves fill one by one: tube ice, bigas, itlog, mantika, toyo, suka, kape, leche flan, ube halaya, ice cream | Products page | reel3d, ui shots |
| 7 | Pangatlo: stamp card | Stamps land, free tube ice, a customer's phone lights up | Rewards, notification | both |
| 8 | Sila, pababaan. Ako, pagandahan | The same street: cheap signs still flipping, ours has the customers | none | reel3d |
| 9 | Offer | Storefront and dashboard side by side, SMART APP, 7 days Free Trial | Both | reel3d |

## Needed from Juan
- `proposal approved`, or changes
- The voice, one file for the whole script
- The AquaLinis fixes in `../START-HERE.md`

## Risks
- This is the heavier video. I suggest making the Vox one first.
- `app-3d-video` was made for Apple silicon. If stills are too slow here, use the backup phone.
