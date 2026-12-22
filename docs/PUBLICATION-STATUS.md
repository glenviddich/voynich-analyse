# Publication status

All results in this repository are **working results**. None has been peer-reviewed. The project
owner decided (15 December 2026) to make every finding public, each with a clear status, rather than
hold anything back. Draft manuscripts are not part of the repository.

## Status vocabulary

| Label | Meaning |
|---|---|
| **established** | pre-registered or replicated, controls passed; still not peer-reviewed |
| **provisional** | waiting for a specific check (usually a human image coder) |
| **preliminary** | recent, not yet fully cross-checked against the literature |
| **exploratory** | not pre-registered; hypothesis-generating only |
| **internal, not for publication** | relative to a model with a post-hoc relaxed null or controls below 90 %; do not cite as evidence |

## Novelty check (29 November 2026, updated 16 December 2026)

| Candidate | Already published? | What is new here | Plan |
|---|---|---|---|
| Replication and critique of Ou (2026) — [study 11](../studies/11-ou-statistical-turing-test/) | No replication or reply found (Research Square, voynich.ninja, web search; members-only forum posts cannot be excluded) | exact replication of all 18 models; Zipf artefact; inert M8; glued words at `<->`; L7 ≠ GPT-2; L2 ≠ Cardan grille; paper's KS rule for M2/M3 fails every model when applied literally (added 16 Dec 2026); corrected L8b 8/8 | **strongest candidate**: short comment/preprint, author to be contacted first |
| Line-start mechanisms — [study 04](../studies/04-line-initial-glyphs/) | **Partly.** Avoidance and o→q direction: tavie/Stafford 2024 and Malta 2026 talk; sorted first-glyph order: Anton 2021 (voynich.ninja tid 3515); extra glyph: Timm 2014 | ~20 % extra-glyph share with null and controls; avoidance not carried by the extra glyph; direction beyond drift; closed cycle confirmed on untouched pairs | forum contribution citing prior work; wait for Malta 2026 proceedings |
| Choice of the line-start glyph — [study 18](../studies/18-line-start-glyph-choice/) | vertical pairs published: tavie 2024; test against the previous line end not found (web search 22 Dec 2026, not exhaustive) | nine influences with page-preserving null; bare *ch/sh* under *q* separated from *ch/sh* with a glyph | provisional; could join a study 17 contribution |
| Labels as o-word class without image reference — [studies 06](../studies/06-labels-versus-images/), [07](../studies/07-label-o-prefix/) | **Largely.** Schwartz 2026 (label register, 59 % o-initial, no naming function); Zhang & Sheng 2026 | direct jar-vs-plant-part test with power analysis; o-prefix label-specific (P3) | at most a supplement citing Schwartz |
| Chunaev copy metrics — [study 12](../studies/12-chunaev-copy-metrics/) | Chunaev hints at the edit-mass issue qualitatively, does not quantify it; line-edge shuffle test not in the paper | shuffle control for edit mass and line edge | possible short note after full review |
| Naibbe re-implementation — [study 12](../studies/12-chunaev-copy-metrics/) | Chunaev (surrogate counts) and Rozanova & Temerev (edge coupling, hapax) report parts of the failure | independent re-implementation with shuffle control; rigidity matched by the affix tables | possible forum contribution; author could be contacted |
| Currier-B residual excess — [study 03](../studies/03-channel-search-and-generators/) | indirectly (Zhang & Sheng 2026: stronger neighbour coupling in B) | only model-relative | **not for publication**; at most one sentence as consistent with Zhang & Sheng |
| Q20 stars mark entry starts — [study 13](../studies/13-stars-cosmology-rosettes/) | not found (Zandbergen, Pelling: descriptive only) | not confirmed on the scans (most stars sit between lines; effect depends on the transliteration's assignment) | **not for publication** |
| No recurring topics (word-pair memory) — [study 14](../studies/14-recurring-topics-and-hidden-structure/) | not found in this form (web search 22 Dec 2026); Zhang & Sheng 2026 test pairs within a line | form-controlled null across distant pages, cipher calibration | preliminary; possible short note after a literature check |
| Line-edge baseline from real manuscripts — [study 16](../studies/16-real-manuscript-baselines/) | proposed on voynich.ninja, no execution found (web search 22 Dec 2026, not exhaustive) | about 135 texts with original line breaks; calibration of abbreviation-expansion arguments | candidate; line-start prediction tested on fresh texts, line end exploratory |
| Line-start mechanism comparison and *ch/sh* balance — [study 17](../studies/17-line-start-mechanism/) | idea published: Smith 2021 (agnosticvoynich), Timm 2014; no controlled comparison found (web search 22 Dec 2026, not exhaustive) | addition vs selection vs substitution with controls; balance across three hands, confirmed on unused lines of hands 4 and 5 | candidate for a forum contribution citing Smith 2021 |
| Doubly drawn plants versus Lombard herbals — [study 15](../studies/15-composite-plants-and-herbals/) | composite idea and f17v = *Tamus* are old; no systematic test found (short search 22 Dec 2026) | leaf + root matching with permutation null and known-answer control | negative; no publication planned |
| chol ↔ alien root — [study 10](../studies/10-chol-doubling-and-root-feature/) | not found | final pre-registered test passed | **provisional** until a human coder replicates the image coding |

## Citation

If you use anything from this repository, cite the repository (see `CITATION.cff`) and the status
given here, and cite the prior work listed in [`LITERATURE.md`](LITERATURE.md) for the elements that
are not new.
