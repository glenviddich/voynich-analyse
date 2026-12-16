# Plan 2: D auf Folgestruktur nachkalibrieren (Ergebnis, 24.11.2026)

Plan: `PLAN2_D_KALIBRIERUNG.md`. Skripte `skripte/t1–t5`, Generator `basis.GenD2`, Daten `daten/t1–t5*.json`.

## Kurzfassung
**Abbruchregel greift (Plan 2, Abschnitt 4, dritter Fall): In der D-Familie passen Oberfläche und Folgestruktur nicht zusammen.** Kein D2 trifft die Folgestruktur von Wortmerkmalen, ohne den 9-Kennzahl-Abstand über 9 zu treiben. Kanalsuche 2 entfällt deshalb wie vorab festgelegt.

Der Grund ist gefunden: **Voynich kopiert fast nur häufige Wörter, D kopiert alles.** Nah-Kopien (Token-Editdistanz ≤ 1 in den letzten 10 Wörtern) betreffen in Voynich 31 % der Wörter, Median-Häufigkeitsrang 39, 55 % aus den Top 50, nur 10 % seltene Wörter (Rang ≥ 500). In D: 60 % der Wörter, Median-Rang 171, 38 % seltene. Kopierte seltene Wörter tragen ihre Merkmale über mehrere Wörter weiter; daher kommt die 10-fach überhöhte Fernkopplung von D.

## Zahlen
- **Stufe 1** (`t1`, 160 Zufallskonfigurationen von GenD2: Schübe q_hi/q_lo/s, Randmutation e, Doppelmutation m2, Quellenalter λ, mut, K): Nur 8 Konfigurationen mit Abstand ≤ 9. Folge-Verlust D = 59,5, bester mit Abstand ≤ 9 = 26,9.
- **Stufe 2** (`t3`, nachträglich ergänzt, 120 Konfigurationen im aussichtsreichen Bereich; beste 5 mit 3 Saaten): bester Kompromiss q 0,8, s 0,05, mut 0,9, K 20, e 0,9, λ 0,05: Abstand 7,9 (max. 9,1), Folge-Verlust 23,3. A2-S1 0,18 statt 0,015, A9-S1 0,16 statt 0,012: immer noch 10–14× zu hoch.
- **Pareto-Front** (`t4_pareto.json`, alle 280 Läufe): Folgestruktur wird erst bei Abstand 13,6–19 getroffen. Dort fällt der lokale Kopierfaktor auf 1,13–1,20 (Voynich 1,65) und Wort-MI auf 0,02 (Voynich 0,12). Korrelation lokaler Kopierfaktor ~ Folge-Verlust: 0,74.
- **Kopierabstand** (`t2`): Quellen-Abstand in Voynich flacher (Lag 1: 16 %, Lag 10: 6 %) als in D (22 % / 4 %). Merkmal bleibt bei der Kopie erhalten: erstes Token V 59 % / D 79 %, letztes Token V 85 % / D 72 %, Tokenzahl V 64 % / D 76 %.
- **Was kopiert wird** (`t5`): siehe Kurzfassung. Der Stufe-2-Kompromiss liegt mit Median-Rang 127 und 37 % seltenen Wörtern nahe bei D.

## Deutung
- Die „lokale Ähnlichkeit“ von Voynich ist kein freies Abschreiben beliebiger Wörter. Sie entsteht im **häufigen Kernwortschatz** (daiin/aiin, chedy/shedy, qokeedy/qokedy …). Das passt zu `voynich-starrheit` (starrer, oft wiederholter Kern, besonders in B/M) und zur Quellenkarte (senkrechtes Abschreiben kaum über D).
- Damit ist Modell D in seiner jetzigen Form als Nullmodell für jede Folgestatistik ungeeignet. Die Kanalsuche 1 bleibt deshalb „unentschieden“ für die Merkmalskanäle. C1 (Zeilenanfänge) steht unabhängig davon.

## Nächster Schritt (Vorschlag, nicht gerechnet)
**Modell E = Kopieren mit Häufigkeitsbindung:** Die Kopierwahrscheinlichkeit einer Quelle steigt mit ihrer Häufigkeit (oder: Kopieren nur aus einem Kernlexikon, sonst frischer Wortbau). Ziel: Kopieranteil 31 %, Median-Rang ~40, lokaler Faktor 1,65 und Folgestruktur gleichzeitig. Gelingt das mit Abstand ≤ 9, Kanalsuche mit E als Null wiederholen (Skripte vorhanden, ca. 2 h).
