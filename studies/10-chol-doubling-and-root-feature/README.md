# Study 10 – "chol chol" doubling and the chol ↔ root link

**Date:** 24 November 2026 · **Type:** pre-registered (`original-de/PLAN.md`), run once ·
**Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

## Questions

- **S1:** Is the immediate doubling of chol-family words (chol, chor, shol, shor, cheol, sheol) more
  frequent than their page density predicts?
- **S2:** Is the excess doubling linked to a plant type?
- **S3:** Third and final test of the earlier finding "chol-family words are rarer on pages with an
  unusual root" (October survey, p ≈ 0.01–0.02), with a final decision rule.

## Method

ZL 3b, cross-check IT2a; seed 20261124. S1: null = words shuffled within page (5,000 permutations);
negative control: model D on the same line structure (100 runs), with "family" = D types at the same
frequency ranks. Second image coding B by a blind Claude coder (123 pages, SHA-256 frozen); features
admitted at κ ≥ 0.7 (or Spearman). S2/S3: permutation of feature rows within quire, 5,000×, positive
controls with planted effects. Brindley's independent visual scores used as an external check (not
redistributed).

## Results

| Test | Result | Verdict |
|---|---|---|
| S0 inventory | 43 clean doubling events on 31 pages; all 32 herbal cases are Currier A; IT2a confirms 37 of 43 | continue |
| S1 in-line doubling | chol family 32 observed vs 10.4 expected (**×3.07**, p 0.0002); vertical 14 vs 11.8 (n.s.); daiin avoids doubling (×0.34) | above page density |
| S1 negative control (model D) | ratio ≥ 1.5 in **65 %** of runs (allowed 5 %); max 2.39 | **explainable by local copying**; Voynich (3.07) is above all 100 D runs |
| Feature admission | alien root κ 0.81, several leaf types 0.63 (Spearman-admitted rank feature: parts 0.76), flower/fruit 0.94; Brindley vs ours κ 0.18–0.21 | root admitted |
| S2 doubling × plant type | omnibus p 0.60; root: detection 87 % at rate ratio 3 | root **no**; leaf/flower undecidable |
| **S3 chol ↔ alien root** | 5.87 vs 8.63 per 100 words (−32 %), **p 0.0028**, 82 consensus pages; positive control 100 % at −20 % | **confirmed** |

Sensitivity (does not change the verdict): coder A only p 0.0016, coder B only p 0.0066; old
"emphasised root" codings (Claude Oct. p 0.028, Kimi p 0.036).

## Interpretation

Doubling is real beyond page density but a pure copy generator reaches the same threshold, so it
needs no separate mechanism. The chol ↔ root link passed its final test (p < 0.005). **Caveats:** same
pages as in October (a more reliable coding, not a replication on new pages); both new coders are
Claude; no human coder yet; Brindley's image model disagrees with us and cannot serve as a check.

## Reproduce

```bash
source tools/env.sh
cd studies/10-chol-doubling-and-root-feature/scripts
python3 s0_bestand.py && python3 s1_haeufigkeit.py && python3 z_zulassung.py && python3 s2s3.py
```

`s1d_negkontrolle.py` imports model D from study 03 (`KS_ALT`/`KS_SKRIPTE`). `z_zulassung.py` uses
Brindley's `all_visual_scores.json` (Zenodo 19372575), which must be downloaded separately to `CC_BRINDLEY` (see
`docs/DATA.md`). Inline comments are in German.

## Status

Internal, not peer-reviewed. The chol ↔ root result rests on AI image coding only; it should not be
cited as established until a human coder replicates it.
