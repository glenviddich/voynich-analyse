# Voynich Manuscript – statistical studies

Quantitative, mostly pre-registered studies of the text of the Voynich Manuscript (Beinecke MS 408):
word formation, copying, line structure, labels versus images, and replications of recent published
work. Author: Denis Reiss, with Claude (Anthropic) as analysis tool. Started October 2026.

> **Nothing has been deciphered.** This repository does not propose a reading. It reports which
> generating mechanisms and cipher families are compatible with measured statistics and which are
> not, with methods, controls and code. **None of it is peer-reviewed;** every finding carries a
> status (see [`docs/PUBLICATION-STATUS.md`](docs/PUBLICATION-STATUS.md)).

## Key results

- **Line starts follow their own rules.** The first glyph of a line avoids the first glyph of the
  line above (O/E 0.52); about one line start in five is an extra glyph (y, o, d, t, s – never q)
  plus an ordinary word; the first-glyph sequence down a page rotates in a direction
  d/o → q → y/ch/sh → d/o, confirmed on untouched line pairs (p < 0.0001). Partly anticipated by
  Timm 2014, Anton 2021 and Stafford 2024. → [study 04](studies/04-line-initial-glyphs/)
- **Labels are a separate word class without detectable reference to the drawn object.** Pharma
  labels do not distinguish jars from plant parts, do not recur in their paragraph and carry no trace
  of the plant-part type (detection power > 90 %). The o-prefix is label-specific. →
  [studies 06–08](studies/06-labels-versus-images/)
- **No word–image link in the stars, cosmological diagrams or rosettes.** Star ray count and red dot are
  unrelated to the text, and so are the diagram and rosette picture types. An apparent link between
  mid-paragraph stars and entry-like lines (p 0.0003) did not survive a blind check on the scans: most
  stars sit between two lines, and the effect depends on the transliteration's assignment.
  → [study 13](studies/13-stars-cosmology-rosettes/)
- **Ou's "Statistical Turing Test" (2026) replicates exactly but rests on construction errors**: its
  Zipf anomaly is an estimation artefact and the Currier metric is inert; corrected, an existing
  model passes all 8 metrics. Our own generators reach 5/8 once new words follow the length blueprint
  of real words and Currier A/B pages use separate building-block stocks. → [study 11](studies/11-ou-statistical-turing-test/)
