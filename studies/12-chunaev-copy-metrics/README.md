# Study 12 – Copy generators against Chunaev's copy metrics

**Date:** 15–16 December 2026 · **Type:** re-implementation + model comparison ·
**Original reports (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md),
[`original-de/ERGEBNIS2_FOLGETESTS.md`](original-de/ERGEBNIS2_FOLGETESTS.md) (follow-up tests),
[`original-de/ERGEBNIS3_NAIBBE_H3.md`](original-de/ERGEBNIS3_NAIBBE_H3.md) (Naibbe re-implementation, model H3)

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
by these metrics. The Naibbe cipher is tested directly in T4.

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
0.64 vs 0.57, like every generator). On Ou's bench H scores 1/8 (same gaps as G). Drift is added in T5.

**T4 – Naibbe cipher, re-implemented** (`naibbe.py`, `naibbe_tabellen.json`, `run_naibbe.py`;
`data/t4_naibbe.json`). Tables 1–4 and the procedure of section 2 of Greshko (2026, CC BY 4.0):
plaintext stripped to 23 letters (our mapping j→i, k→c, w→u), standard two-dice respacing
(47.2 % unigrams / 52.8 % bigrams), one table per letter drawn by card (52-card 20/8/8/8/4/4,
78-card 28/14/11/11/7/7), unigram → word, bigram → prefix + suffix, bigram ciphertexts that equal a
unigram word are redrawn. Check: the table entries of Greshko's worked example match (A prefix β1
<yt>, R suffix β3 <eeor>, M unigram α <qokar>); ~4,470 types per 20,000 tokens (paper: "often 4,500
or more"). Plaintexts: Latin and Italian Bible, 52- and 78-card decks, 2 seeds each, 36,825 tokens.

| | exact | edit | gain | half-life | Δgain (local) | 9-metric distance |
|---|---|---|---|---|---|---|
| Voynich | 0.400 | 0.381 | 3.13 | 236 | **0.49** | 0 |
| Naibbe (8 runs) | 0.35–0.37 | 0.32–0.34 | 2.5–2.7 | 500 | **−0.03 … 0.07** | 16.9–18.0 |
| Chunaev's Naibbe (Pliny) | 0.429 | 0.309 | 3.16 | 500 | surrogates reach it 29–128/199 | – |

- Naibbe nearly matches the edit mass but has **no local repetition** (shuffled = original),
  confirming Chunaev's surrogate result with an independent re-implementation.
- It misses short variant echoes (local ±1 variants 0.99 vs 1.58 × shuffle), **edge coupling**
  (word end → next word start 0.004 vs 0.143 bit) and the hapax share (0.51 vs 0.70).
- **But Naibbe matches the rigidity** h2/h1 (0.542 vs Voynich 0.569) and the variant density
  (0.127 vs 0.151), which none of our generators reach (0.60–0.65). The reason is its fixed, small
  prefix/suffix inventory built on a slot grammar. This points to the source of rigidity (study 02,
  finding A4): a fixed affix inventory, not copying.
- On local repetition Voynich lies between Naibbe (≈ 0) and languages / word codes (≥ 1.0).

**T5 – Model H3: H plus vocabulary drift** (`genh.py` parameters `p_sec`, `p_rec`, `L_rec`, `sec_key`;
`h_suche.py` with `H_DRIFT=1`; `ou_h.py` with `OUH_PAR`; `data/t5_*.json`). The source word for reuse
or variation is drawn with probability p_sec from the current section (quire Q or hand H), with
p_rec from the most recent L_rec tokens, otherwise globally. 36 random configurations around the best
H point.

- Quire beats hand as section key in every top configuration (consistent with finding A8).
- 9-metric distance 8.7–8.9 (H 10.8, D 7.8); Chunaev distance 10.3–12 (H 10.7). The half-life stays
  at the 500 bound: drift is much slower than Chunaev's 250-token window, so Voynich's 236 comes from
  something else.

| Model (10 runs on Ou's bench) | passed | D | M2 rigidity | word-length KS | M7/M8 |
|---|---|---|---|---|---|
| Voynich | – | – | 2.08 | – | – |
| **H3a** (p_sec 0.9, p_rec 0.5, L_rec 3000, quire) | **2/8** | **2.04** | 2.44 | 0.20 | no |
| H3b (p_sec 0.6, p_rec 0.2, L_rec 1000, quire) | 1/8 | 2.54 | 2.44 | 0.20 | no |
| H (no drift) | 1/8 | 3.32 | 2.42 | 0.20 | no |
| D–G (study 11) | 0–2/8 | 2.51–3.82 | 2.33–2.47 | 0.16–0.22 | no |

H3a is our best generator on Ou's bench so far (smallest D). Still unsolved: word lengths, rigidity,
section/Currier signal (M7/M8), line end. T6 builds the words from a fixed prefix × suffix table.

**T6 – Model H4: H3 with a fixed prefix × suffix table** (`genh4.py`, `h4_suche.py`, `ou_h.py` with
`OUH_GEN=h4`; `data/t6_*.json`). H3 unchanged except word building: a new word is a whole table word
(probability p_uni) or prefix + suffix drawn from a fixed table, chosen among k_fit candidates by the
boundary rule; a variant replaces one half (prefix or suffix) from the table, or with p_glyph mutates a
glyph as in H. Two inventories: **naibbe** = all six Naibbe tables (138 prefixes, 138 suffixes, 137
whole words; weights = Latin letter frequency × 52-card deck), external and not fitted to Voynich;
**voy** = Voynich types split into prefix|suffix by frequency, top K each (fitted, an upper bound only).
32 random configurations, then the best 3 per inventory plus a k_cand = 4 variant × 3 seeds.

| Model (mean of 3 seeds) | rigidity r | hapax | edge MI | word length | 9-metric | exact | edit | Δgain | line start/end | Chunaev distance |
|---|---|---|---|---|---|---|---|---|---|---|
| Voynich | 0.569 | 0.696 | 0.143 | 4.77 | 0 | 0.400 | 0.381 | 0.49 | −0.128/−0.152 | 0 |
| H3a | 0.63 | 0.60 | 0.15 | 4.5 | 8.7–10 | – | – | – | – | 10.3–11 |
| **H4a** (naibbe, k_cand 4) | **0.544** | 0.537 | 0.095 | 5.39 | 10.3 | **0.393** | **0.363** | **0.51** | −0.080/−0.073 | **6.4** |
| H4a, k_cand 2 | 0.549 | 0.532 | 0.063 | 5.51 | 11.8 | 0.386 | 0.338 | 0.46 | −0.076/−0.074 | 7.6 |
| H4v (voy, K 300) | 0.598 | 0.556 | 0.065 | 4.52 | 15.0 | 0.388 | 0.388 | 0.52 | −0.093/−0.060 | 7.5 |

H4a parameters: H3a drift (p_sec 0.9, p_rec 0.5, L_rec 3000, quire), v_near 0.1, p_new 0.3, m_mut 0.1,
k_cand 4, alpha 1, p_glyph 0.6, k_fit 16, p_uni 0.47.

| Model (10 runs on Ou's bench) | passed | D | M2 rigidity | word-length KS | Zipf slope |
|---|---|---|---|---|---|
| Voynich | – | – | 2.08 | – | – |
| H3a | 2/8 (M1, M4) | 2.04 | 2.44 | 0.20 | −0.89 |
| **H4a** | 1/8 (M2) | **1.52** | **2.09** | **0.085** | −1.05 |
| H4v | 1/8 (M1) | 2.31 | 2.26 | 0.20 | −1.01 |

- **A fixed affix table produces the rigidity.** With the external Naibbe inventory, H4a reaches
  r 0.544 and Ou's M2 2.09 (Voynich 2.08); every earlier generator of ours stayed at 0.61–0.65
  (M2 2.33–2.47).
- Best Chunaev distance so far (6.4 vs 10.3 for H3, 27–33 for D–G) and smallest profile distance on
  Ou's bench (D 1.52); the word-length KS halves (0.085). Pass count is only 1/8, because the Zipf
  slope becomes too steep (−1.05) and M4 is lost.
- Cost: too few hapax (0.54 vs 0.70), weaker boundary coupling (0.095 vs 0.143), words too long
  (5.4 vs 4.8; Naibbe's parts are long), line end still too weak; the 9-metric distance is therefore
  not better than H3.
- The inventory fitted to Voynich (voy) is **not** better than Naibbe's. Rigidity depends on the
  construction (few fixed parts, freely combined), not on Voynich's exact affixes.
- Still open: hapax and word length (a table with shorter parts and a long tail of rare parts),
  boundary coupling, Zipf slope, line end, section signal (M7/M8).

**T7 – Model H5: H4 with short parts, a long tail and a stronger boundary rule** (`genh4.py`
parameters `lam`, `n_tail`, `tail_mass`, `beta`; `h5_sieb.py`, `h5_suche.py`; `data/t7_*.json`).
Naibbe inventory as in H4a, plus: a length weight exp(−lam × glyphs) on all table parts; a **long
tail** of n_tail extra rare prefixes and suffixes, generated once and then fixed (draw a table part,
swap or drop one glyph; weights ~ 1/rank, total share tail_mass); and an exponent beta on the boundary
rule, also for reuse. Coarse screen of 300 random points on the nine metrics only, then the best 8
points fully measured with 3 **new** seeds each; the two best on Ou's bench (10 runs). Parameters were
not selected on Ou's metrics.

| Model (mean of 3 new seeds) | rigidity r | hapax | edge MI | word length | types | 9-metric | exact | edit | Δgain | line start/end | Chunaev distance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Voynich | 0.569 | 0.696 | 0.143 | 4.77 | 7,452 | 0 | 0.400 | 0.381 | 0.49 | −0.128/−0.152 | 0 |
| H4a | 0.544 | 0.537 | 0.095 | 5.39 | 5,643 | 10.3 | 0.393 | 0.363 | 0.51 | −0.080/−0.073 | 6.4 |
| **H5a** | 0.582 | 0.587 | 0.123 | **4.89** | 7,156 | **5.6** | 0.364 | 0.362 | 0.39 | −0.088/−0.057 | 9.2 |
| **H5b** | **0.557** | 0.584 | 0.172 | 5.41 | 7,276 | 6.7 | 0.356 | 0.360 | 0.59 | −0.088/−0.057 | 9.3 |

H5a: v_near 0.2, p_new 0.5, k_cand 4, p_glyph 0.6, p_uni 0.6, lam 0.3, n_tail 1000, tail_mass 0.1,
beta 1. H5b: v_near 0.2, p_new 0.4, k_cand 2, p_glyph 0.6, p_uni 0.6, lam 0, n_tail 300, tail_mass 0.1,
beta 3. Everything else as H4a.

| Model (10 runs on Ou's bench) | passed | D | M2 rigidity | word-length KS | Zipf slope |
|---|---|---|---|---|---|
| Voynich | – | – | 2.08 | – | – |
| H3a | 2/8 (M1, M4) | 2.04 | 2.44 | 0.20 | −0.89 |
| H4a | 1/8 (M2) | 1.52 | 2.09 | 0.085 | −1.05 |
| H5a | 3/8 (M1, M3, M4) | 1.60 | 2.22 | **0.052** | −0.93 |
| **H5b** | **4/8 (M1–M4)** | **1.32** | **2.11** | 0.083 | −0.94 |

For comparison, Ou's own model list in our replication (study 11): best profile L3 O5 with 3/8 and
D 1.10; most passes L8 with 5/8 and D 2.65.

- **Best 9-metric distance of all our generators**: 5.6 (H5a) on new seeds; D had 7.8. Word length,
  type count and edge coupling are now on target while rigidity stays matched (0.56–0.58).
- **Ou's bench: 4/8 with D 1.32** (H5b); our previous best was 2/8.
- What helped: the long tail and glyph variation raise hapax and type count and flatten Zipf; the
  length weight fixes word length; beta 2–3 restores edge coupling. A small tail (10 % of the mass)
  is enough.
- The Chunaev distance is somewhat worse than H4a (9.2 vs 6.4): half-life back at the 500 bound, line
  end weak (−0.057 vs −0.152), exact mass slightly low. H4a and H5 do not hit the same things at once.
- Still open: hapax (0.59 vs 0.70), word-length KS (narrow fail), line end, half-life 236, M6,
  section/Currier signal (M7/M8).
- H5 is a content-free generator. It shows that weak long-range reuse + variant echoes + drift per
  quire + a fixed affix table with a rare tail accounts for most word statistics. That is neither proof
  of meaninglessness nor a decipherment route. Caveats: selection among 300 points with 3 seeds each;
  the tail is built with the slot grammar of study 02 and thus leans on Voynich's glyph classes.

## Interpretation

Local copy models (D–G, probably also Timm's) start at the wrong end. Voynich needs a **dense,
variant-rich vocabulary with weak, long-range repetition** and **own word forms at line edges**, not
strong near copying. The published Naibbe cipher errs the other way (no local repetition, no edge
coupling) but shows where rigidity comes from: a fixed affix inventory. Voynich sits between the two:
model H4 (T6) combines weak long-range reuse, variant echoes and a fixed affix table and gets closer on
Chunaev's metrics than anything before; H5 (T7) adds a rare tail of parts and reaches our best 9-metric
distance (5.6) and 4/8 on Ou's bench. Hapax, line end and the section signal remain open.

## Reproduce

```bash
source tools/env.sh
cd studies/12-chunaev-copy-metrics/scripts
python3 run_ct.py    # run 1: models vs Voynich  → data/c1_original.json
python3 run_ct2.py   # run 2: shuffle control    → data/c2_gemischt.json
python3 zr.py        # T1 line edge             (ZR_OUT)
python3 hom.py       # T3 homophonic word codes (HOM_OUT)
python3 h_suche.py   # T2 model H search (H_STAGE, H_N, H_OUT); ou_h.py runs H on Ou's bench
python3 run_naibbe.py               # T4 Naibbe re-implementation (NB_OUT)
H_DRIFT=1 python3 h_suche.py        # T5 model H3 search; OUH_PAR='{...}' python3 ou_h.py for Ou
python3 h4_suche.py                 # T6 model H4 search (H_STAGE, H_N, H_OUT); OUH_GEN=h4 OUH_PAR='{...}' python3 ou_h.py
python3 h5_sieb.py && python3 h5_suche.py   # T7 model H5: coarse screen (H5_SIEB, H_N), then full measurement (H5_TOP, H_OUT)
```

Needs `KS_ALT` (runs.pkl/slots.pkl from study 02), `KS_ZL`, `KS_BIB`; T2/T5/T6/T7 also `KS_SKRIPTE` (study 03) and, for `ou_h.py`, `OU_ZL` and study 11. Inline comments are in German.

## Limits

Re-implementation, not Chunaev's code; one window, one bigram order; languages = Bible; hand and
topic not computed; no significance tests beyond 5 seeds/shuffles (edit scatter ±0.01). Naibbe is our
re-implementation from the paper (supplementary code not used); plaintexts are Bible texts, not
Greshko's Dante/Pliny/Grosseteste mix; the letter mapping j/k/w is our choice. Ou's bench needs
`scipy` and `scikit-learn`.

## Status

**Preliminary**, not peer-reviewed. Possible short note/forum contribution after full review.
