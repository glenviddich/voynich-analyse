# Bildteile außer Pflanzen: Ergebnis des Label-Tests

Stand 24.11.2026. Plan `bilder/TESTPLAN.md`, einmal durchgerechnet, Festlegungen nicht geändert (Abweichungen unten ausdrücklich genannt).
Text ZL 3b (voynich.nu, `ZL3b-n.txt`), Gegenprobe RF1b. Skripte `bilder/skripte/`, Zwischendaten und Kodierungen `bilder/daten/`, Seed 20261124.

## Kurzfazit

**Kein Bildbezug der Labels gefunden, wo der Test genug Trennschärfe hatte.** Gefäß- und Pflanzenteil-Labels lassen sich nicht unterscheiden (M1b Pharma), das Label einer Pharma-Reihe steht nicht in ihrem Absatz (M2a), und der Pflanzenteil-Typ hinterlässt keine Spur im Label (M3b). Alle drei Nein-Urteile haben Nachweisquoten über 90 % beim Mindesteffekt.

**Zandbergens Einwand hält aber.** Kein Ziehmodell aus dem Wortvorrat trifft die Labels (M1). Die Labels sind deutlich „einzelförmiger“ als alles, was positionsbasiert gezogen wird (Hapax 80 % gegen 66 %, p < 0,001). Es hängt vor allem am **o-Anlaut**: 77 % der Tierkreis-Labels beginnen mit o, kein Modell kommt über 38 %. Labels sind also kein einfacher Ausschnitt des Fließtexts. Sie verhalten sich wie eine eigene Sorte Wort: aus einer Wortliste gezogen (Typ-Ziehung trifft Hapax und Belegtheit) **und** mit o- vorne.

**Tierkreis (M3a) bleibt offen.** Kein Bildmerkmal kam durch die Zulassung: Stolfis Tabellen und die blinde Scan-Kodierung stimmen bei Schweif, Strahlen, Brüsten und Hand nur mit κ 0,13–0,39 überein (Soll 0,7). Damit ist das Urteil „nicht entscheidbar“, nicht „nein“.

Zusammen spricht das gegen Lager N (Label = Name des Dings) und gegen das reine Lager R (Label = Fließtext in Einzelstellung). Am besten passt: **Labels sind eine eigene, formelhaft gebaute Wortklasse ohne erkennbaren Bezug zum gezeichneten Ding.**

## Die sechs bestätigenden Tests

| Test | Kennzahl | p | Nachweisquote Positivkontrolle (Mindesteffekt) | Urteil |
|---|---|---|---|---|
| M1 Lz: Hapax gegen bestes Positionsmodell | 79,6 % gegen 65,6 % (Band 59,5–71,6), Modell 6 „ohne q“ | < 0,001 | entfällt (Modellvergleich) | **Positionsmodelle verworfen**, Lücke = o-Anlaut |
| M1b Pharma Lc gegen Lf | AUC 0,642 | 0,029 | 97 % (Treue 70 %) | **nein** |
| M1b Bio Ln gegen Lt | AUC 0,512 | 0,37 | 26 % (Treue 70 %) | **nicht entscheidbar** |
| M2a Pharma-Label im eigenen Absatz | Stufe a: 4 eigen gegen 9,8 fremd; Stufe b: 43 gegen 37,5 (1,15×) | 0,95 / 0,15 | 93 % (20 % echte Bezüge) | **nein** |
| M3a Tierkreis Bildmerkmal gegen Label | kein Merkmal zugelassen (κ 0,13–0,39) | – | – | **nicht entscheidbar** |
| M3b Pharma Pflanzenteil/Platz gegen Label | max z 1,46 | 0,61 | 99,5 % Anlaut, 96,5 % Auslaut (Treue 70 %) | **nein** |

Fehlerrate: sechs Tests bei p < 0,005. Kein Test hat die Schwelle erreicht.

## Was im Lauf vom Plan abweicht

