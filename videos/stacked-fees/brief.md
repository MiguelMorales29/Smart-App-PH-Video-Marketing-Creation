# Brief: ₱1,000 benta. ₱45 ang natira.

An online seller sells ₱1,000 and keeps ₱45. One made-up ₱1,000 coupon loses a torn piece for every fee, so the eye follows one object from the first second to the answer.

- **Series:** Nasaan ang Pera?
- **For:** online sellers, then any shop on an app
- **Lesson:** price from your real total percent, not from the commission alone
- **Feeling:** busy and tired, but the payout is small
- **Style:** torn paper (skill `paper-collage`), workflows 2 and 5 in `docs/WORKFLOW_LIBRARY.md`
- **The one object:** `money()` coupon: whole in 1, smaller in 4 to 6, gone in 8, back as a better price tag in 13

## Scenes

Seconds are a guess until the voice is recorded. One row = one function in `scenes.py`. Rows marked DONE are finished examples: keep them, copy their polish.
"Block" is the line number in `voice-script.md`. Captions use the same words as the voice, with numbers as digits.

| # | Sec | Block | Words on screen | What we see, built with | Movement and sound | Wall |
|---|---|---|---|---|---|---|
| 1 | 5 | 01 | ₱1,000 BENTA. / ₱45 ANG NATIRA. | **DONE** `s01`: coupon torn in two, box, shocked seller, ₱45 coin | coupon tears at 0.95, coin slams at 1.6, white ring · paper, coin | red |
| 2 | 3 | 02 | PUYAT SA PACK | `face girl` shock with `bubble` "Ang dami ko ngang order!", stack of 3 `halftone box`, `alarm_clock`, `tape_roll` | boxes drop one by one, clock shakes · pop, tick | navy |
| 3 | 3.5 | 03 | TINGNAN ANG / RESIBO | whole `money()` coupon on top, empty `receipt` rolls down under it, `sample` tag | receipt slides from the top in steps, like a printer · key, paper | kraft |
| 4 | 4.5 | 04 | −₱60 / −₱55 | coupon with 2 torn pieces falling, each piece carries its name: Commission 6%, Shipping program 5.5% | one tear per word, 0.6 s apart, small shake · paper, stamp | teal |
| 5 | 5 | 05 | −₱22 −₱15 −₱3 | 3 smaller pieces tear off: Payment fee 2.24%, Growth fee 1.5%, Per order. Coupon is now clearly shorter | three fast tears on the spoken numbers · paper x3, tick | purple |
| 6 | 4.5 | 06 | ₱155 / BAWAS NA AGAD | all 5 rows in `receipt(..., total=("BAWAS","₱155"))`, `ring` on the total, small line at the bottom: "Rates: 2026 published rates. Iba-iba per app at category." | rows were there, total slams, ring draws · stamp, boom | yellow |
| 7 | 6 | 07 | ₱1,000 PASOK. / SAAN NAPUNTA? | **DONE** `s07`: ₱800 / ₱155 / ₱45 as three torn blocks | blocks slide in one by one, ring on ₱45, handwriting last · paper, coin | navy |
| 8 | 4 | 08 | DALA NILA / ANG BUYERS | `halftone box` in the middle, 3 faces (kuya, ate, girl) around it, `hand` "helpful sila!" | faces pop in a circle, happy · pop x3 | green |
| 9 | 3 | 08 | ANG KULANG: / MATH | `chalkboard` big, words drawn on it: "PRESYO = ?" | board drops, chalk words write · paper, swish | red |
| 10 | 4 | 09 | LAST 5 PAYOUTS | 5 small `receipt` fanned out like cards on a `clipboard` | receipts land one by one, count 1 to 5 in circles · paper x5 | blue |
| 11 | 5 | 09 | BAWAS ÷ BENTA / = TOTOONG % | `note` with 3 lines: "1. Total ng bawas", "2. Hatiin sa total benta", "3. Isulat ang %" | lines tick on the spoken words · tick x3, ok | yellow |
| 12 | 6.5 | 10 | ₱1,000? / ₱1,065 | old price tag ₱1,000 with `cross`, new tag ₱1,065 bigger, under it: "₱1,065 − ₱165 − ₱800 = ₱100", `sample` tag | cross draws, new tag slams, face girl happy · swish, cash (only here) | teal |
| 13 | 3 | 11 | I-SAVE MO ’TO | one clean card for screenshots: "₱ na bawas ÷ benta = %" and "(puhunan + tubo) ÷ (100% − %) = presyo" | card holds still for 2 seconds, tape on the corner · page | kraft |
| 14 | 3.5 | 12 | ILANG PERCENT / ANG SA IYO? | `face girl` looking at the viewer, big empty `coin("__%")` | coin turns, small bounce · snap | purple |
| 15 | 3 | 13 | FOLLOW / for more business tips | `follow(c,T)` | stamp, strip, logo pill · hit, paper, win | red |

