# Study 16 – Real manuscripts as the baseline: recipe books, lists, line edges

**Date:** 22 December 2026 · **Type:** exploration of the line edge, then a plan for sections 2–4
([`original-de/PLAN.md`](original-de/PLAN.md), hashes in `data/plan.sha256`) written before those runs ·
**Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

## Question

Earlier controls were mostly edited texts without original line breaks. Here the Voynich text is compared with diplomatic
transcriptions that keep the scribe's lines: (1) could it be a recipe book, a list or heavily abbreviated text; (2) are
its line-edge effects unusual; (3) is line-final *m* an abbreviation; (4) do paragraphs open or close with formulas?

## Results

| Test | Result | Verdict |
|---|---|---|
| 1. Recipe books, ingredient lists, name lists; plain, truncated, word codes (1–8 spellings), Naibbe | study 14's sequence test V detects 86/88 (z ≥ 3.1), its topic test W the other two; Voynich z 2.7, below the 2.88 threshold | **excluded with these texts**; margin is thin for many-spelling word codes |
| 1b. Topic test W alone on eight real recipe books | only 4/8 detected | **corrects study 14**: W alone does not exclude a recipe book |
| 2. Line end | 236–857 mbit; 56 prose texts up to 492, eleven of them ≥ 235 | hands 1 and 2 within the normal range, hand 3 above |
| 2. Line start | 501–1391 mbit; prose texts ≤ 285 (exploration), 79 fresh texts ≤ 494 (Nuremberg letter-books 1423–1441: 35–162) | **genuinely unusual**; hand 1 at the boundary |
| 2. Vertical avoidance | O/E 0.46–0.81; manuscript median 1.02 | unusual, but **prediction (c) failed**: a household account shows 0.51 because text and sum lines alternate (0.80 without short lines) |
| 3a. What does *m* stand for? | iin 0.71, r 0.70, in 0.66, l 0.65; lead 1.00, required 1.58 | undecidable |
| 3b. *m* on crowded lines | d −0.002, p 0.64 (real abbreviations: only 11/51 manuscripts significant) | uninformative |
| 4. Opening/closing formulas | no group passes (all paragraphs: p 0.0020, halves disagree); detection 23/29 recipe books | none detectable |

**Method note.** The usual argument "which ending is missing at line end?" names the right expansion for only 4 of 45 real
line-final abbreviation signs with known expansions. Matching word stems is right for 56 of 90 fresh signs (41 of 48 with a clear lead).

**Exploratory, not pre-registered.** Dropping the first glyph of a line whenever the remainder is the more frequent word
(53–61 % of lines, 24–39 % at interior positions) brings the line start to 254/120/310 mbit and removes the excess in word
length and hapax legomena. In synthetic controls a *prepended* glyph behaves like hands 1 and 2, a *substituted* one does not;
hand 3 looks mixed. This agrees with study 04 (A2). The rule favours frequent words by construction.

## Caveats

- Statistics are computed on blocks of 400 lines (≥ 4 words) minus a within-line shuffle; shorter texts use one block.
- The letter-books are machine-read. Ingredient lists 0 and 3 are the same material in a different order.
- The recipe manuscripts are mostly German, 15th–16th century. No usable star catalogue or glossary was available.
- Nothing here shows that the text has content, or that it has none.

## Data (not redistributed)

Place under `data/external/manuscripts/`: `corema/<id>.xml` and `corema_r/<id>.xml` (CoReMA, gams.uni-graz.at,
`o:corema.<id>/TEI_SOURCE` and `o:corema.<id>.recipes/TEI_SOURCE`, CC BY 4.0), and the unpacked Zenodo records `8407213`
(CREMMA-Medieval-LAT), `8362890` (HTRomance), `17911438` (HTR Winter School 2025), `7506657` (CREMMA abbreviations),
`13757090` (DReMAR), `17193069` (Nuremberg letter-books), `17533798` (capitularies), each in a folder named after its number.

## Reproduce

```sh
. tools/env.sh && . studies/16-real-manuscript-baselines/scripts/env.sh
cd studies/16-real-manuscript-baselines/scripts
python3 lauf_w.py "RB:wo7,ZU:0,NA:0,RB:wo7|h4" 60 ../data/w.json     # RB recipe book, ZU ingredients, NA names, ~kz truncated
python3 lauf_v.py "RB:wo7,RB:wo7|naibbe,ZU:0~kz|h4" 200 ../data/v.json
PYTHONHASHSEED=0 python3 rand.py ../data/rand.json; PYTHONHASHSEED=0 python3 frisch.py ../data/frisch.json
python3 kuerzel.py ../data/kuerzel_eichung.json; python3 k3.py; python3 gedraengt.py ../data/gedraengt_eich.json
python3 formel.py ../data/formel_eich.json; python3 m_test.py ../data/m_test.json; python3 nach.py; python3 strich2.py
```
`k3.py` and `nach.py` read their inputs from `../daten/`; link `daten` to `data` first (`ln -s data ../daten`).
