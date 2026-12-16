# Ou-Prüfstand: offene Punkte erledigt (16.12.2026)

Fortsetzung von `ERGEBNIS.md`, Abschnitt 4. Skripte `scripts/` (ks_varianten.py, c2–c5, wortlaenge.py), Daten `data/c2_*`, `c3_*`, `c4_beide.json`, `c5_*`.

## Kurzfassung
1. **Paper-KS für M2/M3 ist wörtlich unbrauchbar.** Ein KS-Test von 30 Laufwerten gegen *einen* Voynich-Wert hat immer D ≥ 0,5, also p < 10⁻⁶: jedes Modell fällt durch, auch L8b. Ou kann das nicht gerechnet haben. Sinnvolle Lesart (Block-KS, 10 gleich große Blöcke je Text): Dann bestehen M2 nur Ous Abschnittsmodelle L8–L8d, M3 nur L8b (beide Korpus-Settings). Grund: Voynichs Zeichenentropie schwankt zwischen Textteilen stark (Block-SD 0,11–0,14 bit), stationäre Modelle kaum (0,01). Mit Block-KS wird M2 zu einem Abschnitts-Test. L8b bleibt bei 7/8 (IT) bzw. 6/8 (ZL); die Kernaussage aus ERGEBNIS.md (L8b schafft mit korrigiertem M1/M8 alle 8) ändert sich nicht.
2. **Wortlängen-Fix für D/G wirkt.** Ursache gefunden: D/G bauen neue Wörter aus k Bausteinen, die unabhängig von k und Position gezogen werden; echte Bausteine sind das nicht (Ein-Baustein-Wörter im Mittel 4,3 Glyphen, Bausteine in Mehrbaustein-Wörtern kürzer). Fix „Bauplan“: Bausteinzahl und Länge jedes Bausteins von einem echten Voynich-Wort übernehmen, Bausteine gleicher Position und Länge einsetzen; ersetzte Bausteine behalten Position und Länge. Längen-KS D 0,166 → 0,018, G 0,204 → 0,039. Nebeneffekt: Starrheit h2/h1 0,62–0,64 → 0,58–0,59 (Voynich 0,57), ohne dass Starrheit im Fix steckt.
3. **Currier-eigene Bausteine** (A-Seiten aus A-Inventar, B-Seiten aus B-Inventar) erzeugen erstmals ein Currier-Signal in unseren Modellen: Streuung P(B) 0,07–0,09 → 0,15 (nur Bausteine) bzw. 0,23–0,24 (Bausteine + Bauplan), Voynich 0,27.
4. **Beide Prüfstände zusammen:** Bestes Modell G_PL_cur: korrigierter Ou-Prüfstand 5/8 (M1, M2, M3, M7, M8; Ou-Code-Regeln 3/8, D 1,65), unser 9er-Abstand 5,1 (Studie-03-Messung; D 9,2, G 12,2; H5a 6,0 und H5b 6,6 im selben Lauf). D_PL_cur_gem (auf beide Prüfstände gemeinsam kalibriert) ebenfalls 5/8 korrigiert, Ou-D 1,55, Abstand 5,1, Längen-KS 0,014. **Kein Modell besteht alle 8, kein einzelner Lauf.** Es fehlen M4 (STTR zu niedrig), M5 (Längen) und M6 (nPMI) bzw. M2/M3.
5. **M5 ist bei dieser Textlänge praktisch ein Gleichheitstest:** Kritisches KS-D bei 2 × 34.560 Tokens ≈ 0,0103. D_PL_cur_gem liegt mit 0,014 nah dran und fällt trotzdem durch (p 0,02); nur L8b (zieht echte Voynich-Wörter, KS-D 0,004) besteht.
6. **LSTM mit 15 Epochen** (Nachtrag, `run_lstm15.py`, `c6_lstm15.py`): 1/8, D 2,26 (4 Epochen 2,42; Ou 2,56). Besteht nur das wirkungslose M8, mit korrekter Basis 0/8. Trainingsverlust 0,31 nats/Zeichen (0,44 bit) weit unter Voynichs H1char 2,16 bit → Auswendiglernen; dadurch trifft es zufällig die Currier-Streuung (0,275 vs 0,272), weil es gelernte Passagen wiedergibt. Ous „LSTM scheitert“ stimmt, aber wegen Überanpassung an 36k Tokens, nicht weil Folgemodelle grundsätzlich scheitern.

