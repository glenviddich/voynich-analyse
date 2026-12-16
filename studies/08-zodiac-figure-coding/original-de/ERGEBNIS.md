# Ergebnis: Tierkreis-Nymphen neu kodieren (Plan `PLAN.md`, Lauf ab 24.11.2026 abends)

Laufendes Protokoll. Jeder Schritt wird eingetragen, sobald er fertig ist.

## A1 Bildmaterial (fertig)
- Yale-IIIF, volle Auflösung (Kanäle 1006200–1006207, Seiten 2.793–8.865 px breit).
- Je Label ein Ausschnitt, gedreht (Außenseite oben), Mittelmarken. 298 Ausschnitte in `ausschnitte/`, Erzeugung `skripte/crops.py` (Kreismitte/Bänder `geo.json`, Handkorrekturen `fix_deg.json`, Endlage je Figur `crop_pos.json`).
- Lage der Figur: Stolfis Figurenplatz (zugeordnet nach T0), auf das nächste Tintenmaximum im Band eingerastet (`prof.py`); f71r/f71v (kein Stolfi) und f73r-oben von Hand vermessen; 70 Ausschnitte nach Sichtprüfung der Kontaktbögen von Hand nachgerückt (Doppelbelegungen, Mitte auf Stern statt Figur).

## T0 Zuordnung Label → Stolfi-Figur (vor A2)
Die alte Paarung (`bilder/skripte/zod_tab.py`) war bei ungleicher Zahl gierig und konnte die Reihenfolge brechen. Neu (`skripte/t0_align.py`): je Band reihenfolgetreu zyklisch, minimale Uhr-Abstände, unbeschriftete Figuren erlaubt. 268 von 298 Labels haben eine Stolfi-Figur (f71r, f71v fehlen bei Stolfi). **3 Paarungen geändert** (f72r2.9/10/11, alle um einen Platz verschoben). Ausgabe `daten/nymphen_v2.csv`.

## A2 Prüfung Label ↔ Figur (fertig): bestanden
- 36 Nymphen, 3 je Seite, Seed 20261124 (`daten/a2_stichprobe.json`). Geprüft an gedrehten Kontextausschnitten (3-fache Breite) mit eingezeichnetem Kodierer-Ausschnitt und den ZL-Lesungen des Labels und seiner beiden Nachbarn (`skripte/a2.py`).
- Kriterium: Steht die ZL-Lesung des Labels als Beischrift an der Zielfigur im Ausschnitt?
- **Ergebnis: 35 von 36 richtig, 1 falsch** (f72v1.31: Ausschnitt zeigte zwei Figuren gleich weit von der Mitte; nachgerückt auf die gekrönte Figur links der Beischrift `oeeody`). Schwelle > 3 nicht erreicht → kein Abbruch.
- Nebenbefund (für die Kodierung nützlich): Die Beischrift steht praktisch immer **rechts** (im Uhrzeigersinn) neben ihrer Figur, meist unter oder neben dem Stern. Das galt in allen 36 Fällen.

## Stichproben
`daten/stichproben.json`: Pilot 36 (3 je Seite, Seed 20261125), Denis 72 (6 je Seite, Seed 20261126). 8 Figuren liegen in beiden.

## Pilot (fertig) und Einfrieren
- 36 Nymphen, K1 und K2 (je ein unabhängiger Claude-Kodierer, blind, nur Kodierbuch + Anker). Dateien `daten/pilot/`.
- κ(K1,K2) Entwurf: gefaess 1,0; kleid 1,0; kopf 1,0; blick 0,55; freier_schweif 0,44; halteschnur 0,42; arm_frei 0,0; stern_lage nicht berechenbar (31/36 beide `schulter`); strahlen nicht berechenbar (nur 2 Paare mit Zahl); brueste nicht berechenbar (nur `j`/`?`). `daten/pilot_kappa.json`.
- Hauptursachen laut beiden Kodierern: Schnur vs verlängerte Zacke, verdeckte Linienenden, Dreiviertelblick, freie Hand ohne Haltehand, Bild- vs Körperachse.
- Einmalige Schärfung (Liste am Ende von `KODIERBUCH_V2.md`), dann **eingefroren 24.11.2026 21:45 UTC**, SHA-256 `f2db9c10…22c2` (`daten/kodierbuch_v2.sha256`).
- Vorab-Hinweis: stern_lage und strahlen werden die Streuungs- bzw. Mengenhürde wahrscheinlich nicht nehmen; das ist Datenlage, kein Kodierbuchproblem.

## Hauptkodierung (läuft)
- K1 und K2 je in 6 Stapeln à ~50 (getrennte Zufallsreihenfolgen, Seeds 101/202), alle 298 Ausschnitte. Skripte für Zulassung (`skripte/t3_zulassung.py`) und Tests (`skripte/t4_tests.py`, Probelauf mit Platzhalterdaten läuft fehlerfrei) stehen vorher fest.
- Festlegungen in t3: Stolfi gilt als Gegenprobe nur, wo er beide Werte liefert (≥5 je Wert); `kopf` hat bei Stolfi kein „bloß“ → Denis. Schweif-Merkmale brauchen Stolfi-ODER und Denis.
- Denis-Bogen (72 Nymphen) veröffentlicht, Antworten im Projekt gespeichert.

