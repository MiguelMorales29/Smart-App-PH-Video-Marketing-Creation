# Plan: May water station business ka ba? (Vox), version 2

Status: Juan asked for rebuilt, moving phone screens (Jan 2), added below. Script is locked, word for word. About 1:45, timed to the voice file.

## The idea
Torn paper is the old manual way. Glossy 3D phones are the system. Every tear in the paper opens a hole, and a 3D phone or laptop rises through it. One blue gallon travels through the whole video and carries the viewer from scene to scene.

## Scenes
| # | Script part | On screen | Real screens | Move to the next scene |
|---|---|---|---|---|
| 1 | Manual pa rin? | A notebook full of gallon orders fills the screen, a hand keeps writing, the gallon drops on it with a splash | none | The splash tears the page |
| 2 | POS, sales | A 3D phone rises from the tear. A finger taps Family Week Pack and bigas, total counts to ₱390. Then the laptop opens and sales count up | POS 01 to 03, sales card, best sellers | A printed QR slides out of the laptop |
| 3 | QR sa galon | The QR sticks on the gallon, the last water drains out, a customer scans it, the shop opens on the 3D phone | Share QR, home, 5-gallon refill | Camera goes into the phone |
| 4 | App, saved address | Rebuilt home screen: the page swipes in, the AquaLinis icon drops into the empty spot and the other icons move aside. A finger taps it, the icon grows into the open app, the saved address is already ticked | **Rebuilt:** home screen, app opening. Real: get the app, saved address | The order folds into a paper ticket |
| 5 | Payment | Rebuilt payment step: the four ways pop in one by one as each is said, and the finger picks one. Each choice tears off as a ticket and flies straight to the owner's hand. The receipt photo is sent | **Rebuilt:** payment step with bank transfer. Real: checkout (as the guide), order placed | The ticket lands on the owner's lock screen |
| 6 | New order, on the way | Split scene. Left, "hawak mo": the owner's lock screen wakes, the phone shakes, the new order alert drops in, a tap opens the orders board. Right, "kita ng customer": the On the way alert drops in and opens the order page. The motorcycle with gallons crosses the tear between them | **Rebuilt:** both lock screens and alerts. Real: orders board, on the way | The motorcycle carries the gallon to the store |
| 7 | Gawin mong tindahan | The station unfolds like a pop-up book into a small store. Tube ice, bigas, itlog and leche flan drop on the shelves as each word is said, then fly into one basket | Add bigas, products list, Groceries menu | The basket is stamped |
| 8 | Stamps, notification | Stamps hit 1 to 10 on a big 3D card, the free tube ice drops. Then the owner taps send on the left and the suki message drops on the customer's phone on a kitchen table, beside an almost empty gallon. One tap opens the shop | **Rebuilt:** customer lock screen. Real: stamp card, write message, home | The phone light turns into the price |
| 9 | 399 a month | The 3D laptop and phone side by side, labelled "hawak mo" and "kita ng customer", big price on yellow | Home dashboard, storefront | The labels tear away |
| 10 | SMART APP | The owner from scene 1, notebook closed, with the phone in hand. SMART APP is typed in a comment box, 7 days Free Trial | Storefront, dashboard | end |

## Rebuilt phone screens
Build these in code (React components in `cinetic`), so every icon, card and button can move by itself. Rebuild only what is listed. All other app screens stay the real pictures in `assets/`, and the rebuilt parts must match them in color, font and spacing.

**Home screen.** iPhone-style layout: status bar, 4 icons per row, dock, soft blurred wallpaper in water blue. Draw simple original icons for the other apps (Phone, Messages, Camera, Maps, Music, Calendar). Do not copy Apple's or any other brand's icons. The two real icons are `assets/icons/aqualinis-app-icon.png` (label "AquaLinis", customer's phone) and `assets/icons/smart-app-dashboard-icon.png` (label "Smart App", owner's phone).

