# Study 17 – Does one extra glyph explain the line start?

**Date:** 22 December 2026 · **Type:** pre-registered model comparison ([`original-de/PLAN.md`](original-de/PLAN.md), hashes in
`data/plan.sha256`), then exploration · **Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

## Question

Study 04 found that about one line in five starts with an extra glyph; study 16 found the line start unusual against real
manuscripts. Is the first word simply "an ordinary word, sometimes with a glyph in front", and nothing else?

## Method

Three mechanisms compete per hand: **addition** (glyph + ordinary word), **selection** (ordinary words favoured by first
glyph), **substitution** (first glyph replaced). Ordinary words follow a character 4-gram trained on line interiors. Shares
and glyph distributions are fitted by EM on half of the pages and scored on the other half (20 splits, page bootstrap, 99 %).
In 360 synthetic cases the rules separate the mechanisms almost without error; pure addition at 20 % is confirmed as
*sufficient* in only 17–67 % of cases, but never wrongly called insufficient.

## Results (pre-registered)

| Mid-paragraph lines | Hand 1 | Hand 2 | Hand 3 |
|---|---|---|---|
| addition present | yes, 21 % | yes, 22 % | yes, 28 % |
| share of the gain reached by addition alone | 0.74 | 0.68 | 0.76 |
| **addition alone sufficient** | **no** | **no** | **no** |
| substitution present | no (15 %, borderline) | no | no |
| fit of all three together, first two glyphs (needed 0.7) | 0.57 | 0.62 | 0.63 |

The yes/no verdicts repeat on second and last paragraph lines and in the IT2a transliteration. The second word of the line shows no addition.

## Exploration (not pre-registered, same lines)

The extra glyph depends on the word it precedes: *y, d* before *ch/sh*, *s* before *o/a*, almost never before *q*. A model with
this dependence fits the first two glyphs (1.00–1.02, in-sample) and beats all three mechanisms on held-out pages for hands 1
and 2; hand 3 is inconclusive (−44 to +354 mbit). Hands 1 and 3 still need some selection.

Plain counts of words starting with *ch/sh*, bare or after one of *y d o t s l*:

| | with glyph, interior | with glyph, line start | all *ch/sh* words, interior | all, line start |
|---|---|---|---|---|
| Hand 1 | 7 % | 60 % | 32.2 % | 33.0 % |
| Hand 2 | 9 % | 77 % | 28.4 % | 24.6 % |
| Hand 3 | 8 % | 73 % | 26.9 % | 29.9 % |

So the *ch/sh* words missing at line start reappear in roughly equal number behind a glyph (hand 2 falls about 4 points
short). The stripped remainders match ordinary *ch/sh* words in hand 1 (p 0.21) but differ in mix in hands 2 and 3
(p 0.002, < 0.001). After a drawing gap inside a line the effect is weak (hand 1: 23 %).

## Confirmation on unused lines (pre-registered)

Plan: [`original-de/PLAN2_FRISCH.md`](original-de/PLAN2_FRISCH.md). 115 continuation lines by hand 4, hand 5 and f115r (hand
unassigned) were not used when the pattern was found.

| | New lines | Hand 4 | Hand 5 | f115r | Second word (control) |
|---|---|---|---|---|---|
| *ch/sh* words with a glyph in front, line start | **65 %** (30/46) | 67 % | 53 % | 74 % | 7 % |
| same, interior | 7 % | 7 % | 9 % | 5 % | 7 % |
| glyph is *y* or *d* | 77 % | 63 % | 63 % | 93 % | – |
| all *ch/sh* words, start / interior | 1.20 | 1.05 | 0.91 | 1.80 | 1.43 |

All three predictions hold for the pooled lines (p 0.0002; IT2a gives the same verdicts), and for hands 4 and 5 separately.
The balance fails on f115r alone. The sample is small, so the balance is coarse. The *s* before *o/a* pattern was not tested.

**Reading.** This favours a spelling rule at the line start over a separate line-start vocabulary. It does not show what the glyph means.

## Prior work

The core idea is not new. Emma May Smith (agnosticvoynich.wordpress.com, 28 July and 15 August 2021) removed *y/d* before
*ch/sh*, found only partial compensation, listed *y d o s t p* as candidates and noted that bare *che-* vanishes while *cho-*
stays. Timm and tavie also describe extra line-start glyphs. The controlled comparison of mechanisms and the balance across all
three hands were not found in a non-exhaustive web search.

## Caveats

- The rule was found on hands 1–3; the confirmation lines had entered study 04's overall share, though not separately.
- Some table entries are ambiguous (*ol* may be *o+l* or an ordinary word); the *ch/sh* counts do not depend on them.
- Influence of the preceding line end on the choice of glyph was not tested here; see [study 18](../18-line-start-glyph-choice/).

## Reproduce

```sh
. tools/env.sh && . studies/17-line-start-mechanism/scripts/env.sh && cd studies/17-line-start-mechanism/scripts
python3 kontrolle.py ../data/kontrolle.json 12 && python3 eichung.py ../data/kontrolle.json   # about 20 min on 4 cores
python3 haupt.py ../data/haupt.json; KS_ZL=$KS_IT python3 haupt.py ../data/haupt_it2a.json
python3 rest.py; python3 regel.py ../data/regel.json; python3 bank.py; python3 rest_bank.py; python3 rest_was.py
python3 frisch.py eich; python3 frisch.py echt; KS_ZL=$KS_IT python3 frisch.py echt
```
`data/plan.sha256` refers to the scripts before path adaptation for this repository.
