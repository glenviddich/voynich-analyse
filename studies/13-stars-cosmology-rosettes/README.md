# Study 13 – Words versus images II: stars (Q20), cosmological diagrams, rosettes

**Date:** 16 December 2026 · **Type:** pre-registered (`original-de/PLAN.md`, hash frozen in
`data/plan.sha256` before any text-versus-image computation), run once; deviations listed below ·
**Original reports (German):** [`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md), follow-up [`original-de/ERGEBNIS2_ZUORDNUNG.md`](original-de/ERGEBNIS2_ZUORDNUNG.md) · **Coding manual:**
[`original-de/KODIERBUCH_STERNE.md`](original-de/KODIERBUCH_STERNE.md)

## Question

Study 06 found no link between labels and drawn objects in the pharmaceutical, zodiac and biological
sections. This study covers the sections left out there. **(1)** In the stars/"recipes" quire Q20
(f103–f116), does a marginal star relate to the text next to it? We test its placement and its
appearance. **(2)** In the cosmological diagrams (f67–f70) and the rosette foldout, does the picture
type of a diagram relate to its text?

## Prior work checked (16 Dec 2026)

Q20 star counts, alternating colours and "fake" stars on f111r are described by
[Zandbergen](http://voynich.nu/q20/index.html) and
[Pelling 2010/2016](https://ciphermysteries.com/2016/01/24/the-book-hidden-inside-voynich-quire-20)
(264 tailed stars; tail = "y"/*ytem* hypothesis). Bax 2014 proposed real star names for the f68r
labels. The rosettes have only image interpretations (Brewer & Lewis 2024). The
[incrediblecrab](https://github.com/incrediblecrab/voynich-manuscript) repository measures text
position next to drawings (drawing-gap index 0.79), but not star features. **We found no published
test with a null model** of whether Q20 stars mark text units, of star features against text, or of
cosmological or rosette picture types against text.

## Data and method

- Text ZL 3b; seed 20261216. ZL notes a comment before every starred line ("Light star, dotted, 7
  points, tail"). Q20: 1,084 text lines, 322 stars, 285 paragraph starts (`<%>`), 268 of them starred.
  54 stars sit at lines **inside** a paragraph (31 of them on f108v, f111r and f111v), and 17
  paragraph starts have no star.
- **A1 ★** Mid-paragraph lines with and without a star, compared on the same page: (k1) share of lines
  starting with a gallows (p, t, k, f), (k2) relative length of the preceding line. Statistic = max z
  of both, null = star flags permuted within page (10,000×). Positive control: real starred paragraph
  starts relabelled as mid-paragraph and mixed in at φ = 30/50/70 %. Negative control: random lines.
- **A2 ★★** Star ray count 7 vs 8 (ZL) at starred paragraph starts against (a) first glyph, first-word
  initial/final class and paragraph length (max Miller–Madow mutual information), and (b) vocabulary
  (cosine, same-page pairs). Null = ray count permuted within page. **Admission:** a second, blind
  coding of 172 automatically cropped stars from the Yale scans (12 pages; the coder saw neither page
  nor text) had to reach Cohen's κ ≥ 0.70.
- **Exploratory:** E1 the red-dot sequence; E2 star spacing on star-dense pages; E3 14 Hand-4
  cosmological diagrams, centre picture coded before the text computation (face / no face; sun / moon /
  star / other), trigram-cosine similarity within vs between types, exact permutation; E4 the 9
  rosettes by picture type (radiating star / star field), label o-initial share and similarity.
- Significance threshold p < 0.005 for ★ tests. A "no" verdict needs ≥ 80 % detection at the stated
  minimum effect; otherwise "undecidable". **All image coders are AI models (Claude).**

## Results

| Test | Statistic | p | Detection | Verdict |
|---|---|---|---|---|
| **A1** mid-paragraph stars at start-like lines (ZL star-to-line assignment) | gallows-initial 16.7 % (9/54, all t-) vs 4.4 % without a star; preceding line not shorter (1.02 vs 1.03) | 0.0003 | 100 % at φ = 30 %; false alarm 0.5 % | yes under ZL's assignment, **not confirmed on the scans** (see follow-up) |
| A1 follow-up V3: blind scan check, stars clearly on a line | gallows-initial 2/20 (10 %) vs 4.4 % | 0.22 | p < 0.005 needs ≥ 5/20 | **not confirmed** |
| A2 admission | ray count 7 vs 8: κ 0.84 (n 140; 0.87 when both sure); dot κ 0.71; tail no variance | – | – | admitted |
| **A2a** ray count vs first glyph / initial / final / length | max MI 0.016 (first glyph) | 0.059 | 100 % from 60 % fidelity | **no** |
| **A2b** ray count vs paragraph vocabulary | cosine same − different −0.007 | 0.76 | 0 / 1.5 / 37 % at 60/70/80 % | undecidable |
| E3 cosmological diagrams by centre picture | face vs other −0.011; four types +0.017 | 0.65 / 0.21 | 100 % for a shared word in 10 % of tokens | no link |
| E4 rosettes by picture type | radiating star {4,6}; star field {7,9} | 0.44–0.94 | smallest possible p 0.028 | nothing |

- Calibration for A1: true paragraph starts begin with a gallows in 87 % of cases, mid-paragraph lines
  in 5 %. Without f103r/f116r (the pages Pelling calls "fake") the result is p 0.0004. On the three
  star-dense pages alone it is 4/31 vs 3/106 (p 0.05).
- E1: the red centre dot alternates strictly on 19 of 23 pages (f103r, f104r and f108r have none).
  There are only four genuine breaks, so the dot is a decorative sequence.
- E2: on f108v/f111r/f111v stars are 3.0 lines apart (CV 0.31), more regular than paragraph starts
  elsewhere (3.4 lines, CV 0.43).
- Hint only: paragraphs starting with t- more often carry 8-ray stars (29 of 51) than those starting
  with p- (45 of 134).

## Follow-up: star-to-line assignment checked on the scans (same day, pre-registered in `original-de/PLAN2_ZUORDNUNG.md`)

A1 depends on ZL's convention that a star belongs to the following line. We checked it without the
transliteration.

1. **Automatic measurement (V1): unusable.** Detected line counts match ZL on only 4 of 23 pages, and
   local anchoring on paragraph-start stars puts only 63 % of them on their ZL line (80 % required).
   The errors are symmetric (±1), so this is detection noise. Verdict: undecidable.
2. **Blind coder (V3):** 96 anonymised crops (48 mid-paragraph stars, 48 random paragraph-start stars)
   with a red line at the star's centre height. The coder saw neither page nor aim. Calibration passed:
   91 % agreement with ZL on gallows at paragraph starts.
   - **Most stars sit between two lines**: 34 of 46 paragraph-start stars and 27 of 48 mid-paragraph
     stars. The "star line" is therefore largely a transcription convention.
   - V3a: mid-paragraph stars clearly on a line start with a gallows in 2 of 20 cases (10 % vs 4.4 %),
     p 0.22, so **not confirmed**. Power is low: p < 0.005 would need 5 of 20.
   - Of the 8 A1 hits on checkable pages, only f107r.16 and f111r.34 sit clearly on the gallows line.
     In two cases (f108v.34, f113r.48) the gallows line is *above* the star, so ZL departed from its
     own convention, towards the gallows line. Two more stars sit just below a paragraph start.
   - Between-line stars touch a gallows line in 5 of 24 cases vs 8.7 % expected (p 0.05): a weak
     hint at most.

## Interpretation

**No confirmed word–image link in the stars either.** The strong A1 result (p 0.0003) depends largely on
which line a between-lines star is assigned to, and in at least two cases the transcription assigned
it towards the gallows line. What remains is a weak hint (p 0.05–0.22) that mid-paragraph stars lie next
to entry-like lines somewhat more often than chance. Most mid-paragraph stars (45 of 54) sit at
ordinary lines, in a regular rhythm of about three lines on the star-dense pages, consistent with
stars filled in at paragraph pace. Neither ray count nor the red dot relates to the paragraph text. Cosmological
diagrams and rosettes show no link between picture type and text at the resolution we can test,
consistent with study 06 (M4, M6).

## Deviations and limitations

1. The pre-registered ±1-line sensitivity check for A1 was implemented wrongly (it shifted all stars,
   including those at paragraph starts) and is not informative. It was replaced by the follow-up above,
   whose own automatic step (V1) failed its validity rule and was replaced, before evaluation, by a
   blind AI coder (V3; one coder, n small).
2. The A2b positive control (one marker word per paragraph) was too weak by design, hence
   "undecidable".
3. E3/E4 picture types were coded by one AI coder (frozen before computing). The star crops come from
   an automatic margin-band search (`band.py`). Only pages where the detected star count equals ZL's
   were used for κ.
4. Left out on purpose: bio nymph vs tube labels (detection 26 % in study 06, not improvable with
   110 labels), and f68r star labels vs star appearance (ZL gives no label-to-star mapping).

## Reproduce

```bash
source tools/env.sh            # from repository root; needs BL_ZL (ZL 3b)
cd studies/13-stars-cosmology-rosettes/scripts
python3 q20.py                 # inventory of stars per page
python3 a1.py; python3 a1_erk.py
python3 kappa_sterne.py; python3 a2.py
python3 e12.py; python3 e3.py; python3 e4.py
python3 v_anker.py; python3 v3_auswertung.py   # follow-up (v_*.py and v3_crops.py need WB_SCANS)
```

Scripts reuse the parser from study 06 (`BL_SKRIPTE`). `band.py`, `crops.py` and `lage2.py` need the
Yale scans (`WB_SCANS`, files `<page>_full.jpg`; IIIF manifest 2002046), which are **not
redistributed**, and neither are the star crops. The blind coding (`data/kodierung_B.csv`), the
anonymisation key and the frozen picture-type codings are in `data/`. `kappa_sterne.py`, `e4.py` and
`e12.py` were re-run from the repository with byte-identical output. Inline comments are in German.

## Status

Pre-registered internal study, not peer-reviewed. Net result: no confirmed word–image link in Q20,
the cosmological diagrams or the rosettes. The A1 effect is a transcription-dependent hint, not a finding.
