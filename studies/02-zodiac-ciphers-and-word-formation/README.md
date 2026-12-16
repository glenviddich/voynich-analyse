# Study 02 – Zodiac labels, historical ciphers and word formation

**Date:** 23–24 November 2026 · **Type:** a series of exploratory tests (not pre-registered) ·
**Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

This folder contains the first block of work after the October survey. It started with the zodiac
pages and grew into a systematic check of cipher families, word-building models and the
"rigidity" of Voynichese words. It also produced the slot table, the building-block inventory
(`runs.pkl`) and generator model **D**, which later studies use as their baseline.

Data: ZL 3b; zodiac part: 12 pages (f70v2–f73v), 299 figure labels, 951 ring-text words.

## 1. Zodiac pages (f70v2–f73v)

| Test | Result |
|---|---|
| Labels per sign | 30 (Aries and Taurus 15 + 15 on light/dark halves; Gemini 29 + 1 unlabelled). Ten signs = 300 → structure of degrees or days, **not** 28 lunar mansions. |
| Ring split | mostly 10/20 (decan-compatible), but the 10-ring does not differ in prefixes from the rest. |
| Label initials | 70 % start with `o` (ot 28, ok 25, o 16, op/of 7) versus 21 % elsewhere; `q` almost never (0.3 % vs 14.7 %). |
| Degree numbers 1–30 in labels? | **No.** Identical labels, stems and endings occur *more* often within one sign than by chance (whole word z = 2.1, stem z = 2.6, 3-letter ending z = 3.8). Number words should not repeat within a sign. |
| Neighbouring labels more similar? | barely (edit distance 0.669 vs 0.679, p = 0.08). |
| Labels quoted in the ring text of their own page? | 28 vs 23 on other pages → the ring text is not a list of the figures' names. |
| Drift across the signs | `ot-` falls from 50–80 % (Pisces/Aries) to 7–27 % (Leo–Sagittarius); labels containing `e` rise from 0–13 % to 60–73 %. Group Pisces–Cancer vs Leo–Sagittarius p = 0.002 (page permutation). The ring text does **not** drift → labels have their own production history. The break falls between f72r3 (Cancer) and f72v3 (Leo), recto and verso of the same foldout. |

**Follow-ups**

- *Is the drift zodiac-specific?* (`b1.py`) The decline of `ot-` also occurs in pharma labels
  (22 → 13 %, ρ −0.64, p 0.011) → general label habit. The strong rise of `e` is seen only in zodiac
  labels.
- *Reading direction from copy asymmetry* (`b2.py`): calibrated on running text (3,383 near-copy
  pairs), insertion vs deletion −0.026, 95 % CI [−0.059; +0.006]. **The copying process leaves no
  detectable direction; the method does not work** (negative result).
- *Are text and image chapters mixed?* (`b3.py`, `b4.py`, 219 pages ≥ 40 words, character
  trigram profiles): nearest-neighbour predicts the illustration chapter in 84 % of pages (chance
  36 %) but only 55 % when the same quire is excluded. **Quire beats chapter**: within the same hand
  and chapter, pages of the same quire are more similar in 163 of 179 cases. Controlling for hand,
  the chapter effect is carried by hand 1 (herbal vs pharma) and hand 4 (zodiac) and **vanishes for
  hands 2, 3 and 5**.

## 2. Separate key per scribe or quire?

Hypothesis: the scribe/quire structure exists because each unit had its own key or code book
(nomenclator, Alberti principle, cipher disk).

| Test | Result |
|---|---|
| Shared vocabulary (`c1`, `c2`) | A foreign unit covers 38–39 % of tokens, the other half of the same unit 48–49 % → >80 % of the vocabulary is shared. |
| Own character key (`c2`, hill-climbing over character swaps) | Real pairs gain only +0.4–0.5 points (max +4); an artificially enciphered half (0–2 % coverage) is recovered to ~48 %. **No unit-specific alphabet.** |
| Own code book (`c3`, words ≥ 5× in one unit and nowhere else) | Scribe 1: 2.2 % of tokens (chance 0.4 %); others n.s. **Dialect/style differences, not separate code books.** |
| Disk with per-line key (`c3`, `c4`) | Only the known line-position effect; no fixed period. |
| Running disk key (`c5`, MI word j ↔ j+d) | 2 local peaks in 56 tests, ~3 expected → **no period**. |

## 3. Historical ciphers, alone and combined (`d1`–`d5`)

Each method was applied to real Latin (Beda, ~42k words; control Caesar) and compared with
Voynich (h2/h1 0.58, word length 4.5, near copies 27.5 %, immediate repeats 0.8 %, positional
binding 0.18).