1. **M0-Abbruchregel formal ausgelöst, aber kein Parserfehler.** Mit ZL 3b gibt es 16 statt 13 gemeinsame Typen zwischen Tierkreis- und Pharma-Labels. Derselbe Parser auf Zandbergens eigener Vorlage RF1b ergibt Hapax 79,6 % / 88,9 %, gewichtetes Top-Wort 4,83 / 2,83, ok/ot-Anlaut 52,2 % / 32,1 % und 14 gemeinsame Typen, alles innerhalb der Toleranz. Der Unterschied kommt also aus den Lesarten, nicht aus dem Parser. Ich habe deshalb mit ZL weitergerechnet. Unabhängig bestätigt: Der Fable-Thread kam mit eigenem Parser auf dieselben ZL-Werte (79,6 %, 90,6 %, 16).
2. **Zweitkodierung Pharma** von zwei blinden Kodierern (zwei unabhängige Claude-Instanzen, nur Scans und Kodierbuch, kein Text). Für Pharma gibt es keine veröffentlichte Kodierung als Erstquelle. Beide Kodierer stammen vom selben Modell, ihre Fehler sind also vermutlich korreliert. Das κ ist deshalb eher zu hoch als zu niedrig.
3. **Zweitkodierung Tierkreis**: eine blinde Scan-Kodierung (Claude-Instanz) gegen Stolfis Tabellen. Stolfi hat Tabellen für 10 von 12 Seiten (f71r und f71v fehlen).
4. **M3-Gesamttest**: Die Kennzahl ist das Maximum der standardisierten Transinformation über alle Kombinationen. Die erste Fassung mit min-p konnte bei 400 Permutationen nicht unter (1 + Kombinationen)/401 > 0,005 fallen. Die Positivkontrolle lieferte damit 0 % und war unbrauchbar. Danach ersetzt.
5. **Positivkontrollen M3**: Eingepflanzt wird in **vorhandene** Anlaut- bzw. Auslautklassen (Merkmalswert → je eine häufige Klasse). Eine erste Fassung mit neuer Kunstklasse war zu leicht nachweisbar und wurde verworfen.
6. **M1b-Positivkontrolle**: Als kritischer Wert dient das 99,5-%-Quantil der 5000er-Null der echten Daten. Eine eigene Null je Lauf hätte 1,2 Mio. Modelle bedeutet.

## Ergebnisse je Modul

### M0 Bestand (`m0.json`, `m0_rf1b.json`)

| Label-Typ | n | Hapax-% | im Fließtext belegt | Median-Rang im Fließtext | Top-50-Anteil | ok/ot-Anlaut |
|---|---|---|---|---|---|---|
| Lz Tierkreis | 299 | 79,6 | 51 % | 633 | 5,7 % | 53 % |
| Lf Pflanzenteil | 194 | 91,8 | 49 % | 787 | 2,2 % | 33 % |
| Lc Gefäß | 40 | 100 | 8 % | 1022 | 2,8 % | 38 % |
| Ls Sterne | 76 | 100 | 47 % | 1149 | 1,5 % | 41 % |
| Ln Bio-Nymphen | 63 | 90,5 | 79 % | 511 | 13 % | 40 % |
| Lt Bio-Röhren | 47 | 95,7 | 54 % | 625 | 7,3 % | 55 % |
| L0 Sonstige | 160 | 51,9 | 68 % | 43 | 35 % | 8 % |
| fRos Rosetten | 137 | 86,9 | 53 % | 676 | 5,0 % | 32 % |

Gefäß-Labels kommen im Fließtext fast nie vor (8 %). „L0 Sonstige“ (Einzelwörter auf Astro-Seiten, f66r, f49v) verhalten sich wie Fließtext, die Rosetten-Wörter dagegen wie Labels.

### M1 Ziehmodelle (`m1.json`, Sensitivität `m1_sens_allehaende.json`)

Gezogen wird jeweils 1000× aus dem Nicht-Label-Text derselben Hand (Tierkreis: Hand 4, 2.871 Wörter; Pharma: Hand 1, 10.653 Wörter). Die echten Tierkreis-Labels (Lz) haben: Hapax 79,6 %, gewichtetes Top-Wort 4,5, Top-50-Anteil 11 %, o-Anlaut 77 %, belegt 44 %, Länge 6,3 Glyphen.

