# Water station Reel, variant 1 (torn paper)

An improved version of the first water station Reel: same paper cut look, headline font, paper subtitles and pacing, with the locked script.
`film.py` is the moving version, timed to the recorded voice. `previews/` holds the first stills. Variant 2 is the Antigravity version.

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

## The moving version
- `film.py`: 29 shots, each tied to the words of the voice (`timing.json`)
- `motion.py`: live phone screens (scroll, tap, type, slide), tapping hands, held phones, subtitles on the voice
- `render.py voice.mp3 out.mp4`: 1080x1920, 30 fps, voice plus sound effects. No background music, the owner adds it
- `still.py 3.2 8.1`: looks at moments before a render
- `people.py`: every hand pose. The thumb side is set by one rule in `kitv1.thumb`

The app screens are real AquaLinis pictures from `../vox/assets`, moved by code. The home screen, payment step and lock screen alerts are rebuilt.
The voice and the videos stay out of git.

## Tools
`tools/paper-kit` and `tools/motion-kit` (Python + Skia), `tools/sfx/cc0` for sounds, and a few sounds made in `render.py`. faster-whisper gave the word times.
`stills.py` draws the 19 first previews again. The final is 1080p, and only after the preview video is approved.