## 1. KS-Lesarten für M2/M3 (`ks_varianten.py`, `c2_ks_ou_modelle.py`)
Paper 3.2: „KS test on 30 per-run values vs. the Voynich value, p > 0.05“. Code: |Mittel − Voynich| < 0,10.
- **V0 wörtlich:** Einstichproben-KS gegen Punktmasse am Voynich-Wert. D ≥ 0,5 bei jeder Stichprobe, p ≤ 1,8·10⁻⁷ (L8b), meist D = 1. Alle 16 Modelle fallen in M2 und M3 durch. Nicht als Test verwendbar.
- **V1 Lauf-Spanne:** Voynich-Wert innerhalb der Laufwerte (zweiseitiger empirischer p > 0,05). M2: Markov- und Unigramm-Modelle bestehen (Laufwerte liegen um 2,16 wie Voynich); M3: **kein** Modell (Lauf-SD ~0,005 bit, alle Mittel daneben). Zu streng, um etwas zu lernen.
- **V2 Block-KS:** Text in 10 Blöcke, M2/M3 je Block, Zwei-Stichproben-KS Voynich-Blöcke (10) gegen Modell-Blöcke (10 Läufe × 10).

| Modell (IT, Ou-Parser) | Code M2/M3 | V2 M2 p | V2 M3 p | Pass Code → mit V2 |
|---|---|---|---|---|
| L1 Unigramm | ✓/✗ | 0,001 | 0,085 | 3 → 3 |
| L3 Zeichen-Markov O4 | ✓/✗ | 0,002 | 0,085 | 3 → 3 |
| L4 Wort-Markov O3 | ✗/✗ | 0,134 | 0,062 | 3 → 5 (Zufall: Läufe extrem streuend, SD 0,83) |
| L8 Abschnitts-Bigramm | ✓/✗ | 0,809 | 0,085 | 5 → 6 |
| **L8b** | ✓/✓ | **0,609** | **0,231** | **7 → 7** |
| L8c | ✓/✗ | 0,372 | 0,296 | 3 → 4 |
| L8d | ✓/✗ | 0,085 | 0,011 | 3 → 3 |

ZL sauber: L8b 6 → 6 (p 0,46 / 0,33), L8 4 → 4; jedes stationäre Modell, das M2 nach Code besteht, verliert es mit V2. Voynich-Blöcke: M2 2,08 ± 0,14 (IT) bzw. 2,00 ± 0,11 (ZL); stationäre Modelle ± 0,01.
Urteil: V2 ist die einzige Lesart, die etwas misst, und dann misst M2 Abschnittswechsel. Ous Satz, M2 messe „constrained writing system“, trifft nur den Mittelwert.

## 2. Wortlängen-Fix (`wortlaenge.py`, `c3_kalibrierung.py`)
- Diagnose: Bausteine („Durchläufe“ durch die Slotfolge, Studie 02) haben je nach Wortform andere Längen: Ein-Baustein-Wörter 4,31 Glyphen, 2 Bausteine zusammen 5,62, 3 Bausteine 6,84. D/G ziehen Bausteine unabhängig → Längen 1–13+ fast gleich verteilt (D: 10 % Ein-Glyph-, 6 % ≥ 12-Glyph-Wörter; Voynich 3,5 % / 0,1 %).
- Modi: `P` = Baustein aus seiner Positionsklasse (ganz/erster/mittlerer/letzter); `PL` = Bauplan (k und Bausteinlängen) von einem echten Wort, Baustein gleicher Position und Länge. GenDX/GenGX reproduzieren mit Modus '' D und G bitgenau (geprüft, 3.000 Wörter).
- Neu kalibriert (Zufallssuche 300 Punkte, 1 Saat; beste 5 mit 3 Saaten; Verlust = 9er-Abstand + Längen-KS/0,02):

| Modell | Abstand | Längen-KS | h2/h1 | Parameter |
|---|---|---|---|---|
| D (alt, beste Neukalibrierung) | 8,9 | 0,149 | 0,634 | q 0,7 mut 0,9 K 5 |
| D_P | 6,0 | 0,094 | 0,615 | q 0,6 mut 1,0 K 10 |
| **D_PL** | **5,6** | **0,014** | **0,588** | q 0,3 mut 0,9 K 5 |
| G (alt) | 9,8 | 0,160 | 0,610 | |
| G_P | 5,6 | 0,083 | 0,594 | |
| G_PL | 6,2 | 0,040 | 0,583 | |

Auffällig: Mit Bauplan sinkt die Kopierrate (q 0,3–0,5 statt 0,8–0,9), weil eine längentreue Ersetzung mehr Nah-Varianten (Levenshtein 1) erzeugt.

## 3. Currier-eigene Bausteine und beide Prüfstände (`c4_beide_pruefstaende.py`, `c5_gemeinsam.py`)
Setting wie b2 (ZL 3b, Fließtext, `<->` = Grenze, Tokens ≥ 2), 30 Läufe. „korr.“ = M1 Ränge 1–500, M7 gegen Gleich-Block-Matrix, M8 = Streuung P(B) (siehe ERGEBNIS.md). Abstand = Studie-03-9er-Abstand auf Rohtext (inkl. Ein-Glyph-Wörtern, wie Studien 03/12).

