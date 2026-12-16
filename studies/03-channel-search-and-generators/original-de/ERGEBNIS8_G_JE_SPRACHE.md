# Ergebnis Plan 7: G getrennt für Currier A und B (25.11.2026)

**Kurz:** **B: ABBRUCH nach Vorabregel, Kanalsuche B entfällt.** G trifft in B Oberfläche und Wortfolge gut (Abstand 10,7 / Folge-Verlust 8,1), aber nicht die Starrheit: B hat h2/h1 **0,516**, G liegt bei 0,60–0,62. Konfigurationen mit B-Starrheit verfehlen die Oberfläche (Abstand ≥ 11,9).
**A: angenommen (gelockert)** – erstmals besteht ein Modell alle drei Ziele: Abstand 9,4 / Folge 9,4 / h2/h1 0,592 (Ziel 0,560), mit neuen Saaten bestätigt. Streng (≤ 9) knapp verfehlt.

## Methode
Plan `PLAN7_G_JE_SPRACHE.md`. Teiltexte nach Currier-Sprache (A 114 Seiten/11.231 Wörter, B 82/23.234). Ziele je Teiltext neu (h2/h1: A 0,560, B 0,516, Gesamt 0,556; Kopieranteil A 0,327, B 0,308; Median-Rang A 29, B 30). Je 201 Konfigurationen (inkl. GPAR), 8 beste mit Abstand ≤ 11 → 3 Saaten, Bestätigung mit 3 neuen Saaten. Skript `skripte/k7_kalib.py`, Daten `daten/k7_kalib_A.json`, `k7_kalib_B.json`. Voynich-Messung auf B-Seiten liegt schon vor (`daten/k7_voynich.json`, 316 Kanäle), wird mangels Null nicht ausgewertet.

## Zahlen B
- Einzelläufe: Abstand ≤ 11 bei 21/201, ≤ 9 bei 2.
- 3 Saaten (Abstand / Folge / h2/h1): 10,7/8,1/0,603 · 9,6/13,2/0,605 · 10,7/12,6/0,618 · 11,8/13,5/0,612 · 13,6/13,2/0,613 … → **h2/h1 immer 0,60–0,62, Δ ≈ 0,09** (erlaubt 0,05). Kein Kandidat → keine Bestätigung.
- Einzelläufe mit h2/h1 ≤ 0,566 (38 Stück): bester Abstand 11,9 (Folge 15,1, pF 0,65), sonst 13,7–16,6.
- Bester Punkt ohne Starrheit: pF 0,2, q 0,5, mutD 1,0, K 20, e 0, Np 1000, a 0,7, m 10, n 10, r_new 0,6, mutF 0,3, betaF 1.

## Zahlen A
- Einzelläufe: Abstand ≤ 11 bei 84/201, ≤ 9 bei 52. A ist für G deutlich leichter.
- Streng: Kandidat 9,1/9,2/0,591 → Bestätigung 11,2/10,3/0,601 (fällt durch).
- **Gelockert angenommen:** pF 0,25, q 0,8, mutD 0,8, K 30, e 0,9, Np 1000, a 0,8, m 60, n 60, r_new 1,0, mutF 0,6, betaF 1. Erstsaaten 9,1/9,2/0,591, neue Saaten **9,4/9,4/0,592**.

## Deutung
1. Die Abweichung aus Kanalsuche 5 (S2-Überschuss in B) hat eine Ursache auf Wortebene: **B ist starrer** (h2/h1 0,516 gegen A 0,560). G kann diese Starrheit nicht zusammen mit der B-Oberfläche erzeugen. A dagegen ist mit G gut beschreibbar.
2. Verdacht (nicht getestet): G baut Wörter aus den Bausteinen und Anschlussregeln des **Gesamttexts** (`runs.pkl`, Passungstabelle). B hat eigene Bausteine (qokedy-Typen). Ein G_B mit B-eigenen Bausteinen wäre der direkte Test.
3. Für die Kanalsuche heißt das: In B gibt es weiterhin keine faire Null, also auch kein Urteil über Kanäle in B.
