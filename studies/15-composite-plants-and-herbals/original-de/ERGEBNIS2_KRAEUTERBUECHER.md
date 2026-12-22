# Doppelt gezeichnete Voynich-Pflanzen gegen zwei lombardische Kräuterbücher

22.12.2026. Regeln vorher in `PLAN2_KRAEUTERBUECHER.md`, Suchmerkmale vorher in `daten/suchblatt.md`.

## Ergebnis
- **Als Gesamtbefund negativ.** 6 von 10 Voynich-Pflanzen haben mindestens ein Bild, bei dem Blatt und Wurzel zugleich passen. Werden die Wurzeln unter den Pflanzen vertauscht, sind es im Mittel 5,5 (p = 0,51). Die Treffer sind also nicht mehr, als Zufall hergibt.
- **Das Verfahren findet bekannte Pflanzen.** 7 von 10 Kontrollpflanzen aus Egerton 747 wurden beim richtigen Kapitel getroffen (Grenze war 5). Mit vertauschten Wurzeln wären es im Mittel 3,4 (p = 0,005).
- **Keine Pflanze ist damit bestimmt.** Drei Ähnlichkeiten stehen in beiden Büchern und sind auf der Bildtafel zu sehen.

## Kandidaten (in beiden Büchern, Ähnlichkeit, keine Bestimmung)
| Voynich | Kapitel | Casanatense 459 | Sloane 4016 | Einschätzung |
|---|---|---|---|---|
| f96v / f17v | De viticella | f. 283r | f. 106v | Herzblätter an kletterndem Trieb, dicker schräger Wurzelstock. Optisch der beste Kandidat. |
| f37v | De deronici (Doronicum) | f. 89r | f. 37r | Runde gekerbte Blätter am Stängel, dicke Wurzel mit spitzen Ästen. Die Blätter stehen im Voynich paarig, in den Kräuterbüchern nicht. |
| f47v | De consolida maiori (Beinwell) | f. 78v | f. 33v | Große glatte Blätter, breite Wurzel mit dicken Ästen. Schwach, solche Bilder gibt es viele. |

Die Auswahl "in beiden Büchern" habe ich erst nach dem Test getroffen. Bei vertauschten Wurzeln kommen im Mittel 1,4 solche Pflanzen heraus, hier sind es 3 (p = 0,12).

**Literatur:** f17v deuten Petersen und Ethel Voynich bereits als Schmerwurz (Tamus communis), f96v wird ebenfalls oft so gedeutet ([voynich.nu](https://www.voynich.nu/extra/herb_oldid.html), [Cipher Mysteries](https://ciphermysteries.com/?p=10794)). Welche Art das mittelalterliche "viticella" meint, habe ich nicht belegt gefunden. Für f37v als Doronicum und f47v als Beinwell habe ich keine Quelle gefunden, die Suche war kurz.

## Alle Zahlen
| Pflanze | Bilder mit passendem Blatt | davon Wurzel passend |
|---|---|---|
| f37v | 8 | 3 |
| f1v | 65 | 1 |
| f47v | 45 | 8 |
| f32v | 8 | 0 |
| f19r | 24 | 5 |
| f96v / f17v | 19 | 2 |
| f18v | 24 | 0 |
| f23r | 32 | 1 |
| f48r | 4 | 0 |
| f48v | 43 | 0 |

Kontrolle, richtiges Kapitel getroffen: camomilla, herba sancte marie, vincetosice, acetoso, elleboro nigro, electerio, gelesia. Verfehlt: epithimo, cucurbita, herba paralisis.

## Was das Ergebnis begrenzt
1. **Nur ein Teil der Bücher.** Durchgesehen sind die 334 Bilder, die Wikimedia Commons als Ganzseiten hat, nicht die vollständigen Handschriften: 217 Seiten von Casanatense 459 (Blätter bis 297, also rund 590 Seiten) und 109 von Sloane 4016 (Blätter bis 108, rund 215 Seiten), dazu 8 Einzelbilder. Eine passende Pflanze kann auf einer fehlenden Seite stehen. **Nachtrag 22.12.2026:** Die fehlenden Seiten sind inzwischen durchgesehen, ohne besseren Treffer, siehe ERGEBNIS3_FEHLENDE_SEITEN.md.
2. **Ein Betrachter (Claude), nicht blind.** Die Bildunterschriften waren teils lesbar, und die Namen der Kontrollpflanzen waren mir bekannt. Das kann K = 7 geschönt haben.
3. **Grobe Merkmale.** Viele Pflanzen passen auf dieselbe Form. Mit 10 Pflanzen übersieht der Test schwache Zusammenhänge leicht.
4. **Abweichungen vom Plan:** Wurzeln sind nur dort notiert, wo das Blatt schon passte, und nach Klassen statt einzeln je Pflanze. Beides wurde nach der ersten Seitengruppe festgelegt. Die Wurzelform von f48v (zwei Büschel mit Ausläufer) kam nie vor, f48v konnte also keinen Treffer bekommen.

## Dateien
`bildtafel2_kandidaten.jpg`, `daten/kraeuterbuch_*`, `daten/suchblatt.md`, `skripte/kraeuterbuch_*.py`. Nicht im Repo.
Bilder: Wikimedia Commons (British Library, Biblioteca Casanatense), Voynich-Scans: Yale.
