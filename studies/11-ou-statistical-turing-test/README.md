# Study 11 – Replication and critique of Ou's "Statistical Turing Test"

**Date:** 29 November 2026 · **Type:** replication + code audit ·
**Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

**Subject:** Ou, Y. (2026), *A Statistical Turing Test for the Voynich Manuscript*, Research Square
preprint, doi:10.21203/rs.3.rs-9755825/v1 (not peer-reviewed); code github.com/yangou2012/voynich_stt.
Eight metrics M1–M8 (Zipf slope, character/word entropy, STTR, word-length distribution, nPMI,
section drift, Currier A/B separability); a generator "passes" a metric within a tolerance.

## Results

### 1. Ou's numbers replicate exactly

- Corpus: Ou's 36,375 tokens / 8,474 types arise only if `<->` (drawing gap) is **deleted** instead
  of read as a word boundary, and `?` is stripped — producing glued artificial words up to 54 glyphs.
  We get 36,374 / 8,473. Clean reading: 36,988 / 8,007.
- Baselines: slope −0.8667, R² 0.9021, H1char 2.1618, H1word 4.2263, STTR 0.54989, nPMI 0.15217 —
  identical to the paper. All 18 generators reproduce with near-identical pass counts and distances
  (e.g. L8b 7/8 · 1.25 in the paper vs 7/8 · 1.30 here).

### 2. Construction errors in the test bench

| Issue | Finding |
|---|---|
| Paper vs code | M1 fitted over all ranks (paper: 1–500); M2/M3 ±0.10 tolerance (paper: KS test); overlapping STTR windows; LSTM 15 epochs (paper 50); "GPT-2" is a 4.9 M-parameter model trained from scratch for 140 steps (paper: GPT-2 small, 117 M, fine-tuned) |
| **"Zipf anomaly" = estimation artefact** | Fitting over all ranks is dominated by hapax points; resampling loses hapaxes and steepens the slope for **any** text (Latin Bible Δ −0.08, Hebrew −0.08, Italian −0.06, German −0.03, Voynich −0.12). On ranks 1–500 the gap vanishes (+0.01 everywhere). Latin Bible has the same slope as Voynich (−0.863 vs −0.867). |
| **M8 (Currier) is inert** | Ou's baseline 62.1 % is not reproducible; the same classifier separates A/B folios at 95.1 %. The code labels front chunks A and back chunks B and only requires a one-sided drop < 5 points, so any stationary model passes. With the correct baseline only L5, L8, L8b, L8d pass. |
| M7 half usable | Detects drift with fixed vocabulary, but uniform L0 and character-Markov O1 pass by accident — contradicting the paper's claim that every stationary generator fails M7. |
| L7 not GPT-2 | With current `transformers` (5.24), `decode()` inserts spaces between characters, the code finds 0 words and falls back to unigram sampling (3/8). Not stably reproducible. |
| L2 not a Cardan grille | Code concatenates frequent n-grams; the described 36×18 table with 6×3 grille does not exist in the code. "Rugg quantitatively refuted" is not supported. |
| **Consequence** | With M1 as defined in the paper (ranks 1–500) and the correct M8 baseline, **L8b passes all 8 metrics.** The headline "no model achieves 8/8" depends on the errors. |

### 3. Our generators (study 03) on the same bench

Clean ZL setting (34,560 tokens): D, D2, E, F, G, G per Currier, D per section reach only **0–2/8**.
They fail on word lengths (KS-D 0.16–0.22; newly identified deficit), character entropy (2.32–2.47 vs
2.08 = the known rigidity gap), word-sequence entropy (D/D2 too predictable) and show no Currier
signal (SD of P(B) 0.07–0.09 vs 0.27). Positive: with the 1–500 slope most of them pass M1. Ou's best
models in turn never reproduce our targets (edge coupling, local copying): no known model satisfies
both benches.

### 4. Follow-up, 16 December 2026: open items closed

German report: [`original-de/ERGEBNIS2_OFFENE_PUNKTE.md`](original-de/ERGEBNIS2_OFFENE_PUNKTE.md).

