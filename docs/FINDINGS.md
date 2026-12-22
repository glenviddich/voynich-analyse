# Findings

Summary of all results in this repository, grouped by strength of evidence. Numbers are copied from
the study reports; follow the links for methods, controls and caveats. Status labels are explained in
[`PUBLICATION-STATUS.md`](PUBLICATION-STATUS.md).

**Nothing has been deciphered, and no study here claims a reading.**

Legend: **established** = pre-registered or replicated, controls passed, p < 0.005 where a test
applies · **provisional** = depends on an open check (usually human image coding) · **negative** = a
hypothesis tested with adequate power and rejected · **undecidable** = test ran but lacked power or
controls failed.

## A. Text structure

| # | Finding | Key numbers | Status | Study |
|---|---|---|---|---|
| A1 | Line-initial first glyph avoids the first glyph of the line above | O/E 0.52, p 0.002; only the first glyph; absent in Latin/German on the same layout | established (partly prior work: tavie/Stafford 2024) | [04](../studies/04-line-initial-glyphs/) |
| A2 | About one line start in five is "extra glyph + ordinary word" | Δπ 0.199 [0.171; 0.228], null max 0.026; carriers y/o/d/t/s, never q | established (pre-registered; extends Timm 2014) | [04](../studies/04-line-initial-glyphs/) |
| A3 | First-glyph sequence down the page is directed and closes a cycle d/o → q → y/ch/sh → d/o | C = 47 vs null −5.8, p < 0.0001 on untouched pairs; power 82 %, false alarm 0.4 % | established (pre-registered replication; direction partly prior work: tavie 2024, Anton 2021) | [04](../studies/04-line-initial-glyphs/) |
| A4 | Rigidity of word building (h2/h1) is lower than in any of our generators or any language; it is concentrated in frequent words and nearly fixed word endings | Voynich 0.556 (A 0.558, B 0.515); generators 0.61–0.65; languages ≥ 0.73; only generators with fixed affix tables reach it: Naibbe 0.542 and models H4/H5 0.544–0.582 vs Voynich 0.569 on the 9-metric measure of study 12 | established (descriptive) | [02](../studies/02-zodiac-ciphers-and-word-formation/), [12](../studies/12-chunaev-copy-metrics/) |
| A5 | Spaces do not behave like word boundaries of syllable languages | within/across coherence 0.91 vs 1.5–2.7 in 16 languages | established (descriptive; consistent with Rozanova & Temerev 2026) | [02](../studies/02-zodiac-ciphers-and-word-formation/) |
| A6 | Local similarity lives in the frequent core vocabulary | near copies: Voynich median frequency rank 39 vs model D 171 | established (descriptive) | [03](../studies/03-channel-search-and-generators/) |
| A7 | Chunaev's "edited copies" measure vocabulary density, not local copying; Voynich repeats locally less than 13 languages; the line-edge effect is a word-form property (rare words + extra glyph) | edit mass 0.381 → 0.417 after shuffling; Δgain 0.49 vs ≥ 1.06; line start −0.106 → −0.011 within frequency classes | preliminary | [12](../studies/12-chunaev-copy-metrics/) |
| A8 | Quire beats illustration chapter in text similarity | nearest neighbour 84 % → 55 % without same quire; 163 of 179 same-quire pairs more similar | established (descriptive; consistent with Sterneck et al. 2021) | [02](../studies/02-zodiac-ciphers-and-word-formation/) |
| A9 | At most weak vertical copying from the line above (~2 % of copies), only in B hands | V_phys 1.072 [1.003; 1.143] | undecidable formally (controls biased) | [05](../studies/05-vertical-copying-and-page-seams/) |
| A10 | Remaining S2 excess against model G occurs almost only in Currier B | 25/25 channels in B vs 2/25 in A | **internal, not for publication** (relaxed null, controls < 90 %) | [03](../studies/03-channel-search-and-generators/) |
| A11 | Line starts are unusual against real manuscripts with original line breaks; line ends of hands 1 and 2 are not | line start 501–1391 mbit vs ≤ 494 in about 135 texts; line end 236–857 vs ≤ 492 | line start: prediction confirmed on 79 fresh texts, hand 1 at the boundary; line end: exploratory | [16](../studies/16-real-manuscript-baselines/) |
| A12 | Line starts contain an extra glyph (21–28 %), but addition alone is not sufficient; the glyph depends on the word it precedes and *ch/sh* words are roughly conserved | addition alone reaches 68–76 % of the gain in all hands; *ch/sh* words with a glyph in front 60–77 % at line start vs 7–9 % inside, totals 33.0/24.6/29.9 % vs 32.2/28.4/26.9 % | insufficiency: pre-registered; glyph before *ch/sh* and balance: found on hands 1–3, **confirmed (pre-registered)** on 115 unused lines of hands 4, 5 and f115r (65 % vs 7 %, p 0.0002); idea: Smith 2021 | [17](../studies/17-line-start-mechanism/) |
| A13 | Beyond the following word, the opening glyph depends on the glyph directly above, weakly; bare *ch/sh* words concentrate under *q* | p 0.0002 in three outcomes; held-out uncertainty of the extra glyph 2.12 → 2.06 bit; bare *ch/sh* under *q* 28/22/30 % vs 12/2/8 % elsewhere (hands 1–3) | influence: pre-registered on already used lines, **provisional**; *q* pattern: exploratory; vertical pairs: tavie 2024 | [18](../studies/18-line-start-glyph-choice/) |

