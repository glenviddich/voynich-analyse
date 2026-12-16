# Ergebnis Plan 9: Feinsuche G_B (25.11.2026)

**Urteil: ABBRUCH nach strenger Regel. Die Linie „faire Null für Currier B“ ist damit abgeschlossen, Kanalsuche B wird nicht gerechnet.**

## Methode
`PLAN9_FEINSUCHE_GB.md`: 8 Zentren (Einzelläufe G_B mit h2/h1 ≤ 0,566, Abstand ≤ 11) + je 11 Nachbarn = 96 Punkte, je 3 Saaten (288 Texte, B-Inventar, B-Seiten). Skript `skripte/k9_feinsuche_gb.py`, Daten `daten/k9_feinsuche_gb.json`. Laufzeit ca. 4 Min.

## Zahlen (Mittel 3 Saaten)
- Einzelkriterien: Abstand ≤ 9 bei 13/96, Folge ≤ 15 bei 29, Starrheit ok (h2/h1 0,466–0,566) bei 26. **Alle drei: 0.**
- Pareto unter den Punkten mit passender Starrheit (Abstand / Folge / h2/h1): **7,6 / 15,8 / 0,561** · **9,4 / 13,5 / 0,552** · 10,7 / 11,8 / 0,545. Die beiden ersten verfehlen jeweils ein Kriterium um weniger als eine Einheit (Folge +0,8 bzw. Abstand +0,4).
- Bester Punkt 7,6/15,8/0,561: pF 0,15, q 0,5, mutD 0,8, K 10, e 0, Np 3000, a 0,8, m 40, n 10, r_new 0,3, mutF 0,3, betaF 0.
- Zum Vergleich Plan 8 (beste 3-Saaten-Werte): 8,7/8,0/0,580 – gute Folge, Starrheit daneben. Die Front ist also: Starrheit von B (0,516) erreicht G_B nur bis etwa 0,55–0,56 und dann kippt Folge oder Oberfläche.

## Abschluss der Modellreihe (D → G_B)
- Gesamttext: D, D2, E, F, G, Feinsuche G alle abgebrochen; Kanalsuche 5 nur gegen gelockerte G-Null (kein lesbarer Kanal, S2-Überschuss in B).
- Currier A: G_A gelockert angenommen, Kanalsuche A ohne Signal (P1a/P1b ausgeschlossen, P1c/P3 zu schwach).
- Currier B: G (Gesamtinventar) und G_B (B-Inventar) inkl. Feinsuche abgebrochen; B ist für Kopier-/Teilvokabular-Modelle zu starr (h2/h1 0,516). Das ist der belastbarste Einzelbefund der Reihe: **Currier B hat eine Wortbau-Starrheit, die kein lokales Kopiermodell mit passender Oberfläche erzeugt.**