Total: about 64 seconds, 15 scenes.

## Numbers that must match everywhere

- 60 + 55 + 22 + 15 + 3 = ₱155 (the payment fee is ₱22.40, rounded)
- ₱1,000 − ₱155 − ₱800 = ₱45, before packaging
- ₱155 ÷ ₱1,000 = 15.5%
- (₱800 + ₱100) ÷ 0.845 = ₱1,065. Check: 15.5% of ₱1,065 = ₱165, and ₱1,065 − ₱165 − ₱800 = ₱100
- ₱800 puhunan and 6% commission are made up for the sample: show the `sample` tag

## Sound (for later, after the voice)

- Music: `boombap` from `tools/music`, about 18 dB under the voice, silent for half a second before "Forty-five pesos"
- Cash sound once only, on ₱1,065

## Cover

Scene 1 without the caption bar. Words: ₱1,000 BENTA. ₱45 ANG NATIRA.

## Facebook caption

```
Nakabenta ka ng ₱1,000 online. Bakit ₱45 lang ang natira? 😳

Sample math lang po:
🧾 ₱155 ang pinagsamang bawas (commission, shipping program, payment, growth at per order fee)
📦 ₱800 ang puhunan
💸 ₱45 na lang ang sa iyo, wala pa ang packaging

Gawin mo mamaya:
1️⃣ Kunin ang last 5 payouts
2️⃣ Total bawas ÷ total benta = totoong % mo
3️⃣ Doon ka mag-presyo, hindi sa commission lang

📌 I-save mo ’to. Iba-iba ang rates per app at category, kaya i-check ang sarili mong payout.

Ikaw, ilang percent ang bawas sa last payout mo? 👇

#OnlineSellerPH #NegosyoTipsPH #PricingTips #SmallBusinessPH #MSMEPH #NegosyoPH #BusinessTips
```

## Checked sources

- Fee table for a ₱1,000 order at 6% commission, by [PayMongo, Sept 16, 2026](https://www.paymongo.com/blog/shopee-lazada-tiktok-shop-seller-fees): totals of ₱137 to ₱142, ₱82 to ₱122 and ₱155 on three apps. The Reel uses the ₱155 one. PayMongo sells its own payment service, so it gains when sellers go direct.
- 2.24% payment fee and 5.5% shipping program: also on [TikTok Shop’s own seller page](https://seller-ph.tiktok.com/university/essay?knowledge_id=3055569473406721&lang=en).
- ₱3 per order and 1.5% growth fee: also in [TokFees, rates as of July 25, 2026](https://tokfees.com/ph/fees-explained).
- Real commission can be higher than 6%: [Shiply, July 13, 2026](https://shiply.ph/pages/shopee-fees-guide-philippines) puts one app at about 8.5% to 10.5%.
- Not opened: the official Shopee fee page shows nothing without its own app. Check rates again the day before posting.

## Do not say or show

- No app names or logos, and no colour set that copies one.
- Do not tell sellers to put an "order direct" card in the parcel. [This guide to Shopee PH rules](https://www.bigseller.com/blog/articleDetails/3236/shopee-ph-prohibited-and-restricted-items.htm) says sellers may not lead buyers to transact outside the platform.
- Do not say "all apps take ₱155". It is one sample.

## Final, Dec 29, 2026

The scenes follow the recorded voice now, so the seconds and some rows in the table above are the old plan. `timing.json` holds the start of every spoken word, `voice.py` ties scenes to it, `render.py` makes the video in the cloud. Voice and videos stay out of git.

- Length: 65.0 seconds
- Who speaks: narrator (male) in 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15; seller (female) in 2
- The per order fee went from ₱3 to ₱5 on Sept 1, 2026, on the app this sample is based on. The voice says ₱3, so the video calls it a sample and shows no year. Real numbers with ₱5: ₱157, ₱43 left, 15.7%.
