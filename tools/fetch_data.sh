#!/bin/sh
# Download the third-party inputs that are NOT redistributed in this repository.
# Everything lands in data/external/ (git-ignored). Run from the repository root:
#   sh tools/fetch_data.sh
# Check the terms of use of each source before you redistribute anything.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
EXT="$ROOT/data/external"
mkdir -p "$EXT/bib"

# 1. Voynich transliterations (R. Zandbergen / voynich.nu, IVTFF format)
curl -fsS -o "$EXT/ZL.txt"      https://www.voynich.nu/data/ZL3b-n.txt   # ZL 3b, main text for all studies
curl -fsS -o "$EXT/IT2a-n.txt"  https://www.voynich.nu/data/IT2a-n.txt   # Takahashi, cross-check + Ou replication
curl -fsS -o "$EXT/GC2a-n.txt"  https://www.voynich.nu/data/GC2a-n.txt || true

# 2. Parallel Bible corpus (christos-c/bible-corpus) used as language controls
B=https://raw.githubusercontent.com/christos-c/bible-corpus/master/bibles
for L in Latin German Dutch English French Italian Spanish Czech Polish Greek Hebrew Arabic \
         Turkish Finnish Hungarian Albanian Maori Indonesian Vietnamese; do
  curl -fsS -o "$EXT/bib/$L.xml" "$B/$L.xml"
done

echo "Done. Further corpora (Beda, Cato, Caesar, Apicius, Columella from The Latin Library;"
echo "Quran/Hebrew Bible for the abjad test) are described in docs/DATA.md and must be"
echo "placed manually under data/external/corp/ and data/external/lang/."