| Modell | Treffer (von 6) | Mittelwerte der Kennzahlen |
|---|---|---|
| 1 Token | 1 | Hapax 66,5, Top-Wort 6,5, Top-50 33, o-Anlaut 37, belegt 66, Länge 5,3 |
| 2 Typ (Wortliste) | 3 | Hapax 85,2, Top-Wort 2,6, Top-50 3,6, o-Anlaut 35, belegt 46, Länge 6,4 |
| 3 Mischung (λ = 0,7) | 3 | Hapax 82,4, Top-Wort 3,2, Top-50 12, o-Anlaut 36, belegt 52, Länge 6,1 |
| 4 Absatz-Erstwörter | 1 | Hapax 13 (Pool nur 30 Wörter) |
| 5a Zeilen-Erstwörter | 0 | o-Anlaut 13 |
| 5b Zeilen-Letztwörter | 0 | – |
| 6 ohne q | 1 | Hapax 65,6, o-Anlaut 38 |
| 7 Modell D, leerer Puffer | 0 | Hapax 69,5, Top-Wort 8,3, o-Anlaut 26 |

Bei Pharma ist es dasselbe Bild: Die Mischung mit λ = 0,9 trifft 4 von 6, scheitert aber an o-Anlaut (18 % gegen 53 % echt) und Länge.
Die Absatz- und Zeilenpools von Hand 4 sind klein. Deshalb Sensitivität mit Pools aus allen Händen: Treffer bleiben 0 bis 1, o-Anlaut 5–23 %. Das 2. Wort der Zeile habe ich als eigene Variante gerechnet, weil das erste Zeichen der Zeile ein eigenes Randelement ist (`zeilenanfang/ERGEBNIS.md`). Ergebnis: o-Anlaut 17 %, ändert nichts.
**Urteil nach Plan:** Kein Modell trifft. Die Lücke ist der Befund, und sie hängt am **o-Anlaut**, dazu an Länge und Belegtheit. Typ-Ziehung kommt am nächsten, mit λ < 0,8 bei Lz. Für N reicht das nicht, das reine Kopiermodell (R) widerlegt es aber.

### M1b Weiß das Label, an welchem Ding es hängt? (`m1b.json`)

- **Pharma**: 40 Gefäß- gegen 146 Pflanzenteil-Labels auf 12 Seiten. AUC 0,642, p = 0,029, das 99,5-%-Quantil der Null liegt bei 0,682. Positionskontrolle: AUC 0,51, wobei nur 4 Reihenanfänge ohne Gefäß zur Verfügung standen. **Nein.** Als Erkundung bleibt ein schwacher Hinweis (p 0,03), der zur bekannten Sonderstellung der Gefäß-Labels passt (kaum im Fließtext).
- **Bio**: 53 Nymphen- gegen 36 Röhren-Labels auf 7 Seiten. AUC 0,51. Bei Treue 70 % liegt die Nachweisquote nur bei 26 %, erst bei 80 % bei 93 %. **Nicht entscheidbar.**
- **Erkundung** (`m1b_erkundung.json`): Roh liegen die Tierkreis-Labels näher an den Stern-Labels (Abstand 0,283) als an den Bio-Nymphen-Labels (0,317). Rechnet man den Abstand der umgebenden Texte heraus, kehrt sich das um: Die Nymphen-Labels beider Teile sind sich ähnlicher, als ihre Texte erwarten lassen. D = 0,23, Bootstrap-KI [0,02; 0,35]. Die Hände sind verschieden, deshalb nur ein Hinweis.

### M2 Label-Echo

- **M2a** (`m2a.json`): 35 Reihen, davon 32 auf 12 Seiten mit mehreren Reihen, 180 Label-Wörter. Die Zuordnung Reihe → Absatz habe ich an f88r, f99r und f102r2 am Scan geprüft, sie stimmt. Ergebnis: Das eigene Label steht **seltener** im eigenen Absatz als in fremden (Stufe a: 4 gegen 9,8). Die zweite Null mit fremden Pharma-Seiten zeigt dasselbe. **Nein**, bei 93 % Nachweisquote. Absatz und Bildreihe hängen also nicht über die Label-Wörter zusammen.
- **M2b** (`m2b.json`, Erkundung): Bio-Labels gegen den Fließtext der eigenen Seite, Null = Seiten in Q13 permutiert. Ln: 13 Treffer gegen 13,4 erwartet (p 0,66), Lt: 13 gegen 13,0 (p 0,59). Kein Seitenbezug.
- **M2c** (`m2c.json`): Labels gegen Absatz-Erstwörter in Q20 (n = 293 Lz, 74 Ls). Stufe a: Lz 0 % gegen 2,3 % bei zufälligen Wörtern mit gleichem Anlaut, Ls 1,4 % gegen 2,5 %. Also **keine** Anreicherung. Zandbergens „nächster Verwandter“ gilt für die Statistik der Wortformen, nicht für gemeinsame Wörter.
- **M2d** (`m2d.json`): Bild-Anker Kräuter ↔ Pharma. Von 14 Paaren (Stolfi Report 091 und ZL-Kommentare) tragen nur 10 Pharma-Pflanzen ein Label. Auf f102r2 ist nur die untere Reihe beschriftet, auf f102r1 Reihe 3 gar nicht, beides am Scan geprüft. Stufe a: 0 Treffer bei 0,12 erwartet, Stufe b: 2 bei 1,65 (p 0,55), als erstes Wort 0. Nachweisgrenze: Erst ab etwa 2 exakten Treffern unter 10 würde es signifikant. Nachweisbar wäre also nur ein Effekt, bei dem 20–30 % der Labels auf der Kräuterseite wiederkehren. Das Label einer gleich gezeichneten Pflanze kehrt auf ihrer Kräuterseite nicht wieder.

