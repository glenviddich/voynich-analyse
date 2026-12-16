# Study 12 – Copy generators against Chunaev's copy metrics

**Date:** 15–16 December 2026 · **Type:** re-implementation + model comparison ·
**Original reports (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md),
[`original-de/ERGEBNIS2_FOLGETESTS.md`](original-de/ERGEBNIS2_FOLGETESTS.md) (follow-up tests)

**Subject:** Chunaev (2026), arXiv 2612.21159 — a probabilistic model that explains each token as a
mixture of a background character bigram and copies (exact or edited) of earlier tokens. Code not
published; re-implemented from the formulas (sections 3–4) and tables 4/5.

## Method

- Per token S_t = (1−π)·P_bg + π·Σ_j κ(t−j)·φ_r(j,t): character bigram (add-0.25), backward window
  W = 250 tokens, candidate filters (edit distance 3, block length 6, Jaccard 0.15), exponential
  distance kernel with half-life prior around 50, EM 30 rounds, pruning after round 15.
  Simplified: ε terms omitted, fixed W, one pruning step.
- Train on first 80 %, measure on last 20 %. Voynich = ZL paragraph text (36,825 words); 13 Bible
  languages of equal length; models D, D2, E, F, G, G_Currier (study 03), 5 seeds each, laid onto
  Voynich's pages and lines.
- Calibration against Chunaev: exact 0.400 vs 0.396, edit 0.381 vs 0.347, gain 3.13 vs 3.03 nats,
  half-life 236 vs 323, line start/end −0.128/−0.152 vs −0.122/−0.162 → close enough.
- Control: global word shuffle (destroys local copying, keeps vocabulary).

## Results

| Text | exact | edit | gain | half-life | line edge start/end |
|---|---|---|---|---|---|
| **Voynich** | 0.400 | **0.381** | 3.13 | **236** | **−0.13 / −0.15** |
| D … G_Currier | 0.42–0.58 | 0.15–0.25 | 3.3–4.7 | 42–60 | ≈ 0 |
| 13 languages | 0.37–0.74 | 0.03–0.13 | 4.3–5.9 | 93–163 | – |

**All our copy generators fail:** too little edit mass, far too short-ranged (half-life 42–60 vs 236
tokens), no line-edge effect.

| Shuffle control | Voynich | Languages | D / D2 | F |
|---|---|---|---|---|
| edit original → shuffled | 0.381 → **0.417** | ≈ equal | ≈ equal | ≈ equal |
| Δgain (= local part) | **0.49** | 1.06–2.82 | 3.05 / 2.88 | 0.52 |
| line edge after shuffle | **−0.14 / −0.15** (unchanged) | – | – | – |

