# Study 09 – Herbal section: what are the plants? Are the drawings recipes?

**Date:** 24 November 2026 · **Type:** literature review + pre-registered text test
(`original-de/VORREGISTRIERUNG.md`) · **Original report (German):**
[`original-de/ERGEBNIS.md`](original-de/ERGEBNIS.md) · **Table of historical identifications:**
[`original-de/bestimmungen_alt.md`](original-de/bestimmungen_alt.md)

## Questions

1. Which plant identifications exist, and where do independent lists agree?
2. Are there water plants, exotic or composite plants?
3. Pre-registered: is a herbal drawing an encoded recipe (one paragraph per drawn plant part, H1;
   more text on composite pages, H2)?

## Method

- Literature (secondary sources): voynich.nu historical lists (Petersen with Holm/O'Neill, Ethel
  Voynich), Tucker & Janick, Touwaide 2015, Beasley (via ciphermysteries), Turenne 2026, Steckley &
  Steckley 2024.
- Own image coding of 123 herbal pages (Yale IIIF 800 px; one coder = Claude; text figures not looked
  at beforehand): number of plants, leaf types, flower types, root (0/1/2 = alien), water plant.
  File `data/bildkodierung.csv`.
- Test: Spearman correlations, permutation within Currier A/B (20,000×), one-sided.

## Results

- **Little is identified, nothing securely.** Where the old lists agree (13 pages) an identification
  is plausible (e.g. f1v belladonna, f4r St John's wort, f6v castor, f9v pansy, f25v plantain, f29r
  burdock, f31r henbane, f32r mint, f56r borage, f65v chamomile, f90r1 opium poppy). Ethel Voynich
  partly used Petersen's list, so "independent" is only half true.
- New-World identifications (Tucker & Janick, 166 plants) conflict with the radiocarbon date
  1404–1438.
- Only **f2v** is clearly a water plant in the image (water lily vs fringed water lily disputed).
- The unusual part is mostly the **root** (alien on 46 of 123 coded pages); several leaf or flower
  types on one plant are rare (23 pages).

| Test (n = 122 pages) | Result |
|---|---|
| H1 drawn parts ~ paragraphs (main test) | rho −0.021, **p 0.61** → not supported |
| drawn parts ~ words | rho +0.163, p 0.014 (secondary, one coder) |
| H2 words on composite vs plain pages | median 91 vs 85, p 0.061 → not supported |

## Interpretation

The drawings look like the stylised north-Italian *Tractatus de herbis* / alchemical herbal
tradition: real models, heavily stylised, exaggerated roots. There is no text signal for encoded
ingredients. If recipes exist, the pharmaceutical section is the more likely place.

## Limits

One coder, coarse categories; "alien root" is the most subjective feature (second coding: study 10).
Identifying the species of individual parts was not possible, which blocks any comparison with
period recipes (Antidotarium Nicolai, Circa instans).

## Reproduce

```bash
source tools/env.sh
cd studies/09-herbal-plant-identification/scripts
python3 p1_text_vs_bild.py   # output as in p1.out
```

Inline comments are in German.

## Status

Internal study, not peer-reviewed. The identification summary is a literature review, not new
botanical work.
