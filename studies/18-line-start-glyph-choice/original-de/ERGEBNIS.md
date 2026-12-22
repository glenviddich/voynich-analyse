# Wovon hängt ab, welches Zeichen am Zeilenanfang steht? (22.12.2026)

**Antwort: Außer vom folgenden Wort nur vom Zeichen direkt darüber, und auch das nur schwach. Das Ende der Vorzeile spielt keine Rolle. Der größte Teil der Wahl bleibt unerklärt.**
Vorläufig: Alle Zeilen waren schon für andere Fragen benutzt, unbenutzte gibt es nicht mehr.

## 1 Der festgelegte Test (`PLAN.md`)
Drei Fragen: **A** Steht vor einem ch/sh-Wort ein Zeichen (992 Zeilen)? **B** Wenn ja, welches (674)? **C** Welches Erstzeichen hat eine Zeile überhaupt (3.338)? Herausgerechnet sind Schreiber, folgendes Wort, Platz im Absatz und Seite. Schwelle p < 0,00185.

| Möglicher Einfluss | A: ob | B: welches | C: Erstzeichen | Urteil |
|---|---|---|---|---|
| **Zeichen direkt darüber** | 0,0002 | 0,0002 | 0,0002 | **ja**, in A, B und C (je mind. 2 von 3 großen Händen, IT2a gleich) |
| letztes Zeichen der Vorzeile | 0,36 | 0,60 | 0,59 | **nein** |
| Anfang des letzten Worts der Vorzeile | 0,42 | 0,15 | 0,33 | nein |
| Zeichen zwei Zeilen darüber | 0,12 | 0,77 | 0,04 | nein (IT2a in C 0,0008, uneinheitlich) |
| letzte Wahl auf der Seite (Abwechslung) | 0,66 | 0,07 | 0,0002 | nein in A und B; in C fast immer die Zeile direkt darüber |
| erstes Zeichen des Absatzes („Schlüssel“) | 0,25 | 0,87 | 0,71 | nein |
| Anfang des zweiten Worts | 0,27 | 0,08 | 0,004 | nein |
| zweites Zeichen darüber | 0,002 | 0,10 | 0,0002 | nur scheinbar: mit dem Zeichen darüber im Modell p 0,42 / 0,85 / 0,54 |
| Zeichen darunter | 0,44 | 0,002 | 0,0002 | in C dieselben Zeilenpaare von unten gesehen; in B knapp verfehlt (IT2a 0,0002) |

Die kleinsten erreichbaren p-Werte sind 0,00017.

**Wie belastbar ist das Nein?** In C hätte der Test eine feste Regel immer erkannt, wenn nur jede zehnte Zeile ihr folgte. In B reicht jede fünfte Zeile, in A braucht es rund 30 % (dort ist „letzte Wahl“ mit 67 % nicht sicher geprüft). Trennschärfe wurde für drei der neun Merkmale gerechnet, mit je 12 Läufen.

## 2 Erkundung: Was macht das Zeichen darüber?
**Unter q stehen nackte ch/sh-Wörter.** Anteil an allen Zeilen (ab der 3. Absatzzeile):

| | nackte ch/sh-Wörter: unter q | sonst | ch/sh mit Zeichen: unter q | sonst | q-Wörter: unter q | sonst |
|---|---|---|---|---|---|---|
| Hand 1 | **28 %** | 12 % | 23 % | 17 % | 1 % | 21 % |
| Hand 2 | **22 %** | 2 % | 16 % | 19 % | 7 % | 26 % |
| Hand 3 | **30 %** | 8 % | 15 % | 22 % | 2 % | 11 % |

Es fällt also **nicht** das Zusatzzeichen weg (zusammen 19 % gegen 19 %). Vielmehr fehlen dort q-Wörter, und etwa ebenso viele nackte ch/sh-Wörter stehen zusätzlich da. Bei Hand 2 gibt es nackte ch/sh-Anfänge außerhalb dieser Lage fast nicht. Dass ch und sh gern unter q stehen, ist bekannt (tavie 2024); neu ist die Aufteilung nackt / mit Zeichen.

**Welches Zusatzzeichen?** (beobachtet / erwartet)
- unter o: d 8 / 24, o 0 / 6, dafür y 39 / 28 und s 12 / 6
- unter y: y 21 / 34, dafür d 47 / 33 und o 17 / 6
- unter q: t 2 / 11
- unter d: d 22 / 30, dafür t 19 / 12 und s 11 / 7

Das ist mehr als „nicht zweimal dasselbe“: Ein Modell nur mit dieser Meidung sagt ungesehene Seiten schlechter voraus (um 41 Millibit, Spanne 1–80).

## 3 Wie viel ist damit erklärt? (ungesehene Seiten)
| | Unsicherheit ohne Vorwissen | mit folgendem Wort, Schreiber, Platz | dazu Zeichen darüber |
|---|---|---|---|
| A: ob ein Zeichen steht | 0,91 bit | 0,78 | 0,74 |
| B: welches | 2,18 bit | 2,12 | **2,06** |
| C: Erstzeichen | 3,09 bit | 1,88 | 1,83 |

In B bleiben rund 95 % der Unsicherheit. Das Ende der Vorzeile macht die Vorhersage sogar schlechter.

## 4 Was das heißt
- **Kein einfaches Verfahren gefunden:** kein Absatzschlüssel, kein regelmäßiges Abwechseln, kein Weiterlaufen über den Zeilenumbruch. Das Gedächtnis reicht im Wesentlichen eine Zeile nach oben, und zwar am linken Rand.
- Das passt gut zu einer **Schreibgewohnheit**: Der Schreiber sieht beim Ansetzen das Zeichen darüber und variiert. Bewiesen ist das nicht.
- **Offen bleibt der Rest von rund 2 bit je Zusatzzeichen.** Er kann freie Wahl sein oder etwas tragen, das von außen nicht sichtbar ist. Der Test kann beides nicht trennen.

## 5 Grenzen
- Abschnitte 2 und 3 sind Erkundung an denselben Zeilen.
- Gegenprobe zweites Wort: acht der neun Merkmale bleiben in A und C ohne Treffer. Das neunte („Anfang des zweiten Worts“) ist dort das Wort selbst und damit wertlos. B ist dort nicht gerechnet.
- In B sind die Zahlen je Hand klein; bei Hand 3 ist das Zeichen darüber nicht gesichert (p 0,09, IT2a 0,047).
- Eichung für C bei 20 und 30 % wegen Laufzeit abgebrochen; bei 10 % war die Erkennung schon vollständig. Nach der Eichung wurden nur Aufruf und Zahl der Tauschläufe geändert, vor den echten Daten.

## 6 Literatur
- Smith & Ponzi 2019 (Zeichen über Wortgrenzen) lassen Zeilenumbrüche ausdrücklich weg.
- Pelling, ciphermysteries.com, 2026: „Nothing carries over from the end of the previous line“, dort für sh am **zweiten** Wort in Lage 20. Unser Nein betrifft das Erstzeichen im ganzen Buch und passt dazu.
- tavie 2024 (voynich.ninja tid 4343): senkrechte Paare o-o, q-q gemieden, q-ch, q-sh, y-o, d-q bevorzugt.
- Einen Test der Zeichenwahl gegen das Zeilenende davor habe ich nicht gefunden; die Suche war nicht erschöpfend.

Dateien: `skripte/wahl.py` (Test), `nachlauf.py`, `unter_q.py`; Ausgaben in `daten/` (`zl_*`, `it_*`, `*1.out` = Gegenprobe).
