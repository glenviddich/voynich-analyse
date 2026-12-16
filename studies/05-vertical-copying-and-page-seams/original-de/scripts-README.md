# Quellenkarte-Skripte (24.11.2026)
Arbeitsordner-Layout: `w/dl/ZL.txt` (ZL3b-n.txt), `w/raw/` (bede.words, cato.words, caes.words, German.xml, Italian.xml, Latin.xml),
`w/skripte/` = Kopie von tierkreis/skripte (mit neu gerechneten runs.pkl/slots.pkl via s1.py, s2.py), `w/q/` = diese Skripte
(Symlinks dl -> ../dl, runs.pkl/slots.pkl -> ../skripte/). sig.py erwartet Korpora unter dem alten Scratchpad-Pfad (corp/caes.words, bede.words, bib/*.xml).
Reihenfolge: qparse (Parser) -> qdata (Korpora/Raster) -> qcore (Zählung, Nullmodelle, V-Bootstrap) -> a1_kontrollen -> a2_voynich -> b_naht (B0/B1) -> b2_kette -> c_gegenprobe.
d0check.py: Modell D nachrechnen (Abstand 8,11). Ausgaben *.out.
