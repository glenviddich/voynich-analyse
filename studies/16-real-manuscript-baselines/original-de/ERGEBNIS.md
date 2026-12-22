# Voynich gegen echte Rezeptbücher, Listen und Zeilen (22.12.2026)

Plan: `PLAN.md` (Abschnitte 2–4 vor der Rechnung festgelegt, Prüfsummen in `daten/plan.sha256`). Die Erkundung des Zeilenrands (`rand.py`) lief vor dem Plan.
Material: 38 Kochrezept-Handschriften, vor allem 15./16. Jh. (CoReMA Graz), rund 25 meist lateinische Handschriften (CREMMA, HTRomance, HTR Winter School), Nürnberger Briefbücher 1423–1441, 69 Kapitularien-Handschriften, Wauchier, Rechnungen des 14. Jh. Alle mit den Zeilen des Originals.

## Kurzfazit

| Frage | Ergebnis | Urteil |
|---|---|---|
| Rezeptbuch, Zutatenliste, Namensliste oder stark gekürzter Text hinter Klartext, Wortcode (1–8 Schreibungen) oder Naibbe-Chiffre? | Folgentest erkennt 86 von 88 Fällen, Thementest die beiden übrigen; Voynich zeigt beides nicht | **so gut wie raus** |
| Zeilenende auffällig? | Stärke 235–857, echte Handschriften bis 492; elf von 56 liegen im Voynich-Bereich | **bei Hand 1 und 2 normal**, Hand 3 stärker |
| Zeilenanfang auffällig? | Stärke 501–1391 gegen höchstens 285 (Erkundung) und 494 (frische Texte) | **echte Besonderheit** |
| „m“ am Zeilenende = Kürzel, wofür? | iin, r, in, l passen gleich gut (Vorsprung 1,00; nötig 1,58) | **nicht entscheidbar** |
| Anfangs- oder Schlussformeln wie „Nim …“, „… gib es hin“? | keine Gruppe erfüllt die Regel | **keine nachweisbar** (Nachweis nur 79 %) |

## Richtigstellung zu Test W (Studie 14)
Der Thementest W erkennt **nur 4 von 8 echten Rezeptbüchern** im Klartext. Rezeptbücher benutzen auf jeder Seite denselben Wortschatz und schwanken in der Schreibung. Der Satz „Klartext mit Themen wäre aufgefallen“ gilt also nicht für Rezeptbücher, wenn man W allein nimmt. Den Ausschluss trägt hier der Folgentest V.

## 1 Listen und Rezepte
11 Grundtexte: 8 Rezeptbücher, 2 Zutatenlisten (dieselben 47.000 Wörter, anderer Start), 1 Namensliste (Vulgata). Jeder normal und stark gekürzt (höchstens 3 Buchstaben, Binnenvokale weg).
- Naibbe darüber: 22 von 22 erkannt, C 1,43–1,94. Klartext, Kürzung und Wortcodes: 64 von 66 erkannt.
- Es fehlen die Namenslisten mit 4 und 8 Schreibungen je Name. Die erkennt W (z 13,4 und 11,0).
- Voynich: C 1,10, z 2,7. Schwelle z 2,88. Die schwächsten erkannten Fälle liegen bei z 3,1, also nah dran. Für Wortcodes mit vielen Schreibungen ist der Ausschluss deshalb schwächer als für Klartext und Naibbe.

## 2 Zeilenrand
Kennzahl: Wie viel verrät das letzte (erste) Zeichen eines Worts darüber, dass es am Zeilenende (Zeilenanfang) steht, in Millibit, nach Abzug des Zufalls, je 400 Zeilen.

| | Zeilenende | Zeilenanfang |
|---|---|---|
| Voynich Hand 1 / 2 / 3 | 284 / 290 / 669 | 501 / 971 / 1391 |
| nur Absatzmitte | 236 / 377 / 857 | 512 / 883 / 1199 |
| 56 echte Prosatexte (Median, Maximum) | 131, 492 | 62, 285 |
| Nürnberger Briefbücher 1423–1441, neun Bände | 58–154 | 35–162 |
| 69 Kapitularien (Median, Maximum) | 56, 214 | 139, 494 |