### M3 Bildmerkmal gegen Label

**Kodierung (eingefroren mit Zeitstempel und SHA-256, `*_kodierung_eingefroren.txt`; Kodierbücher `bilder/KODIERBUCH_*.md`):**

- **Pharma**: zwei blinde Kodierer, je 234 Labels.
  - Pflanzenteil: **κ 0,78** (n 194; bei beidseits „sicher“ κ 1,0, n 95). Verteilung bei Übereinstimmung: P 105, W 53, B 10, F 2; 24 fehlend. Variation auf 7 Seiten. **Zugelassen.**
  - Gefäß schlicht/verziert: **κ 0** (A: 11 schlicht, B: 0 schlicht). Nicht zugelassen. Die Grenze „gestufter Zylinder“ ist im Kodierbuch nicht scharf genug.
  - Beide Kodierer haben unabhängig gemerkt, dass meine Ausschnitte f102v1/f102v2 vertauscht waren, und nach Inhalt kodiert. f101v: Die 18 Labels liegen über zwei Ausschnitte verteilt, ihre Reihenfolge ist unsicher. Fast alles ist dort „P“, das Gewicht ist also gering.
- **Tierkreis**: Stolfi gegen Scan. κ für Schweif 0,13 (n 189), Strahlen ≤7/≥8 0,32, Brüste 0,39 (n 72), Hand 0,39 (n 122). Kein Merkmal zugelassen. Eine Prüfung mit verschobener Zuordnung (±1, ±2 Plätze je Band) bessert nichts. Die Uneinigkeit ist systematisch: Auf f72v–f73v trägt Stolfi kaum Schweife ein, der Scan-Kodierer sieht fast überall einen Stiel. Das ist ein Definitionsproblem („Schweif“ gegen „Stiel“) und keine falsche Zuordnung. Blick, Kleid, Zuber und Krone gibt es nur aus einer Quelle. Kleid und Zuber variieren ohnehin kaum innerhalb der Seiten (Zuber nur auf 1 Seite).

**M3a Tierkreis** (`m3a.json`): nicht entscheidbar. Als Erkundung habe ich alle Merkmale ohne Zulassung (Stolfi, Lücken aus dem Scan aufgefüllt) mit derselben Statistik gerechnet, geschichtet nach Seite × Ring × Ringhälfte: max z 2,31, Gesamt-p 0,64. Die kleinsten Einzelwerte sind Blick × Auslaut (p 0,022) und Krone × Auslaut (p 0,03), beide nach Mehrfachkorrektur nichts. Die Positivkontrolle dieser Erkundung (Schweif → Auslaut, Treue 70 %) findet den Effekt in 100 % der Läufe. Eine starke Kopplung hätte man also gesehen. Wegen der fehlenden Zulassung bleibt es trotzdem beim Plan-Urteil „nicht entscheidbar“.

**M3b Pharma** (`m3b.json`): Pflanzenteil und Platz in der Reihe gegen 6 Label-Familien, geschichtet nach Seite. Max z 1,46, Gesamt-p 0,61 (Bonferroni für einen Teiltest). Bester Einzelwert Pflanzenteil × Auslaut, p 0,08. **Nein.** Der alte wacklige Befund (chol-Familie seltener auf Wurzelseiten) findet hier keine Entsprechung.

