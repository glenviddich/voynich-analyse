# Plan: Zeilenanfang-Marker abtrennen (vorregistriert, 24.11.2026)

Für einen einmaligen Rechenlauf in einem eigenen Strang. Der Planer hat nichts gerechnet. Alle Schwellen stehen hier fest und werden nach dem ersten Blick auf echte Daten nicht mehr geändert. Abweichungen gehören ausdrücklich in den Bericht.

Vorher lesen: `zeilenanfang/ERGEBNIS.md`, `kanalsuche/ERGEBNIS.md` Abschnitt 5, Memory `voynich-zeilenanfang`, `voynich-kanalsuche`, `voynich-starrheit`.

## 1. Frage

Das erste Zeichen einer Zeile meidet das erste Zeichen der Zeile darüber (O/E 0,52), der Rest der Zeile nicht. Ist dieses Zeichen ein **zusätzliches Element vor einem gewöhnlichen Wort** (Lager Z, „Zusatz“) oder wird am Zeilenanfang nur ein **gewöhnliches Wort mit passendem Anlaut gewählt** (Lager W, „Wortwahl“)? Und falls Zusatz: Verhält sich die Folge der Zusatzzeichen wie eine Zählung, also gerichtet, oder nur wie Abwechslung?

## 2. Was schon gerechnet ist (nicht wiederholen)

- Senkrechte Selbstvermeidung nur des Erstzeichens, in allen Händen, kein Layout-, Absatz- oder Spracheffekt (`c1a`–`c1e`).
- Erstwort ohne Erstzeichen senkrecht unauffällig (O/E 0,90, p 0,29).
- Präfix-Probe `c1f` auf Wortlisten-Ebene: Rest ist „bekanntes Wort“ etwa so oft wie bei Binnenwörtern mit gleichem Anlaut. Ausnahmen sh 0,72 gegen 0,43, ch 0,60/0,51, t 0,77/0,67.
- Keine gerade/ungerade-Phase (p 0,08). Lag 2 ist Folge von Lag 1.
- Markov-1-Ersatzfolgen erklären den Löser-Treffer der Kanalsuche (`s13`).
- Zeilenrand-Häufigkeiten (m, g am Ende, p am Anfang) und Starrheit der Randwörter (`t4`).

Neu sind hier: ein Mischmodell mit Schätzung des Zusatz-Anteils je Zeichen, die Kopplung dieses Anteils an die senkrechte Vermeidung, und der Richtungstest.

## 3. Abgleich mit veröffentlichten Arbeiten (frisch recherchiert 24.11.2026)