| Method | Excluded? | Reason |
|---|---|---|
| Caesar shift, Atbash, Kama-Sutra, invented alphabets | yes | Any 1:1 substitution leaves all statistics unchanged (h2/h1 stays 0.85). |
| Homophonic substitution | yes | Raises entropy (h1 3.95 → 6.10), near copies fall to 1.1 %. |
| Polybius square | yes | Word length doubles (12.2), alphabet shrinks to 5–10 signs. |
| Scytale / transposition, random anagram | yes | Destroys word structure (h2/h1 0.98–0.99, binding 0.00). |
| Mirror writing | no, but meaningless | Changes no statistic. |
| Boustrophedon | yes | `q` would end words on every second line; observed 0.00 % word-final `q` in both line types. |
| Sorted anagram (fixed order rule) | partly fits, still no | Best single candidate for rigidity (0.62) but near copies 4.3 %, length 6.1. |
| Number / gematria | yes as a cipher | Structurally close (0.56, 36.5 % near copies) but not invertible (11,820 Latin forms → 1,016 values); TTR 0.09. |
| Vowel strokes (Notae) | yes | Word length 11.5. |
| Combinations (sorted + homophonic, Notae + sorted, Polybius + sorted, Scytale + sorted, gematria + homophonic) | yes | Each fails on length, near copies or rigidity. |

**Correction with a formulaic-plaintext control** (`d3`–`d5`): shuffling word order shows that most
of Voynich's 27.5 % near copies come from a **dense word space** (18.0 % after shuffling); the
local factor is 1.52. Formulaic Latin (Cato 1.39; an artificial degree table 1.72) reaches similar
local factors, so local copying alone does **not** exclude a cipher. What no combination achieves
is **a dense word space (18 %) together with a large vocabulary (TTR 0.29)**: at TTR 0.2–0.4 the
density stays ≤ 9.2 %.

## 4. Abjads and vowel-less writing (`f1`, `f2`, `g1`, `h1`)

| Text | h2/h1 | length | TTR | density | local × |
|---|---|---|---|---|---|
| **Voynich** | **0.58** | **4.48** | **0.29** | **18.2 %** | **1.51** |
| Latin Beda / Cato | 0.85 / 0.83 | 6.1 / 5.4 | 0.47 / 0.34 | 3.5 / 4.2 % | 1.06 / 1.49 |
| Arabic unvocalised / rasm | 0.80 / 0.91 | 4.25 | 0.32 / 0.30 | 8.4 / 12.9 % | 1.21 / 1.14 |
| Hebrew unpointed | 0.82 | 3.79 | 0.29 | 9.1 % | 1.40 |
| Arabic rasm + sorted letters | 0.67 | 4.25 | 0.24 | 18.7 % | 1.07 |
| Beda without vowels, initial vowel kept | 0.81 | 3.62 | 0.36 | 16.2 % | 1.02 |

- Consonant scripts and dropped vowels reproduce the dense word space, but **not the rigidity**.
- Voynich is strongly ordered but **not sorted**: under the best fixed glyph order 86 % of glyph
  pairs respect it, but only 58.5 % of words are fully ordered. Pure sorting anagrams are excluded.
- **19 languages × 5 models** (vowel-less, vowel markers `e`/`i`, sorted consonants + markers;
  parallel Bible corpus): length, density and positional binding reach the Voynich range in almost
  every language (density 15–23 %), so the test **does not single out a language**. Rigidity stays
  ≥ 0.73 in all 95 combinations (Voynich 0.58). Vowel-less writing + 1:1 cipher is excluded.

## 5. Slot grammar and syllables (`s1`–`s8`, `z1`)

- A 19-slot table (see `docs/METHODS.md`) covers 57 % of words in one pass; 35 % need two passes.
  One pass ("run") is a natural unit: 1,686 types, the top 37 cover 55.6 %.
- **Runs look like syllables in inventory and frequency** (16 languages compared), **but spaces do
  not behave like word boundaries**: in every language, syllables cohere 1.5–2.7× more within a word
  than across a word boundary; Voynich runs show the reverse (0.91). Re-spacing natural text at
  random yields 0.99–1.01, i.e. Voynich spaces look like randomly placed gaps in a stream.
- Excess coupling of adjacent units: Voynich 0.52 bit vs 1.28–1.85 bit for syllables (0.96–1.46 with
  vowels reduced). Robust in direction across four segmentations, magnitude depends on the
  segmentation. The line "slot table → syllables → language" is closed.
- Zattera's 12-slot model rebuilt (`z1`): 80.8 % regular, 14.9 % separable, 4.3 % unstructured on
  ZL 3b (Zattera: 86.6 / 10.4 / 3.0 on his transcription). Zattera's model is the better
  description; separable words carry most single-occurrence forms.

## 6. Benchmarks and copy generators (`k1`–`k5`, `n1`)

Literature values (Rozanova & Temerev 2026) confirmed on ZL 3b: Voynich has 68 % single forms,
edge MI 0.160 bit, next-word predictability 1.2 %, word MI 0.15 – the most single forms, the
strongest edge coupling and the weakest word-order binding of all comparison texts.

