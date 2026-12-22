# Study 18 – What decides which glyph opens the line?

**Date:** 22 December 2026 · **Type:** pre-registered test ([`original-de/PLAN.md`](original-de/PLAN.md), hashes in
`data/plan.sha256`), then exploration · **Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)
**Status:** provisional. All lines had been used for other questions; no unused lines remain.

## Question

Study 17 showed that the extra line-start glyph depends on the word it precedes. Does anything else decide which glyph is
written: the end of the previous line, the glyph above, the paragraph's first glyph, or the last choice made on the page?

## Method

Three outcomes on continuation lines: **A** whether a *ch/sh* word gets a glyph (992 lines), **B** which glyph (674),
**C** the first glyph of any line given the rest of its word (3,338). A ridge multinomial baseline holds hand, following
word and paragraph position. The null swaps glyphs within a page, accepting swaps by baseline probability, so page inventory,
following words and positions are preserved. Predictors that are themselves line-start glyphs are rebuilt after every swap.
Nine predictors × three outcomes, threshold p < 0.05/27 = 0.00185; "found" also requires p < 0.05 in two of the three large
hands and the same verdict in IT2a. Mean false-alarm rate at the 5 % level: 4.4 / 4.7 / 2.5 % (A/B/C). A fixed rule obeyed by 10 % of
lines is always detected in C; B needs about 20 %, A about 30 % (last choice: only 67 % there). Power was computed for three of the nine predictors, 12 runs each.

## Results (pre-registered)

| Predictor | A | B | C | Verdict |
|---|---|---|---|---|
| **glyph directly above** | 0.0002 | 0.0002 | 0.0002 | **found** in all three |
| last glyph of previous line | 0.36 | 0.60 | 0.59 | **no** |
| first glyph of previous line's last word | 0.42 | 0.15 | 0.33 | no |
| glyph two lines above | 0.12 | 0.77 | 0.04 | no (IT2a disagrees in C, p 0.0008) |
| last choice on the page | 0.66 | 0.07 | 0.0002 | no in A, B; in C mostly the line directly above |
| paragraph's first glyph | 0.25 | 0.87 | 0.71 | no |
| start of second word | 0.27 | 0.08 | 0.004 | no |
| second glyph above | 0.002 | 0.10 | 0.0002 | vanishes once the glyph above is in the baseline (0.42 / 0.85 / 0.54) |
| glyph below | 0.44 | 0.002 | 0.0002 | in C the same pairs seen from below; in B just missed (IT2a 0.0002) |

## Exploration (same lines)

**Bare *ch/sh* words sit under *q*** (share of all lines from the third paragraph line on, under *q* / elsewhere): hand 1
28 / 12 %, hand 2 22 / 2 %, hand 3 30 / 8 %. The extra glyph is not dropped there (19 / 19 % pooled); bare *ch/sh* words take
the place of the missing *q* words (4 / 20 %).

**Which glyph:** under *o* few *d* (8 vs 24 expected) and more *y* (39 vs 28); under *y* fewer *y* (21 vs 34), more *d* and *o*;
under *q* almost no *t* (2 vs 11). This is more than avoiding repetition (41 mbit better on held-out pages, 1–80).

**How much is explained** (held-out pages, bits per line; no knowledge → baseline → plus glyph above): A 0.91 → 0.78 → 0.74,
B 2.18 → 2.12 → 2.06, C 3.09 → 1.88 → 1.83. The previous line's end makes predictions worse.

**Reading.** No paragraph key, no regular alternation, no carry-over across the line break; memory reaches essentially one line up
the left margin. This fits a writing habit, but does not prove one. The remaining ~2 bits per extra glyph may be free choice or may
carry something not visible from outside; the test cannot tell these apart.

## Prior work

Vertical pairs (*o-o*, *q-q* avoided; *q-ch*, *q-sh*, *y-o*, *d-q* favoured): tavie, Voynich Day 2024 (voynich.ninja tid 4343).
Smith & Ponzi 2019 study glyphs across word breaks but exclude line breaks. Pelling (ciphermysteries.com, 2026) reports that nothing
carries over from the previous line's end, for *sh* at the **second** word in Quire 20. No test of the line-start glyph against the
previous line's end was found (search not exhaustive).

## Caveats

- In B, hand 3 alone does not secure the glyph above (p 0.09; IT2a 0.047).
- Second-word control: eight of nine predictors are clean in A and C; the ninth is the word itself there and is meaningless. B was not run.
- Calibration of C at 20 and 30 % was stopped for run time; at 10 % detection was already complete.

## Reproduce

```sh
. tools/env.sh && . studies/18-line-start-glyph-choice/scripts/env.sh && cd studies/18-line-start-glyph-choice/scripts
python3 wahl.py eich ../data/eichung.json                      # more than 10 min
for m in A B C; do python3 wahl.py echt ../data/zl_${m}0.json $m 0; KS_ZL=$KS_IT python3 wahl.py echt ../data/it_${m}0.json $m 0; done
python3 wahl.py echt ../data/zl_A1.json A 1; python3 wahl.py echt ../data/zl_C1.json C 1   # second-word control
python3 nachlauf.py; python3 unter_q.py
```
