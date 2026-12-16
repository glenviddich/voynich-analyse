# Plan 4: Modell F (Teilvokabular je Abschnitt), Ergebnis (24.11.2026)

Plan: `PLAN4_MODELL_F.md`. Generator `basis.GenF`, Skript `skripte/v1_kalibrierung_f.py`, Daten `daten/v1_kalibrierung_f.json`.

## Kurzfassung
**Abbruchregel greift: 0 von 200 Konfigurationen mit Abstand ≤ 9.** Kanalsuche 4 entfällt, wie vorab festgelegt keine weitere Stufe.
**Nebenbefund:** F trifft als erstes Modell die **Starrheit** h2/h1 fast genau (Abstand 0,2–0,4 Skaleneinheiten, D: 1,7), dazu TTR und Dichte. Es scheitert an der **Folgewort-Vorhersage** (zu leicht, Abstand 2,7–6,3) und, sobald die Folgestruktur stimmt, am lokalen Kopierfaktor und der Randkopplung.

## Pareto-Front (Abstand / Folge-Verlust, Einzelläufe)
| Abstand | Folge-Verlust | stärkste Abweichungen (Skaleneinheiten) | Parameter |
|---|---|---|---|
| 11,5 | 46,4 | Folgewort 5,0, lokal 1,4 | Np 3000, a 0,8, m 10, n 60, r 1, p 0,8, mut 0,6 |
| 12,8 | 32,8 | Folgewort 6,3, Länge 2,2 | Np 3000, a 1,0, m 5, n 60, r 0,6, p 0,6, mut 0,6 |
| 13,9 | 15,7 | lokal 3,6, Rand 2,9, Folgewort 2,7 | wie oben, p 0,4 |
| 15,5 | 13,8 | lokal 4,6, Rand 2,4 | Np 300, m 5, n 10, r 0,3, p 0,4 |
| 19,5 | 11,3 | lokal 6,1, Rand 5,0 | Np 3000, a 0,8, m 20, n 25, p 0,4, mut 0,3 |

Starrheit bei allen Front-Punkten 0,2–0,8 Einheiten. Zum Vergleich: D erreicht Abstand 7,7 bei Folge-Verlust 59,5; D2-Kompromiss 7,9 / 23,3; E nie ≤ 11,5.

## Deutung
- Teilvokabular statt Abschreiben erklärt den **starren, wiederholten Kern** (offene Frage aus `voynich-starrheit`) besser als jedes Kopiermodell. Es macht aber Wortfolgen zu vorhersagbar: Voynich wiederholt seinen Kern, ohne feste Nachfolger.
- Bilanz aller vier Generatorfamilien (D, D2, E, F): Keine trifft Oberfläche und Merkmals-Folgestruktur zugleich. Die Kanalsuche bleibt für Merkmalskanäle **unentschieden**; es gibt derzeit kein tragfähiges Nullmodell.
- Mögliche Fortsetzung (eigener Plan, nicht in diesem Thread): F + Anschlussregel nur über Zeichen statt Wortwahl aus dem Teilvokabular nach Passung, oder Mischmodell D (lokal) + F (Kern). Erst lohnt ein Blick, warum Voynich trotz wiederholtem Kern kaum feste Wortnachfolger hat (Folgewort 1,3 %).
