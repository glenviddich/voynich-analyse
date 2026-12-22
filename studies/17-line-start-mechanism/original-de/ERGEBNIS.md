# Erklärt ein Zusatzzeichen den ganzen Zeilenanfang? (22.12.2026)

**Antwort: Nein, nicht als einfacher Zusatz. Aber fast ganz, wenn das Zeichen vom folgenden Wort abhängt.**
Der erste Satz stammt aus dem vorab festgelegten Test, der zweite aus einer anschließenden Erkundung.

## 1 Der festgelegte Test (`PLAN.md`)
Verglichen wurden drei Mechanismen für das erste Wort einer Zeile: **Zusatz** (Zeichen vor gewöhnlichem Wort), **Auswahl** (Wörter mit bestimmten Anfängen bevorzugt), **Tausch** (erstes Zeichen ersetzt). An 360 künstlichen Fällen trennt das Verfahren sie fast fehlerfrei.

| Absatzmitte | Hand 1 | Hand 2 | Hand 3 |
|---|---|---|---|
| Zusatz ist dabei | ja, 21 % | ja, 22 % | ja, 28 % |
| Zusatz allein erklärt vom Gewinn | 74 % | 68 % | 76 % |
| Zusatz allein reicht | **nein** | **nein** | **nein** |
| Tausch ist dabei | nein (15 %, knapp) | nein | nein |
| Passung aller drei Mechanismen zusammen (nötig 0,7) | 0,57 | 0,62 | 0,63 |

Dieselben Ja/Nein-Urteile an den zweiten und letzten Absatzzeilen und in der Umschrift IT2a. Beim zweiten Wort der Zeile ist kein Zusatz dabei. Selbst alle drei Mechanismen zusammen lassen einen Rest, die Regel „Rest unerklärt“ greift also in jeder Hand.

## 2 Erkundung: Was steckt im Rest?
Das Zusatzzeichen steht nicht vor beliebigen Wörtern: y und d vor ch/sh, s vor o/a, vor q praktisch nie. Ein Modell, in dem das Zeichen vom Wort dahinter abhängt, trifft die ersten zwei Zeichen fast genau (Passung 1,00–1,02 in allen Händen; an denselben Zeilen geschätzt). An ungesehenen Seiten ist es bei Hand 1 und 2 besser als alle drei Mechanismen zusammen, bei Hand 3 nicht gesichert (−44 bis +354).
Ganz ohne Auswahl kommt auch dieses Modell bei Hand 1 und 3 nicht aus. Einzelne Zeilen seiner Tabelle sind mehrdeutig: „ol“ kann o + l oder ein gewöhnliches Wort sein.

### Die Bilanz geht fast auf (reine Auszählung)
Wörter, die mit ch/sh beginnen, nackt oder mit einem Zeichen davor (y, d, o, t, s, l):

| | mit Zeichen davor: Zeileninneres | am Zeilenanfang | ch/sh-Wörter zusammen: Zeileninneres | am Zeilenanfang |
|---|---|---|---|---|
| Hand 1 | 7 % | **60 %** | 32,2 % | 33,0 % |
| Hand 2 | 9 % | **77 %** | 28,4 % | 24,6 % |
| Hand 3 | 8 % | **73 %** | 26,9 % | 29,9 % |

Die am Zeilenanfang fehlenden ch/sh-Wörter tauchen also etwa in gleicher Zahl mit einem Zeichen davor wieder auf. Bei Hand 2 fehlen rund 4 Punkte. Zieht man das Zeichen ab, sind die Reste bei Hand 1 von gewöhnlichen ch/sh-Wörtern nicht zu unterscheiden (p 0,21), bei Hand 2 und 3 weicht die Mischung ab (p 0,002 und < 0,001).
Auffällig bei Hand 1: „che…“ kommt am Zeilenanfang fast nie nackt vor, „cho…“ dagegen schon.
Nach einer Zeichnung mitten in der Zeile tritt der Effekt nur schwach auf (Hand 1: 23 %). Er gehört also überwiegend zum echten Zeilenanfang.

**Nachtrag:** Der Kern (y/d vor ch/sh, Bilanz) ist inzwischen an 115 unbenutzten Zeilen bestätigt, siehe `ERGEBNIS2_FRISCH.md`.

## 3 Was das heißt
- Das spricht für eine **Schreibregel am Zeilenanfang**: das gewöhnliche Wort, davor je nach Wortanfang ein bestimmtes Zeichen. Es spricht dagegen, dass am Zeilenanfang ein eigener Wortschatz steht.
- **Praktisch:** Wer Voynich-Wörter zählt oder entschlüsseln will, sollte ych…, dch…, ysh…, dsh… am Zeilenanfang als ch…/sh… behandeln oder Zeilenanfänge weglassen.
- Ob das Zeichen etwas bedeutet (Laut, Zahl, Zierde), sagt der Test nicht. Auch nicht, ob der Text Inhalt hat.

## Was davon neu ist
Die Grundidee ist **nicht neu**: Emma May Smith hat 2021 y/d vor ch/sh am Zeilenanfang abgezogen und die Verteilung nur teilweise ausgeglichen; sie beschreibt auch, dass „che…“ nackt fehlt und „cho…“ bleibt, und nennt die Zeichen y, d, o, s, t, p (agnosticvoynich.wordpress.com, 28.07. und 15.08.2021). Timm und tavie beschreiben Zusatzzeichen ebenfalls. Nicht gefunden habe ich den Vergleich der Mechanismen mit Kontrollen und die ausgeglichene Bilanz über alle drei Hände. Die Suche war nicht erschöpfend.

## Grenzen
- Abschnitt 2 ist nachträglich an denselben Zeilen gefunden. Unberührte Zeilenanfänge gibt es kaum noch; eine echte Bestätigung bräuchte neue Vorhersagen.
- Regel 3 des Plans erkennt schwachen reinen Zusatz (20 %) nur in 17–67 % der Fälle. Das „reicht nicht“ kam dort aber nie fälschlich.
- Ob das vorige Zeilenende die Wahl mitbestimmt, ist hier nicht geprüft.

Dateien: `skripte/zmod.py` (Modell), `kontrolle.py`, `eichung.py`, `haupt.py`, `regel.py`, `bank.py`, `rest*.py`; Ausgaben in `daten/`.
