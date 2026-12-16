# Plan 4: Modell F (lokales Teilvokabular statt Abschreiben) – festgelegt vor dem Rechnen (24.11.2026)

Auslöser: `ERGEBNIS3_MODELL_E.md`. Freigabe: Denis „mach gerne weiter“, Koordinator: Modell F rechnen, Abbruchregel vorher festlegen.

## Modell F (`basis.GenF`)
- **Pool:** Np Wörter, gebaut wie D-Frischwörter (Bausteine aus `runs.pkl`, Bausteinzahl nach Voynich-Verteilung), Zipf-Gewicht Rang^−a.
- **Abschnitte** von n Wörtern (Textstrom, unabhängig von Zeilen). Je Abschnitt Teilvokabular aus m Pool-Wörtern (nach Zipf gezogen); beim Abschnittswechsel wird ein Anteil r davon neu gezogen.
- **Wortwahl:** mit Wahrscheinlichkeit p aus dem Teilvokabular (Gewicht Zipf × Anschluss-Passung wie D, beta = 1), danach mit Wahrscheinlichkeit mut eine Mutation wie D; sonst frisches Wort mit Anschlussregel wie D.
- **Kein Abschreiben aus dem Wortfenster.**
Gitter: Np {300, 1000, 3000}, a {0,8; 1,0; 1,2}, m {5, 10, 20, 40}, n {10, 25, 60}, r {0,3; 0,6; 1,0}, p {0,4; 0,6; 0,8; 0,9}, mut {0; 0,3; 0,6}.

## Kalibrierung
Ziele und Verlust wie Plan 3 (9 Kennzahlen, S1/S2 A1/A2/A9, S1 B1, Kopieranteil 31 %, Median-Rang 39). 200 Zufallskonfigurationen, die 5 besten **unter Abstand ≤ 9** nach Folge-Verlust mit 3 Saaten nachrechnen.

## Abbruchregel (vorab)
**F wird angenommen, wenn eine Konfiguration im Mittel von 3 Saaten Abstand ≤ 9 UND Folge-Verlust ≤ 15 erreicht** (zum Vergleich: D 59,5; bester D2-Kompromiss 23,3; E erreichte Abstand ≤ 9 nie).
- Angenommen → Kanalsuche 4 wie Plan 3 mit F als Null (200 Texte), Kalibrierkanäle nicht auswertbar, C1 nicht neu bewertet.
- Nicht angenommen → Abbruch, Kanalsuche entfällt, Pareto-Front berichten. Keine weitere Stufe in diesem Thread.
