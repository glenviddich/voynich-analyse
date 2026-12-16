# Study 03 – Channel search and the generator series D → G

**Date:** 24–25 November 2026 · **Type:** pre-registered (plan 1 = `original-de/TESTPLAN.md`,
follow-up plans 2–9) · **Original reports (German):** `original-de/ERGEBNIS*.md`, `original-de/PLAN*.md`

## Question

Earlier work identified a copy process (model D) that reproduces the *surface* of the text. This
study asks whether a narrow **channel inside that surface** carries a letter sequence with language
structure while the rest is filler: Trithemius-style word-choice ciphers, feature ciphers (only one
slot counts), change ciphers (the modification relative to the previous word is the letter) and
acrostics. Capacity would suffice: ~38,000 words × 1 letter ≈ 6,000 Latin words.

## Method (plan 1)

- **316 channels**, each turning the text into a symbol sequence: A = static word features (first
  token, last token, first/last two, gallows type, e-run, i-run, token count, each Zattera slot,
  slot pairs and triples), B = change channels (operation, inserted/replaced token, position,
  vertical source), C = sparse positional channels (first token of each line, last token, first
  word of paragraphs, gallows sequence, word-length sequence, words per line, zodiac rings). Each
  word channel also in an `_innen` variant without line-initial and line-final words.
- **Tests:** S1 = long-range mutual information Σ_{k=2..6} I(s_t; s_{t+k}) minus within-page
  shuffles; S2 = Sukhotin vowel/consonant alternation minus expectation; M3 entropy profile;
  M4 = solver (simulated annealing on 4-gram models of 8 languages, homophones allowed; scored by
  dictionary coverage).
- **Nulls:** N1 = 200 texts of model D laid onto Voynich's pages and lines; N2 = line/paragraph
  permutation within the page (for C channels). Family-wise thresholds from the 95 % quantile of
  the maximum z over all channels.
- **Positive controls:** Beda and German Genesis embedded by D as P1a (first token), P1b (Zattera
  slots 3 + 6), P1c (ending), P2 (change cipher), P3 (acrostic), with noise ε ∈ {0, 0.2, 0.4} and
  density δ ∈ {1, ½, ⅓}; 20 texts per cell.
- Solver sanity check: Beda with simple substitution, 8,000 characters → 99.9 % correct.

## Results of plan 1

| Finding | Numbers |
|---|---|
| Formal "signal" in ~150 channels vs D | S2 above threshold in 150 of 156 main channels; S1 of Voynich is only ~9 % of the D value (e.g. first token 0.028 vs 0.140). Replicates in all four halves. |
| …but unspecific | A weaker-copying D (q 0.6 or K 40) reproduces the same pattern (137–150 channels), as does D with a planted feature cipher (136–149). Pure D: 0 of 156. → What was found is a **defect of D: it copies far too persistently over 2–10 words**. |
| One genuine single result: **line-initial tokens (C1)** | The first token of each line alternates between two groups ({d, o, s, sh, ch, l} vs {q, y, t, p, k …}); S2 = 0.109, p = 0.001 against line permutation, in all four halves and without paragraph-initial lines. The first word repeats the previous line's first word less often than expected (15 vs 28.8). D shows none of it. Followed up in study 04. |
| **No readable text** | Solver dictionary coverage 0.01–0.09 in all 7 selected channels × 8 languages, equal to the channel's own shuffle. A formal hit for C1 + Spanish was withdrawn after a Markov surrogate with the same transitions reached the same coverage. |
| Detection limits | P1b, P1c (to ε 0.4/δ ½) and P2 detected reliably; P1a and P3 only up to ε 0.2 at δ 1 (40 % / 60 % at δ ½). |

Verdict per plan: signal at C1 only; the rest is a defect of the null model; **undecidable** for
feature channels because D is unsuitable as a null for sequence statistics.

## Generator series (plans 2–9): searching for a fair null model

Acceptance box (fixed in advance): 9-metric distance ≤ 9, sequence loss ≤ 15, |Δ h2/h1| ≤ 0.05,
mean of 3 seeds, confirmed with new seeds.

