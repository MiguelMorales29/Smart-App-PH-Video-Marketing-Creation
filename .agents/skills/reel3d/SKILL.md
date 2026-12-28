---
name: reel3d
description: Make 9:16 story Reels in three.js with our drawn characters, free 3D props (KayKit, Kenney, Quaternius) and real app recordings in phone frames, rendered frame by frame to 1080p MP4 with voice, sound effects and music. Use for 2D/3D story Reels like Parehong Resipe or 4 Missed Calls.
---

# reel3d: story Reels in three.js

Code: `tools/reel3d/`. Models: `assets/3d/` (read `assets/3d/CATALOG.md` and look at `assets/3d/catalog/*.jpg` first).

## How a Reel is built
1. **Voice first.** Transcribe the voice with word timings (faster-whisper large-v3, language `tl`) into a JSON list of segments `{s,e,t,w:[[start,end,word]]}`.
2. **One file per Reel** (`rN.js`): `export default async function(E){...}`.
   - `await E.preload([...model names])`, then `E.model(parent,'rest/food_burger',{x,y,z,ry,h|w|s})`. Short names: `city/`, `rest/`, `furn/`, `kr/`, `kc/`, `q/Animal_Pack_Vol2/Dog.fbx`.
   - `E.world({sky,sun,...})` makes a scene with sky, sun shadow and ground. `E.person(scene,{shirt,skin,hairStyle,cap,helmet,apron})` makes a character with a drawn face. Use `P.mood('happy'|'shock'|'sad'|'worry'|'angry'|'smug')`, `P.talk(t,mood,on)` for lip flaps, `P.pose({...})` (arms `alx/arx/alz/arz/flx/frx`, legs `ll/lr`, knees `kl/kr`, head `hx/hy/hz`, torso `tx`), `P.walk(t)`. Sitting: `ll:-1.45,lr:-1.45,kl:1.45,kr:1.45`. Riding: `E.RIDE`.
   - `E.deliveryBike()` = Kenney motorcycle + our sidecar with gallons. `E.rider(scene,bike)`.
   - DOM layers on top: `E.layer()`, `E.phoneDom(layer,{clip,w,x,y,rot,mask})` plays an app recording (frames in `clips/<name>/NNNN.jpg`, 30 fps), `E.deviceDom` (laptop/iPad), `E.zoomDom` (crop of a screen).
   - `shots=[{t0,t1,scene,cam,dom,capY,update(lt){...}}]`, cut every 2-3 s, camera always moving (`E.camPath`).
   - Captions come from the word timings: one short chunk at a time, centered at x 452, low (y 1350; 1445 on app shots).
3. **Stills first:** `node snap.js rN out_prefix t1 t2 ...` and check them before any render.
4. **Render:** `node render.js rN video.mp4` (about 1 s a frame on a 4-CPU cloud box; one process is as fast as four).
5. **Sound:** `python audio.py rN studN house SEED '[[t,"sfx-name",gain],...]'` puts a whoosh on every cut, a pop on every popped label, extra accents, and original music 15 dB under the voice, mixed to -14 LUFS. Then mux with ffmpeg.

## House rules (from Juan)
- Taglish, mostly basic English. Brand blue #0047FF, mint #2DE8B3, navy #0B1633. Archivo Expanded Black titles, Montserrat Black captions.
- Every Reel ends on the real system: laptop/iPad dashboard + phone storefront, "Comment SMART APP", ₱399 / month.
- Real screens only. Cover phone numbers (`mask`), avoid QR codes that point to a live address.
- Safe zones: nothing important above y 270, right side x>853 from y 1150-1520, or below y 1520.
- Rewards must be realistic (water station: free tube ice, never ₱100 off).
- 1080p finals. Sample frames, then preview, then final only after Juan's OK.
- Caption text is white only: no blue or mint word highlights. Unspoken words in a line show dimmed so the line stays centered. Filler words (um, uh) are dropped.
- App screens must be readable: one phone ~720 px wide, two phones ~600 px each, laptop ~1000 px. Thin iPhone frames (style.css `.iph`).
- On app shots, captions go to the top (`capY:300`) and the shot has no title, so nothing covers the screen.
- No flat color-only scenes: a question or title scene sits over a 3D wide shot or a blurred 3D backdrop.
- Speech bubbles and labels go above the heads (top ~300), never over eyes or faces. Labels never sit on a phone screen.
- Each chip must fit inside the frame (check the right edge), and the end scene uses a two-line "COMMENT / “SMART APP”" chip.
- Check that props don't pass through each other (for example, a phone through a QR stand).

## Covers
`node cover.js rN t out.jpg "TITLE<br>LINE2" "sub chip" clip frame [mask|-] [fontSize]` saves a 2160x3840 cover: 3D frame at t, navy top gradient, title, sub chip and a phone with a real app screen.
- Every Reel shows the shop's own home page or products (real screenshots) before any ordering, chat or payment screen, so viewers know what the shop sells and what the app looks like.
- Check every character pose in stills: no hand resting at the crotch or coming out of the chest; arms stay attached at the shoulder and elbow.
- Each Reel uses only its own shop's screens, products and hashtags (the water station Reel shows only the water station's app).
