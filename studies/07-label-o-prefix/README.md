# Study 07 – Does the o-prefix of labels mark something?

**Date:** 24 November 2026 · **Type:** pre-registered (`original-de/PLAN.md`), run once ·
**Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

## Question

Study 06 found that labels behave like "o/ot/ok + word". Three pre-registered predictions:

- **P1 stem echo:** a label stem recurs, with another prefix, in the text of its own page/paragraph.
- **P2 conditions in running text:** what does o- depend on in running text — the preceding word
  ("joint"), line position, page/topic, or layout?
- **P3 prediction:** does running text of the same hand predict the label o-rate?

## Method

ZL 3b, seed 20261124, 2,000 permutations, threshold per part 0.0025. Word split into prefix
(qot/qok/qo/ot/ok/o/none) + stem; stems < 3 glyphs excluded. P2: logistic models (own IRLS) with
deviance reduction per factor, df-corrected; positive controls with deterministic and noisy planted
rules on a Latin Bible text in Voynich's line grid; negative control with model D text. P3: logit
model fitted on running text of the same hand, stem effects ridge-shrunk toward the stem's initial
class, bootstrap over stems.

## Results

| Part | Result | Verdict |
|---|---|---|
| S0 recomputation | zodiac o-initial 76.6 %, pharma 52.6 % (≤ 0.4 points off study 06) | passed |
| P1 zodiac, label ↔ ring text of same page | 38 hits vs 37.6 with pages swapped, p 0.50; detection 100 % | **no** |
| P1 pharma, label ↔ paragraph of own row | 10 vs 11.0, p 0.65; detection only 33.5 % | undecidable |
| P2 hand 1 (41 stems, 3,998 tokens) | joint 4.5 %, position 0.6 %, page 7.5 %, layout 1.1 % (all p 0.0005) | no pure case |
| P2 negative control (model D) | page factor fires in 100 % of runs (≤ 5 % allowed) | page effect = local clustering, not content |
| P2 without line starts | joint effect unchanged (4.6 %, p 0.0005) | joint is genuine, not a hidden line-start effect |
| **P3 pharma (confirmatory)** | real 52.6 % vs predicted 28.3 % (as line start, 99.5 % bound 33.3) | **confirmed: o- is label-specific** |
| P3 zodiac (descriptive) | real 76.6 % vs 61.1 % (bound 67.2) | above bound |

Exploratory:
- Every label type attached to a figure or object has 52–77 % o-initial (2–3× the running text of its
  hand); free-standing words (L0) have 21 %.
- In running text, o- alternates with qo- and the bare form depending on the end of the previous word
  (after -o only 12.6 % o-; after -y 21.5 % o- plus 25.9 % q-forms), consistent with Smith & Ponzi.
- Label stems are "prefix-friendly": in running text they carry more distinct prefixes than equally
  frequent non-label stems (zodiac 1.94 vs 1.51, pharma 2.24 vs 1.79).
- The o[tk]…al pattern reported in a preprint (12.7 % of zodiac labels vs 0 % stars) does not
  reproduce on ZL 3b (5.0 % vs 1.3 %).

## Interpretation

In running text o- is a joining phenomenon (depends on the previous word), plus local clustering.
Labels have no previous word and still carry far more o- than even line starts. This fits best with
**"o- marks the mode 'caption at a figure'" (or a writing convention for it)**, not with names that
recur in the text. A meaning such as an article is not shown.

## Deviations from the plan

P1 pharma positive control weaker than planned (33.5 %) → "undecidable"; P2 implant strength was not
fixed in the plan (deterministic main + noisy sensitivity); first P2 control run hit a 30-minute time
limit, remainder recomputed with its own seed (`p2_kontrollen_rest.py`); P3 used all stems with ridge
shrinkage; hand 4 descriptive only (abort rule 2).

## Reproduce

```bash
source tools/env.sh
cd studies/07-label-o-prefix/scripts
python3 s0_nachrechnen.py && python3 p1_stammecho.py && python3 p2_voynich.py && python3 p3_vorhersage.py
```

`p2_kontrollen.py` needs the Latin Bible XML (`OP_LAT`, fetched by `tools/fetch_data.sh`). Shared
code in `ocommon.py`, `p2core.py`. Results in `data/*.json`. Inline comments are in German.

## Status

Internal study, not peer-reviewed. Related public discussions exist (voynich.ninja threads on label
prefixes; Pelling's article hypothesis); see `docs/LITERATURE.md`.
