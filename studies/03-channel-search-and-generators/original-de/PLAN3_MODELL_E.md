# Plan 3: Modell E (Kopieren mit Häufigkeitsbindung) und Kanalsuche 3 (24.11.2026)

Festgelegt vor dem Rechnen. Auslöser: `ERGEBNIS2_D_KALIBRIERUNG.md` (Voynich kopiert fast nur häufige Wörter). Freigabe: Denis „mach gerne weiter“, Koordinator bestätigt Modell E.

## Modell E (`basis.GenE`)
D2 plus **Häufigkeitsbindung**: Gewicht der Kopierquelle = Passung × exp(−λ·Alter) × (n(w)+1)^γ, n(w) = bisherige Häufigkeit des Quellworts im erzeugten Text. Zusätzlich **Kernschwelle** c: Quellen mit n(w) < c werden nicht kopiert (Wort wird frisch gebaut). γ ∈ {0; 0,5; 1; 1,5; 2}, c ∈ {0; 2; 5; 10}, übrige Parameter wie D2.

## Kalibrierung
- Ziele wie Plan 2 (9 Kennzahlen, S1/S2 von A1, A2, A9, S1 von B1), **zusätzlich** Kopier-Diagnose aus `t5`: Anteil Nah-Kopien (Voynich 31 %), Median-Rang der Kopien (39). Verlust = Plan 2 + |ΔAnteil|/0,03 + |Δlog Rang|/0,3.
- 200 Zufallskonfigurationen, beste 6 mit 3 Saaten. **Annahme nur bei Abstand ≤ 9 (Mittel der 3 Saaten).** Sonst Abbruch.

## Kanalsuche 3 (nur wenn E angenommen)
Wie Plan 1 mit E statt D (200 Nulltexte, 900 Kontrolltexte mit E als Träger). Kalibrierkanäle A1, A2, A9, B1 (+ `_innen`) nicht auswertbar, A3/A4 eingeschränkt. Laut Thread Zeilenanfang (`zeilenanfang/ERGEBNIS.md`) ist das erste Randzeichen der Zeile ein Sonderelement: C1 wird nicht neu bewertet. Voynich-Messung aus Lauf 1 (`s3_voynich.json`) wird wiederverwendet (hängt nicht am Nullmodell). Hälften: alle Prüfkanäle über Schwelle (höchstens 25) gegen 100 E-Texte. M4: höchstens 5 Signal-Prüfkanäle, 4 Neustarts, 5 Nulltexte, Markov-1-Gegenprobe.
Urteile wie Plan 1, Abschnitt 7.
