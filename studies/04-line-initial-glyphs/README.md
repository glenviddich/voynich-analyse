# Study 04 – Line-initial glyphs: vertical avoidance, extra glyph and a directed cycle

**Date:** 24 November 2026 · **Type:** cause analysis (exploratory, part 1), then two
pre-registered tests (`original-de/PLAN.md`, `original-de/PLAN3_KREIS.md`) ·
**Original reports (German):** `original-de/ERGEBNIS.md`, `ERGEBNIS2_MARKER.md`, `ERGEBNIS3_KREIS.md`

**Status:** results are robust in this data set but **partly anticipated by prior work** (Timm 2014;
Anton 2021, voynich.ninja tid 3515; tavie/Stafford 2024, tid 4343, and her Malta 2026 talk "Hidden
Vertical Patterns", proceedings pending). See "Relation to prior work" below.

Data: ZL 3b, loci P* and Cc, 4,191 lines. Main pairs ("middle"): line t at paragraph position ≥ 2,
not the last line of its paragraph, previous line position ≥ 1, same page (1,983 pairs). This
excludes paragraph starts (gallows) and short closing lines.

## Part 1 – What causes the line-start effect found in study 03?

Null: permutation of values within page × position class, 500–1,000 runs.

| Feature compared with the line above | O/E | p (lower tail) |
|---|---|---|
| **word 1, first glyph** | **0.52** | 0.002 |
| word 1, whole word | 0.54 | 0.014 |
| word 1 without first glyph | 0.90 | 0.29 |
| word 1, last glyph | 1.08 | 0.99 |
| word 2 / word 3, first glyph | 1.09 / 1.02 | n.s. |
| last word, first / last glyph | 1.13 / 1.04 | n.s. |
| horizontal: word 1 vs word 2 of the same line | 1.01 | – |

- It is **not layout**: unchanged without drawing gaps, split lines, special loci, or with only
  lines next to drawings; not paragraph position either.
- It is **self-avoidance, not a two-group rule**: the diagonal of the transition matrix is low
  throughout (o→o 0.26, q→q 0.24, ch→ch 0.00, sh→sh 0.46, t→t 0.49, d→d 0.65, y→y 0.73), with
  pair preferences such as q→ch 2.6, q→sh 1.9, q→t 0.26.
- **Only the first glyph** is affected; the avoidance of whole first words follows from it.
- Plain text on Voynich's line layout (Latin, German) shows nothing (O/E 0.99–1.12).
- Present in all parts, strength varies: Currier A 0.38, B 0.59; hand 1 0.38, hand 2 0.54, hand 3
  0.64; herbal 0.40, pharma 0.38, biological 0.51, stars/astro 0.68.

## Part 2 – Separating an extra line-initial glyph (pre-registered)

Model: a 4-gram glyph model with Witten–Bell smoothing, trained only on line-internal words and
10-fold cross-validated by page. Each first word w = g + r is scored as "ordinary word starting
with g" versus "extra glyph g + ordinary word r"; the mixing share π_g is estimated by EM and
compared with the same quantity on line-internal words. Null: 2,000 re-wrappings (words of each
paragraph shifted cyclically, words per line kept), each with full retraining.

| Test | Result | Verdict |
|---|---|---|
| T1 share of extra glyph | **Δπ = 0.199**, bootstrap CI [0.171; 0.228]; null max 0.026, p < 0.0005. Controls: Latin/German/model D ≤ 0.03; planted f = 0.05…0.40 recovered as 0.057…0.397. | **confirmed** |
| T3 does the vertical avoidance sit on the extra glyph? | O/E both unmarked 0.51, mixed 0.40, **both marked 1.29**; p 0.99. Positive control only 17 % → formally undecidable. | not confirmed; points the **other way** |
| T4 direction of the first-glyph sequence | S = 148.5 vs null mean 70.3 (99.5 % 97.0), p < 0.0005; positive control 100 %. | **directed sequence confirmed** |
| T2 (exploration) does the line look normal after removal? | Marked first words drop from 6.00 to 4.98 letters (internal 4.94) and from 3.25 to 2.18 bit/char surprisal (internal 2.21); anomaly rate of all first words 48.0 → 33.1 % (controls −1 to −2 points). | reported only |

Extra-glyph shares by glyph: y 0.39, o 0.29, d 0.28, t 0.23, s 0.15, ch 0.14; **never q** (−0.004),
hardly sh. So about **one line start in five is "one glyph + an ordinary word"**, but the vertical
avoidance sits with the *other* first words. Timm's second-word effect (3.7 % vs 2.1 %) is
independent of the extra glyph.

Exploration (not pre-registered): the direction is more than within-paragraph drift (drift-preserving
nulls: S mean 84–91, 99.5 % 110–118, observed 148); a three-group cycle A = {d, o} → Q = {q} →
Y = {y, ch, sh} → A appears in all three hands (A→Q 208/115, Q→Y 149/78, Y→A 213/169).

## Part 3 – Replication of the cycle on untouched line pairs (pre-registered)

Test statistic C = (N_AQ − N_QA) + (N_QY − N_YQ) + (N_YA − N_AY); null: group of the following line
permuted within Currier language × section, 10,000 runs. Confirmation requires p < 0.005 and all
three edges in cycle direction.

| Test set | pairs (A/Q/Y) | C | null | p | edges (forward / back) | verdict |
|---|---|---|---|---|---|---|
| **K1** pairs ending in a paragraph's last line | 675 (387) | **47** | −5.8 | **< 0.0001** | A→Q 43/28, Q→Y 29/12, Y→A 87/72 | **confirmed** |
| K2 first → second paragraph line | 729 (80) | 2 | −5.9 | 0.094 | – | undecidable (< 150 A/Q/Y pairs) |

Controls for K1: power 82 % with a planted cycle of the observed strength, false alarm 0.4 %.
Per hand, only the edge Q → Y points in cycle direction in every hand; equal strength per scribe is
**not** shown.

## Interpretation

At the left margin two mechanisms coexist: (a) occasionally an extra glyph (y, o, d, t, s) is put
in front of an ordinary word; (b) the choice of the line start depends on the start of the line
above, avoids repeating it and rotates softly in a preferred direction d/o → q → y/ch/sh → d/o. It is
not a strict count (repeats and deviations are frequent). Whether it is a writing rhythm or a
procedure that advances per line (table column, wheel) is not decided by the data. The direction
holds for the **reading** order; some lines may have been written after the line below (bvanheu,
voynich.ninja tid 5943).

## Relation to prior work

| Element | Prior work | What is added here |
|---|---|---|
| Extra glyph at line start (68 % y/o/d/s) | Timm 2014 (no null) | share ≈ 20 % with null and controls; carriers y/o/d/t/s, never q |
| Vertical avoidance, pair preferences, o→q direction | tavie / Stafford, Voynich Day 2024 (percentages, no null); Malta 2026 talk | null model; avoidance limited to first glyph; not carried by the extra glyph |
| Sorted first-glyph order k y d ch o q s sh in k-paragraphs | Anton 2021 (linear, no null) | direction beyond drift; closed cycle; confirmation on untouched pairs. Open contradiction: Anton places ch between d and o, here ch belongs to group Y. |
| First glyph anomalous | JoJo_Jost 2026 (tid 5644); Rozanova & Temerev 2026 (frequency populations) | anomaly reduction rebuilt with controls (−15 vs −1/−2 points) |

## Reproduce

```sh
. tools/env.sh     # KS_ZL, KS_BIB, KS_ALT (study 02 pickles), KS_SKRIPTE (study 03 scripts)
cd studies/04-line-initial-glyphs/scripts
python3 c1d.py     # part 1, first-glyph O/E 0.518 (verified identical on 16 Dec 2026)
python3 m3_t1.py; python3 m4_t3.py; python3 m5_t4.py; python3 m6_t2.py   # part 2 (m1_null.py: 2,000 re-wrappings, long)
python3 k1_kreis.py; python3 k2_kreis_test.py                           # part 3
```

`zz.py` builds the line table, `mcore.py` holds data, re-wrapping, glyph model and mixture.
`*.out` files are console outputs of the original runs. Inline comments are in German.
