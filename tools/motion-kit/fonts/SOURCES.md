# Fonts in this folder

All fonts here are under the SIL Open Font License 1.1 (https://openfontlicense.org), free for commercial use, also inside videos.
They come from the Fontsource packages on npm. For most of them the `latin` and `latin-ext` files were joined into one TTF so the peso sign works.
The OFL text and copyright line of each family is in its Fontsource package (`@fontsource/<name>/LICENSE`).

| Code | Family | Has ₱ |
|---|---|---|
| BG | Bricolage Grotesque 800 | yes |
| UN | Unbounded 900 | yes |
| SG | Space Grotesk 700 | yes |
| BS | Big Shoulders Display 900 | yes |
| DM, DI | DM Serif Display, italic | no |
| SO | Sora 800 | no |
| BO | Bowlby One | no |
| SY | Syne 800 | no |
| RU, RI | Rubik 900, italic | no |
| GA | Gabarito 900 | no |
| AEB, AC | Archivo Expanded Black, Condensed Black | yes |
| AN | Anton | yes |
| FR | Fraunces 900 | yes |
| MB | Montserrat 900 | yes |
| PJ | Plus Jakarta Sans 800 (brand font) | yes |
| CB | Caveat Brush | yes |
| SM | Space Mono Bold | yes |
| PX | Press Start 2P | no |
| IS | Instrument Serif Italic | yes |

Poster fonts added later the same day: SH Shrikhand, AS Alfa Slab One, BU Bungee, LI Lilita One, TI Titan One, RM Rammetto One, UL Ultra, PF and PFI Playfair Display Black, OSB Old Standard Bold, UF UnifrakturCook, BC and BCI Barlow Condensed, SX Saira Extra Condensed Black, PM Permanent Marker, SE Special Elite, YT Yellowtail, KS Kaushan Script, CH Chango, RS Racing Sans One, LO Lobster, BV Bevan, PO Passion One Black, SW Sansita Swashed Black, KA Kalam Bold, LG League Gothic.
These all have a ₱. Where the original had none, `make_fonts.py` drew it from the font's own P, which the OFL allows.

When a font still has no ₱, the kit draws only that sign in Plus Jakarta Sans.