- **Copying is not what makes Voynich special.** Chunaev's "edited copies" measure how densely the
  vocabulary is packed with one-glyph variants, not local copying; Voynich repeats locally *less*
  than 13 languages; the line-edge effect comes from rare word forms. Simple and homophonic word codes
  are ruled out by these metrics. The Naibbe cipher (re-implemented) has no local repetition and no
  edge coupling, but its fixed affix tables reproduce the word-building rigidity; our generators H4/H5
  (variant echoes + vocabulary drift + those tables, H5 with a tail of rare parts) match rigidity; H5 is
  our closest model overall (9-metric distance 5.6, 4/8 on Ou's bench), still short on hapax and line end. → [study 12](studies/12-chunaev-copy-metrics/)
- **No recurring topics.** Words that share a page do not share distant pages again (1.005×, p 0.20), unlike all 14
  plain-text controls; word codes would show it, but real recipe books often would not (4/8, see study 16). A second test sees through Naibbe-type ciphers (14/14
  detected) and finds no comparable trace in the Voynich (C 1.10 vs 1.24–1.94).
  → [study 14](studies/14-recurring-topics-and-hidden-structure/)
- **Swapping plant parts back does not yield real plants, and two Lombard herbals match no better than chance.** Coarse shapes
  cannot solve the puzzle even for real plants; leaf and root stay together where a plant is drawn twice. Against the complete
  Casanatense 459 and Sloane 4016, 8 of 10 plants find a match, 7.5 by chance (p 0.52).
  → [study 15](studies/15-composite-plants-and-herbals/)
- **Line starts are unusual, line ends mostly are not.** Against about 135 texts with the scribe's own line breaks, the line-start
  effect exceeds every one; the line-end effect of hands 1 and 2 is in the normal range. Real recipe books and lists, plain,
  abbreviated or enciphered in the tested ways, would have been noticed. → [study 16](studies/16-real-manuscript-baselines/)
- **No readable channel and no tested cipher family fits.** ~150 feature channels, historical
  ciphers alone and combined, vowel-less writing, per-scribe keys and a two-key nomenclator are
  excluded; no copy or sub-vocabulary generator reproduces the word-building rigidity (h2/h1 0.556).
  → [studies 02–03](studies/02-zodiac-ciphers-and-word-formation/)

The full list with numbers and status is in [`docs/FINDINGS.md`](docs/FINDINGS.md).

## Repository layout

```
studies/NN-topic/       one folder per study
  README.md             question, method, results, interpretation, how to reproduce (English)
  scripts/              analysis code (Python 3; inline comments in German)
  data/                 own codings and result files
  original-de/          original German plans and reports (authoritative record of each run)
docs/                   METHODS, FINDINGS, LITERATURE, DATA, PUBLICATION-STATUS
legacy/2026-10-initial-survey/   the original repository state (October 2026), unchanged
tools/                  fetch_data.sh (third-party data), env.sh (paths)
.env.example            path configuration
```

| Study | Topic | Type |
|---|---|---|
| [02](studies/02-zodiac-ciphers-and-word-formation/) | Zodiac labels, historical ciphers, abjads, slot grammar, copy generators, rigidity | exploratory series |
| [03](studies/03-channel-search-and-generators/) | Search for hidden channels; generator models D–G as null models | pre-registered series |
| [04](studies/04-line-initial-glyphs/) | Line-initial glyphs: avoidance, extra glyph, directed cycle | pre-registered |
| [05](studies/05-vertical-copying-and-page-seams/) | Vertical copying, page seams, writing order | pre-registered |
| [06](studies/06-labels-versus-images/) | Labels versus images (pharma, zodiac, bio, rosettes) | pre-registered |
| [07](studies/07-label-o-prefix/) | The o-prefix of labels | pre-registered |
| [08](studies/08-zodiac-figure-coding/) | Zodiac nymph features versus labels | pre-registered, **provisional** |
| [09](studies/09-herbal-plant-identification/) | Herbal plant identifications; drawing = recipe? | review + pre-registered test |
| [10](studies/10-chol-doubling-and-root-feature/) | "chol chol" doubling; chol ↔ root | pre-registered |
| [11](studies/11-ou-statistical-turing-test/) | Replication and critique of Ou (2026) | replication |
| [12](studies/12-chunaev-copy-metrics/) | Generators versus Chunaev's copy metrics; Naibbe re-implementation; models H/H3/H4/H5 | re-implementation |
| [13](studies/13-stars-cosmology-rosettes/) | Words versus images II: Q20 stars (placement, ray count), cosmological diagrams, rosettes; blind star-to-line check | pre-registered |
| [14](studies/14-recurring-topics-and-hidden-structure/) | Recurring topics, glyph variants, line quotas, alphabetical order, degree tables | pre-registered |
| [15](studies/15-composite-plants-and-herbals/) | Composite plants: swapping parts back; doubly drawn plants versus two herbals (c. 1400–1440) | pre-registered |
| [16](studies/16-real-manuscript-baselines/) | Real manuscripts as baseline: recipe books and lists, line edges, line-final *m*, paragraph formulas | exploration + pre-registered tests |
| [17](studies/17-line-start-mechanism/) | Does one extra glyph explain the line start? Addition, selection and substitution compared | pre-registered + exploration |
| [18](studies/18-line-start-glyph-choice/) | What decides which glyph opens the line? Nine possible influences, among them the previous line end and the glyph above | pre-registered + exploration |

Study numbering starts at 02; the October 2026 survey (in `legacy/`) counts as 01.

## Reproducing

```sh
pip install -r requirements.txt
sh tools/fetch_data.sh                 # transliterations + Bible corpus into data/external/ (not redistributed)
cp .env.example .env                   # adjust paths if needed
. tools/env.sh                         # exports absolute paths
cd studies/02-zodiac-ciphers-and-word-formation/scripts && python3 s1.py && python3 s2.py   # word-building pickles used by later studies
```

Then follow the *Reproduce* section of each study. Spot checks on 16 December 2026 reproduced the
reported numbers exactly (study 04 first-glyph O/E 0.518; study 03 model D distances 7.7/8.0/7.5).
Some inputs must be obtained manually; see [`docs/DATA.md`](docs/DATA.md). Methods common to all
studies are described in [`docs/METHODS.md`](docs/METHODS.md).

## Important caveats

- **Image codings are by AI models** (independent Claude instances; Kimi and Gemini in October).
  Agreement between instances of one model can overstate reliability. No human coding is complete.
- Results depend on the ZL 3b transliteration; cross-checks with IT2a/RF1b are reported where run.
- Pre-registered plans were run once; every deviation is listed in the study reports.

## License and data

Code and own data: MIT (see [`LICENSE`](LICENSE)). Third-party transliterations, corpora, images,
tables and papers are **not** included and not covered by this license; see
[`docs/DATA.md`](docs/DATA.md). How to cite: [`CITATION.cff`](CITATION.cff).
