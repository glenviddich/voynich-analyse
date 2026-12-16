# Plan 5: Mischmodell G (D + F), Ergebnis (24.11.2026)

Plan: `PLAN5_MISCHMODELL_G.md`. Generator `basis.GenG`, Skript `skripte/w1_kalibrierung_g.py`, Daten `daten/w1_kalibrierung_g.json`.

## Kurzfassung
**Abbruchregel greift, aber knapp.** Keine Konfiguration erfüllt im Mittel von 3 Saaten alle drei Bedingungen (Abstand ≤ 9, Folge-Verlust ≤ 15, Starrheit |Δ| ≤ 0,05). Kanalsuche 5 entfällt wie festgelegt.
G ist trotzdem das **beste Modell bisher**: In einem Einzellauf trifft es Abstand 8,7 bei Folge-Verlust 12,7. Mit 3 Saaten streut es aber auf Abstand 12,1 (Folge 18,2). Die drei Ziele lassen sich jeweils paarweise erreichen, nicht alle drei zugleich.

## Zahlen (240 Konfigurationen)
- Nur 3 Einzelläufe mit Abstand ≤ 9 (8,0 / 8,7 / 8,9). Alle mit pF = 0,2 (wenig Teilvokabular), q = 0,85, betaF = 1.
- Bester Einzellauf: pF 0,2, q 0,85, mutD 1,0, K 20, e 0, Np 1000, a 0,8, m 40, n 25, r 0,3, mutF 0,3, betaF 1 → Abstand 8,7, Folge-Verlust 12,7, Kopieranteil 41 %, Median-Rang 45, A1/A2/A9-S1 0,025/0,060/0,044 (Voynich 0,027/0,015/0,012). **Mit 3 Saaten: Abstand 12,1 (lokaler Kopierfaktor 3,0, Dichte 2,0 Einheiten daneben), Folge 18,2, h2/h1 0,620.**
- Pareto-Front (Einzelläufe): Abstand 8,0 / Folge 40,3 · 8,7 / 12,7 · 10,8 / 10,6 · 12,9 / 9,6. Starrheit dort 0,60–0,64 (Voynich 0,556).
- **Starrheit genau** (0,556–0,557) nur bei viel Teilvokabular (pF 0,5–0,65); bester solcher Lauf: Abstand 11,6, Folge 15,6 (pF 0,5, q 0,85, K 20, e 0,9, Np 3000, m 40, n 10).
- Zum Vergleich: D 7,7 / 59,5 · D2 7,9 / 23,3 · E nie unter 11,5 · F nie unter 11,5.

## Deutung
- Die Mischung schließt die Lücke deutlich, aber nicht ganz: wenig Teilvokabular → Oberfläche und Wortfolge fast gut, Starrheit nicht; viel Teilvokabular → Starrheit und Wortfolge gut, lokales Kopieren und Dichte nicht.
- Die Streuung zwischen Saaten (8,7 vs. 12–13 bei gleichen Parametern) ist groß; ein Einzellauf reicht als Beleg nicht.
- Für die Kanalsuche gilt weiter: kein tragfähiges Nullmodell, Merkmalskanäle **unentschieden**.

## Was als Nächstes möglich wäre (eigener Plan nötig)
1. Feinsuche um den Einzellauf (pF 0,15–0,35, q 0,8–0,9, m 30–60) mit 3 Saaten je Punkt und denselben Abbruchregeln.
2. Lockerung der Annahme diskutieren: Wenn Denis eine Toleranz für die Starrheit (z. B. |Δ| ≤ 0,07) akzeptiert, ist G nahe an brauchbar. Das ist eine inhaltliche Entscheidung, keine statistische.
