# Ergebnis Plan 8: G_B mit B-Bausteinen + Kanalsuche A (25.11.2026)

**Kurz:**
1. **G_B (Bausteine nur aus B): ABBRUCH, aber knapp.** Mit dem B-eigenen Bauinventar wird G in B deutlich besser (Abstand 8,7 / Folge 8,0 statt 10,7 / 8,1), die Starrheit bleibt aber bei h2/h1 **0,580** (Ziel 0,516, erlaubt ± 0,05). Kanalsuche B entfällt nach Regel.
2. **Kanalsuche A gegen G_A (gelockerte Null): kein Signal, kein lesbarer Kanal.** 48 Prüfkanäle liegen über der Schwelle, alle über S1 (Fernfolge), aber keiner hält in allen vier Teilen. Der Überschuss sitzt fast nur in der **zweiten Hälfte der A-Seiten** (21 von 25 Kanälen, erste Hälfte 3 von 25) → Abschnittseffekt, kein Kanal. Urteil: **unentschieden**, weil P1c und P3 unter 90 % bleiben. P1a/P1b-artige Kanäle (≥ ½ Buchstabe je Wort im ersten Token bzw. Slot 3+6, ε ≤ 0,2) sind in A gegen diese Null **ausgeschlossen** (Erkennung 90–100 %).

## Teil 1: G_B
Methode: `basis.set_inventory('B')` (Schalter `KS_INV=B`): Läufe, Häufigkeiten, Bausteinzahl, Anschlussregel und Passungstabelle nur aus den 23.234 B-Wörtern (23.204 zerlegbar, 1.290 Baustein-Typen). Slot-Grammatik bleibt. Kalibrierung `skripte/k8_kalib.py`, Daten `daten/k8_kalib_B.json`.
- Einzelläufe: Abstand ≤ 11 bei 44/201 (mit Gesamtinventar: 21), ≤ 9 bei 13 (vorher 2).
- 3 Saaten, beste (Abstand / Folge / h2/h1): **8,7 / 8,0 / 0,580** · 10,4/8,4/0,589 · 11,3/8,5/0,588 · 11,0/10,7/0,575 · 9,8/11,0/0,585 · 10,1/11,5/0,573. Starrheit immer 0,56–0,59 → kein Kandidat.
- Einzelläufe mit h2/h1 ≤ 0,566 gibt es jetzt mit gutem Abstand (8,4/17,1/0,564; 8,5/16,4/0,545; **9,1/11,5/0,563**), sie kamen aber nach der Vorabregel (Auswahl nach Folge-Verlust) nicht in die 3-Saaten-Runde.
- Deutung: Der Verdacht aus Plan 7 bestätigt sich teilweise. B-Bausteine bringen h2/h1 von 0,60 auf 0,58 und den Abstand unter 9. Der Rest der B-Starrheit (≈ 0,06) ist noch nicht erklärt.

## Teil 2: Kanalsuche A
Null G_A: pF 0,25, q 0,8, mutD 0,8, K 30, e 0,9, Np 1000, a 0,8, m 60, n 60, r_new 1,0, mutF 0,6, betaF 1 (Gesamtinventar; 9,4/9,4/0,592; **gelockert**). Ablauf Plan 7, Abschnitt 3 auf 114 A-Seiten (`skripte/k7_*.py` mit `KS_SUBL=A`), Daten `daten/k8A_*`.
- Schwellen: Haupt S1 z > 3,73, S2 z > 3,46; innen S1 > 3,55, S2 > 3,15.
- 301 Prüfkanäle: Median S1(V)/S1(G_A) = **1,76**; S1 unter G-Mittel nur in 27 %, S2 über G-Mittel in 47 % (S2 passt). **Über Schwelle: 48, alle S1**, Gruppen A11 26, A12 13, A10 3 (A10.3, A10.6_innen, A10.10_innen), A5 2, A6 2, A8 1, C5 1. Stärkste: A5 z 7,9, A6 7,8, A11.3-6_innen 6,8.
- Kalibrierkanäle (Info): A1 z S1 5,5 (!), B1 2,7 / −3,5.
- Replikation (25 Kanäle gegen 100 G_A-Texte, S1 p < 0,01): erste Hälfte 3, **zweite Hälfte 21**, ungerade 15, gerade 11. **In allen vier Teilen: keiner.** Knappste: A11.3-4 (p 0,0099/0,0099/0,0099/0,02), A12.1-3-11_innen (0,0099/0,0099/0,0099/0,12).
- M4 entfällt (kein Signalkanal).
- Kontrollen (Anteil erkannt, ε0 δ1 / ε0 δ½ / ε0,2 δ1 / ε0,2 δ½): P1a 1,00/1,00/0,90/0,95 · P1b 1,00/1,00/1,00/0,95 · P1c 1,00/1,00/1,00/**0,45** · P2 0,10*/1,00/0,00*/1,00 · P3 0,95/**0,45**/**0,55**/**0,10**. (*P2 δ 1 unrealistisch, Wortlängen explodieren.)

## Deutung
- In A ist das Bild umgekehrt zu B: Wortwechsel (S2) passt, aber Merkmale wiederholen sich über 2–6 Wörter stärker als in G_A, und zwar vor allem in der späteren Hälfte der A-Seiten. Das passt zu Abschnittswechseln innerhalb A (z. B. Kräuterteil gegen Pharma-Seiten), die ein Modell mit einem Parametersatz nicht abbildet.
- Eine Botschaft in einem der Kanäle ist damit in A nicht gefunden. Für eingebettete Merkmals-Chiffren der Art P1a/P1b ist A gegen G_A sauber negativ, für Endungs- (P1c) und Zeilenanfangs-Chiffren (P3) reicht die Nachweisstärke nicht.