| Modell | Ou Code | Ou korr. | Ou-D | Abstand | h2/h1 | Längen-KS | Streuung P(B) | Block-KS p M2/M3 |
|---|---|---|---|---|---|---|---|---|
| Voynich | – | – | – | 0 | 0,569 | 0 | 0,272 | – |
| D | 1/8 | 1/8 | 3,66 | 9,2 | 0,644 | 0,166 | 0,087 | 0,000/0,000 |
| G | 1/8 | 3/8 | 2,72 | 12,2 | 0,619 | 0,204 | 0,074 | 0,000/0,216 |
| D_PL | 1/8 | 3/8 | 2,27 | 5,3 | 0,586 | 0,018 | 0,083 | 0,000/0,000 |
| G_PL | 1/8 | 2/8 | 1,94 | 6,2 | 0,585 | 0,039 | 0,095 | 0,000/0,001 |
| G_cur (nur Bausteine) | 1/8 | 2/8 | 2,65 | 10,4 | 0,624 | 0,200 | 0,152 | 0,000/0,526 |
| D_PL_cur | 2/8 | 4/8 | 1,89 | **4,3** | 0,589 | 0,023 | 0,230 | 0,001/0,067 |
| **G_PL_cur** | 3/8 | **5/8** | 1,65 | 5,1 | 0,586 | 0,058 | 0,225 | 0,042/**0,631** |
| **D_PL_cur_gem** | 3/8 | **5/8** | **1,55** | 5,1 | 0,587 | **0,014** | **0,240** | 0,010/0,067 |
| G_PL_cur_gem | 3/8 | 4/8 | 1,72 | 7,4 | 0,591 | 0,070 | 0,217 | 0,002/0,179 |
| H5a (Studie 12) | 3/8 | 4/8 | 1,61 | 6,0 | 0,582 | 0,054 | 0,064 | 0,000/0,016 |
| H5b (Studie 12) | 3/8 | 4/8 | **1,35** | 6,6 | **0,555** | 0,089 | 0,064 | 0,010/0,093 |

Bestanden (korr.): G_PL_cur M1 M2 M3 M7 M8; D_PL_cur_gem M1 M4 M6 M7 M8. Durchgefallen: G_PL_cur M4 (STTR 0,475 vs 0,515), M5, M6 (nPMI 0,117 vs 0,147); D_PL_cur_gem M2 (2,187 vs 2,084, knapp), M3 (4,22 vs 4,44), M5 (KS-D 0,014, p 0,02).
Gemeinsame Kalibrierung (`c5`, 150 Punktpaare A/B, Verlust = Abstand + 8 × Ou-D korr., beste 5 + Startpunkt mit 3 Saaten): hilft bei D (Verlust 15,0 → 12,3), nicht bei G (Startpunkt der getrennten Kalibrierung gleich gut; Einzelsaat-Auswahl rauscht).
Hinweis: H5b besteht hier 3/8 nach Ou-Code (Studie 12: 4/8 mit 10 Läufen); M3 4,34 liegt knapp außerhalb ± 0,10. Unterschiede nur Saaten/Laufzahl.

## Bewertung
- Der Wortlängen-Mangel aus ERGEBNIS.md ist behoben, und er war ein Baufehler der Generatoren, kein Befund über Voynich.
- Die Starrheit (h2/h1) sinkt mit dem Bauplan von allein auf 0,58–0,59: Ein Teil der „Starrheitslücke“ der Kopiermodelle kam von zu frei kombinierten Bausteinen. Rest-Lücke 0,015–0,02 (H5b trifft sie mit fester Affix-Tabelle besser: 0,555).
- Currier A/B lässt sich durch getrennte Bausteinvorräte erzeugen, ohne Bedeutung. Das passt zu „zwei Schreib-Gewohnheiten“, sagt aber nichts über Inhalt.
- Beide Prüfstände zugleich: bester bisheriger Stand (5/8 korr. + Abstand 4,3–5,1), aber weiter nicht 8/8. Offene Kennzahlen: STTR/nPMI (Wortschatz-Dichte und Wortpaar-Bindung) und die extrem strenge Längenprüfung.
- Nächster sinnvoller Schritt: H5-Affixtabelle mit Currier-eigenem Inventar und Bauplan-Längen kombinieren (H5 trifft M2/Starrheit, G_PL_cur trifft Currier/M3).

## Offen
- Parameterwahl aus 1-Saat-Suchen; Endwerte immer mit 30 frischen Läufen gemessen.
