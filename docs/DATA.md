# Data

## Principle

The repository contains **code, own codings and derived numbers only.** Third-party data
(transliterations, corpora, images, other researchers' tables and papers) are **not redistributed**.
They are downloaded or placed locally under `data/external/` (git-ignored). Paths are configured in
`.env` (template [`.env.example`](../.env.example); `tools/env.sh` exports absolute defaults).

## Third-party inputs

| Input | Source | How to obtain | Used by |
|---|---|---|---|
| ZL 3b transliteration (IVTFF, EVA) | R. Zandbergen, voynich.nu (`ZL3b-n.txt`) | `tools/fetch_data.sh` → `data/external/ZL.txt` | all studies |
| IT2a transliteration | T. Takahashi, via voynich.nu (`IT2a-n.txt`) | `tools/fetch_data.sh` | 10 (cross-check), 11 (Ou's corpus) |
| GC2a transliteration | G. Claston, via voynich.nu | `tools/fetch_data.sh` | legacy |
| RF1b transliteration | R. Zandbergen, voynich.nu | manual | 06 (parser check) |
| Parallel Bible corpus (19 languages) | christos-c/bible-corpus (GitHub) | `tools/fetch_data.sh` → `data/external/bib/` | 02, 03, 07, 11, 12 |
| Latin plain texts (Beda, Cato, Caesar, Apicius, Columella) | The Latin Library | manual → `data/external/corp/` | 02, 05 |
| Arabic (Quran), Hebrew Bible, other plain texts for abjad tests | public-domain editions | manual → `data/external/lang/` | 02 |
| Beinecke MS 408 images | Yale Beinecke Library IIIF | scripts download on demand | 06, 08, 09, 10, 13, 15 |
| Herbals Casanatense 459, Sloane 4016, Egerton 747 (images) | Wikimedia Commons; Library of Congress item 2021667882; British Library | `studies/15…/scripts/kraeuterbuch_laden.py` (Commons part), rest manual | 15 (viewing only) |
| Stolfi zodiac tables, Report 091 | J. Stolfi, unicamp.br | manual → `data/external/stolfi/` (`BL_STOLFI`) | 06 |
| Brindley visual scores (`all_visual_scores.json`) | Brindley 2026, Zenodo 19372575 | manual (`CC_BRINDLEY`) | 10 |
| Ou (2026) preprint and code | Research Square rs-9755825; github.com/yangou2012/voynich_stt | read/clone yourself | 11 |
| Rohonc Codex transcription | Király & Tokai, rechnitzer-kodex.hu | `legacy/…/ktfetch.sh` | legacy |
| Diplomatic transcriptions with original lines | CoReMA (Graz), Zenodo 8407213, 8362890, 17911438, 7506657, 13757090, 17193069, 17533798 | manual → `data/external/manuscripts/` (`LI_DL`) | 16 |

Check the terms of use of each source before redistributing anything.

## Own data in this repository

| Data | Where | Notes |
|---|---|---|
| Image codings (pharma, zodiac, herbal, bio quire) | `studies/06…/data`, `08…/data`, `09…/data`, `10…/data`, `15…/data` | AI coders; frozen with timestamps / SHA-256 before analysis |
| Test outputs (`*.json`, `*.out`) | `studies/*/data`, `studies/*/scripts` | as produced by the runs reported |
| Ou baseline statistics | `studies/11…/data/ou_baseline_stats.json` | numbers only |
| Legacy ratings and own transcriptions | `legacy/2026-10-initial-survey/` | e.g. 13 entries of UVM MS 2 |

## Excluded for size

Null-model dumps of study 03 (`*_null.json.gz`, 6–7 MB each) and the 298 zodiac crops of study 08
(regenerable with `crops.py`) are not committed. Pickles `runs.pkl`/`slots.pkl` are regenerated from
study 02 (`s1.py`, `s2.py`).
