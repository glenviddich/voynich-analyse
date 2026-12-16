# Plan 3: Kreislauf der Zeilenanfänge (vorregistriert 24.11.2026, ~23:15 UTC, vor jeder Rechnung auf den Prüfdaten)

Folge von `ERGEBNIS2_MARKER.md` (T4 + Erkundung `m5d`). Dort wurden die Gruppen **nach Ansicht** der Mitte-Paare gebildet: A = {d, o}, Q = {q}, Y = {y, ch, sh}. Kreis A → Q → Y → A (Mitte-Paare: 208/115, 149/78, 213/169). Die Mitte-Paare und ihre Aufteilung nach Händen sind damit verbraucht und zählen hier nicht als Bestätigung.

## 1. Frage

Zeigen Zeilenpaare, die bisher **nicht angesehen** wurden, denselben gerichteten Kreis A → Q → Y → A?

## 2. Abgleich mit veröffentlichten Arbeiten (24.11.2026)

| Quelle | Inhalt | Folge |
|---|---|---|
| tavie, Voynich Day 2024, Zusammenfassung [voynich.ninja tid 4343](https://www.voynich.ninja/printthread.php?tid=4343), 08.08.2024 | „Vertical Impact Effect“: Zeichen am Zeilenanfang direkt untereinander. o-o bei Schreiber 1 (Kräuter A) kaum („über 40 erwartet“, 1 gesehen), q-q von Schreiber 1 und 2 gemieden, Vorliebe für q-ch, q-sh, y-o (S1), d-q (S2). Nur Prozentvergleich, kein Nullmodell. „Unteres Zeichen hängt vom oberen ab, falls die Zeilen der Reihe nach geschrieben wurden.“ | **Die senkrechte Vermeidung ist damit seit 2024 öffentlich beschrieben.** Unsere Notiz „nicht in Literatur“ war falsch und wird korrigiert. Einzelne Kanten unseres Kreises (d→q, q→ch/sh, y→o) stehen dort als Paarvorlieben, aber ohne Richtungstest und ohne geschlossenen Kreis. |
| nablator, ebd. 14.08.2024 | Erinnert einen älteren Faden „über die bevorzugte Reihenfolge der Erstzeichen von Zeilen im Absatz … klar nicht zufällig“, findet ihn nicht. | Eine Reihenfolge-These könnte es schon geben. Nicht auffindbar. |
| JoJo_Jost, tid 5644, 2026 | Erstzeichen-Statistik, Chi-Quadrat, keine senkrechte Folge im lesbaren Teil. | – |
| bvanheu, tid 5943, 19.07.2026 | Hinweise, dass manche Zeilen nach der darunterliegenden geschrieben wurden (f58v). | Vorbehalt für jede Richtungsdeutung. |
| Timm 2014 (arXiv 1407.6639) | Selbstkopie aus Vorzeilen, ähnliche Elemente an gleicher Stelle. | Erwartet Angleichung, nicht Vermeidung oder Kreis. |

Nicht gefunden: ein Test auf Richtung mit Nullmodell, ein geschlossener Kreis über drei Gruppen.

## 3. Prüfdaten (unberührt)

ZL 3b, `zz.py`/`mcore.voynich_text()`, Erstwort sicher lesbar, gleiche Seite, gleicher Absatz.
- **H1 Endpaare:** Vorzeile Position ≥ 1, Folgezeile = Absatz-Letzte mit Position ≥ 2. (In T4 ausgeschlossen, weil Folgezeile Letzte.)
- **H2 Kopfpaare:** Vorzeile = Absatz-Erstzeile (Position 0), Folgezeile Position 1.
Beide Mengen wurden bisher nicht nach Richtung oder Gruppenfolge ausgezählt (c1a hat sie nur in der Gruppengleichheit „im Absatz“ mitgezählt).

## 4. Prüfgröße und Null

Gruppen fest: A = {d, o}, Q = {q}, Y = {y, ch, sh}, R = Rest.
C = (N_AQ − N_QA) + (N_QY − N_YQ) + (N_YA − N_AY).
Null: Erstzeichen der Folgezeilen innerhalb (Currier-Sprache × Abschnitt $I) über die Paare derselben Menge permutiert, 10.000 Läufe. Erhält beide Randverteilungen (auch Positionseffekte wie Galgen in Erstzeilen, Drift), zerstört nur die Kopplung. p einseitig (C groß). Seed 20261124.

## 5. Bestätigende Tests

- **K1 (Haupttest, H1):** bestätigt, wenn p < 0,005 **und** alle drei Kanten in Kreisrichtung (N_AQ > N_QA, N_QY > N_YQ, N_YA > N_AY).
- **K2 (H2):** gleiche Regel, eigenes Urteil. Vorbehalt vorab: Erstzeilen beginnen meist mit Galgen (R), daher wenig A/Q/Y-Vorzeilen, Trennschärfe evtl. gering.
- Gesamturteil „Kreis repliziert“ nur, wenn K1 bestätigt. K2 allein reicht nicht.

## 6. Kontrollen und Nachweisgrenze

- **Trennschärfe:** Folgezeilen-Gruppen simuliert aus P(b | a) ∝ Randverteilung b (Stratum) × O/E-Matrix der Mitte-Paare (4×4, A/Q/Y/R). 1.000 Simulationen je Menge, Null je 2.000. Anteil „bestätigt“ (gleiche Regel) = Trennschärfe.
- **Fehlalarm:** dasselbe mit symmetrisierter O/E-Matrix ((O/E + O/Eᵀ)/2): Anteil „bestätigt“ muss ≤ 1 % sein.

## 7. Abbruch- und Urteilsregeln

1. Fehlalarm > 2 %: Methode verzerrt, Abbruch der betroffenen Menge.
2. Weniger als 150 Paare mit beiden Zeilen in A/Q/Y: Menge „nicht entscheidbar“.
3. Trennschärfe < 80 %: ein Nein wird „nicht entscheidbar“.
4. Ein Durchlauf. Gruppen, Strata, Schwellen werden nicht nachgestellt.

## 8. Erkundung (kein Urteil)

Kantenzahlen je Menge und je Hand (H1+H2 zusammen), O/E der drei Kanten, Kreis mit anderen Gruppengrenzen nur beschreibend.

## 9. Ablage

Skript `skripte/k1_kreis.py`, Daten `daten/k1_kreis.json`, Bericht `ERGEBNIS3_KREIS.md`, Memory `voynich-zeilenanfang`.