**a) The paper's KS rule for M2/M3 cannot be applied literally** (`ks_varianten.py`,
`c2_ks_ou_modelle.py`). A one-sample KS test of 30 run values against a single Voynich value always
has D ≥ 0.5 (p < 10⁻⁶), so every model fails, L8b included; Ou cannot have computed it. Three readings:

| Reading | Rule | Outcome |
|---|---|---|
| V0 literal | KS of 30 run values vs point mass at the Voynich value | all 16 models fail M2 and M3 — not a test |
| V1 run range | Voynich value inside the run spread (two-sided empirical p > 0.05) | M3: no model passes (run SD ≈ 0.005 bit) |
| **V2 block KS** | both texts cut into 10 equal blocks, two-sample KS of block values | M2: only the section models L8–L8d pass; M3: only L8b (both corpus settings) |

Voynich's character entropy varies strongly between parts of the text (block SD 0.11–0.14 bit vs
≈ 0.01 for stationary models), so under V2, M2 becomes a test for section heterogeneity. L8b stays at
7/8 (IT) / 6/8 (ZL); the conclusion of section 2 (corrected, L8b passes 8/8) is unchanged.

**b) Word-length fix for generators D and G** (`wortlaenge.py`, `c3_kalibrierung.py`). Cause of the
length deficit found: D/G build a new word from k building blocks drawn independently of k and of
their position, but real blocks are not exchangeable (one-block words average 4.3 glyphs, blocks inside
longer words are shorter). Fix "blueprint" (`PL`): take the number of blocks and each block's length
from a real Voynich word and fill every slot with a block of the same position class and length; a
mutated block keeps position and length. After re-calibration word-length KS-D drops from 0.166 to
0.018 (D) and from 0.204 to 0.039 (G), and **rigidity h2/h1 falls from 0.62–0.64 to 0.58–0.59**
(Voynich 0.569, same function) although rigidity is not part of the fix.

**c) Currier-specific building blocks + both benches at once** (`c4_beide_pruefstaende.py`,
`c5_gemeinsam.py`). A pages are generated from an A inventory, B pages from a B inventory. 30 runs per
model, clean ZL setting; "corrected" = M1 on ranks 1–500, M7 against the equal-block matrix, M8 =
spread of the classifier's P(B); distance = study-03 9-metric distance on the raw stream.

| Model | Ou code rules | Ou corrected | Ou D | 9-metric distance | h2/h1 | length KS-D | SD P(B) |
|---|---|---|---|---|---|---|---|
| Voynich | – | – | – | 0 | 0.569 | 0 | 0.272 |
| D (original) | 1/8 | 1/8 | 3.66 | 9.2 | 0.644 | 0.166 | 0.087 |
| G (original) | 1/8 | 3/8 | 2.72 | 12.2 | 0.619 | 0.204 | 0.074 |
| D_PL (blueprint) | 1/8 | 3/8 | 2.27 | 5.3 | 0.586 | 0.018 | 0.083 |
| G_cur (A/B blocks only) | 1/8 | 2/8 | 2.65 | 10.4 | 0.624 | 0.200 | 0.152 |
| D_PL_cur | 2/8 | 4/8 | 1.89 | **4.3** | 0.589 | 0.023 | 0.230 |
| **G_PL_cur** | 3/8 | **5/8** | 1.65 | 5.1 | 0.586 | 0.058 | 0.225 |
| **D_PL_cur_gem** (calibrated on both benches) | 3/8 | **5/8** | 1.55 | 5.1 | 0.587 | **0.014** | **0.240** |
| H5a (study 12, same runs) | 3/8 | 4/8 | 1.61 | 6.0 | 0.582 | 0.054 | 0.064 |
| H5b (study 12, same runs) | 3/8 | 4/8 | **1.35** | 6.6 | **0.555** | 0.089 | 0.064 |

