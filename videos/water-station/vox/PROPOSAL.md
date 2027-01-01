# Proposal: May water station business ka ba? (Vox)

Status: **waiting for Juan** (draft by Claude, Jan 2, 2027)

## The idea
- **In one sentence:** the owner's paper notebook gets torn away piece by piece, and the real system is behind every tear.
- **Who it is for:** water station owners who still write orders and sales by hand.
- **First 2 seconds:** a full notebook page of gallon orders fills the screen, a hand adds one more line, and the title strip lands: "Manual pa rin?"
- **What makes it different:** the tear is the only transition. Each tear removes one manual job and shows the screen that replaces it.
- **Script:** locked, `script-LOCKED.txt`, about 1:40.

## Tools we will use
| Tool or skill | What it makes in this video | Scenes | Why this one | Runs on |
|---|---|---|---|---|
| `paper-collage` (`tools/paper-kit`) | Torn paper world, notebook, gallons, characters, strips | All | It already makes the torn paper look, and its stills are fast | Stills on this Mac, final in cloud |
| `ui-perspective-shots` | Tilted, moving clips of the real storefront and dashboard | 2, 3, 4, 6, 7 | Real screens that move, not flat screenshots | Test on this Mac first |
| `cinetic-studio` | Direction only: checks the hook, the cuts and the pace | Review | Good second opinion, no new engine | Anywhere |
| `taglish-captions`, `music-and-sfx` | Captions, paper sounds, quiet music | All | Our own rules | Anywhere |

- **Main builder:** `tools/paper-kit`. The screen clips go in as finished files.
- **Considered, not used:** `app-3d-video` (bright toy world, clashes with torn paper), `cinetic` Remotion kit (a second engine for the same scenes), `motionmaxxing` (web launch film look).
- **Needs an install?** `playwright-core` for `ui-perspective-shots`. Ask Juan first. Backup: app screenshots placed inside the paper phones.
- **Costs money?** No.

## Scenes
| # | Script part | What is on screen | System screen | Tool |
|---|---|---|---|---|
| 1 | May water station business ka ba? | Water station cut-out, gallons drop in, notebook page with a hand writing | none yet | paper-kit |
| 2 | POS and sales dashboard | The notebook page rips open, the dashboard is behind it, the total counts up | Dashboard, sales today ("hawak mo") | both |
| 3 | QR sa bawat galon | QR sticker goes on a gallon, an empty gallon, a phone scans it | Storefront opens on the 5-gallon refill ("kita ng customer") | both |
| 4 | Install as an app | The shop icon lands on a phone home screen, one tap, order done | Installed app, saved address | both |
| 5 | Flexible payment | Four torn tickets: GCash, Maya, bank transfer, COD, all slide to the owner | Payment choices | paper-kit |
| 6 | Notification | Split paper: the owner's phone rings on the left, the customer's status moves on the right | New order, On the way | both |
| 7 | Gawin mong tindahan | The station's sign flips to a store. Tube ice, bigas, itlog and leche flan fill the shelf, then the basket | Products page | both |
| 8 | Stamp card | Stamps hit one by one, a tube ice bag drops, the notification slides in | Rewards, notification | both |
| 9 | ₱399 and offer | Storefront and dashboard side by side, big ₱399, then SMART APP and 7 days Free Trial | Both | paper-kit |

## Needed from Juan
- `proposal approved`, or changes
- The voice, one file for the whole script
- The AquaLinis fixes in `../START-HERE.md`

## Risks
- `ui-perspective-shots` is not tested on this Mac yet. Try one still first.
- No brand logos for GCash or Maya: write the names as text.
