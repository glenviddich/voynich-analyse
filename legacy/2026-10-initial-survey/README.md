# Legacy: initial survey (October 2026)

This folder preserves the **original state of the repository** (statistical survey of the Voynich
Manuscript, Beinecke MS 408, October 2026) unchanged, so that earlier references and commits stay
valid. The German README is kept as [`README-de.md`](README-de.md); the full German reports are in
[`docs/Gesamtbericht.md`](docs/Gesamtbericht.md) and [`docs/Preprint-Entwurf.md`](docs/Preprint-Entwurf.md).

> **Status:** superseded working material. The preprint draft in `docs/` was never submitted and is
> **not** a publication; several of its claims were later re-tested (see the studies in
> `../../studies/` and `../../docs/FINDINGS.md`). Scripts here are flat working scripts of an analysis
> session that load `ZL.txt` and each other via `exec(open(...).read())`. They are complete but not
> refactored, and comments are in German.

**Nothing has been deciphered.**

## Findings as of 4 October 2026 (with what happened to them later)

| # | Finding (October) | Later status |
|---|---|---|
| 1 | **Text knows image, weakly:** the chol/chor/shol/shor family is rarer on herbal pages with an emphasised root; stratified by Currier language −1.6 per 100 words, p ≈ 0.01 (0.02 corrected over 81 families). A pre-registered replication on 17 further pages had no power. | Re-tested in study 10 with a stricter feature ("alien root", κ 0.81): **p 0.0028, confirmed** on the same pages; AI coders only. |
| 2 | **Copying with variation, three hands, one rate:** near-twins +6.1 to +7.1 points per scribal hand, in mid-line rather than at the edges. | Developed into generator model D (studies 02–03); later shown to be too short-ranged (study 12). |
| 3 | **Paragraph first words are page-specific** in all sections: hapax share 41–59 % vs 11–21 % at ordinary line starts, also after removing the gallows initial. | Stands; related to the line-start findings in study 04. |
| 4 | **Function words are missing**, also against a herbal of the same genre (UVM MS 2: top-10 words 26 % of tokens vs 17 % in Voynich). | Stands (descriptive). |

Also: 10 % of tokens are ordering variants of the same glyph inventory, hand-dependent (hand 1
dchey/ckhey, hands 2–3 chedy/cheky); the zodiac carries exactly 30 labels per sign, no degree
numbers; **17 hypotheses excluded by measurement** (simple substitution, "spoon language"
(Löffelsprache), compression, shorthand, verbose cipher, homophones, codebook, Rugg grille,
self-citation as sole mechanism, syllabary, agglutination, numbers, Llull, leet, mirror writing,
f57v key, magic formulae, running shift per word). The Takahashi transliteration (IT2a) was used as
a cross-check; a comparison with the Rohonc Codex is included.

## Reproduce (original layout)

```sh
pip install pillow           # only for image helper scripts
./fetch_data.sh              # ZL3b-n, IT2a-n, GC2a-n from voynich.nu
python3 qtest.py             # loader + q-prefix analysis (exec'd by many scripts)
python3 imgcorr.py           # image features vs word families, 110 pages (feats.txt)
python3 rep_test.py          # pre-registered replication (prereg_rep.txt, feats_rep.txt)
python3 para.py && python3 slot.py && python3 shift.py
```

Comparison corpora (`la.txt` Augustine, `it.txt` Dante, `de.txt` Faust, Czech, Finnish Kalevala,
Hungarian, Chinese pinyin, Vietnamese) are not included; any plain text of ≥ 30,000 words in the
language gives the same orders of magnitude. The Rohonc transcription (`kt/`, Király & Tokai via
rechnitzer-kodex.hu) is not included; `ktfetch.sh` downloads it.

## Key scripts

| Script | Purpose |
|---|---|
| `tests.py`, `qtest.py`, `para.py` | ZL loader with page metadata (section, language, hand, paragraph marks) |
| `common.py`, `opt.py`, `stream.py`, `hybrid2.py`, `residual.py` | metrics (h2, positional fidelity, twins, coupling, Zipf) and generative models; hybrid block stream + 15 % copying |
| `imgcorr*.py`, `rep_test.py` | image features ↔ word families, permutation tests, second rater Kimi, negative control Gemini, replication |
| `scribe.py`, `twins.py`, `variants.py` | scribal hands, near-twins, copy variants |
| `slot.py` | ordering variants of the same glyph inventory (slot grammar test) |
| `shift.py` | running shift per word (distance profile, period search) |
| `dialekt.py` | Middle High German / Early New High German texts vs Voynich |
| `combo*.py` | combined period ciphers (abbreviation + homophones + nulls + function-word fusion; nomenclator) |
| `zod.py` | zodiac labels |
| `sterne_cmp.py` | stars section vs Antidotarium Nicolai 1471 and Tesoro de' poveri 1494 |
| `alch98.py`, `uvmstat.py` | alchemical herbals (98 chapter names), UVM MS 2 formula statistics |
| `rohonc_cmp.py`, `rohonc2.py` | Rohonc Codex comparison |
| `loeffel.py`, `steno.py`, `leet.py`, `zahlen.py`, `llull.py`, `grille.py`, `lazy.py`, `codebook.py`, `selfcite*.py`, `agglut.py`, `viet.py`, `pinyin_test.py`, `sukhotin.py` | single hypothesis tests |

## Data files (own work)

| File | Content |
|---|---|
| `feats.txt` | image features of 110 herbal pages f1v–f57r (root emphasised, large leaves, conspicuous flower), blind rating by Claude |
| `feats_kimi.txt`, `kimi.csv`, `feats_cons.txt` | independent second rating (Kimi), consensus pages |
| `feats_gemini.txt`, `gemini.csv` | Gemini rating used as negative control (κ ≈ 0) |
| `prereg_rep.txt`, `feats_rep.txt` | pre-registration and blind rating of the 17 replication pages |
| `herbidx.json`, `uvm_idx.json`, `bod_idx.json` | folio → scan mappings (archive.org, UVM IIIF, Bodleian IIIF) |
| `alch98.txt` | the 98 plant names of the alchemical herbals (after Philip Neal / Segre Rutz) |
| `uvm_entries.txt` | own transcription of 13 entries from UVM MS 2 (Italian herbal, 15th c.) |
| `ap_aries.txt`, `ap_pisces.txt` | degree texts Aries and Pisces from the Astrolabium Planum (Augsburg 1488) |

All image raters are AI models (Claude, Kimi; Gemini as negative control).