- Separate block inventories alone produce a Currier signal (SD P(B) 0.07–0.09 → 0.15), with the
  blueprint fix 0.23–0.24 (Voynich 0.27) — without any meaning in the text.
- Best combined result so far: 5/8 on the corrected Ou bench together with a 9-metric distance of
  4.3–5.1. **Still no model and no single run passes all 8.** Missing: STTR and nPMI (G_PL_cur 0.475 /
  0.117 vs 0.515 / 0.147), M2/M3 for D_PL_cur_gem, and M5 everywhere.
- **M5 is practically an equality test at this text length:** the critical KS-D for 2 × 34,560 tokens
  is ≈ 0.0103; D_PL_cur_gem at 0.014 fails (p 0.02). Only L8b, which samples real Voynich words,
  passes (0.004).
- H5b reaches 3/8 here (study 12: 4/8 with 10 runs); its M3 (4.34) sits just outside ±0.10.
- Joint calibration (`c5`) helped D (loss 15.0 → 12.3), not G.
- Interpretation: the length deficit was a construction fault of our generators, not a property of
  Voynich; part of the rigidity gap came from blocks combined too freely; Currier A/B can be produced by
  two block stocks (two writing habits). Next useful step: combine H5's affix table with
  Currier-specific inventories and blueprint lengths.

**d) LSTM with the full 15 epochs** (`run_lstm15.py`, `c6_lstm15.py`, `data/c6_lstm15.json`; Ou's code
settings, resumed from per-epoch checkpoints). Result unchanged in substance: **1/8, D 2.26** (4 epochs:
1/8, D 2.42; Ou: 1/8, D 2.56). Only M8 passes, and only because M8 is inert; with the correct M8 baseline
0/8. Slope −1.09 (Ou −1.11), H1char 1.96 (Ou 1.91), STTR 0.470 (Ou 0.448). Training loss falls to
0.31 nats/glyph (= 0.44 bit), far below Voynich's own conditional character entropy (2.16 bit): the network
memorises the 36k-token text. Its output reproduces the Currier classifier spread (SD P(B) 0.275 vs
0.272) because it replays memorised passages. Under the KS readings M2/M3 fail in every variant.
Ou's statement that the LSTM "fails" therefore holds, but for the trivial reason of over-fitting a tiny
corpus, not because sequence models cannot capture Voynich.

## Reproduce

```bash
source tools/env.sh
cd studies/11-ou-statistical-turing-test/scripts
python3 korpus_it.py && python3 b0_basis.py && python3 b1_ou_modelle.py && python3 b2_unsere.py
python3 p1_zipf_artefakt.py
# follow-up 16 Dec 2026 (needs runs.pkl/slots.pkl from study 02, KS_SKRIPTE)
python3 c2_ks_ou_modelle.py it_ou && python3 c2_ks_ou_modelle.py zl_sauber
for g in D G; do for m in - P PL; do python3 c3_kalibrierung.py $g $m full; done; python3 c3_kalibrierung.py $g PL cur; done
python3 c5_gemeinsam.py G && python3 c5_gemeinsam.py D
python3 c4_beide_pruefstaende.py
OU_TMP=/tmp/voynich-ou python3 run_lstm15.py && OU_TMP=/tmp/voynich-ou python3 c6_lstm15.py   # ~3 h CPU, resumable (OU_CKPT)
```

Needs IT2a (`OU_IT`), ZL (`OU_ZL`), Bible XML (`OU_BIB`); L5 needs `hmmlearn`; the follow-up also needs `runs.pkl`/`slots.pkl` from study 02 and the study-03 and study-12 scripts; neural models (`gen_ou_neural.py`)
optionally need torch/transformers. Ou's PDF is not redistributed. Inline comments are in German (follow-up scripts c2–c5, `wortlaenge.py`, `ks_varianten.py` in English).

## Status

**Candidate for publication** (strongest novelty in this repository), **not peer-reviewed**. The
replication and the code audit refer to the preprint version v1 and the public repository as of
29 November 2026. See `docs/PUBLICATION-STATUS.md`.
