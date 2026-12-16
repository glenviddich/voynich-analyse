# Study 06 – Labels versus images (pharmaceutical, zodiac, biological, rosettes)

**Date:** 24 November 2026 · **Type:** pre-registered (`original-de/TESTPLAN.md`), run once; deviations
listed below · **Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md) ·
**Coding manuals:** [`original-de/KODIERBUCH_PHARMA.md`](original-de/KODIERBUCH_PHARMA.md),
[`original-de/KODIERBUCH_TIERKREIS.md`](original-de/KODIERBUCH_TIERKREIS.md)

## Question

Do the short labels next to drawn objects (jars, plant parts, zodiac nymphs, stars, tubes) refer to
what they are drawn next to (camp N, "label = name of the thing"), or are they ordinary running-text
words placed alone (camp R)? Background: Zandbergen's observation that labels are statistically
unlike running text.

## Method

- Text ZL 3b, cross-check RF1b; seed 20261124. Label classes: Lz zodiac (n 299), Lf plant part (194),
  Lc jar (40), Ls stars (76), Ln biological nymphs (63), Lt biological tubes (47), L0 other single
  words (160), fRos rosette words (137).
- **M1 draw models:** 1,000 samples from non-label text of the same hand (token, type, mixture,
  paragraph-first, line-first, line-last, without q, model D); six metrics (hapax share, weighted top
  word, top-50 share, o-initial share, attested in running text, length).
- **M1b:** can a classifier tell jar labels from plant-part labels (AUC, 5,000-permutation null)?
- **M2:** label echo — does a label recur in "its" paragraph/page more often than elsewhere?
- **M3:** image feature × label form (initial/final families), permutation null stratified by page,
  max-z statistic; features admitted only if inter-coder κ ≥ 0.7.
- Positive controls (planted effects at 70 % fidelity) define detection power; a "no" verdict needs
  ≥ 90 % detection at the minimum effect. Significance threshold p < 0.005.
- Image coding: two blind coders for pharma (independent Claude instances, scans + manual only);
  zodiac: one blind scan coder against Stolfi's tables. **All coders are AI models; errors are
  probably correlated, κ is if anything too high.**

## Results

| Test | Statistic | p | Detection at min. effect | Verdict |
|---|---|---|---|---|
| M1 zodiac labels vs best position model | hapax 79.6 % vs 65.6 % (band 59.5–71.6) | < 0.001 | – | **position models rejected**; gap = o-initial (77 % vs ≤ 38 %) |
| M1b pharma jar vs plant-part labels | AUC 0.642 | 0.029 | 97 % | **no** |
| M1b bio nymph vs tube labels | AUC 0.512 | 0.37 | 26 % | undecidable |
| M2a pharma label in own paragraph | 4 own vs 9.8 foreign (exact); 43 vs 37.5 (loose) | 0.95 / 0.15 | 93 % | **no** |
| M3a zodiac image feature vs label | no feature admitted (κ 0.13–0.39) | – | – | undecidable |
| M3b pharma plant part / position vs label | max z 1.46 | 0.61 | 99.5 % / 96.5 % | **no** |

Further (exploratory): no page reference of bio labels (M2b); labels not enriched among paragraph
first words (M2c); a herbal↔pharma plant pair does not share its label (M2d, 0 exact hits at 0.12
expected); no calendar crib in the twelve-fold circles of f67r1/f67r2 (M4); bio-quire pages with the
same image type are slightly more similar in text (p ≈ 0.02, hint only, one coder, confounded with
bifolio, M5); rosette words behave like labels, not like L0 single words (M6).

**Follow-up (exploratory, same day): labels = o-prefix + word?** Drawing a word without o-/q-initial
from the same hand and prepending o/ot/ok in the observed distribution (model B2) matches **all six
metrics** in both the zodiac (token draw) and the pharma section (mixture λ 0.6) — the first model
to do so. Caveat: the prefix distribution and λ are fitted from the data, so the o-initial share is
not independently matched. The stripped stems are rarer than normal text words (54–56 % attested in
other hands vs 77–78 % for random words).

## Interpretation

No image reference of the labels was found wherever the test had enough power. Labels are not a
simple excerpt of running text either: they behave like **their own, formulaically built word class
(o/ot/ok + a word, often a rare one) with no detectable link to the drawn object.** The zodiac case
remains open because no image feature passed admission (followed up in study 08). The o-prefix is
studied further in study 07.

## Deviations from the plan (all documented in the original report)

1. The M0 abort rule fired formally (16 instead of 13 shared types zodiac/pharma); the same parser on
   RF1b reproduces Zandbergen's numbers, so the difference is the transliteration, not the parser.
2. The pharma second coding was done by AI coders because no published coding exists.
3. The M3 omnibus statistic was changed from min-p to max-z (min-p could not reach p < 0.005 with
   400 permutations).
4. Positive controls for M3 plant into existing initial/final classes, not a new artificial class.

## Reproduce

```bash
source tools/env.sh            # from repository root
cd studies/06-labels-versus-images/scripts
BL_ZL=$BL_ZL python3 m0.py     # inventory; then m1.py … m6.py, m1o.py, m1o_stamm.py
```

`m1.py` additionally needs `KS_ALT` (folder with `runs.pkl`/`slots.pkl` from study 02 `s1.py`,
`s2.py`) and `KS_ZL`. `zod_tab.py` needs Stolfi's zodiac tables (`BL_STOLFI`), which are **not
redistributed**; see `docs/DATA.md`. Image codings and frozen hashes are in `data/`. The folder
`text/` holds a small parser variant used for the M0 cross-check. Inline comments are in German.

## Status

Exploratory/pre-registered internal study, not peer-reviewed. The finding "labels form their own word
class" overlaps with published work (Schwartz 2026, Zandbergen); see `docs/PUBLICATION-STATUS.md`.