New findings (not in Chunaev's paper, checked against the full text on 16 Dec 2026):

1. **The 34.7 % "edited copies" are not local copying.** Shuffled Voynich text has slightly *more*
   edit mass. The quantity measures how densely the vocabulary is packed with one-block variants
   (daiin/aiin/dain …). Only the exact share (+0.06) and the gain (+0.49 nats) are local.
2. **Voynich repeats locally less than any of the 13 languages** (Δgain 0.49 vs ≥ 1.06; caveat: Bible
   texts, different genre).
3. **The line-edge effect is a property of word forms, not of copying.** Copy mass computed on
   shuffled text and mapped back to the original positions reproduces it (−0.14/−0.15). Words at line
   edges are simply harder to derive from any other word (see study 04: ~20 % of line starts carry an
   extra glyph). Chunaev's reading "copying drops at line edges" is not supported.

Chunaev himself notes that his surrogate tests only concern the total gain (sec. 5.6.1) and lists
"exact-copy-only vs exact-plus-edit" as future work; point 1 is hinted at qualitatively there but not
quantified.

## Follow-up tests (16 December 2026)

**T1 – Where does the line-edge effect come from?** (`zr.py`, `data/t1_zeilenrand.json`)
Copy mass per token, edge minus mid-line, stratified by word frequency (1×, 2–3×, 4–10×, 11–50×,
> 50×): line start −0.106 raw → **−0.011 within frequency classes**; line end −0.152 → −0.054. Line
starts carry twice as many hapax (21 % vs 11 %) and fewer very frequent words. Line-start words whose
remainder after the first glyph is a frequent internal word show no deficit (+0.045); cutting that
extra glyph moves the start effect from −0.128 to −0.087 (control: no change). Line ends: 15 % end in
-m (mid-line 1 %), 23 % hapax. **The line-edge effect = rare/own word forms at the edge**; the extra
glyph of study 04 explains about a third of it at line start.

**T3 – Word codes with k homophones** (`hom.py`, `data/t3_homophone.json`). Latin Bible, each Latin
word mapped rank-faithfully to k Voynich word forms, one drawn per occurrence:

| k | types | exact | edit | Δgain (local) |
|---|---|---|---|---|
| 1 | 7,885 | 0.517 | 0.211 | 1.18 |
| 4 | 12,843 | 0.302 | 0.250 | 0.82 |
| 16 | 18,657 | 0.129 | 0.204 | 0.40 |
| **Voynich** | **7,452** | **0.400** | **0.381** | **0.49** |

Voynich's weak locality is only reached at 8–16 homophones, and then with twice the vocabulary and
half the exact copy mass; no k matches all three. **Simple and homophonic word codes are ruled out**
by these metrics. The Naibbe code itself could not be downloaded automatically; from Chunaev's table
it shows practically no locality, i.e. less than Voynich.

**T2 – Model H** (`genh.py`, `h_suche.py`, `ou_h.py`; `data/t2_*.json`). Vocabulary grows by
modifying a *globally* drawn word, reuse by frequency, short **variant echoes** (variant of one of the
last 10 words, never an exact copy), D's boundary rule, extra glyph at line start, gallows at
paragraph start, -m/rare forms at line end. Best point over 48 configurations × 3 seeds:

| | exact | edit | half-life | Δgain | line start | line end | Chunaev distance | 9-metric distance |
|---|---|---|---|---|---|---|---|---|
| Voynich | 0.400 | 0.381 | 236 | 0.49 | −0.128 | −0.152 | 0 | 0 |
| **H** | 0.337 | 0.331 | 500 | **0.55** | **−0.107** | −0.044 | **10.7** | 10.8 |
| D | 0.453 | 0.230 | 42 | 3.05 | 0.00 | 0.00 | ~33 | 7.8 |
| G | 0.518 | 0.222 | 59 | 1.80 | 0.00 | 0.00 | ~27 | 10.6 |

H matches locality and line start and nearly the edit mass, cutting the Chunaev distance to a third.
Still open: line end, half-life (no slow vocabulary drift across pages/sections), rigidity (h2/h1
0.64 vs 0.57, like every generator). On Ou's bench H scores 1/8 (same gaps as G). Work on H may
continue (next: slow vocabulary drift per section/hand).

## Interpretation

Local copy models (D–G, probably also Timm's) start at the wrong end. Voynich needs a **dense,
variant-rich vocabulary with weak, long-range repetition** and **own word forms at line edges**, not
strong near copying.

## Reproduce

```bash
source tools/env.sh
cd studies/12-chunaev-copy-metrics/scripts
python3 run_ct.py    # run 1: models vs Voynich  → data/c1_original.json
python3 run_ct2.py   # run 2: shuffle control    → data/c2_gemischt.json
python3 zr.py        # T1 line edge             (ZR_OUT)
python3 hom.py       # T3 homophonic word codes (HOM_OUT)
python3 h_suche.py   # T2 model H search (H_STAGE, H_N, H_OUT); ou_h.py runs H on Ou's bench
```

Needs `KS_ALT` (runs.pkl/slots.pkl from study 02), `KS_ZL`, `KS_BIB`; T2 also `KS_SKRIPTE` (study 03) and, for `ou_h.py`, `OU_ZL` and study 11. Inline comments are in German.

## Limits

Re-implementation, not Chunaev's code; one window, one bigram order; languages = Bible; hand and
topic not computed; no significance tests beyond 5 seeds/shuffles (edit scatter ±0.01).

## Status

**Preliminary**, not peer-reviewed. Possible short note/forum contribution after full review.
