# Study 05 – Vertical copying and page seams ("source map")

**Date:** 24 November 2026 · **Type:** pre-registered (`original-de/TESTPLAN.md`), run once ·
**Original report (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md)

## Questions

A. Timm (2016) observed that similar words often stand **above each other**. Is that copying from
the line above at the same physical place, or an effect of page, hand and position?
B. Do the last lines of one page and the first lines of another share material (page seams), and
can a writing order of pages be reconstructed? Compared with Layfield & Davis (2026), who propose
that the bifolios were written as singulions and later bound out of order.

## Method

- ZL 3b, linear loci only (titles, centred and right-aligned loci excluded), 4,080 running-text
  lines, 34,894 words; 3,464 lines without drawing gaps in the main analysis.
- Three coordinate systems per word: physical glyph offset (K-phys), word index (K-idx), offset from
  the right edge (K-rechts).
- Statistic V = enrichment of near pairs (|Δx| ≤ 3 glyphs) over far pairs (13–30 glyphs) at Δz = 1
  line, against a null that keeps page, hand and position (N-pos, 200 draws); bootstrap over pages.
- Controls: four plain texts cast into Voynich's line grid (Beda, Cato, German, Italian), 20 model D
  texts (pure 1-D copying), and D-2D with planted vertical copying v = 0.1/0.3/0.5.
- Seams: similarity S(X→Y) between the last three lines of page X and the first three lines of Y;
  calibrated within pages (B0), then real page transitions (B1, Bonferroni over 21 tests), then
  greedy + 2-opt chains with bootstrap (B2).

## Results

| Part | Result | Verdict per plan |
|---|---|---|
| A controls | Languages ≈ 1. **Model D controls biased**: K-idx mean ≈ 1.05 (6 of 20 intervals above 1), K-phys 0.986. Planted vertical copying detected already at v = 0.1 (V 1.34). | **Abort rule triggered**: part A gives no formal verdict. |
| A Voynich (diagnostic only) | V_phys **1.072 [1.003; 1.143]**, K-idx 1.034, K-rechts 1.075; hand 2 1.13, hand 3 1.14, **hand 1 0.89**; Currier B 1.13, A 0.91. About 3 SD above the D mean; interpolated v ≈ 0.024. | below the 1.15 threshold: at most weak vertical copying (~2 % of copies), only in B hands |
| A map | The whole page is enriched 1.3–1.6× against "same hand, other page", almost flat in Δx; no visible column ridge. About half the "above" excess is page vocabulary. | – |
| B0 calibration | AUC **0.702** [0.650; 0.750]; rank-1 27 % (chance 8.5 %) | discriminative → B1 runs |
| B1 real page transitions | 1 of 21 tests significant after Bonferroni (hand 3, inner conjugate pages, n = 4, carried by f94v→f95r and f103v→f116r) | formally a seam signal, substantively too thin |
| B2 chains | Links not stable (bootstrap mean 10–18 %, almost none ≥ 50 %); same leaf / same bifolio preferred 2–3× over chance; Layfield & Davis orders for quires 13 and 20 not supported (40 % vs 40 % chance; 23 % vs 33 %) | no writing order reconstructable |
| C D-2D with v = 0.024 | distance 7.7 vs 9.5 for v = 0 with the same seed; within seed scatter | no gain |

## Interpretation

Timm's "words above each other" is mostly a page/hand/position effect, not copying in place. At
most a small column residue (~2 % of copies) exists in Currier B / hands 2–3. Pages hardly connect
across their seams: **each page essentially starts afresh**, with a slight preference for the same
leaf/bifolio, which is compatible with Layfield & Davis's "bifolios written individually" but not
with their proposed new orders.

Why D is biased: D copies from the last 10 words; the word with the same index one line up is about
9 words back and therefore inside the copy window. A rerun would need a null stratified by stream
distance. Not done.

## Reproduce

The scripts were run in a working layout described in
[`original-de/scripts-README.md`](original-de/scripts-README.md): `qparse` (parser) → `qdata`
(corpora/grid, expects plain texts in `../raw/`) → `qcore` → `a1_kontrollen` → `a2_voynich` →
`b_naht` → `b2_kette` → `c_gegenprobe`; `d0check.py` recomputes model D (distance 8.11). `qgen.py`
and `c_gegenprobe.py` import the study 02 scripts via `../scripts` in that layout; set it up by
copying `studies/02-…/scripts` (with `runs.pkl`, `slots.pkl`) next to this folder or adjust
`sys.path`. Outputs: `scripts/*.out`. Inline comments are in German.