### M4 Zwölfer-Kreise (`m4.json`, Erkundung, p < 0,01)

| Kreis | Wörter | Stufe a | Stufe b | Stufe c |
|---|---|---|---|---|
| f67r1, 12 Radien | 17 | p 0,73 | 0,19 | 0,74 |
| f67r2, 12 rote Rand-Labels | 28 | 0,048 | 0,69 | 0,71 |
| f67r2, 12 Sektor-Absätze | 99 | 0,41 | 0,17 | 0,81 |

Kein Treffer bei p < 0,01. Die Nachweisquote ist schwach: Bei 4 von 10 richtigen Zeichen 0 %, bei 6 von 10 30 %, bei 8 von 10 88 %. Ein Kalender-Anker mit wenigen gemeinsamen Wörtern wäre also unsichtbar. Fazit: keine Krippe.

### M5 Bio-Lage, zwei Stoffe? (`m5.json`, Erkundung; Seitentypen `q13_seitentypen.csv`, ein Kodierer, vor der Rechnung kodiert)

Typen je Bogen: Bogen 1 BBBM, Bogen 2 0RRR, Bogen 3 RRMM, Bogen 4 BBBB, Bogen 5 MMMM. Nicht jeder Bogen hat nur einen Typ, die Abbruchregel greift also nicht. Bildtyp und Bogen liegen aber stark übereinander.
Ähnlichkeit innerhalb gegen zwischen den Typen, Paare vom selben Bogen ausgeschlossen: Worthäufigkeit +0,078 (p 0,025), Trigramme +0,038 (p 0,017). Die Null hat nur 120 Bogen-Permutationen, kleinstmögliches p 0,008. **Hinweis, keine Bestätigung**: Seiten mit gleichem Bildtyp scheinen sich textlich etwas ähnlicher zu sein. Die Kernwort-Wiederholung (Top-20-Anteil) ist dagegen auf allen Typen gleich: B 34,5 %, R 34,3 %, M 32,0 %. Die Starrheit der Lage ist kein Becken-Effekt.

### M6 Rosetten (nur beschreibend, `m6.json`)

- Die 137 Einzelwörter auf dem Rosettenblatt verhalten sich wie Labels (Hapax 87 %, Top-50-Anteil 5 %, ok/ot 32 %) und nicht wie die übrigen L0-Einzelwörter (52 %, 35 %, 8 %).
- Benachbarte Rosetten sind sich textlich nicht ähnlicher: Trigramm-Kosinus 0,415 gegen 0,402 (12 gegen 24 Paare). Rosetten 8 und 9 haben nur 6 bzw. 4 Wörter.
- T-O-Felder: In f68v3 stehen oben zwei Einzelwörter (otodol, opcholdg) und unten ein dreizeiliger Block. Der kleine T-O-Kreis auf dem Rosettenblatt (unten links, „Brumbaughs Uhr“) hat keinen Text in den Feldern, nur darüber „sar.odaiin.or“. Ein Feldvergleich ist also nicht möglich.

## Was daraus folgt

- **Pharma ist als Rezeptsammlung mit lesbaren Zutaten-Positionen vom Tisch.** Weder kehrt das Label im Absatz wieder, noch hängt es am Pflanzenteil-Typ, noch unterscheiden sich Gefäß- und Teil-Labels. Die Nachweisquoten lagen dabei überall über 90 %.
- **Labels sind eine eigene Wortklasse.** Sie sind einzelförmig, o-lastig und gemischt gebaut: teils wie aus einer Wortliste, teils wie normale Wörter mit o- davor. Nächster Schritt, falls gewünscht: Labels mit abgetrenntem o-/ot-/ok-Anlaut erneut gegen M1 rechnen (Stamm-Ziehung). Trifft das, sind Labels „Fließtext-Wort + o-Präfix“, eine bezifferbare Bildungsregel.
- **Tierkreis bleibt offen.** Für einen sauberen Test braucht es eine zweite menschliche Kodierung oder ein schärferes Kodierbuch für „Schweif/Stiel“ und „Hand“.
- **Q13**: Der Bildtyp-Hinweis (p ≈ 0,02) lohnt eine Nachprüfung mit einem zweiten Kodierer. Bogen und Bildtyp lassen sich in der Lage aber kaum trennen.

