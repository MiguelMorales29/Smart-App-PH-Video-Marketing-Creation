# Water station Reel, variant 1 (torn paper)

An improved version of the first water station Reel: same paper cut look, headline font, paper subtitles and pacing, with the locked script.
Previews only. No video is rendered yet. Variant 2 is the Antigravity version.

## What changed from the first Reel
- Clear product photos in `obj/`, no dot texture
- Yellow strips use Archivo Expanded Black in place of the thin serif
- Labels are an icon plus "Owner" or "Customer", no mint
- Subtitles sit at y 1410 to 1440, above the Facebook page name and description (`python stills.py --zones` shows the covered areas)
- Ate Joy, Kuya and a customer, with faces, arms and hands (`people.jpg`)
- The POS, storefront, install as an app, saved address, payment choices, order alert, delivery status, stamps and suki message

## Scenes
1. May water station ka ba?
2. Manual pa rin?
3. Hindi na kailangang isulat ang sales
4. POS + sales, automatic na
5. Idikit ang QR sa bawat galon
6. Naubos na? Scan lang
7. Hindi na need tumawag
8. I-install nila as an app
9. Isang tap, next order na
10. Flexible ang payment
11. Diretso sa 'yo ang bayad
12. May bagong order? May alert ka agad
13. On the way na? Kita rin nila
14. Gawin mong tindahan
15. Mas maraming benta sa isang delivery
16. Every order may stamp
17. I-notify mo ang suki mo
18. For only 399 pesos a month
19. I-comment ang SMART APP

## Tools
`tools/paper-kit` and `tools/motion-kit` (Python + Skia), app pictures in `../vox/assets`, and rebuilt phone screens (home screen, payment step, lock screen alerts) in `scenes.py`.

`python stills.py` draws all previews, `python stills.py 6 13` draws only those.
Every scene is a function of time, so the same code makes the video. Scene lengths are estimates until the recorded voice sets the timing.
The final is 1080p, and only after the previews are approved.
