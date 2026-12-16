# Zeilenanfang-Effekt C1: Ursache (24.11.2026)

Folgeschritt aus `kanalsuche/ERGEBNIS.md` Abschnitt 5. Daten: ZL 3b (voynich.nu, `ZL3b-n.txt`), Loci P* und Cc, 4.191 Zeilen.
Skripte `skripte/` (Pfad zur ZL-Datei per `KS_ZL`, Bibel per `KS_BIB`), Ergebnisse `daten/c1a–c1f.json`.

## Kurzfazit

Der Effekt ist **keine Gruppen-Alternation und kein Layout-Artefakt**, sondern eine **senkrechte Selbstvermeidung genau des ersten Zeichens der Zeile**: Das erste Glyph einer Zeile ist nur halb so oft gleich dem ersten Glyph der Zeile darüber wie erwartet (O/E 0,52). Schon das zweite Zeichen des Erstworts, das zweite und dritte Wort, das Zeilenende: alles auf Zufallsniveau oder leicht darüber. Klartext (Latein, Deutsch) auf dieselben Zeilen gesetzt zeigt nichts. Der Effekt steckt in allen Händen und Seitentypen, am stärksten in Hand 1 / Currier A.

Damit verhält sich das erste Zeichen der Zeile wie ein **eigenes Element am linken Rand**, das bewusst anders als das darüberstehende gewählt wird: Schreibkonvention (Randvariation) oder Marker/Zähler. Inhalt lässt sich daraus nicht ablesen.

## Methode

- Zeilentabelle (`zz.py`): Absatzanfang `<%>`, Absatzende `<$>`, Zeichnungslücke `<->`/`<~>`, Locus-Typ und Trennzeichen (`@ + = *`), Seiten-Metadaten ($L, $H, $I). Erstes Token = erstes Glyph nach z1-Tokenisierung (ch, sh, cth … als ein Zeichen).
- Positionsklassen: Absatz-Erstzeile (F), zweite Zeile (2), Mitte (M), Absatz-Letzte (E).
- **Hauptpaare „Mitte“**: Zeile t mit Position ≥ 2, nicht Absatz-Letzte, Vorzeile Position ≥ 1, gleiche Seite (1.983 Paare). So fallen Absatzanfänge (Galgen, bekannter Positionseffekt) und kurze Endzeilen raus.
- Null: Permutation der Werte innerhalb Seite, bzw. innerhalb (Seite, Positionsklasse). 500–1000 Läufe.

## Ergebnisse

### 1. Layout und Absatzposition erklären es nicht (`c1a`)

Anteil „gleiche Gruppe wie Vorzeile“ (Gruppe V = {d, o, s, sh, ch, l}, y, Rest):

| Teilmenge | Paare | beobachtet | erwartet | p |
|---|---|---|---|---|
| alle Paare auf der Seite | 3.968 | 0,285 | 0,403 | 0,001 |
| nur innerhalb Absatz | 3.427 | 0,293 | 0,404 | 0,001 |
| dito, Null Seite+Position | 3.427 | 0,293 | 0,379 | 0,001 |
| nur Mitte | 1.983 | 0,301 | 0,404 | 0,001 |
| Mitte, Null Seite+Position | 1.983 | 0,301 | 0,419 | 0,001 |
| Mitte ohne Zeichnungslücken, nur P0, nur `+`-Zeilen, Erstwort sicher | 1.456 | 0,293 | 0,400 | 0,001 |
| Mitte, nur Zeilen mit Zeichnungslücke | 386 | 0,295 | 0,407 | 0,001 |

Geteilte Zeilen (`=`-Loci, 46), Sonderloci (Pb, P1, Pc, Pr, Pt), Zeichnungslücken: kein Einfluss. Absatz-Erst- und Letztzeilen: kein Einfluss.

### 2. Es ist Selbstvermeidung, keine Zwei-Gruppen-Regel (`c1c`)

O/E-Matrix (Null Seite+Position, Zeile = Vorzeile): Diagonale durchweg niedrig: o→o 0,26, q→q 0,24, ch→ch 0,00, sh→sh 0,46, t→t 0,49, d→d 0,65, y→y 0,73. Daneben einzelne Paarvorlieben: q→ch 2,6, q→sh 1,9, q→t 0,26, t→q 0,52, y→d/o 1,5. Die Gruppen der Kanalsuche ergeben sich aus diesem Muster, sind aber nicht die Ursache.

- Keine feste Phase im Absatz (gerade/ungerade Zeile: −0,047, p 0,08). Lauflängen gleicher Gruppe: 1.379× Länge 1, 365× 2, 106× 3.
- Lag 2: gleiche Gruppe 0,48 statt 0,41 (Folge der Lag-1-Vermeidung, kein eigener Effekt).

### 3. Nur das erste Zeichen ist betroffen (`c1d`)

Senkrechter Vergleich Zeile t gegen Vorzeile, Mitte-Paare, Null Seite+Position:

| Merkmal | O/E | p (kleiner) |
|---|---|---|
| **Wort 1, erstes Zeichen** | **0,52** | 0,002 |
| Wort 1, ganz | 0,54 | 0,014 |
| Wort 1 ohne erstes Zeichen | 0,90 | 0,29 |
| Wort 1, letztes Zeichen | 1,08 | 0,99 |
| Wort 2, erstes Zeichen | 1,09 | 0,99 |
| Wort 3, erstes Zeichen | 1,02 | 0,73 |
| letztes Wort, erstes / letztes Zeichen | 1,13 / 1,04 | 1,0 / 0,89 |
| Wort 2, ganz | 1,18 | 0,85 |
| waagrecht: Wort 1 gegen Wort 2 derselben Zeile, erstes Zeichen | 1,01 | – |