## Folgetest 24.11.2026 abends: Labels = Wort + o-Präfix? (`m1o.json`, `m1o_stammcheck.json`, Skript `m1o.py`, Erkundung)

Frage: Lassen sich die Labels als „gewöhnliches Wort mit o-, ot- oder ok- davor“ erzeugen?

**A. Präfix abtrennen, dann wie M1.** Kein Modell trifft. Ohne Präfix sehen die Tierkreis-Labels zu sehr nach Kernwörtern aus: Hapax 69 %, Top-Wort 7,3. Bei Pharma trifft die Mischung (λ 0,7) 5 von 6 Kennzahlen.

**B. Generativ.** Ziehe ein Wort aus dem Text derselben Hand und setze ein Präfix in der echten Verteilung davor. Tierkreis: ot 28 %, ok 25 %, o 23 %, keins 23 %. Pharma: ot 17 %, ok 17 %, o 19 %, keins 47 %.

| Variante | Tierkreis (Lz) | Pharma (Lf+Lc) |
|---|---|---|
| B1: alle Wörter + Präfix | höchstens 3/6 (o-Anlaut zu hoch, 85 %) | 5/6 (Mischung) |
| **B2: nur Wörter ohne o-/q-Anlaut + Präfix** | **6/6** (Token-Ziehung: Hapax 77,6, Top-Wort 4,5, Top-50 13 %, belegt 40 %, Länge 6,2) | **6/6** (Mischung λ 0,6: Hapax 91,3, Top-Wort 3,0, Top-50 8,7 %, belegt 30 %, Länge 5,7) |

Das ist das erste Modell, das die Labels in allen sechs Kennzahlen trifft, und zwar in beiden Teilen. Vorbehalt: Die Präfix-Verteilung und λ stammen aus den echten Daten. Der o-Anlaut ist deshalb nicht unabhängig getroffen, die übrigen fünf Kennzahlen schon.

**Gegenprobe Stamm.** Sind die abgetrennten Stämme echte Textwörter? Nur zum Teil. Von den Stämmen der o-Labels kommen 54 % (Tierkreis) bzw. 56 % (Pharma) im Text anderer Hände vor. Bei zufälligen Wörtern derselben Hand (ohne o/q) sind es 78 % bzw. 77 %, Band 72–83 % bzw. 69–85 %. Die Stämme sind also seltener als normale Textwörter. Das Modell trifft die Oberfläche, aber die Stämme stammen eher aus dem seltenen Teil des Wortschatzes oder sind teils eigene Bildungen.

**Lesart:** Die Labels verhalten sich zahlenmäßig wie **Präfix (o/ot/ok) + Wort ohne eigenen o-Anlaut**, wobei das Wort häufiger eine seltene Form ist als im Fließtext. Das ist eine bezifferte Bildungsregel, aber keine Bedeutung. Sie passt zu „Labels = eigene Sorte Wort“ und nicht zu „Labels = Namen“, denn ein Namensbezug zum Bild fehlt weiterhin (M1b, M2a, M3b). Offen bleibt, ob das o-Präfix selbst etwas markiert (etwa „dies ist eine Beschriftung“) oder nur Schreibgewohnheit ist.

## Dateien

Skripte: `bparse.py` (Parser inkl. fRos und `/`-Trenner), `bcommon.py`, `m0.py`, `m1.py`, `m1s.py`, `m1o.py`, `m1o_stamm.py`, `m1b.py`, `m1b_erk.py`, `m2a.py`, `m2b.py`, `m2c.py`, `m2d.py`, `m3core.py`, `m3a.py`, `m3b.py`, `kappa.py`, `zod_tab.py`, `m4.py`, `m5.py`, `m6.py`. Aufruf mit `BL_ZL=<ZL3b-n.txt>` (für m1 zusätzlich `KS_ALT` mit runs.pkl/slots.pkl aus `tierkreis/skripte/s1.py`, `s2.py` und `KS_ZL`; für zod_tab `BL_STOLFI`, Stolfi-Tabellen liegen in `daten/stolfi/`).
Kodierungen: `daten/pharma_A.csv`, `pharma_B.csv`, `zodiac_nymphen.csv` (ZL + Stolfi), `zodiac_scan.csv`, `q13_seitentypen.csv`.
