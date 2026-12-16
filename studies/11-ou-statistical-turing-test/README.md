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

## Reproduce

```bash
source tools/env.sh
cd studies/11-ou-statistical-turing-test/scripts
python3 korpus_it.py && python3 b0_basis.py && python3 b1_ou_modelle.py && python3 b2_unsere.py
python3 p1_zipf_artefakt.py
```

Needs IT2a (`OU_IT`), ZL (`OU_ZL`), Bible XML (`OU_BIB`); neural models (`gen_ou_neural.py`)
optionally need torch/transformers. Ou's PDF is not redistributed. Inline comments are in German.

## Status

**Candidate for publication** (strongest novelty in this repository), **not peer-reviewed**. The
replication and the code audit refer to the preprint version v1 and the public repository as of
29 November 2026. See `docs/PUBLICATION-STATUS.md`.
