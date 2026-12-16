# Plan 7: Modell G getrennt für Currier A und B, dann Kanalsuche nur in B (25.11.2026)

Status: **festgelegt vor dem Rechnen.** Auslöser: Kanalsuche 5 (`ERGEBNIS7_KANALSUCHE5.md`): S2-Überschuss gegen G nur in Currier B (25/25 Kanäle, A 2/25). Denis 25.11., 00:02: „ok mach“.

## 1. Teiltexte
- **A** = Seiten mit Sprache A (114 Seiten, 11.231 Wörter), **B** = Seiten mit Sprache B (82 Seiten, 23.234 Wörter). Seiten ohne Sprachangabe (27) fallen raus.
- Ziele je Teiltext neu gemessen: 9 Kennzahlen (`allstats` auf den Wörtern des Teiltexts, Saat 131), S1/S2 von A1, A2, A9, S1 von B1, Kopieranteil und Median-Rang. Generiert wird je Teiltext genau so viele Wörter, zugeschnitten auf dieselben Seiten/Zeilen.
- Hinweis: Die Kennzahl-Skalen stammen vom Gesamttext; im kleineren A schwanken die Werte stärker. Wird so hingenommen.

## 2. Kalibrierung je Teiltext (Verlust wie Plan 5)
- Gitter: Plan-5-Gitter vereinigt mit Feinsuche-Werten: pF {0,15 0,2 0,25 0,35 0,5 0,65}, q {0,5 0,7 0,8 0,85 0,9}, mutD {0,8 0,9 1,0}, K {10 15 20 30}, e {0 0,5 0,9}, Np {1000 3000}, a {0,7 0,8 1,0}, m {10 20 30 40 60}, n {10 15 25 60}, r_new {0,2 0,3 0,6 1,0}, mutF {0,3 0,6}, betaF {0 1}.
- 200 Zufallskonfigurationen (Saat 7007 für A, 7008 für B), je 1 Text, dazu als Startpunkt `GPAR` aus Kanalsuche 5.
- Die 8 besten mit Abstand ≤ 11 (nach Folge-Verlust) mit 3 Saaten; Annahme-Kandidaten mit 3 **neuen** Saaten bestätigen (höchstens 3 Versuche).
- **Annahme streng:** Mittel 3 Saaten Abstand ≤ 9, Folge-Verlust ≤ 15, |Δ h2/h1| ≤ 0,05, in beiden Saatsätzen.
- **Annahme gelockert** (wie Kanalsuche 5): dasselbe mit Abstand ≤ 11. Nur wenn streng nichts besteht; wird im Ergebnis so markiert.
- **Abbruch:** B besteht auch gelockert nicht → keine Kanalsuche B, Pareto-Front berichten. A wird nur berichtet (keine Kanalsuche A).

## 3. Kanalsuche B (nur bei Annahme für B)
- Voynich-Messung neu auf den B-Seiten (alle Kanäle außer N2-Teil und C10; M1 mit 100 Mischungen wie Lauf 1).
- N1 = 200 G_B-Texte (Saaten 10000+i) auf B-Seiten; Familien und Schwellen wie Kanalsuche 5, Kalibrierkanäle A1, A2, A9, B1 (+ `_innen`) raus, A3/A4 eingeschränkt, C1 nicht bewertet.
- Kontrollen: 900 mit G_B als Träger auf B-Seiten (10 je Klartext und Zelle).
- **Replikation innerhalb B** (statt A/B): Hand 2 gegen übrige B-Hände, und ungerade gegen gerade B-Seiten (Seitenreihenfolge im Text), für die stärksten ≤ 25 Prüfkanäle über Schwelle gegen 100 G_B-Texte.
- **Signal** = über Schwelle und p < 0,01 in allen vier Teilen. **Treffer** = Signal + M4-S4b auf ganz B über dem Maximum aller Nulltexte; dann zusätzlich Prüfung in beiden Teilen von Hand 2 / Rest mit demselben Schlüssel (M4: ≤ 5 Signal-Kanäle, 4 Neustarts, 5 Nulltexte, 8 Sprachen; bei formalem Treffer Markov-1-Gegenprobe mit 20 Ersatzfolgen).
- Urteile sonst wie Plan 1, Abschnitt 7.
