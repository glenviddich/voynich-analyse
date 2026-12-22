# Study 15 – Composite plants and two Lombard herbals

**Date:** 21–22 December 2026 · **Type:** pre-registered in three parts, each plan written before the images were
viewed or coded · **Status:** negative; part 3 observations exploratory; **AI-coded, one viewer, not blind** ·
**Original reports (German):** [part 1](original-de/ERGEBNIS.md), [part 2](original-de/ERGEBNIS2_KRAEUTERBUECHER.md),
[part 3](original-de/ERGEBNIS3_FEHLENDE_SEITEN.md)

## Question

The herbal plants look as if root, leaves and flowers came from different species. Can the parts be swapped back
across all pages so that real plants result? And do the plants that the manuscript draws twice match illustrations in
herbals made around 1400?

## Method

- **Part 1.** 120 herbal pages; root and upper part coded separately from shuffled crops (7 leaf, 7 flower, 4 root types
  plus "alien"). Reference: 142 medicinal plants coded from general botanical knowledge, not checked against a flora.
  P0: can shuffled *real* plants be reassembled? P1: fit of root to upper part versus 20,000 random root swaps.
  P2: fit after shifting roots by up to ±8 pages. P3: ten herbal/pharma pairs of the same plant (Stolfi, Report 091).
- **Part 2.** The ten doubly drawn plants (f1v, f18v, f19r, f23r, f32v, f37v, f47v, f48r, f48v, f96v with f17v), leaf and root
  only, against 334 page images on Wikimedia Commons: Casanatense 459 (Lombardy, c. 1395–1400), Sloane 4016 (Lombardy, c. 1440) and
  8 single images. A hit is one drawing whose leaf **and** root class both fit. Null: root classes swapped among the plants.
  Control: ten plants from Egerton 747 whose correct chapter is known.
- **Part 3.** The 483 pages missing from part 2, from the complete scans at the Library of Congress and the British Library.
  Same criteria, Voynich plants only.

## Results

| Test | Result | Verdict |
|---|---|---|
| P0 | about 1 % of real roots return to their plant; root type right 44 % (chance 27 %) | **the puzzle cannot be solved with coarse shapes** |
| P1 | fit −0.306 vs −0.287 by chance, p 0.60 (n 89); detection only 50 % at 20 % coding error | no evidence either way |
| P2 | best shift z 1.40, p 0.75 | no swap rule found |
| P3 | 8 of 10 pairs show leaf and root on both pages; both parts agree in 6, root unclear in 2 | leaf and root behave as fixed units within the book |
| Control, part 2 | correct chapter hit for 7 of 10 plants; 3.4 expected with swapped roots, p 0.005 | method works, but was not blind |
| Voynich, part 2 | 6 of 10 plants with a hit, 5.5 by chance, p 0.51 | negative |
| Voynich, part 3 pages alone | 6 of 10, 5.9 by chance, p 0.65 | negative |
| **Voynich, both books complete** | **8 of 10, 7.5 by chance, p 0.52** (29 image hits vs 31.5, p 0.64) | **negative** |

**Nearest images (resemblance, not identification).** f96v/f17v and *viticella* (Casanatense f. 283r, Sloane f. 106v); f37v and
*deronici* (f. 89r, f. 37r); f47v and *consolida maior* (f. 78v, f. 33v, weak). They were singled out after the test because they occur in both books
(3 plants versus 1.4 by chance, p 0.12). Part 3 found nothing closer: *smilax* fits f96v in leaf only, *malva* fits f37v in leaf margin only.
Untested observation: f1v and *lingua pagana* in both books, weak.

## Interpretation

Whoever combined the parts did so before or while drawing the plant for the first time; there is no sign of swapping inside the book.
The two herbals match the doubly drawn plants no better than chance at this level of detail. This does not show that the plants are invented:
the features are coarse, and a weak relation would be missed.

## Prior work

The composite idea is old. Mark Knowles collected about 108 internal image pairs (voynich.ninja thread 4067); in the same thread
Stolfi (2025) suggests sketches of market specimens with flowers added later. f17v was read as black bryony (*Tamus communis*) by Petersen and
E. Voynich, and f96v is often read the same way. No earlier attempt to swap the parts back was found (short search).

## Limits

- One AI viewer (Claude), captions partly legible, control names known beforehand.
- P3 pairs were chosen for their similarity, so cases of "same leaf, different root" are under-represented.
- f48v could not score in either part: its root class (two tufts joined by a runner) was never assigned to a herbal image.
- Roots were coded only where the leaf fitted, and in classes; both rules were set after the first six pages of part 2.
- In part 3, 122 of 483 pages were excluded from thumbnails only, and the positive control was not repeated.
- A wrong version of the codes for part 3 pages 0–63 was written by mistake and replaced by the viewing notes before any analysis.
- The planned same-bifolio swap test of part 1 was not run. Only one image tradition (*Tractatus de herbis*) was compared.

## Reproduce

```bash
cd studies/15-composite-plants-and-herbals/scripts
python3 puzzle.py ../data /tmp/puzzle.json     # part 1, equals data/puzzle.json
python3 kraeuterbuch_auswertung.py             # part 2, equals data/kraeuterbuch_auswertung.txt
python3 kraeuterbuch3_auswertung.py            # part 3, equals data/kraeuterbuch3_auswertung.txt
```

No external data are needed for these three. `ausschnitte.py` (part 1 crops) needs Yale page images in `img/`, and `kraeuterbuch_laden.py`
downloads the Commons pages of part 2. Scans and picture panels are not redistributed; the original reports mention panels that are not in this repository.

| File in `data/` | Content |
|---|---|
| `R.txt`, `O.txt`, `key_*.json`, `kodierung.csv` | part 1 codes, shuffling keys, merged table |
| `ref.txt` | reference plants: leaf, flower, root type |
| `kraeuterbuch_*` | part 2: codes, page order, chapters, output |
| `kraeuterbuch3_*` | part 3: the same; `all/NNN.jpg` = image number in Library of Congress item 2021667882, `im/Sl_*` = Sloane folio |

A code line reads *drawing, plants whose leaf fits, root class*. V1–V10 and K1–K10 and the classes are defined in
[`original-de/suchblatt.md`](original-de/suchblatt.md). Inline comments are in German.