## Hauptkodierung (fertig) und A5-Zulassung ohne Denis
- K1 und K2 je 298 Zeilen (`daten/haupt/K1.csv`, `K2.csv`, Hashes `daten/haupt/sha256.txt`), Konsens `daten/konsens.csv`, Zulassung `daten/zulassung.json`.

| Merkmal | κ(K1,K2) | Mensch | Seiten mit Streuung (≥6 nötig) | Konsens-Verteilung | Status |
|---|---|---|---|---|---|
| halteschnur | 0,68 | Stolfi-ODER 0,68 (n 122) | 2 | j 7 / n 177 / ? 114 | nein (κ, Streuung) |
| freier_schweif | 0,90 | Stolfi-ODER 0,68 | 1 | j 14 / n 175 | nein (Streuung) |
| stern_lage | – | – | 0 | schulter 9 / ? 289 | nein |
| strahlen | 1,0 | Stolfi n 10 (<15) | 0 | ≤7 15 / ≥8 2 / ? 281 | nein |
| gefaess | 0,99 | – | 0 | j 71 / n 220 | nein (ganze Seiten im Gefäß, keine Streuung innerhalb) |
| kleid | 1,0 | Stolfi n 9 (<15) | 5 | j 32 / n 242 | nein (Streuung knapp) |
| kopf | 0,97 | Denis offen | 7 | bloß 145 / bedeckt 43 / ? 110 | **vorläufig** |
| blick | 0,73 | Denis offen | 8 | rechts 85 / frontal 44 / links 1 / ? 168 | **vorläufig** |
| brueste | 1,0 | Stolfi 0,72 (n 74) | 3 | j 197 / n 10 | nein (Streuung) |
| arm_frei | 0,79 | Denis offen | 2 | Hüfte 104 / ausgestreckt 11 | nein (Streuung) |

- Zwei Merkmale (beide vorläufig) → Abbruchschwelle „weniger als zwei“ knapp **nicht** gerissen, Tests laufen. Urteil trägt Zusatz „vorläufig“, bis Denis' Bogen da ist; kopf/blick brauchen dann κ(Konsens, Denis) ≥ 0,60.
- Nebenbefund: Blick fast nie gegen den Uhrzeigersinn (links 1 von 130 bekannten). Die Figuren schauen in Richtung ihrer Beischrift (die rechts/im Uhrzeigersinn steht, siehe A2).

## Teil B (gerechnet 24.11.2026, einmal, Seed 20261127, `skripte/t4_tests.py`, `daten/t4_ergebnis.json`)
Merkmale: kopf, blick (beide vorläufig). 298 Nymphen, Schicht Seite × Ring × Hälfte.
- **B1 Gesamttest:** max z 1,25, **Gesamt-p 0,74** (5.000 Perm.). Kleinster Einzelwert blick × Anlaut p 0,11. Die alten Erkundungs-Hinweise (Blick/Krone × Auslaut p 0,02/0,03) sind weg: kopf × Auslaut p 0,44, blick × Auslaut noch höher.
- **Positivkontrolle:** beide Merkmale, Anlaut und Auslaut, schon bei Treue 60 % in 100 % der 200 Läufe gefunden → Nachweisgrenze ≤ 60 %. Bedingung für „Nein“ erfüllt.
- **Negativkontrolle** (Kodierung einer Seite gleicher Bauart): 2 von 200 Läufen = 1,0 %, genau an der Grenze „höchstens 1 %“ → bestanden.
- **B2 Label-Zwillinge:** 99 Paare (ed ≤ 1, gleiche Seite), Übereinstimmung Zwilling minus Zufallspaar 0,009 gegen Null-Mittel 0,014, **p 0,54** → nein.
- **Urteil: B1 nein, B2 nein, beide VORLÄUFIG** bis Denis' Gegenprobe. Fällt κ(Konsens, Denis) für kopf oder blick unter 0,60, bleiben weniger als zwei Merkmale → Abbruchregel 2, Urteil wird „mit Bildkodierung nicht entscheidbar“. Ein Ja kann daraus nicht mehr werden.

## Erkundung
- Stamm nach Abtrennen o/ot/ok als 7. Familie: p 0,48.
- **Brindley (-ey innen, -al außen) nicht bestätigt, eher umgekehrt** (`skripte/t5_brindley.py`, `daten/t5_brindley.json`): gepoolt außen -ey 15,1 % / -al 8,4 %, innen -ey 8,4 % / -al 15,5 %. Innen mehr -ey nur auf 2 von 12 Seiten. Annahme: erste @Cc-Zeile der Seite = äußerer Ring (passt zur Labelfolge in ZL). Wenn Brindley die Ringe andersherum zählt, wäre es dasselbe Muster mit vertauschten Namen.
