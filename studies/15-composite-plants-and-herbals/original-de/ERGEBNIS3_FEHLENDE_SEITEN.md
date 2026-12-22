# Teil 3: die fehlenden Seiten der beiden Kräuterbücher (22.12.2026)

**Ergebnis: negativ.** Auf den neuen Seiten gibt es kein Bild, das besser zu f96v/f17v passt als viticella oder besser zu f37v als deronici. Auch über beide Bücher zusammen passen die Voynich-Pflanzen nicht öfter als durch Zufall.

## Was durchgesehen wurde
Vollständige Scans von Casanatense 459 (Library of Congress, 593 Aufnahmen) und Sloane 4016 (British Library). 483 Seiten fehlten in Teil 2. 122 davon wurden in einer Miniaturübersicht aussortiert (Text, Tiere, Minerale), 361 einzeln angesehen, 279 Pflanzenbilder kodiert, deren Blatt zu mindestens einer der 10 Voynich-Pflanzen passt. Plan vorher geschrieben: PLAN3_FEHLENDE_SEITEN.md.

## H1: besseres Vorbild für f96v/f17v oder f37v? Nein.
Bildtafel: bildtafel3_neue_seiten.jpg

| Voynich | neuer Kandidat | Urteil im direkten Vergleich |
|---|---|---|
| f96v/f17v | smilax (Cas. Bild 488) | Blatt und Ranke passen gut, Wurzel nicht (dünne Fasern), kein regelgerechter Treffer |
| f96v/f17v | leusticus (Cas. Bild 285) | Treffer nach Regel, aber aufrecht mit Dolde statt Ranke |
| f37v | matrisilva (Cas. Bild 321) | Paarblätter am Stängel, aber glattrandig und verwachsen, Wurzel nur kleine Gabel |
| f37v | malva (Cas. Bild 312) | Blattrand passt, aber alle Blätter aus der Wurzel |

viticella und deronici bleiben die ähnlichsten Bilder. Ähnlichkeit ist keine Bestimmung.

## H2: Trefferzahl gegen vertauschte Wurzeln
| Seiten | Pflanzen mit Treffer | Zufall | p | Bildtreffer | Zufall | p |
|---|---|---|---|---|---|---|
| neu | 6/10 | 5,9 | 0,65 | 9 | 15,3 | 0,94 |
| Teil 2 | 6/10 | 5,5 | 0,51 | 20 | 16,2 | 0,25 |
| zusammen | 8/10 | 7,5 | 0,52 | 29 | 31,5 | 0,64 |

## H3: selbes Kapitel in beiden Büchern (nur Beobachtung, kein Test)
Neu dazu kommt f1v und lingua pagana / sigillum sancte marie (Cas. Bild 292, Sloane f. 90v): ganzrandige Blätter, klumpige Wurzel. Schwach, weil f1v eine einzelne Blüte oben und eine breite schuppige Masse unten hat. Kein p-Wert gerechnet, weil die Kapitelnamen der neuen Seiten nur bei den Treffern gelesen wurden.

## Grenzen
- Ein Betrachter (Claude), nicht blind, grobe Merkmale. Positivkontrolle aus Teil 2 (7/10) wurde nicht wiederholt.
- Die 122 aussortierten Seiten sind nur in Miniatur geprüft.
- Kodierpanne: Für die Seiten 0 bis 63 stand zwischenzeitlich eine falsche Fassung in der Datei, die nicht der Sichtung entsprach. Sie wurde vor jeder Auswertung verworfen und durch die Notizen der Sichtung ersetzt.
- Nur zwei Bücher einer Bildtradition (Tractatus de herbis). Über andere Kräuterbücher sagt das nichts.

Daten: daten/kraeuterbuch3_*.txt/json (Bildnummer all/NNN = Reihenfolge bei der Library of Congress), Skript skripte/kraeuterbuch3_auswertung.py.
