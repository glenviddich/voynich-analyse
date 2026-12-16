# Plan 3: Kreislauf der Zeilenanfänge, Ergebnis (gerechnet 24.11.2026, spät)

Plan: `PLAN3_KREIS.md`, abgelegt bevor die Prüfdaten gerechnet wurden. Skripte: `skripte/k1_kreis.py` (Prüfmengen, Prüfgröße, Kontrollen) und `skripte/k2_kreis_test.py` (Bestätigung, Erkundung). Daten: `daten/k1_kreis.json`.

## Kurzfazit

**Der Kreis A = {d, o} → Q = {q} → Y = {y, ch, sh} → A wiederholt sich an Zeilenpaaren, die vorher nicht angesehen wurden** (K1, Endpaare). Der zweite Prüfsatz (Kopfpaare) ist zu klein, um etwas zu entscheiden. Das war vorher schon absehbar: Erstzeilen beginnen fast immer mit einem Galgenzeichen.

| Test | Paare (davon A/Q/Y) | C beobachtet | C Null | p | Kanten (vor / zurück) | Urteil |
|---|---|---|---|---|---|---|
| **K1** Endpaare | 675 (387) | **47** | −5,8 | **< 0,0001** | A→Q 43/28, Q→Y 29/12, Y→A 87/72 | **bestätigt** |
| K2 Kopfpaare | 729 (80) | 2 | −5,9 | 0,094 | A→Q 6/12, Q→Y 12/1, Y→A 9/12 | nicht entscheidbar (< 150 A/Q/Y-Paare) |

**Gesamturteil nach Plan: Kreis repliziert.**

## Kontrollen

| Menge | Trennschärfe (Kreis eingepflanzt, Stärke wie Mitte-Paare) | Fehlalarm (symmetrisch) |
|---|---|---|
| H1 Endpaare | 82 % | 0,4 % |
| H2 Kopfpaare | 0 % | 0 % |

Für H1 sind alle Bedingungen erfüllt (Fehlalarm ≤ 1 %, Trennschärfe ≥ 80 %, ≥ 150 Paare).

## Methode (kurz)

- Prüfmengen, beide bisher nicht nach Richtung ausgezählt. H1: Vorzeile Position ≥ 1, Folgezeile ist die letzte Zeile des Absatzes. H2: erste Zeile des Absatzes → zweite Zeile. Gleiche Seite, gleicher Absatz, Erstwort sicher lesbar.
- Prüfgröße: C = (N_AQ − N_QA) + (N_QY − N_YQ) + (N_YA − N_AY).
- Null: Die Gruppe der Folgezeile wird innerhalb von Currier-Sprache × Abschnitt über die Paare permutiert, 10.000 Läufe. Beide Randverteilungen bleiben dabei erhalten, also auch Positionseffekte. Das erklärt, warum C unter der Null leicht negativ ist.
- Bestätigt heißt: p < 0,005 und alle drei Kanten zeigen in Kreisrichtung.

## Erkundung je Hand (H1 + H2 zusammen, kleine Zahlen)

| Hand | Paare | A→Q | Q→Y | Y→A |
|---|---|---|---|---|
| 1 | 433 | 16 / 21 | 17 / 7 | 39 / 31 |
| 2 | 314 | 11 / 10 | 12 / 3 | 13 / 7 |
| 3 | 529 | 19 / 5 | 10 / 2 | 32 / 37 |

Nur die Kante Q → Y zeigt in jeder Hand klar in Kreisrichtung. Die anderen beiden Kanten schwanken je Hand, bei 10 bis 40 Fällen. Der Kreis ist also als Gesamtmuster belegt. Dass jeder Schreiber ihn gleich stark zeigt, ist **nicht** belegt.

## Abgleich mit der Literatur

- **tavie, Voynich Day 2024** ([voynich.ninja tid 4343](https://www.voynich.ninja/printthread.php?tid=4343), 08.08.2024), „Vertical Impact Effect“: Die senkrechte Vermeidung (o-o, q-q) und Paarvorlieben (q-ch, q-sh, y-o, d-q) sind dort schon beschrieben, aber nur als Prozentvergleich. Unsere frühere Notiz „nicht in der Literatur“ war falsch und ist in `ERGEBNIS.md` und `ERGEBNIS2_MARKER.md` korrigiert.
- Neu bei uns: der Richtungstest mit Nullmodell, der geschlossene Kreis über drei Gruppen und die Bestätigung an unberührten Daten.
- nablator (ebd., 14.08.2024) erinnert sich an einen älteren Faden über eine „bevorzugte Reihenfolge der Erstzeichen“, findet ihn aber nicht. Das könnte eine Vorarbeit sein.
- bvanheu (tid 5943, 2026): Manche Zeilen wurden offenbar nach der Zeile darunter geschrieben. Die Laufrichtung des Kreises gilt also für die **Lesereihenfolge**. Ob sie auch die Schreibreihenfolge ist, bleibt offen.

## Deutung

Am linken Rand läuft eine weiche Rotation zwischen drei Anfangsgruppen in fester Richtung: d/o → q → y/ch/sh → d/o. Wiederholungen und Abweichungen sind häufig, eine strenge Zählung ist es also nicht. Denkbar sind eine Schreibregel (z. B. ein Rhythmus beim Zeilenanfang) oder ein Verfahren, das je Zeile zur nächsten Spalte oder Tabellenzeile weiterschaltet. Was davon zutrifft, entscheiden die Daten nicht.

## Offene Punkte

- Unterschiede zwischen den Händen mit mehr Daten prüfen, z. B. mit einer zweiten Transkription.
- Bildprüfung der Schreibreihenfolge an Stellen wie f58v.
