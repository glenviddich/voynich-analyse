# Literature

Works consulted and how they relate to the studies here. Status as of 16 December 2026. Many recent
items are **preprints (not peer-reviewed)**; several were read from abstracts or secondary sources
only, as marked. Forum posts on voynich.ninja are partly members-only; prior work hidden there cannot
be excluded.

## Directly compared or replicated

| Work | Content | Relation to this repository |
|---|---|---|
| Ou, Y. (2026). *A Statistical Turing Test for the Voynich Manuscript.* Research Square, doi:10.21203/rs.3.rs-9755825/v1 [preprint]; code github.com/yangou2012/voynich_stt | 8 metrics, 18 generators; "no model passes 8/8", "Zipf anomaly" | replicated exactly and audited: study 11 |
| Chunaev (2026). *Unsupervised Copy-Transform Rule Mining.* arXiv 2612.21159 [preprint] | copy/edit rules against a character background; 34.7 % edited copies; copy drops at line edges | re-implemented; edit mass and line edge re-interpreted: study 12 |
| Rozanova & Temerev (2026). *A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space.* arXiv 2608.17096 [preprint] | order sits at token edges; edge MI; Naibbe and self-citation miss edge coupling and hapax rate | benchmarks reproduced on ZL 3b; model D built to meet them: studies 02–03 |
| Zhang & Sheng (2026). *Can Statistics Tell Whether an Undeciphered Text Is Language?* arXiv 2610.34499 [preprint] | calibrated tests; copy process beats one-key ciphers; nomenclator open for Arabic/Hebrew; labels have own vocabulary; stronger coupling in Currier B | nomenclator tested and excluded (02); consistent with labels (06) and the internal B result (03) |
| Layfield & Davis (2026). *Singulion Structure and the Voynich Manuscript.* Digital Medievalist 19, doi:10.4000/16k0a; companion DHQ 20(1) | bifolios written as singulions, bound out of order; proposed orders for quires 13 and 20 | seam test does not support the orders: study 05 (paper read via press/secondary sources) |
| Timm (2014) arXiv 1407.6639; Timm & Schinner (2020) Cryptologia 44(1); Timm (2016) arXiv 1601.07435 | self-citation hypothesis; extra glyph at line start; vertical co-occurrence | copy models 02–03; line start 04; vertical copying 05 |
| Zattera (2022). Slot alphabet, CEUR 3313 paper 10; v4j | 12-slot word model | rebuilt on ZL 3b: study 02 |
| Brindley (2026). Working paper, Zenodo 19372575 | AI-model visual scores; ring endings -ey inner / -al outer | used as external check (10); ring pattern not confirmed (08) |
| Schwartz, M. D. (2026). *How the Voynich Manuscript was written.* bootloops.ai [preprint, partly AI-generated] | label register, 59 % o-initial, no naming function | prior work for studies 06–07 |
| Greshko (2025). The Naibbe cipher. Cryptologia, doi:10.1080/01611194.2025.2566408 | hand-executable homophonic cipher with Voynich-like statistics (Cryptologia 50(6), 2026, 573–609, CC BY 4.0) | re-implemented from tables 1–4; fails local repetition and edge coupling, matches rigidity: study 12 |

## Prior work for the line-start findings (study 04)

- Timm 2014: 68 % of line-first words start with y/o/d/s; "extra glyph" interpretation, no null.
- Anton 2021, voynich.ninja tid 3515 ("Regaining the lost order"): sorted first-glyph order in
  k-paragraphs; members-only, numbers from search excerpts.
- tavie / T.-E. Stafford, Voynich Day 2024 (voynich.ninja tid 4343), and Malta 2026 talk "Hidden
  Vertical Patterns": vertical avoidance and o→q direction, percentages without a null.
- JoJo_Jost 2026, voynich.ninja tid 5644: first glyph anomalous.
- Feaster 2022 (CEUR 3313 paper 12): rightward and downward grapheme distributions.
- Kummervold (2026), arXiv 2612.17262 [preprint, abstract only]: word-boundary memory resets at every
  line break in all five hands.

## Background

- Bowern & Lindemann (2021), *The Linguistics of the Voynich Manuscript*, Annu. Rev. Linguist. 7;
  Lindemann & Bowern (2020), arXiv 2010.14697: character entropy too low for any natural language.
- Gaskell & Bowern (2022), *Gibberish after all?*; Bowern & Gaskell (2022), *Enciphered after all?*
  (CEUR 3313 papers 4 and 6): Zipf and word length are not evidence of language.
- Davis (2020), *How Many Glyphs and How Many Scribes?*, Manuscript Studies 5(1): five scribes (the
  hand assignment used here).
- Sterneck, Polish & Bowern (2021), arXiv 2107.02858: topic clusters follow scribe × illustration.
- Montemurro & Zanette (2013), PLoS ONE 8(6) e66344: section-bound keywords.
- Parisel (2025, 2026), arXiv 2509.10573, 2604.19762, 2604.25979 [preprints]: directionality;
  layered positional constraints; Currier distinction as a per-folio switch.
- Hauer & Kondrak (2016), TACL: Hebrew anagram hypothesis (widely criticised).
- Stafford (2022), CEUR 3313 paper 13: gallows behaviour by paragraph position.
- Steckley & Steckley (2024), arXiv 2404.13069: token distribution depends on layout and drawing.
- Stolfi, word grammar and Report 091 (repeated plant drawings), ic.unicamp.br/~stolfi/voynich.
- Zandbergen, Quire 20 page (voynich.nu/q20) and Pelling, Cipher Mysteries (2010, 2016): star counts,
  alternating colours, "fake" stars on f111r, tail = "ytem" hypothesis; descriptive (study 13).
- Bax (2014), stephenbax.net: proposed star names for the f68r labels (not tested here).
- Brewer & Lewis (2024), Social History of Medicine 37(3): women's-health reading of the rosettes
  (interpretation, not tested here).
- Turenne (2026), arXiv 2609.20835 [preprint]: "pastiche hypothesis", LLM-based image matching
  (uncalibrated).
- Touwaide (2015), *L'Erbario Voynich*; Tucker & Janick (2018/2019): herbal identifications (study 09).
- Knowles, "Matching Plant Images Internally", voynich.ninja thread 4067 (about 108 pairs), with Stolfi's
  2025 remarks on market specimens in the same thread (study 15).

## Not evidence

Claims of AI or LLM "decipherments" (e.g. Zenodo "morphemic nomenclator 99.8 %", Jama 2025 arXiv
2505.02261, various blog posts) give no testable method and are not used.

## Original German research notes

The German literature notes from which this summary was compiled are kept internally; numbers quoted
from them are reproduced in the study reports where they were used.
