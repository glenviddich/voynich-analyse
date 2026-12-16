# Methods

This document describes the conventions shared by all studies in `studies/`. Each study's own
README describes only what is specific to it. Where a study deviates from these conventions, it
says so.

## 1. Text basis

| Item | Choice |
|---|---|
| Main transliteration | René Zandbergen's **ZL 3b** (`ZL3b-n.txt`, version 13 May 2025, IVTFF, EVA alphabet), from voynich.nu. Not redistributed; `tools/fetch_data.sh` downloads it to `data/external/ZL.txt`. |
| Cross-check transliteration | Takahashi **IT2a** (`IT2a-n.txt`, version 2a, 25 June 2025). Used for replication (legacy survey, study 10) and as the corpus of Ou (2026) in study 11. |
| Running text | Loci of type `P*` (paragraph text) and, where stated, `Cc` (circular text). 223 pages, 4,191 lines, 36,825 words, 325 paragraph starts (study 03 baseline). |
| Labels | Loci of type `L*` (and `fRos` for the rosettes page), parsed separately (studies 06–08). |
| Page metadata | From the IVTFF page headers: `$L` Currier language (A/B), `$H` hand (Davis 2020, five scribes), `$I` illustration type (herbal, pharma, biological, stars, zodiac, …), `$Q` quire, `$B` bifolio. |
| Drawing gaps | `<->` and `<~>` are read as **word boundaries**. (Gluing words across gaps produces artificial long "words"; see study 11, where exactly this explains Ou's corpus.) |
| Uncertain spaces | `,` is treated as a space unless a study states otherwise. Words containing `?` or unreadable glyphs are excluded from word-level statistics where noted. |

### Tokenisation (glyph tokens)

Unless stated otherwise, EVA strings are split into glyph tokens with the regular expression

```
cth | ckh | cph | cfh | ch | sh | eee | ee | e | iii | ii | i | [a-z]
```

so that benched gallows, `ch`/`sh` and runs of `e`/`i` each count as one token. Character-level
entropies in the legacy survey were computed on raw EVA characters; values are therefore not
directly comparable across the two phases (for example h2 = 2.49 bit in the legacy survey versus
the ratio h2/h1 = 0.556 used from study 02 on).

### Slot grammar and building blocks ("runs")

Study 02 derives a 19-slot ordering of glyph tokens from the text
(`q | p | sh | f | ch | cth/cph/c | o | t/k/ckh | e | ee/eee | s | d | a | l | i | r | y | ii | n/m/g`).
A **run** is a maximal stretch of a word that passes through this table once, left to right, with
at most one glyph per slot. 57.3 % of words are exactly one run; the 1,686 run types are the
"building blocks" from which the generator models D–G assemble words. The inventory is stored in
`runs.pkl` / `slots.pkl`, created by `studies/02-…/scripts/s1.py` and `s2.py` (see
`.env.example`, variable `KS_ALT`). Zattera's (2022) 12-slot model was also rebuilt for comparison
(80.8 % regular words on ZL 3b).

## 2. Core statistics

| Name | Definition | Voynich (ZL 3b, running text) | Natural-language range used for comparison |
|---|---|---|---|
| **Rigidity h2/h1** | Conditional character entropy h2 = H(c_t \| c_{t−1}) over glyph tokens with word-boundary symbols, divided by unigram entropy h1. Small = predictable. Sample-size dependent: only compared at equal N. | 0.556 (Currier A 0.560, B 0.516) | 0.73–0.88 (Bible corpus, Beda, Cato) |
| **Word length** | Mean glyph tokens (or EVA letters, where stated) per word. | 4.5–4.8 tokens | – |
| **TTR** | Type/token ratio of the first 10,000 words. | 0.29 | 0.12–0.47 |
| **Word-space density** ("density") | Share of words that have a word at edit distance exactly 1 among the previous 10 words, **after shuffling word order**. Measures how crowded the space of word forms is. | 0.153–0.18 | 0.035–0.05 (Latin prose) |
| **Near copies** | Same as density, but in the original order. | 0.275 | 0.037–0.062 |
| **Local copy factor** ("loc") | Near copies ÷ density. Measures the *local* part of similarity. | 1.52–1.65 | 1.0–1.5 |
| **Hapax share** ("hap", "single forms") | Share of word types that occur once (at fixed N). | 0.68 | 0.48–0.61 |
| **Edge MI** ("edge coupling") | Mutual information between the last glyph of a word and the first glyph of the next word, minus the same after shuffling. | 0.145–0.160 bit | 0.03–0.14 bit |
| **Next-word predictability** ("nxt") | Share of words correctly predicted from the previous word by a bigram model trained on held-out text. | 1.2–1.3 % | 3–13 % |
| **Word MI** ("wmi") | Mutual information between consecutive words, excess over shuffled lines. | 0.11–0.15 bit | 0.38–1.06 bit |

### The 9-metric distance

Generators are compared with the text through the sum of scaled absolute deviations over the nine
metrics above:

```
distance = Σ |model_k − voynich_k| / scale_k
scales: h2/h1 0.05, length 0.5, TTR 0.05, density 0.03, loc 0.1, hapax 0.05, edge MI 0.03, nxt 0.01, word MI 0.1
```

Reference values: copy model D 7.7–8.0 (three seeds), best legacy model about 2.6 on the older
metric set. Differences below about 1 unit are within seed scatter.

### Sequence-structure loss ("Folge-Verlust")

Study 03 adds a second criterion: the long-range mutual information S1 = Σ_{k=2..6} I(s_t; s_{t+k})
(excess over within-page shuffles) of word features such as first token, last token and token
count. The sequence loss is the scaled deviation of these values from the Voynich values.

## 3. Generator models

All generators use the Voynich building-block inventory (runs) as given and test the **process**,
not the inventory. They are therefore descriptive models; their fit says "this mechanism can
produce these statistics", not "this is how the text was made".

| Model | Mechanism | Introduced in |
|---|---|---|
| Legacy "block stream + 15 % copies" | ~37 blocks coupled across word boundaries; every ~7th word a modified copy of one of the last ~10 words. | legacy survey |
| A | Word copying (Timm & Schinner style) from the last K words, with mutation. | study 02 |
| B / C | Block-level copying with random spaces; C adds a boundary rule. | study 02 |
| **D** | Word copying (q = 0.8 copy rate, mutation 0.8, window K = 10) **plus a boundary rule**: each new word (fresh or copied) is chosen to fit the last glyph of the previous word. | study 02 |
| D2 | D with bursts, edge mutation and source age. | study 03 |
| E | D with copying biased towards frequent words. | study 03 |
| F | Words drawn from a small, changing sub-vocabulary per section (no copying). | study 03 |
| **G** | Mixture of D (local copying) and F (sub-vocabulary). | study 03 |
| G_A, G_B | G calibrated separately on Currier A / B; G_B uses B-only building blocks. | study 03 |
| H | Vocabulary grows by modifying a globally drawn word; reuse by frequency; short variant echoes of the last 10 words (never exact copies); D's boundary rule; extra glyph at line start, gallows at paragraph start, -m/rare forms at line end. | study 12 |

## 4. Null models, controls and decision rules

The studies from November 2026 on follow a fixed protocol:

1. **Pre-registration.** A plan (`PLAN*.md`, `TESTPLAN.md`, `VORREGISTRIERUNG.md` in each
   study's `original-de/` folder) fixes data, test statistic, null model, thresholds and the
   meaning of each possible outcome *before* the first result is seen. Deviations are listed in
   the result report.
2. **Null models** are permutations that keep the structure that is *not* under test: words
   shuffled within a page, line order permuted within a page (N2), labels permuted within
   page × ring × half, page labels permuted within quire, or generator texts laid onto Voynich's
   exact page/line layout (N1).
3. **Positive controls.** An effect of known size is planted into real or generated text and the
   full test is run on it. A "no" is only reported as a **negative result** if the test finds the
   planted minimum effect in at least 90 % of runs; otherwise the result is **undecidable**, and the
   detection limit is reported.
4. **Negative controls.** Plain-text languages (Latin, German, …) and generator texts laid onto the
   same layout must *not* trigger the test (false-alarm rate ≤ 1–5 %, as pre-registered).
5. **Thresholds.** Family-wise: the 95 % quantile of the maximum statistic over all channels or
   features, or Bonferroni. Typical single-test threshold p < 0.005.
6. **Replication by halves.** Signals must hold separately in Currier A and B and in hand 1 versus
   the rest (or in held-out line pairs) to count as a signal.
7. **Abort rules.** If a calibration or control fails, the study stops at that point and reports
   the failure instead of adjusting parameters post hoc.

Exploratory analyses that were not pre-registered are labelled as such ("exploration") in every
report.

## 5. Image coding

Image features (root type, leaf types, flowers, nymph attributes, pharma plant parts) were coded
by blinded model coders (Claude instances, in one case Kimi; Gemini served as a negative control)
from Yale/Beinecke IIIF scans, with written codebooks that were frozen (SHA-256) before the text
statistics were computed. A feature is admitted only if inter-coder agreement reaches Cohen's
κ ≥ 0.6–0.7 (study-specific) and it varies across enough pages. **All coders are AI models; no
human coding has been completed yet.** Two model instances of the same family may share viewing
habits, so κ between them is an upper bound on real reliability.

## 6. Comparison corpora

| Corpus | Use |
|---|---|
| Parallel Bible corpus (christos-c/bible-corpus), first 20,000 words per language, 8–19 languages | Language controls with identical content. Formulaic and with small vocabulary (TTR 0.12–0.32). |
| Beda, *Historia ecclesiastica* (The Latin Library), Cato *De agri cultura*, Caesar, Apicius, Columella XII | Latin prose and recipe-style Latin. |
| Quran suras 2–9 (unvocalised and rasm), Hebrew Genesis + Exodus (WLC, unpointed) | Abjad controls (study 02). |
| Project Gutenberg texts (Augustine, Apicius, Goethe, Dante, Czech Dostoevsky, Culpeper), Kalevala, Hungarian, Pinyin, Vietnamese | Legacy survey only. |

None of these corpora are redistributed; see `docs/DATA.md`.

## 7. Software and seeds

Python 3 with NumPy, SciPy and scikit-learn; no other dependencies except for the neural baselines
of study 11 (PyTorch, transformers). Every script uses a fixed seed (mostly `20261124`, otherwise
stated in the script). Scripts are run from their own `scripts/` folder; inputs are located through
environment variables (see `.env.example` and `tools/env.sh`).

**Language of the code.** Analysis scripts were written during the working sessions in German:
variable names and inline comments are German, and the authoritative run records are the German
reports in each study's `original-de/`. The English study READMEs summarise them; where they differ,
the German report and the result files in `data/` are the reference. Paths were rewritten for this
layout; the code was otherwise not modified.
