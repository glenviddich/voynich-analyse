# Plan 6: Feinsuche Mischmodell G (24.11.2026)

Status: **festgelegt vor dem Rechnen.** Auslöser: Plan 5 knapp abgebrochen (Einzellauf Abstand 8,7 / Folge-Verlust 12,7, mit 3 Saaten 12,1 / 18,2). Denis am 24.11.: „Erstmal die Feinsuche“ (Option a, Abbruchregeln unverändert).

## 1. Gitter (Nachbarschaft des guten Einzellaufs)
Zentrum: pF 0,2, q 0,85, mutD 1,0, K 20, e 0, Np 1000, a 0,8, m 40, n 25, r_new 0,3, mutF 0,3, betaF 1.
Zufallspunkte (Saat 616161) aus:
pF {0,15 0,2 0,25 0,3 0,35}, q {0,8 0,85 0,9}, m {30 40 60}, mutD {0,9 1,0}, K {15 20 30}, e {0 0,5}, Np {1000 3000}, a {0,7 0,8 0,9}, n {15 25 40}, r_new {0,2 0,3 0,45}, mutF {0,3}, betaF {1}.
**100 Punkte** (Zentrum + 99 Zufall), **je 3 Saaten** (Saaten 20000+3i+j), Verlustfunktion wie Plan 5 (`w1_kalibrierung_g.evalp`).

## 2. Annahme (unverändert aus Plan 5, Mittel über 3 Saaten)
Abstand ≤ 9 **und** Folge-Verlust ≤ 15 **und** |Δ h2/h1| ≤ 0,05.
**Zusatz gegen Gewinnerfluch:** Der beste angenommene Punkt (kleinster Folge-Verlust) wird mit 3 **neuen** Saaten (21000+j) nachgerechnet und muss die Regel dort ebenfalls erfüllen. Sonst nächster angenommener Punkt (höchstens 3 Versuche). Fällt alles durch → Abbruch.

## 3. Folgen
- Angenommen → Kanalsuche 5 nach PLAN5 mit diesem G als Null.
- Abbruch → Befund „Mischmodell G trifft Oberfläche, Folgestruktur und Starrheit nicht gleichzeitig“, Denis entscheidet über Toleranz (Option b) oder Ende der Modellreihe.
