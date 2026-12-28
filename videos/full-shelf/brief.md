# Brief: Puno ang estante. Bakit nagsara?

A full shelf looks safe, but the money is asleep on it. One small store stays on screen and changes: full, then grey and stuck, then moving again.

- **Series:** Bakit Nagsara?
- **For:** sari-sari store, ukay, bakery, milk tea, any shop with stock
- **Lesson:** money on the shelf does not work until it sells, so test slow items for 30 days
- **Feeling:** fear of an empty shelf
- **Style:** torn paper (skill `paper-collage`), workflows 2 and 5 in `docs/WORKFLOW_LIBRARY.md`
- **The one object:** `store()`: full in 1, nearly empty in 2, `dusty=True` in 8, bright again in 13

## Scenes

Seconds are a guess until the voice is recorded. One row = one function in `scenes.py`. Rows marked DONE are finished examples: keep them, copy their polish.
"Block" is the line number in `voice-script.md`. Captions use the same words as the voice, with numbers as digits.

| # | Sec | Block | Words on screen | What we see, built with | Movement and sound | Wall |
|---|---|---|---|---|---|---|
| 1 | 4.5 | 01 | PUNO ANG ESTANTE. / BAKIT NAGSARA? | **DONE** `s01`: full `store`, red SARADO sign taped on top | sign falls at 1.5, shake, tape lands · boom, paper | yellow |
| 2 | 4.5 | 02 | BAKANTE? / KABADO. | `store(.25)`, `face ate` worry beside it, `arrow` to an empty shelf | goods drop off the shelf one by one, face changes from calm to worry · pop, swish | navy |
| 3 | 4 | 03 | 2 PESOS OFF! | `face kuya` talk, `bubble` "Basta 20 pieces!", 2 `halftone box` and `crate_plastic` | boxes slide in from the right, bubble pops · whoosh, pop | teal |
| 4 | 4 | 04 | TIPID: / ₱40 | 20 `tin()` drop in a 5 x 4 grid, `face ate` happy, `coin("₱40")`, `sample` tag | tins rain in rows, coin lands · tick x20 soft, coin | green |
| 5 | 3 | 05 | 1 MONTH LATER | `wall_clock` with fast hands, a small calendar page tears off, 5 of 20 tins leave | clock spins, five tins slide out · tick, page | kraft |
| 6 | 5.5 | 06 | 15 x ₱28 = / ₱420 | 15 tins turn grey and lie on `pillows`, small "Zzz" with `hand`, `sample` tag | tins tip over slowly, total counts up to 420 · swish, stamp | purple |
| 7 | 4 | 07 | TIPID: ₱40 / NATULOG: ₱420 | **DONE** `s07`: grid with 5 SOLD, 15 grey, red stamp 15 NAKATENGGA | grey at 1.2, stamp at 1.75 · stamp, boom | navy |
| 8 | 4 | 08 | BEST SELLER: / UBOS NA | `store(.8,dusty=True)` with one bright empty gap in the middle, `ring` on the gap, `face girl` sad | ring draws, face looks at the gap · swish, err | red |
| 9 | 6 | 09 | 7 SA 10 / GANITO RIN | newspaper page, 10 mini `store` in 2 rows, 7 turn grey. Bottom line: "Pallera et al., 2026. Noveleta, Cavite. 10 owners lang." | stores pop in, 7 turn grey one by one · pop, tick x7 | news, navy text |
| 10 | 2.5 | 10 | “PARANG NATUTULOG / YUNG PUHUNAN.” | the quote huge on a torn `paper` sheet, "sabi ng isang may-ari" in `hand`, no drawn face for the real person | words land with the voice, no music · paper | blue |
| 11 | 7 | 11 | TAPE TEST | `tape_roll`, then 3 big tins get `tapedate("Jan 5")`, small counter 1 to 10 | roll drops, tapes slap on with each step · paper x3, stamp | yellow |
| 12 | 6.5 | 12 | 30 DAYS? / I-BUNDLE | two tins (one grey, one red) tied by a `tape` strip with one tag "BUNDLE", then coins with `arrow` to a tin named BEST SELLER | tape ties them, coins jump right · paper, coin (cash here) | teal |
| 13 | 3.5 | 13 | LAGING / UMIIKOT | `store(.7)` bright, round `arrow` loop made of 3 arrows around it, `face ate` happy | arrows draw in a circle · swish x3, win | green |
| 14 | 3.5 | 14 | ANONG / NAKATENGGA? | one dusty tin alone on `monobloc`, `ring` | slow push in, ring · snap | purple |
| 15 | 3 | 15 | FOLLOW / for more business tips | `follow(c,T)` | stamp, strip, logo pill · hit, paper, win | red |

Total: about 66 seconds, 15 scenes.

## Numbers that must match everywhere

- Normal price from the supplier ₱30, promo ₱28, 20 pieces: saving 20 x ₱2 = ₱40
- 5 sold, 15 left: 15 x ₱28 = ₱420
- These are made up for the sample: show the `sample` tag
- Study: 7 of 10 owners, never "70% of stores"

## Sound (for later, after the voice)

- Music: `cine` very low until scene 10, silence under the quote, then `marimba` from the tape test
- One sleepy sound only in scene 6

## Cover

Scene 1 without the caption bar. Words: PUNO ANG ESTANTE. BAKIT NAGSARA?

## Facebook caption

```
Puno ang estante, pero walang pang-restock ng best seller? 😴

Sample lang po:
🛒 20 pieces na promo, tipid ka ng ₱40
📉 5 lang ang nabenta after one month
💤 ₱420 ang natutulog sa estante

Try mo ang 30-day tape test:
1️⃣ Masking tape, isulat ang date ngayon
2️⃣ Idikit sa 10 items na hindi gumagalaw
3️⃣ After 30 days nandiyan pa rin? I-bundle, tapos ilipat ang pera sa best seller

✅ Hindi kailangang laging puno. Kailangan, laging umiikot.

Ikaw, anong paninda mo ang pinakamatagal nang nakatengga? 👇

#SariSariStorePH #NegosyoTipsPH #InventoryTips #SmallBusinessPH #UkayUkayPH #NegosyoPH #BusinessTips
```

## Checked sources

- [Sa Likod ng Tindahan, by Pallera and others, 2026](https://www.multiresearchjournal.com/admin/uploads/archives/archive-1776337799.pdf): interviews with 10 sari-sari store owners in Noveleta, Cavite, by senior high school researchers. 7 of 10 said slow items tied up their capital. The quote is from Store 3 and goes on: "kasi hindi agad siya bumabalik."
- The 30 day tape test and the bundle idea are our own tip, not from the study.

## Do not say or show

- Do not use the 90% and 80% figures from Gemini’s report. They come from [10 owners in one town in Bukidnon](https://journals.e-palli.com/home/index.php/ajebi/article/view/6209), and the 90% mixes stock problems with customer debt.
- Do not say a real store closed because of this. Say "puwede pa ring magsara".
- No brand labels on tins or bottles.

## Final, Dec 29, 2026

The scenes follow the recorded voice now, so the seconds and some rows in the table above are the old plan. `timing.json` holds the start of every spoken word, `voice.py` ties scenes to it, `render.py` makes the video in the cloud. Voice and videos stay out of git.

- Length: 74.9 seconds
- Who speaks: narrator (male) in 1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15; sales agent (male) in 3; owner (female) in 10
- Scene 10: Ate stands in for the store owner who is quoted in the study, with the tag SABI NG ISANG MAY-ARI. She is a drawn character, not the real person.
