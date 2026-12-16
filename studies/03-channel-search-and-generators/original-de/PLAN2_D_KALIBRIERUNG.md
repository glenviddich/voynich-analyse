# Plan 2: Modell D auf Folgestruktur nachkalibrieren, dann Kanalsuche wiederholen (24.11.2026)

Status: **festgelegt vor dem Rechnen.** Auslöser: Kanalsuche 1 (`ERGEBNIS.md`): D kopiert über 2–10 Wörter zu beständig (Voynich-S1 im Median 9 % von D), Voynich kopiert in Schüben (B1). Denis hat am 24.11. „mach gerne weiter“ gesagt.

## 1. Neues Modell D2 (Erweiterung von D, `basis.GenD2`)
Parameter zusätzlich zu q, mut, K, beta:
- **Schübe:** zwei Zustände (Kopieren / frisch), Wechsel je Wort mit Wahrscheinlichkeit s; Kopierrate q_hi bzw. q_lo.
- **Randmutation:** Anteil e der Mutationen, die gezielt den ersten oder letzten Baustein treffen (statt zufällig).
- **Doppelmutation:** Wahrscheinlichkeit m2 einer zweiten Mutation.
- **Alter der Quelle:** Gewicht der Quelle ∝ Passung × exp(−λ·Alter).
D selbst ist der Sonderfall s=0, q_hi=q_lo=0,8, mut=0,8, e=0, m2=0, λ=0, K=10.

## 2. Kalibrierung (gegen Voynich, keine Kanalsuche)
- **Kalibrierziele:** 9 Kennzahlen (`altstats`), dazu S1 und S2 von **A1, A2, A9** und S1 von **B1**.
- Zufallssuche 160 Konfigurationen, je 1 Text; die besten 6 mit 3 Saaten nachgerechnet. Verlust = Summe 9-Kennzahl-Abstand + |ΔS1|/0,02 + |ΔS2|/0,01 (je Kanal) + |ΔS1(B1)|/0,003.
- **Annahme D2 nur, wenn** 9-Kennzahl-Abstand ≤ 9 bleibt (D: 7,7). Sonst Abbruch und melden.

## 3. Kanalsuche 2
Wie Plan 1, Abschnitte 4–7, mit D2 statt D als N1 (200 Texte) und als Träger der Positivkontrollen (900 Texte). N2-Teil und C10 ändern sich nicht (hängen nicht an D), werden nicht neu gerechnet.
- **Kalibrierkanäle** A1, A2, A9, B1 (und ihre `_innen`-Varianten) sind **nicht auswertbar** (zirkulär) und fallen aus der Familie. Ebenfalls nur eingeschränkt: A3/A4 (enthalten A1/A2).
- Alle anderen Kanäle = **Prüfkanäle**. Urteile wie Plan 1, Abschnitt 7.
- Löser M4 nur auf Prüfkanälen mit Signal (höchstens 5, stärkste zuerst), 4 Neustarts, 5 Nulltexte, 8 Sprachen, Markov-1-Gegenprobe wie s13 gleich mitrechnen.

## 4. Was welches Ergebnis heißt
- D2 trifft die Kalibrierziele und Prüfkanäle liegen im D2-Band → D2 erklärt die Folgestruktur mit; Kanalsuche ohne Signal → mit Nachweisgrenzen ein **sauberes Nein** oder **unentschieden** (wie Plan 1).
- Prüfkanäle weichen weiter ab → konkrete Stelle, die weder D noch D2 erklärt → Signal, M4.
- D2 schafft die Kalibrierziele nicht ohne Abstand > 9 → Befund „Folgestruktur und Oberfläche passen in der D-Familie nicht zusammen“, Kanalsuche 2 entfällt.
