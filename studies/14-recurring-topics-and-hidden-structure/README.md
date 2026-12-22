# Study 14 – Recurring topics and other overlooked structure

**Date:** 22 December 2026 · **Type:** pre-registered ([`original-de/PLAN.md`](original-de/PLAN.md), hashes in
`data/plan.sha256`); three addenda, each written before the computation it covers · **Original report
(German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

## Question

Five tests that neither this repository nor a (non-exhaustive) web search had in this form: do topics
recur across the book (W)? Do glyph variants that EVA merges carry information (F)? Do lines contain
fixed quotas, as in verse or forms (Q)? Are entries in alphabetical order (A)? Do zodiac labels follow
astrological degree tables (G)?

## Method

- **W.** Words found on 2–22 pages; only word pairs that share no glyph bigram. Statistic: how often pairs
  co-occur again on pages at least 8 pages apart. Null: words of the same form class (first glyph, last
  glyph, length) are swapped between neighbouring pages of the same hand and section, which preserves
  scribe, quire, drift and spelling style (1,000 runs for Voynich, 100 for controls, 40 for ciphers).
  The first version of the statistic failed its negative control (model D triggered it) and was replaced
  **before** Voynich was computed.
- **F.** GC2a (v101) aligned to ZL 3b on 2,590 lines with equal word counts; mutual information of variant and
  word type, permuted within page × neighbouring glyphs.
- **Q.** Variance of feature counts per line against words shuffled within the page (edge words fixed).
- **A.** Same first glyph in neighbouring paragraph/page openings; the second word is the drift control.
- **G.** Masculine/feminine, light/dark (Lilly 1647), Egyptian terms, decans × four label features, maximised over
  all rotations and both directions, null with the same maximisation.

## Results

| Test | Result | Verdict |
|---|---|---|
| **W** | Voynich 1.005×, z 0.8, p 0.20. All 14 plain texts 1.017–1.205×, z 2.9–31.9. Generators D/H5 ≤ 1.014×, z ≤ 1.9 | **no recurring topics** |
| W, ciphers | word codes with 1–8 spellings per word: 13/13 runs detected (z 4.5–25.7); Naibbe hides the signal (z 0.6–2.4) | word codes excluded, re-bundling ciphers not |
| **F** | y, sh, o: nothing (detection 100 %); d (v101 8 vs 7) p 0.001, ≈ 0.005 after correction, no word has a fixed variant; p undecidable | no channel; d a hint at most |
| **Q** | no under-dispersion (smallest p 0.50) | negative from about 60 % of lines (not for very frequent glyphs such as k), undecidable below |
| **A** | Q20 openings O/E 1.30, p 0.0012, but the second word shows 1.31 | negative (local clustering); herbal undecidable (detection 83 %) |
| **G** | smallest corrected p 0.61; detection 10/10 at 60 % fidelity | negative |
| Exploration | every one of 9 languages has a frequent word class that avoids itself in adjacent position (O/E 0–0.54); the Voynich minimum is 0.78 | no function-word-like class |
| Follow-up | self-avoidance of *-n* words (daiin, aiin): 0.80, p 0.0002 where found, 0.97, p 0.32 on untouched lines | **not confirmed** (detection of the hold-out only ~58 %) |

## Follow-up V: ciphers that dissolve word boundaries

Report (German): [`original-de/ERGEBNIS2_FOLGEN.md`](original-de/ERGEBNIS2_FOLGEN.md). Such ciphers hide topic words, but frequent
plaintext sequences still produce recurring pairs of adjacent cipher words. Statistic C: excess recurrence (pages ≥ 8 apart)
of adjacent pairs relative to pairs at distance 4–6. Null: only words with the same first and last glyph are swapped within
the page, so page vocabulary and edge coupling are preserved exactly. Rules were frozen after calibration, before Voynich.

| Text | C | z |
|---|---|---|
| 14 Naibbe ciphertexts (7 languages, both decks, 4 with 20 % errors) | 1.24–1.94 | 4.5–15.3 |
| **Voynich** | **1.10** | 2.7 (p 0.005, threshold 0.002; Currier A 0.3, B 1.9) |
| Voynich without short words (< 3 glyphs; not pre-registered) | 1.06 | 1.2 |
| 10 generator texts (D, H5) | 0.89–1.08 | ≤ 1.5 |

**Verdict:** negative for Naibbe-type ciphers over running text. The raw excess of adjacent pairs (1.21×, z 9, all three main
hands) is partly clustering and partly split words: "or aiin" alone recurs on 441 distant page pairs against 145 expected. Limits: one
cipher of this family was tested; stronger homophony, added transposition or list-like content could hide the signal; at 60 %
errors only 2 of 4 texts are detected. Kummervold (arXiv 2612.17262) reports adjacent-word leakage of Naibbe with another method.

## Interpretation

> **Correction (22 December 2026, [study 16](../16-real-manuscript-baselines/)):** on real recipe manuscripts W detects only 4 of 8.
> The statement below holds for topical running text; for recipe books the exclusion rests on test V.

If the text had recurring subject matter and stable word spellings, W would have seen it. This is a second,
independent argument against plain text, letter substitution and word codes. Follow-up V extends it to
Naibbe-type ciphers. Neither excludes ciphers that additionally blur letter sequences, lists without recurring words, or a text without content. **No study here shows
that the manuscript is meaningful, nor that it is meaningless.**

## Caveats

- The full pre-registered "yes" rule (z > 2 in Currier A and B separately) is met by only 8 of 14 plain texts; the
  "no" rests on the overall value, where 14 of 14 exceed z 2.88.
- With 30 % random misspellings 3 of 4 texts are still detected, with 50 % 1 of 2.
- Ten of the 14 plain texts are Bible extracts (6 languages). Degree tables follow Lilly; medieval versions differ.

## Reproduce

```sh
. tools/env.sh && . studies/14-recurring-topics-and-hidden-structure/scripts/env.sh   # needs runs.pkl/slots.pkl from study 02
cd studies/14-recurring-topics-and-hidden-structure/scripts
W_NORMAL=1 python3 w_paare.py "Voynich#11,Voynich#12,Voynich#13,Voynich#14" 250 ../data/w_voynich.json
python3 f_feinformen.py; python3 q_quoten.py; python3 a_alphabet.py; python3 g_grade.py; python3 z_abstossung.py; python3 z3_pruef.py
python3 v_folgen.py "Voynich#1,Voynich#2,Voynich#3,Voynich#4" 500 ../data/v_voynich.json   # V_MINLEN=3 drops short words
```