| Model | rigidity | TTR | density | local × | single forms | edge MI | distance |
|---|---|---|---|---|---|---|---|
| **Voynich** | **0.556** | **0.29** | **0.16** | **1.61** | **0.68** | **0.147** | – |
| A word copying (Timm/Schinner-like) | 0.624 | 0.34 | 0.20 | 1.32 | 0.64 | 0.004 | 13.1 |
| B block stream, random spaces | 0.638 | 0.43 | 0.19 | 1.34 | 0.82 | 0.022 | 16.5 |
| C B + boundary rule | 0.646 | 0.43 | 0.21 | 1.30 | 0.81 | 0.138 | 13.1 |
| **D word copying + boundary rule** | 0.644 | 0.37 | 0.20 | **1.68** | **0.66** | **0.147** | **7.8** |
| E D + rule also inside words | 0.648 | 0.36 | 0.22 | 1.55 | 0.63 | 0.339 | 16.7 |
| F D + fresh words from Zattera's grammar | 0.613 | 0.29 | 0.14 | 1.74 | 0.53 | 0.197 | 8.2 |

- Model A misses the edge coupling, as Rozanova & Temerev report for self-citation. **Confirmed.**
- **Model D hits edge coupling, single forms and local copying at once** with one extra rule: each
  new word is chosen to fit the last glyph of the previous word. The boundary table is estimated
  from Voynich, so D *describes* rather than *explains*.
- **Two-key nomenclator** (`n1`, Arabic/Hebrew/Latin, code book by frequency rank, second key = form
  at edit distance 1, with scribal errors): matches next-word and word MI but fails on local copying
  (≤ 1.20 vs 1.64) and edge MI (≤ 0.04 vs 0.15). Arabic and Hebrew do no better than Latin.
  **Excluded** (Zhang & Sheng 2026 had left it open for Arabic/Hebrew).

## 7. Where does the rigidity come from? (`t1`–`t10`)

All generators reach h2/h1 0.61–0.65 instead of 0.556.

- Over word *types*, Voynich 0.652 vs D 0.670 → the gap is in token usage.
- Bits per transition (Voynich / D): word end 0.68 / 1.61, within block 1.94 / 2.23, block seam
  4.38 / 5.12 → Voynich word endings are nearly fixed.
- Rigidity by word frequency: hapax 0.67 → 2–4× 0.60 → 5–19× 0.56 → 20–99× 0.46 → 100+× 0.32. The
  same gradient exists in Latin, German, Hebrew, Arabic, but at a much higher level. Without the
  top-10 words Voynich rises to 0.576, without the top 300 to 0.640.
- *Restricted glyph inventory per scribe?* No (20–22 glyphs, h1 3.82–3.87 per hand).
- *Line-edge constraints?* Exist (`m` line-final 34 ‰ vs 2 ‰ mid-line, `g` only line-final, `p`
  line-initial) but edge words are *less* rigid; they do not explain rigidity.
- Rigidity differs: Currier A 0.558, B 0.515; hand 1 0.555, hand 2 0.504, hand 3 0.522; quire M
  (biological) 0.473. B and quire M have tighter word building (ending `-dy`: A 7 %, B 24 %, M 30 %)
  and more core-word repetition.
- *Count-dependent meaning of core words per line?* No signal (z < 2.5 in 23 of 24 tests). Doubled
  words follow the boundary rule (daiin 11 instead of 30 expected), except `chol` (24 vs 8, 20 of 22
  on herbal A pages) → followed up in study 10.
- Core generator K (vocabulary of 30–3000 words) reaches the rigidity only with far too few word
  forms; D3 (regular endings and seams) halves the gap (0.58–0.60) but loses edge coupling.

**Conclusion of the block.** Rigidity has two sources: (1) regular word endings and block seams
(about half, reproduced by D3), (2) a small, extremely rigid and frequently repeated core
vocabulary (daiin, chol, chedy, ol …), strongest in Currier B / quire M. No generator reproduces
both together with edge coupling and local copying. Restricted inventories, line-edge constraints
and count-dependent meanings are excluded.

## 8. Bifolio order (`e1`–`e3`)

The current binding is not random: the path through 50 bifolios (≥ 150 words) is shorter than for
random orders (hand 1, 26 bifolios, p = 0.001; hand 3 p = 0.03; hand 2 p = 0.09). Within a quire,
neighbouring bifolios are not more similar than distant ones. Bootstrap-stable cross-quire pairs
(hand 1): f1+f8 ↔ f42+f47 (30/30), f3+f6 ↔ f17+f24, f18+f23 ↔ f44+f45, f27+f30 ↔ f49+f56; plus a
pharma group. These are candidates for *joint writing sessions*, not proof of misbinding.

## Limitations

Comparison texts are Latin and Bible translations; the Bible corpus is formulaic with a small
vocabulary. All generators use the Voynich block inventory. Exploratory, many tests, no
family-wise correction across the whole block.

## Reproduce

```sh
. tools/env.sh                     # from the repository root, after tools/fetch_data.sh
cd studies/02-zodiac-ciphers-and-word-formation/scripts
python3 s1.py && python3 s2.py     # slot table + building blocks -> slots.pkl, runs.pkl (needed by studies 03–12)
python3 k1.py; python3 k3.py       # benchmarks, generator D
```

The scripts read `../../../data/external/ZL.txt`. Scripts `d1`, `d3`, `f1`, `h1`, `sig`, `t1` also
need comparison corpora under `data/external/{corp,lang,bib}/` (see `docs/DATA.md`). `*.out` files
are the console outputs of the original runs. Inline comments are in German.