**Alerts.** Use the app's real words. In the app, these are the exact words it sends:

| Phone | Title | Message |
|---|---|---|
| Owner | New order #022 · ₱120 | Joy · Delivery. Open Orders to accept it. |
| Owner | Payment photo to check · #022 | Joy sent ₱120. Check it, then tap Yes or No. |
| Customer | AquaLinis Water Refilling Station | Order #022 is on the way. |
| Customer | AquaLinis Water Refilling Station | Order #022 is done. You got a stamp: 3 of 10. |
| Customer | Suki, paubos na ba ang tubig niyo? | Isang tap lang ang order. Ihahatid namin sa inyo. |

- Icon on the left, "now" on the right, title in bold. Look at `customer/14-suki-notification-iphone.jpg` for the shape. Make the card big enough to read on a small phone.
- Scene 6 needs the first and third. The payment photo alert is for a GCash, Maya or bank order, so leave it out while the real order page in the scene says "Pay on delivery".
- Joy is a made-up sample name. Show one alert at a time, and hold each long enough to read.

**Payment step.** Copy the look of `customer/06-checkout-cash-gcash-maya.jpg`. Four choices, in the script's order: GCash, Maya, Bank transfer (simple bank building icon), Cash on delivery. Smart App PH supports bank transfer, this sample shop just has not turned it on. Never show an account number, a bank's name or a QR for it.

**Motion.** Alert: drops from the top with a small bounce, one soft sound, the phone shakes slightly. App icon: presses down, then grows into the full app. Show the finger on every tap.

## Tools
| Tool | Makes |
|---|---|
| cinetic (main builder) | One moving camera, smooth joins, taps, scrolling, counting numbers, big type |
| app-3d-video | The polished 3D phone: its light, shadow, angles and button press. It only runs on a Mac, so the same look is rendered in the cloud with Blender because his Mac is slow |
| paper-collage | Torn paper, notebook, strips, tickets, halftone objects |
| ui-perspective-shots | Close, tilted camera angles for the POS, board and stamps (used as the guide for the angles) |
| taglish-captions, music-and-sfx | White captions on a dark pill, paper, water, tap and stamp sounds |

## Fixed from the first video
Empty frames, small flat phones, screens that never moved, phones cut by the edge, thin serif words on yellow.

## Assets
All in `assets/`. Look at `sheet-customer.jpg` and `sheet-dashboard.jpg` first, then open only the screens a scene needs. Screens are sharp still pictures (phone about 1084x2216, board 2860x1624), not recordings: animate the taps, scrolling and counting. Product photos are AI-made, 1080x1080.

Use with care:
- `dashboard/12-member-stamp-card-9-of-10.jpg`: crop to the stamp card only.
- `dashboard/04-sales-today-card.jpg`: crop out the hour chart.
- `dashboard/07-orders-phone-live.jpg`: orders say "Late 2 h". Prefer `08-orders-board-desktop.jpg`.
- `dashboard/06-home-desktop-full.jpg` is small (1027 px wide): only for wide shots. Use 04 and 05 for close-ups.
- The shop's sample contact numbers and the GCash "sample" QR are not real.

Still missing:
- The voice, one file for the whole script.

## On this Mac (2017 Intel, macOS 12)
- Blender stays off this Mac. Juan wants heavy software kept off it.
- `app-3d-video`: ask before installing anything, then test one phone still first. If it is slow or fails, use a clean tilted phone in `cinetic` for the previews, and ask Claude in the cloud to render the 3D phones as transparent pictures.
- `cinetic`: write and preview here. For a still, try `npx remotion still` with `--browser-executable` set to the installed Google Chrome. If that fails, use Remotion Studio. The final render runs in the cloud.

## Order of work
1. This plan. 2. One preview picture per scene, 10 in all, then stop. 3. Juan approves the pictures. 4. Voice, then motion timed to it. 5. Final 1080p in the cloud only after his yes.