| Quelle | Was dort steht | Gelesen | Folge |
|---|---|---|---|
| Timm 2014, [arXiv 1407.6639](https://arxiv.org/pdf/1407.6639), S. 19 f. | Zeilen-Erstwörter beginnen zu 68 % mit y, o, d oder s, Binnenwörter zu 50 %. Deutung als „zusätzliches Zeichen“. Das zweite Wort einer Zeile ist doppelt so oft ein Teilstück des ersten (2,6 % gegen 1,3 %). Kein Nullmodell. | Volltext, Stellen geprüft | Die Zusatz-These ist alt. Neu wäre die Schätzung mit Null und Kontrolle. Timms 2,6 % wird in T2 nachgerechnet. |
| Timm 2016, [arXiv 1601.07435](https://arxiv.org/pdf/1601.07435) | Wiederholt 68/50. Zitiert Vogt: Erstwort länger, Zweitwort kürzer als der Schnitt. | Volltext, Stellen geprüft | Länge ist Prüfgröße in T2. |
| JoJo_Jost, [voynich.ninja Faden 5644](https://www.voynich.ninja/printthread.php?tid=5644), 19.04.2026 | Erstwort 4,91 gegen 4,49 Zeichen. „Anomalie-Rate“ (Wörter mit Bigramm negativer PMI) 41,5 % an Position 1 gegen 28,2 %. Nach Abtrennen des ersten Zeichens fällt sie an Position 1 um 20 Punkte, sonst um 7 bis 8. Sieben Zeichen stellen 85,5 % der Zeilenanfänge. Kein Zufalls-Null. | Eröffnungsbeitrag und 4 Antworten. Rund 40 Antworten nur mit Anmeldung. | Das Abtrennen selbst ist also schon öffentlich behauptet. Wir liefern Null, Kontrolle und Anteil je Zeichen. |
| Derselbe Faden, ReneZ 22.04.2026 | Erwähnt einen „Vertical Impact Effect“. Der Beitrag, aus dem der Begriff stammt, ist verborgen. | nur die Erwähnung | **Vorbehalt:** Die senkrechte Abhängigkeit könnte dort schon stehen. „In der Literatur nicht beschrieben“ gilt nur für das öffentlich Lesbare. Denis könnte den Faden mit Anmeldung prüfen. |
| Feaster 2022, [CEUR 3313 paper12](https://ceur-ws.org/Vol-3313/paper12.pdf) | Verteilung von Wörtern und Zeichen nach Lage in Zeile und Absatz. Erklärt die Wortfugen-Anomalien von Smith und Ponzi (y.q, n.q) als Positionseffekt. Keine Prüfung Zeile gegen Vorzeile. | Volltext nach Stichwörtern | Positionsklassen in jeder Null erhalten. |
| Stafford 2022, [CEUR 3313 paper13](https://ceur-ws.org/Vol-3313/paper13.pdf) | Galgenzeichen nach Lage im Absatz. | nur Kurzfassung | Absatz-Erstzeilen bleiben draußen. |
| Rozanova & Temerev 2026, arXiv 2608.17096 | Zeilenanfang als zwei Populationen (JSD 0,528 und 0,179). | aus Projektnotiz | JSD ist Prüfgröße in T2. |

Nicht gefunden: eine Schätzung, welcher Anteil der Zeilenanfänge „Zusatz + Wort“ ist, mit Nullmodell. Ebenso kein Test auf Richtung in der Folge der Anfangszeichen.

## 4. Daten und Festlegungen

- ZL 3b, `bilder/text/dl/ZL.txt`. Zeilentabelle mit `zeilenanfang/skripte/zz.py`, Zerlegung wie dort (ch, sh, cth … als ein Zeichen).
- Hauptmenge wie bisher: Mitte-Zeilen (Position ≥ 2, nicht Absatz-Letzte), Erstwort sicher lesbar.
- Binnenwörter: Position ≥ 3 in der Zeile und nicht letztes Wort. Position 2 bleibt wegen Timms Zweitwort-Effekt draußen.
- Zeichenmodell P_int: 4-Gramm über Zeichen mit Wortrand, Witten-Bell-Glättung, trainiert nur auf Binnenwörtern, 10-fach kreuzvalidiert nach Seiten. Ordnung und Glättung werden nur an den Kontrolltexten festgelegt.
- Seed 20261124. Permutationen 2.000, Bootstrap über Seiten 1.000.
- Drei bestätigende Tests (T1, T3, T4), je p < 0,005. Alles andere ist Erkundung.

## 5. Schritt 0: Nachrechnen

Mit `zz.py` und `c1d.py` müssen 1.983 Mitte-Paare und O/E 0,52 (± 0,03) wieder herauskommen. **Abbruch**, wenn nicht: Dann stimmt der Datenstand nicht, erst klären.

## 6. Bestätigende Tests

### T1 Mischmodell: Wie viel Zusatz steckt im Zeilenanfang?

Für ein Erstwort w mit Anfangszeichen g und Rest r gilt
- Lager W: w ist ein gewöhnliches Wort mit Anlaut g, also P_int(w) / P_int(Anlaut g).
- Lager Z: r ist ein gewöhnliches ganzes Wort, also P_int(r).

Die Verteilung der Anfangszeichen selbst wird in beiden Lagern frei gelassen. Je Zeichen g wird der Mischanteil π_g per EM geschätzt, dazu der Gesamtanteil π.

**Kontrolle, die abgezogen wird:** dieselbe Schätzung auf Binnenwörtern mit gleichem Anlaut (π_g^innen). Voynich-Wörter sind ohnehin oft „Zeichen + Wort“, deshalb zählt nur der Überschuss Δπ_g = π_g − π_g^innen.

**Null:** Zeilen neu umbrechen. Innerhalb jedes Absatzes werden die Wörter um eine zufällige Zahl von Plätzen kreisförmig verschoben, die Wortzahlen je Zeile bleiben. 2.000 Läufe.

**Bestätigt (Lager Z)**, wenn Gesamt-Δπ ≥ 0,10 und p < 0,005 gegen die Umbruch-Null. **Lager W**, wenn Δπ < 0,05 und die Positivkontrolle bei Anteil 0,10 in mindestens 90 % der Läufe anschlägt. Dazwischen: nicht entscheidbar.

Je Zeichen (y, o, d, s, sh, ch, t, p, q, k, l, Rest) wird Δπ_g mit Bootstrap-Intervall berichtet, ohne eigenes Urteil.

### T3 Hängt die senkrechte Vermeidung am Zusatz?

Jedes Erstwort bekommt aus T1 die Wahrscheinlichkeit, ein Zusatz-Fall zu sein. Einteilung in „markiert“ (> 0,5) und „unmarkiert“. Für Paare Zeile/Vorzeile wird O/E „gleiches Erstzeichen“ getrennt gerechnet: beide markiert, gemischt, beide unmarkiert. Null wie in `c1d` (Permutation in Seite und Positionsklasse), zusätzlich innerhalb der Markiert-Klasse.

- Vorhersage Zusatz mit Abstimmung (Marker, Zählung): Vermeidung sitzt bei den markierten Paaren, unmarkierte liegen nahe 1.
- Vorhersage Abwechslung fürs Auge: Vermeidung in allen drei Gruppen ähnlich.

**Bestätigt**, wenn O/E(beide markiert) < O/E(beide unmarkiert) mit p < 0,005 (Permutation der Markierung innerhalb Seite und Anfangszeichen) und der Unterschied ≥ 0,2 beträgt. Fällt T1 als Lager W aus, entfällt T3.

### T4 Richtung: Zählung oder bloße Abwechslung?

Übergangsmatrix der Erstzeichen von Vorzeile zu Zeile, nur Mitte-Paare. Prüfgröße: Summe über Zeichenpaare (N_ab − N_ba)² / (N_ab + N_ba). **Null:** Je Absatz wird die Zeilenfolge mit Wahrscheinlichkeit ½ umgekehrt. Das erhält Vermeidung und Häufigkeiten und zerstört nur die Richtung.

**Bestätigt (gerichtete Folge)**, wenn p < 0,005. Eine Zählung oder feste Reihung müsste das zeigen. Bleibt es aus und findet die Positivkontrolle eine eingepflanzte Reihung, ist die Zählung vom Tisch.

Dazu als Erkundung: Transinformation zwischen Erstzeichen und Zeilennummer im Absatz (2, 3, 4 …), Null = Zeilen im Absatz ab Zeile 2 permutiert. Und Dreierfolgen gegen Markov-1-Ersatzfolgen.

## 7. T2 Erkundung: Sieht die Zeile nach dem Abtrennen normaler aus?

Bei den markierten Erstwörtern wird das erste Zeichen entfernt. Dann gegen Binnenwörter verglichen:
- Wortlänge (vorher 4,9 gegen 4,5),
- mittlere Überraschung im Zeichenmodell,
- JSD der Anlaut-Verteilung gegen die Binnenwörter (vorher 0,179),
- Timms Zweitwort-Effekt (2,6 % gegen 1,3 %): verschwindet er?
- JoJo_Josts Anomalie-Rate, nachgebaut.

Weil die Auswahl der markierten Wörter schon auf dem Zeichenmodell beruht, zählt nur der Unterschied zur gleichen Prozedur an Binnenwörtern (Position 3) und am neu umbrochenen Text. Keine Bestätigung, nur Bericht mit Intervallen.

## 8. Kontrollen und Nachweisgrenze

- **Positiv 1 (Zusatz):** In neu umbrochenem Voynich-Text wird bei einem Anteil f der Zeilen ein Zeichen aus der echten Anfangsverteilung vor das Erstwort gesetzt, f = 0,05 / 0,10 / 0,20 / 0,40. Je 100 Texte. T1 muss f auf ± 0,05 treffen.
- **Positiv 2 (Abstimmung):** Wie Positiv 1 mit f = 0,20, das Zusatzzeichen meidet das der Vorzeile. T3 muss in ≥ 90 % anschlagen.
- **Positiv 3 (Reihung):** Zusatzzeichen laufen je Absatz in fester Reihenfolge mit 30 % Störung. T4 muss in ≥ 90 % anschlagen.
- **Negativ:** Latein und Deutsch auf Voynich-Zeilen (wie `c1e`) und 20 Texte aus Modell D. Dort muss Δπ ≤ 0,03 sein.

## 9. Abbruchregeln

1. Schritt 0 scheitert.
2. Negativkontrolle zeigt Δπ > 0,05: Die Methode misst dann Wortbau und keinen Zusatz. T1 und T3 abbrechen, nur T4 rechnen.
3. Positiv 1 trifft f = 0,20 nicht auf ± 0,05: T1 abbrechen, Urteil „nicht entscheidbar“.
4. Jede Positivkontrolle unter 90 % macht ein Nein im zugehörigen Test zu „nicht entscheidbar“.
5. Ein Durchlauf. Keine zweite Modellvariante, kein Nachstellen von Ordnung, Glättung oder Schwelle 0,5.

## 10. Erkundung am Bild (nur wenn Zeit bleibt)

60 Zeilenanfänge, je 30 markiert und unmarkiert, zufällig aus Hand 1. Ausschnitte aus Yale-IIIF in voller Auflösung. Zwei blinde Kodierer ohne Kenntnis der Einteilung: „Abstand zwischen erstem Zeichen und Rest sichtbar größer als der übliche Zeichenabstand, ja/nein“. Nur auswerten bei κ ≥ 0,6. Vorhersage Lager Z: markierte öfter abgesetzt.

## 11. Ablage

`zeilenanfang/ERGEBNIS2_MARKER.md`, Skripte `zeilenanfang/skripte/m*.py`, Daten `zeilenanfang/daten/m*.json`. Memory `voynich-zeilenanfang` ergänzen: Methode, Zahlen, Urteil je Test, auch bei Null.