- **Zeilenende:** Kürzel und Schlusszeichen häufen sich auch in echten Handschriften am Zeilenende, einzelne Kürzel bis zum 6- bis 7-Fachen, „etc.“ bis zum 10-Fachen. „m“ liegt beim 3- bis 8-Fachen. Dafür braucht es keine Sondererklärung.
- **Zeilenanfang:** Vorhersage (a) hält: Von 79 frischen Texten (und Wauchier, nachgeholt: 38) erreicht keiner 500. Hand 1 liegt mit 501 aber genau an der Grenze (IT2a: 495), Hand 2 und 3 weit darüber. Am nächsten kommen Texte mit nummerierten Kapiteln und Rechnungen, bei denen die Zeile ein Eintrag ist.
- Vorhersage (b) hält knapp: ein frischer Text (Rechnungen, 403) liegt im Voynich-Bereich des Zeilenendes.
- **Vorhersage (c) ist falsch:** Die Rechnungen zeigen ebenfalls starke senkrechte Meidung (0,51, z −5,3). Dort wechseln Textzeile und Summenzeile; ohne Kurzzeilen bleibt 0,80. Senkrechte Meidung kann also schlicht aus dem Aufbau der Einträge kommen. Median echter Handschriften: 1,02, Voynich 0,46–0,81.
- Zweite Umschrift (IT2a) gibt dieselben Werte.

### Nachträgliche Erkundung: ein einziges Zeichen zu viel?
Streicht man am Zeilenanfang das erste Zeichen, sobald der Rest das häufigere Wort ist (53–61 % der Zeilen; im Zeileninneren nur 24–39 %), verschwindet die Auffälligkeit fast ganz: 512/883/1199 fällt auf 254/120/310, Wortlänge 1,16/1,14/1,06 auf 1,01/1,02/0,92, Überschuss an Einmalwörtern auf rund 0.
Künstliche Gegenprobe: Ein **vorangestelltes** Zeichen macht Erstwörter länger, ein **ausgetauschtes** nicht. Voynich passt bei Hand 1 und 2 zum vorangestellten, bei Hand 3 eher zu einer Mischung. Das stützt den Befund aus Studie 04 (rund jeder fünfte Zeilenanfang = Zusatzzeichen + Wort) und zeigt, dass dieser eine Mechanismus den Zeilenanfang weitgehend erklären könnte. Nicht vorab festgelegt; die Regel bevorzugt von sich aus häufige Wörter.

## 3 „m“ am Zeilenende
- Das übliche Verfahren (welche Endung fehlt am Zeilenende?) nennt bei echten Kürzeln mit bekannter Auflösung nur in **4 von 45** Fällen die richtige. Darauf gestützte Deutungen des „m“ (etwa als r) sind damit nicht belastbar.
- Eigenes Verfahren (gleiche Wortstämme): 62 % richtig an 90 frischen Kürzelzeichen, 85 % bei klarem Vorsprung. Voynich „m“ hat keinen Vorsprung: iin 0,71, r 0,70, in 0,66, l 0,65.
- Gedrängte Zeilen: kein Zusammenhang (d −0,002, p 0,64). Auch bei echten Kürzeln nur in 11 von 51 Handschriften nachweisbar, sagt also wenig.

## 4 Formeln
- Rezeptbücher haben sie fast alle: „gib“, „hin“, „versalcz“, „recht“ am Schluss, „wiltu … machen“ am Anfang. Bei 23 von 29 Büchern (je bis 120 Rezepte) nachweisbar, mit 30 % Verschreibern ebenso; bei 2, 4, 8 Schreibungen je Wort 20, 19, 12.
- Voynich: Sterne-Teil Anfang p 0,19, Schluss p 0,49. Kräuter 0,17 und 0,40. Bad 0,02 und 0,05. Alle zusammen Anfang p 0,0020 (Schwelle < 0,002), aber die Hälften nennen verschiedene Wörter; Schluss 0,06.
- Roh schlagen Wörter mit p in ersten Zeilen an (opchedy); das ist die bekannte Häufung des Zeichens p.

## Grenzen
- Briefbücher sind maschinell gelesen, Lesefehler senken die Werte eher. Kapitularien sind teils aufgelöst.
- Die Listen sind Zutaten- und Namenslisten. Echte Sternverzeichnisse und Glossare lagen nicht in brauchbarer Umschrift vor.
- Keiner der Tests zeigt, dass der Text Inhalt hat, oder dass er keinen hat.
- Zur Neuheit: In der Websuche fand sich nur der Vorschlag in einem Forum, Zeilen gegen echte Handschriften zu messen, keine Ausführung. Die Suche ist nicht erschöpfend.
