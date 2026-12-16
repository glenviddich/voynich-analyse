# Ergebnis Plan 6: Feinsuche Mischmodell G (24.11.2026)

**Urteil: ABBRUCH nach vorab festgelegter Regel.** Kein Punkt erfüllt Abstand ≤ 9, Folge-Verlust ≤ 15 und |Δ h2/h1| ≤ 0,05 gleichzeitig (Mittel 3 Saaten). Kanalsuche 5 entfällt.

## Methode
Plan: `PLAN6_FEINSUCHE_G.md`. 100 Punkte (Zentrum = guter Einzellauf aus Plan 5 + 99 Zufallsnachbarn), je 3 Saaten = 300 Texte, Verlust wie Plan 5. Skript `skripte/w2_feinsuche_g.py`, Daten `daten/w2_feinsuche_g.json`. Laufzeit ca. 10 Min.

## Zahlen
- **Zentrum** (Plan-5-Bestwert 8,7 / 12,7 im Einzellauf): mit 3 neuen Saaten Abstand **20,7**, Folge-Verlust 18,6, h2/h1 0,617 → der Einzellauf war Saatenglück.
- Einzelkriterien: Abstand ≤ 9 bei 2 von 100 Punkten, Folge-Verlust ≤ 15 bei 12, Starrheit ok bei 52 (h2/h1 min 0,531, Median 0,605; Ziel 0,556 ± 0,05).
- Paarweise: Abstand+Folge 0, Abstand+Starrheit 0, Folge+Starrheit 2. Dreifach: 0.
- Pareto (3 Saaten, Abstand / Folge / h2/h1): 8,4/16,7/0,620 · 9,9/15,8/0,613 · 10,6/13,1/0,601 · 10,6/12,6/0,619 · 11,2/12,4/0,626 · 11,7/12,3/0,611 · 12,7/11,5/0,632.
- Bester Abstand (8,4): pF 0,2, q 0,9, mutD 1,0, K 20, e 0,5, Np 1000, a 0,8, m 30, n 25, r_new 0,2 – aber Kopieranteil 0,43 (Ziel 0,31), Median-Rang 47 (Ziel 39).
- Bestätigungsschritt (neue Saaten) nicht nötig, da kein Punkt angenommen.

## Deutung
Die Front verschiebt sich gegenüber Plan 5 kaum: Mit stabilen Mitteln liegt G bei Abstand ≈ 10–11 für Folge-Verlust ≤ 15, bzw. Folge ≈ 16–17 bei Abstand ≤ 9. Das Mischmodell kommt nahe, aber nicht in die Annahmebox. Befund: **Oberfläche, Folgestruktur und Starrheit sind in der Familie D/D2/E/F/G nicht gleichzeitig erreichbar**; der Rest liegt bei 1–2 Abstandseinheiten (v. a. loc, D) bzw. ~1,5 Folge-Einheiten.

## Optionen (Denis)
(b) Toleranz: z. B. Abstand ≤ 11 zulassen und den Pareto-Punkt 10,6/13,1/0,601 als Null nehmen (alle anderen Kriterien erfüllt) – dann Kanalsuche 5 mit ausdrücklich gelockerter Null. (c) Modellreihe hier beenden und den Befund so festhalten.