## B. Labels and images

| # | Finding | Key numbers | Status | Study |
|---|---|---|---|---|
| B1 | Labels are their own word class: o-heavy, single-occurrence forms; no draw model from running text matches them | hapax 79.6 % vs 65.6 %; o-initial 77 % vs ≤ 38 % | established (largely prior work: Zandbergen, Schwartz 2026) | [06](../studies/06-labels-versus-images/) |
| B2 | "o/ot/ok + word without o/q initial" reproduces all six label metrics in zodiac and pharma | 6/6 in both sections (prefix distribution fitted) | exploratory | [06](../studies/06-labels-versus-images/) |
| B3 | The o-prefix of labels is label-specific, not predicted by running text | pharma real 52.6 % vs predicted 28.3 % (bound 33.3) | established (pre-registered) | [07](../studies/07-label-o-prefix/) |
| B4 | In running text o- is a joining phenomenon (depends on the previous word's ending) | joint 4.5 % deviance, p 0.0005, survives removal of line starts | established | [07](../studies/07-label-o-prefix/) |
| B5 | chol-family words are rarer on herbal pages with an alien root | 5.87 vs 8.63 per 100 words, p 0.0028 | **provisional** — passed its final pre-registered test, but same pages as Oct. 2026 and AI coders only | [10](../studies/10-chol-doubling-and-root-feature/) |
| B6 | Zodiac labels: 30 per sign; label drift across signs that the ring text does not share | ot- 50–80 % → 7–27 %; p 0.002 | established (descriptive) | [02](../studies/02-zodiac-ciphers-and-word-formation/) |

## C. Negative results (hypotheses rejected with adequate power)

| # | Rejected | Key numbers | Study |
|---|---|---|---|
| C1 | Pharma labels name what they are drawn next to | jar vs plant part AUC 0.642 (p 0.029, detection 97 %); plant-part type max z 1.46, p 0.61 | [06](../studies/06-labels-versus-images/) |
| C2 | Pharma label recurs in its own paragraph | 4 own vs 9.8 foreign, detection 93 % | [06](../studies/06-labels-versus-images/) |
| C3 | Zodiac label stems recur in the ring text of their page | 38 vs 37.6, detection 100 % | [07](../studies/07-label-o-prefix/) |
| C4 | Zodiac nymph features (head, gaze) couple with label form | p 0.74; label twins p 0.54 | [08](../studies/08-zodiac-figure-coding/) (**provisional**) |
| C5 | Herbal drawing = recipe (one paragraph per drawn part) | rho −0.02, p 0.61 | [09](../studies/09-herbal-plant-identification/) |
| C6 | chol doubling linked to alien root | omnibus p 0.60, detection 87 % at ratio 3 | [10](../studies/10-chol-doubling-and-root-feature/) |
| C7 | Readable text in ~150 feature channels; dense feature ciphers of type P1a/P1b in Currier A | dictionary coverage = shuffle level; detection 90–100 % | [03](../studies/03-channel-search-and-generators/) |
| C8 | Simple, homophonic, Polybius, transposition, sorting, gematria, notae ciphers and their combinations; vowel-less writing + 1:1 cipher | each fails on length, near copies, density or rigidity | [02](../studies/02-zodiac-ciphers-and-word-formation/) |
| C9 | Separate key or code book per scribe/quire | > 80 % shared vocabulary; no unit-specific alphabet | [02](../studies/02-zodiac-ciphers-and-word-formation/) |
| C10 | Two-key nomenclator (Arabic/Hebrew/Latin) | local copying ≤ 1.20 vs 1.64; edge MI ≤ 0.04 vs 0.15 | [02](../studies/02-zodiac-ciphers-and-word-formation/) |
| C11 | Degree numbers 1–30 in zodiac labels | identical labels repeat within a sign (z 2.1–3.8) | [02](../studies/02-zodiac-ciphers-and-word-formation/) |
| C12 | Brindley's ring pattern (-ey inner, -al outer) | if anything reversed | [08](../studies/08-zodiac-figure-coding/) |
| C13 | 17 further hypotheses from the October survey (substitution, shorthand, grille, syllabary, Llull, …) | see legacy report | [legacy](../legacy/2026-10-initial-survey/) |
| C14 | Simple and homophonic word codes (k = 1–16 homophones) | no k matches exact, edit and locality together | [12](../studies/12-chunaev-copy-metrics/) |
| C15 | Q20 star ray count (7 vs 8) relates to the paragraph it marks | max MI 0.016, p 0.059 (detection 100 %); vocabulary p 0.76 but undecidable (control too weak) | [13](../studies/13-stars-cosmology-rosettes/) |
| C16 | Cosmological diagrams / rosettes with the same picture type share more text (exploratory) | face vs other p 0.65; four types p 0.21; rosettes p ≥ 0.44 | [13](../studies/13-stars-cosmology-rosettes/) |
| C17 | Q20 stars inside a paragraph mark entry-like (gallows-initial) lines | 16.7 % vs 4.4 % (p 0.0003) only under ZL's star-to-line assignment; most stars sit between lines; blind scan check 2/20 on-line stars, p 0.22 (weak power); hint at most | [13](../studies/13-stars-cosmology-rosettes/) (**not confirmed**) |
| C15 | Naibbe cipher as published (re-implemented, Latin/Italian, 52/78 cards) | no local repetition (Δgain ≈ 0 vs 0.49), edge coupling 0.004 vs 0.143 bit, hapax 0.51 vs 0.70; 9-metric distance 17 | [12](../studies/12-chunaev-copy-metrics/) |
| C18 | Topics recur across distant pages (word pairs co-occur again) | Voynich 1.005×, p 0.20; 14 plain texts 1.017–1.205×; word codes with up to 8 spellings detected 13/13; Naibbe-type ciphers hide it (see C22). **Corrected 22 Dec 2026:** only 4/8 real recipe books trigger this test, so W alone does not exclude a recipe book (see C25) | [14](../studies/14-recurring-topics-and-hidden-structure/) |
| C19 | Glyph variants merged by EVA (y, sh, o) carry information | detection 100 %; d (v101 8/7) corrected p ≈ 0.005, a hint at most | [14](../studies/14-recurring-topics-and-hidden-structure/) |
| C20 | Alphabetical order of Q20 paragraph openings; zodiac labels follow astrological degree tables | second word clusters equally (1.31 vs 1.30); smallest corrected p 0.61 | [14](../studies/14-recurring-topics-and-hidden-structure/) |
| C21 | *-n* words (daiin, aiin) avoid each other | 0.80 where found, 0.97 (p 0.32) on untouched lines | [14](../studies/14-recurring-topics-and-hidden-structure/) (**not confirmed**) |
| C22 | Running text behind a word-dissolving homophonic cipher (Naibbe type) | adjacent-pair recurrence C 1.10 (p 0.005, below threshold), 1.06 without split words, vs 1.24–1.94 in 14/14 Naibbe texts; 0/10 false alarms | [14](../studies/14-recurring-topics-and-hidden-structure/) |
| C23 | Herbal drawings can be swapped back into real plants using coarse root/leaf/flower types | even real plants: ~1 % of roots recovered; Voynich fit p 0.60 (detection only 50 %, so no proof either way); page shift p 0.75; leaf and root agree in 6 of 8 comparable herbal/pharma pairs, 2 unclear | [15](../studies/15-composite-plants-and-herbals/) |
| C24 | The ten doubly drawn plants match Casanatense 459 / Sloane 4016 in leaf and root better than chance | 8/10 vs 7.5, p 0.52 (both books complete); control 7/10, p 0.005, not blind; coarse features, weak relations would be missed | [15](../studies/15-composite-plants-and-herbals/) |
| C25 | Recipe book, ingredient list, name list or heavily abbreviated text behind plain writing, word codes (1–8 spellings) or Naibbe | tests V and W together detect 88/88 control texts; Voynich below threshold in both (V: z 2.7, weakest detected control 3.1) | [16](../studies/16-real-manuscript-baselines/) |
| C26 | Paragraphs open or close with fixed formulas, as recipes do | no group passes; detection 23/29 recipe books | [16](../studies/16-real-manuscript-baselines/) (**below 90 % power**) |
| C27 | Line-final *m* is an abbreviation of one particular ending | iin, r, in, l fit equally well (lead 1.00, required 1.58) | [16](../studies/16-real-manuscript-baselines/) (**undecidable**) |
| C28 | The opening glyph follows from the previous line's end, a paragraph key or regular alternation | p 0.36–0.60, 0.25–0.87, 0.07–0.66 (the last without the all-lines outcome, where it reflects the line above); a rule obeyed by 10 % of lines would be seen among all lines, 20–30 % among *ch/sh* words | [18](../studies/18-line-start-glyph-choice/) |

## D. Models

| # | Finding | Study |
|---|---|---|
| D1 | Model D (word copying + boundary rule) matches edge coupling, single forms and local copying at once (distance 7.8) — but describes rather than explains | [02](../studies/02-zodiac-ciphers-and-word-formation/), [03](../studies/03-channel-search-and-generators/) |
| D2 | No model of the family D/D2/E/F/G reproduces surface statistics, long-range structure and rigidity together | [03](../studies/03-channel-search-and-generators/) |
| D3 | All our generators of the D–G family fail Ou's word-length and character-entropy metrics (0–2/8) and Chunaev's copy metrics (half-life 42–60 vs 236 tokens); the word-length part is fixed in D9 | [11](../studies/11-ou-statistical-turing-test/), [12](../studies/12-chunaev-copy-metrics/) |
| D4 | Model H (global variation + short variant echoes, no exact local copying) matches Voynich's locality and line start; Chunaev distance 10.7 vs ~27–33 for D/G; still misses line end, long-range drift and rigidity | [12](../studies/12-chunaev-copy-metrics/) |
| D5 | Model H3 (H + vocabulary drift per quire and over the last 3,000 tokens) is our best generator on Ou's bench (2/8, D 2.04 vs ≥ 2.51 for D–G); 9-metric distance 8.7–8.9; still misses word lengths, rigidity, Currier/section signal | [12](../studies/12-chunaev-copy-metrics/) |
| D6 | Rigidity comes from a fixed affix inventory: Naibbe's prefix/suffix tables reach it, and so does model H3 once its words are built from those tables (H4, r 0.544, Ou M2 2.09 vs 2.08); no copy or glyph-mutation generator does; an inventory fitted to Voynich is not better | [12](../studies/12-chunaev-copy-metrics/) (exploratory) |
| D7 | Model H4 (H3 + fixed Naibbe prefix × suffix table) has the best Chunaev distance (6.4) and the smallest profile distance on Ou's bench (D 1.52, word-length KS 0.085) of all our generators, but passes only 1/8 (Zipf too steep) and misses hapax (0.54 vs 0.70) and edge coupling | [12](../studies/12-chunaev-copy-metrics/) (exploratory) |
| D8 | Model H5 (H4 + length weight + long tail of rare affixes + stronger boundary rule) is our best generator: 9-metric distance 5.6 on new seeds (D 7.8), Ou's bench 4/8 with D 1.32 (previous best 2/8), rigidity still matched (0.56–0.58); open: hapax 0.59 vs 0.70, line end, half-life, M5–M8 | [12](../studies/12-chunaev-copy-metrics/) (exploratory) |
| D9 | D/G's word-length deficit was a construction fault: blocks were drawn independently of word length and position. Taking each new word's blueprint (number and lengths of blocks) from a real word fixes lengths (KS-D 0.17 → 0.02) and lowers rigidity to 0.58–0.59 (Voynich 0.57). Separate block stocks for Currier A and B pages produce the Currier signal (SD P(B) 0.23–0.24 vs 0.27). Best combined result: 5/8 on the corrected Ou bench with 9-metric distance 4.3–5.1 (H5 in the same runs 4/8, 6.0–6.6); no model passes 8/8; STTR, nPMI and the very strict length test (critical KS-D 0.010) remain | [11](../studies/11-ou-statistical-turing-test/) (exploratory) |

## E. Critique of published work

| # | Finding | Status | Study |
|---|---|---|---|
| E1 | Ou's Statistical Turing Test replicates exactly, but its "Zipf anomaly" is an estimation artefact, M8 is inert, L7 is not GPT-2, L2 is not a Cardan grille, and the paper's KS rule for M2/M3 always fails when applied literally (D ≥ 0.5); corrected, L8b passes 8/8 | **publication candidate, not peer-reviewed** | [11](../studies/11-ou-statistical-turing-test/) |
| E2 | Chunaev's edit mass is not local; line-edge effect is a word-form property | preliminary | [12](../studies/12-chunaev-copy-metrics/) |
| E5 | The Naibbe cipher reproduces edit mass and rigidity but not local repetition, edge coupling or hapax rate (independent re-implementation; agrees with Chunaev's surrogate counts and Rozanova & Temerev) | preliminary | [12](../studies/12-chunaev-copy-metrics/) |
| E3 | Layfield & Davis's reorderings of quires 13 and 20 are not supported by page-seam similarity | undecidable (seam signal thin) | [05](../studies/05-vertical-copying-and-page-seams/) |
| E4 | The preprint's o[tk]…al label pattern (12.7 % vs 0 %) does not reproduce on ZL 3b (5.0 % vs 1.3 %) | exploratory | [07](../studies/07-label-o-prefix/) |

## Caveat common to all image-based results

Every image coding in this repository was done by AI models (Claude instances; Kimi and Gemini in
the October survey). Agreement between two instances of the same model may overstate reliability.
No human coding has been completed yet.