Die Vermeidung des ganzen Erstworts (Kanalsuche: 15 statt 28,8) ist allein Folge des Erstzeichens; ohne dieses ist das Erstwort unauffällig.

### 4. Kontrollen (`c1e`, `c1f`)

- Klartext auf Voynich-Zeilen (gleiche Wortzahl je Zeile, gleiche Paare, gleiche Null), erster Buchstabe: Latein O/E 1,10 / 1,06, Deutsch 0,99 / 1,12 (je zwei Abschnitte). Sprache allein erzeugt das nicht.
- Präfix-Probe: Erstwort ohne erstes Zeichen ist ein bekanntes Wort (≥ 5× im Binnentext) etwa so oft wie bei Binnenwörtern mit gleichem Anfang (d 0,89/0,88, q 0,82/0,84, o 0,73/0,78). Ausnahmen: **sh 0,72 gegen 0,43, ch 0,60/0,51, t 0,77/0,67**: Zeilen, die mit sh, ch oder t beginnen, sind öfter „Zeichen + normales Wort“.
- Je Teil (Erstzeichen, O/E): Currier A 0,38, B 0,59; Hand 1 0,38, Hand 2 0,54, Hand 3 0,64; Kräuter 0,40, Pharma 0,38, Bio 0,51, Sterne 0,68, Astro 0,68 (p 0,06). Überall vorhanden, Stärke schwankt.

## Abgleich mit veröffentlichten Arbeiten

- **voynich.ninja, Faden 5644 (JoJo_Jost, 19.04.2026):** Erstwort länger (4,91 vs 4,49), Erstglyph anomal, „p“ 8,5×, „s“ 5,7× angereichert; Deutung offen (kalligraphische Konvention, Klitikon, Teil der Chiffre). Nur der Eröffnungsbeitrag ist ohne Anmeldung lesbar. **Kein** Bezug auf aufeinanderfolgende Zeilen.
- **Rozanova & Temerev, arXiv 2608.17096 (Aug. 2026):** Zeilenanfang = Mischung zweier Populationen (Absatz-Erstzeilen JSD 0,528 vs. übrige 0,179). Das ist der **Häufigkeits**-Effekt je Position; die senkrechte Abhängigkeit kommt dort nicht vor. Unsere Prüfung schließt deren Populationen aus (Null mit Positionsklassen), der Effekt bleibt.
- **Currier 1976 / Stolfi:** „Zeile als funktionale Einheit“, Zeichenwahl hängt von der Position ab. Ebenfalls nur Häufigkeiten.
- **Hermes, „Polygraphia III“, Voynich-Konferenz 2022 (CEUR Vol-3313, paper7):** Tabellenchiffre nach Trithemius, nur Gesamtstatistik, kein Zeilenbezug. Eine Tabellenchiffre, die je Zeile neu ansetzt, würde Zeilenanfänge eher angleichen, nicht abstoßen. Kein Erklärungsbeitrag.

~~Soweit gefunden, ist die senkrechte Selbstvermeidung des Zeilen-Erstzeichens in der Literatur nicht beschrieben.~~ **Korrektur 24.11.2026:** Sie ist beschrieben, von tavie (Voynich Day 2024, voynich.ninja tid 4343, „Vertical Impact Effect“), dort ohne Nullmodell. Die Antworten im Ninja-Faden konnten nicht gelesen werden; dort könnte es stehen.

## Deutung

Gesichert: ein Mechanismus, der nur das erste Zeichen am linken Rand betrifft und mit der Zeile darüber abgestimmt ist. Mögliche Ursachen, nicht entschieden:

1. **Schreibkonvention am Rand:** Beim senkrechten Blick auf den linken Rand werden gleiche Anfangszeichen vermieden (Variation). Passt dazu, dass nur das Randzeichen betroffen ist und der Rest des Worts unberührt bleibt. Gegen reine Optik: Paarvorlieben wie q→ch, q↛t.
2. **Randzeichen als Zusatzelement** (Marker, Zähler, Füller), das vor ein normales Wort gesetzt wird: stützt die Präfix-Probe für sh/ch/t und JoJo_Josts „Erstglyph weglassen“. Ein Zähler mit fester Folge müsste eine Phase oder feste Nachfolger zeigen; das tut er nur schwach.
3. Chiffre mit Zeilenschlüssel: nach Teil 3 trifft sie nur das erste Zeichen, ein Schlüsselwechsel je Zeile müsste den ganzen Zeilentext färben. Unwahrscheinlich.

Für die Kanalsuche heißt das: C1 ist **kein Botschaftskanal**, sondern ein Randeffekt mit eigener Regel. Bei Generator-Vergleichen (Modell D) sollte das Erstzeichen der Zeile künftig getrennt behandelt werden.

## Offene Punkte

- Bild-Prüfung: Steht das Erstzeichen räumlich abgesetzt (Lücke zum Rest, andere Größe)? Bräuchte Zeilen-Koordinaten (z. B. die Locator-Boxen aus Rozanova & Temerev).
- Antworten im Ninja-Faden 5644 (Anmeldung nötig).
- Gleiches für das letzte Zeichen am rechten Rand: hier geprüft am letzten Wort, unauffällig (O/E 1,04).