| Plan | Model | Outcome |
|---|---|---|
| 2 | **D2** (bursts, edge mutation, source age; 280 configs) | Abort. Sequence structure only reached at distance 13.6–19. **Cause found: Voynich copies almost only frequent words** (near copies: 31 % of words, median frequency rank 39, 55 % from the top 50, 10 % rare); D copies everything (60 %, median rank 171, 38 % rare). |
| 3 | **E** (copying biased to frequent words; 360 configs) | Abort, 0 configs with distance ≤ 9. Frequency bias fixes the copy diagnosis but concentrates the vocabulary and destroys local similarity. |
| 4 | **F** (sub-vocabulary per section; 200 configs) | Abort. Side result: F is the first model to hit the **rigidity** almost exactly, but makes next words too predictable. |
| 5 | **G** = D + F mixture (240 configs) | Abort, narrowly. One single run 8.7 / 12.7, but 12.1 / 18.2 over 3 seeds. |
| 6 | Fine search around G (100 points × 3 seeds) | Abort. The single run was seed luck (20.7 with new seeds). Pareto front e.g. 10.6 / 13.1 / 0.601. |
| 5′ | **Channel search 5 against a relaxed G null** (distance ≤ 11, point chosen by inspection – exploratory) | Long-range structure (S1) now fits (median ratio 0.92 vs 0.09 for D). Remaining S2 excess in 83 channels, **almost only in Currier B** (25/25 channels in B, 2/25 in A). One channel replicated in all halves (A12.2-3-10_innen); solver finds nothing in it. |
| 7 | **G per Currier language** | B: abort – B has h2/h1 0.516, G stays at 0.60–0.62. A: accepted in relaxed form (distance 9.4, sequence 9.4, h2/h1 0.592, confirmed with new seeds). |
| 8 | **G_B with B-only building blocks** + **channel search A** | G_B improves (8.7 / 8.0) but rigidity stays 0.580 → abort. Channel search A against G_A: 48 channels above threshold, none in all four parts; excess sits in the later half of A pages (section effect). Feature ciphers of type P1a/P1b (≥ ½ letter per word, ε ≤ 0.2) **excluded for Currier A** (detection 90–100 %); P1c and P3 below 90 % → undecidable. |
| 9 | Fine search G_B (96 points × 3 seeds) | Abort; best points miss one criterion by < 1 unit. Line closed. |

## Conclusions

1. **No readable channel** was found anywhere; for Currier A, dense feature ciphers in the first
   token or Zattera slots 3 + 6 are excluded with ≥ 90 % sensitivity.
2. **No copy or sub-vocabulary model** in the family D/D2/E/F/G reproduces surface statistics,
   long-range feature structure and rigidity at once.
3. Voynich's local similarity lives in the **frequent core vocabulary**, not in free copying of
   arbitrary words.
4. **Currier B has a word-building rigidity (h2/h1 0.516) that no local copy model with matching
   surface reproduces.**

> **Status of finding 4 / the B-only S2 excess: internal, not for publication.** It is relative to
> a model (G) whose null was relaxed after the fact, and the controls were below 90 %. It is
> consistent with Zhang & Sheng (2026), who report stronger neighbour coupling in B, and should at
> most be cited as such.

## Reproduce

```sh
. tools/env.sh            # KS_ZL, KS_ALT (runs.pkl/slots.pkl from study 02), KS_BIB, KS_LAT
cd studies/03-channel-search-and-generators/scripts
python3 s0_check.py       # data + model D distance (expected 7.7 / 8.0 / 7.5)
python3 s0b_loeser.py     # solver check on Beda (needs KS_LAT with Beda text)
# plan 1: s1_kontrollen -> s2_null -> s3_voynich -> s4_m4 -> s5_auswertung -> s6_* -> s7…s13
# plans 2–9: t1–t5 (D2), u1–u2 (E), v1 (F), w1–w2 (G), k5_* (channel search 5), k7_* (G per language), k8_*, k9_*
```

Runtime: plan 1 about 4 h on 4 cores; each calibration 10–60 min. `basis.py` contains all
generators (`GenD`, `GenD2`, `GenE`, `GenF`, `GenG`) and the 9 metrics. The null-model dumps
`*_null.json.gz` (6–7 MB each) are not in the repository; they are regenerated by `s2_null.py`,
`k5_null.py` and `k7_*` with the fixed seeds. The full 316-channel table is
`data/kanal_tabelle.csv`. Inline comments are in German.
