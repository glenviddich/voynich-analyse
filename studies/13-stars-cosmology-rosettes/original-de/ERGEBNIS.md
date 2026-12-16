# Wort-Bild-Test II: Sterne (Q20), Kosmologie, Rosetten – Ergebnis

> **Nachtrag 16.12.2026:** A1 wurde am Scan nachgeprüft (`ERGEBNIS2_ZUORDNUNG.md`) und ist **nicht bestätigt**. Die meisten Sterne sitzen zwischen zwei Zeilen, die Zuordnung zur Galgenzeile stammt aus der Umschrift. Das „ja“ unten gilt nur unter der ZL-Zuordnung.

Gerechnet 16.12.2026 nach dem vorher eingefrorenen Plan `PLAN.md` (SHA-256 in `daten/plan.sha256`). Text ZL 3b, Seed 20261216. Skripte `skripte/`, Zahlen `daten/*.json`.

## Kurzfassung

| Test | Kennzahl | p | Nachweisquote | Urteil |
|---|---|---|---|---|
| **A1** Sterne mitten im Absatz an „Anfangszeilen“? ★ | Galgen am Zeilenanfang 16,7 % (9/54) mit Stern vs 4,4 % ohne; Vorzeile nicht kürzer | **0,0003** | 100 % schon bei 30 % echten Anfängen; Fehlalarm 0,5 % | **ja** |
| **A2a** Zackenzahl 7/8 ↔ erstes Zeichen, Anlaut, Auslaut, Absatzlänge ★ | max. Transinformation 0,016 (erstes Zeichen) | 0,059 | 100 % ab Treue 60 % | **nein** |
| **A2b** Zackenzahl ↔ Wortschatz des Absatzes ★ | Kosinus gleich − ungleich −0,007 | 0,76 | 0 / 1,5 / 37 % bei 60/70/80 % | nicht entscheidbar |
| E3 Kosmologie-Diagramme: gleiches Mittelbild → ähnlicherer Text? | Gesicht/kein Gesicht d −0,011; 4 Typen d +0,017 | 0,65 / 0,21 | 100 % ab Markerwort in 10 % der Wörter | kein Bildbezug |
| E4 Rosetten nach Bildtyp | Strahlenstern {4,6}, Sternfeld {7,9} | 0,44–0,94 | kleinstes mögliches p 0,028 | nichts |

## A1 Markieren Sterne Textgrenzen? (`a1.py`, `a1.json`, `a1_erkundung.json`)

Q20 hat 1084 Textzeilen, 322 Sterne und 285 Absatzanfänge (`<%>`). 268 Anfänge tragen einen Stern, 17 nicht. 54 Sterne stehen an Zeilen mitten im Absatz, davon 31 auf f108v, f111r und f111v.

- Kalibrierung: Echte Absatzanfänge beginnen zu 87 % mit einem Galgen (p, t, k, f), Zeilen mitten im Absatz nur zu 5 %. Die Vorzeile eines echten Anfangs ist kurz (Median 0,63 der Seitenzeilenlänge, Mitte 1,04).
- Absatzmitte-Zeilen mit Stern beginnen zu 16,7 % mit einem Galgen (9 von 54, alle t-), ohne Stern zu 4,4 %. z 4,27, p über das Maximum beider Kennzahlen 0,0003 (10 000 Permutationen innerhalb der Seite). Die Vorzeile ist **nicht** kürzer (1,02 gegen 1,03).
- Kontrollen: Positivkontrolle 100 % bei 30/50/70 % eingemischten echten Anfängen. Negativkontrolle 0,5 % (Kontrollen mit 300 Permutationen, Schwelle 0,01).
- Erkundung: Ohne f103r/f116r (Pelling: „unechte“ Sterne) bleibt es bei p 0,0004. Nur die sterndichten Seiten f108v/f111r/f111v: 4 von 31 gegen 3 von 106, p 0,05.
- Sichtprüfung am Scan, nicht blind: Bei f111r.34 sitzt der Stern eindeutig auf der t-Zeile. Bei den übrigen acht wirkt die ZL-Zuordnung in den Ausschnitten stimmig, ich konnte sie aber nicht Zeile für Zeile sichern.
- **Abweichung vom Plan:** Die Empfindlichkeitsprüfung (Stern ±1 Zeile) ist im Skript falsch umgesetzt. Sie verschiebt alle Sterne, auch die an Absatzanfängen, und ist deshalb nicht aussagekräftig. Ersatz wäre eine blinde Zeilenzuordnung am Scan (offen).

**Lesart:** Wer die Sterne gesetzt hat, kannte Eintragsgrenzen, die der Schreiber nicht durch eine kurze Zeile abgesetzt hat, und hat dort öfter einen Stern gesetzt. Die meisten Sterne mitten im Absatz (45 von 54) stehen aber an gewöhnlichen Zeilen. Auf den sterndichten Seiten folgen sie einem gleichmäßigen Takt von etwa drei Zeilen (E2). Das passt zu „Sterne im Absatztakt aufgefüllt, mit Vorliebe für erkennbare Neuanfänge“. Es ist ein Bezug zur Gliederung, nicht zum Inhalt. Vorsicht bei „Eintragsanfang“: Nach `zeilenanfang/ERGEBNIS2_MARKER.md` ist rund ein Fünftel der Zeilenanfänge „Zusatzzeichen + Wort“, und t gehört zu den Trägern (Anteil 0,23). Die t-Zeilen mit Stern könnten also auch solche markierten Zeilen sein statt versteckter Absätze. Der Stern-Bezug bleibt in beiden Fällen bestehen. Die Richtung bleibt offen: Der Schreiber könnte auch neben einem schon gemalten Stern einen neuen Eintrag begonnen haben.

## A2 Zackenzahl gegen Absatz (`kappa_sterne.py`, `a2.py`, `a2_zulassung.json`, `a2.json`)

**Zulassung bestanden.** Ein blinder Claude-Kodierer bekam 172 anonymisierte Ausschnitte von 12 Seiten (`ausschnitte/sterne/`, Kodierbuch `KODIERBUCH_STERNE.md`) und sah weder Seite noch Text. 168 Ausschnitte waren lesbar. Zacken 7 gegen 8: κ 0,84 (n 140, Übereinstimmung 92 %), bei beidseits sicherer Angabe κ 0,87. Die Abweichungen kommen fast alle von der Frage „letzte Zacke oder Schweifansatz“. Punkt: κ 0,71. Das bestätigt zugleich, dass die automatische Bildreihenfolge zur ZL-Reihenfolge passt. Schweif: κ ≈ 0, weil fast jeder Stern einen hat. 7 und 8 kommen auf 21 Seiten gemeinsam vor.

- Einheit: 246 Absatzanfänge mit sicherer Zackenzahl 7 (148) oder 8 (98).
- **A2a:** Größte Transinformation hat das erste Zeichen (0,016), p 0,059. Das liegt über der Schwelle 0,005 → **nein**, bei 100 % Nachweisquote. Als Hinweis: Absätze mit t- haben öfter 8 Zacken (29 von 51) als solche mit p- (45 von 134).
- **A2b:** Kein Wortschatzunterschied (p 0,76). Die Positivkontrolle mit einem einzelnen Markerwort je Absatz ist aber zu schwach (37 % bei 80 % Treue) → **nicht entscheidbar**. Das war ein Planfehler: Ein einzelnes Wort in Absätzen von 30 bis 80 Wörtern bewegt den Kosinus kaum.

## Erkundung

- **E1 Punktfolge** (`e12.json`): Der rote Mittelpunkt wechselt auf 19 von 23 Seiten streng ab. f103r, f104r und f108r haben gar keine Punkte. Echte Brüche (zwei gleiche hintereinander) gibt es nur vier: f105r.6, f108v.34 (eine der t-Zeilen aus A1), f112v.7, f115r.19. Der Punkt ist also eine Schmuckfolge und kein Inhaltsmerkmal.
- **E2 Abstände:** Auf f108v/f111r/f111v stehen die Sterne im Mittel 3,0 Zeilen auseinander (Streuung 0,31), echte Absatzanfänge sonst 3,4 (0,43). Die Sterne dort sind gleichmäßiger verteilt als Absätze.
- **E3 Kosmologie** (`e3.py`, `e3.json`; Mittelbild vorher eingefroren in `kosmo_diagrammtyp.csv`, ein Kodierer). 14 Diagramme der Hand 4. Gesicht in der Mitte (f67r1, f67v1, f68r3, f68v1, f70r2) gegen den Rest: Trigramm-Kosinus innerhalb minus zwischen −0,011, p 0,65 (exakt über 2002 Aufteilungen). Vier Typen (Sonne, Mond, Stern, Sonstiges): p 0,21. Ein gemeinsames Wort in 10 % der Wortstellen würde zu 100 % gefunden. Ein schwächerer Bezug bleibt möglich.
- **E4 Rosetten** (`e4.py`, `e4.json`; Typen eingefroren in `rosetten_typ.csv`; Raster laut ZL 1 4 7 / 2 5 8 / 3 6 9). Rosetten mit blau-gelbem Strahlenstern (4, 6) und mit Sternfeld (7, 9) unterscheiden sich weder im o-Anlaut der Labels noch in der Textähnlichkeit (p 0,44 bis 0,94, kleinstes mögliches p 0,028). ot gegen ok schwankt je Rosette zwischen 0 und 100 %. Das ist örtliche Klumpung, wie beim o-Präfix (Memory `voynich-opraefix`).
- **Ausgelassen, mit Grund:** Bio Ln gegen Lt. Die Nachweisquote lag bei 26 % und ist mit den vorhandenen 110 Labels nicht zu verbessern. f68r-Sternlabels gegen Sternaussehen: ZL nennt nur Petersen-Nummern, es fehlt die Zuordnung Label ↔ Stern.

## Was daraus folgt

1. **Erster positiver Bild-Text-Bezug im Projekt, aber nur zur Gliederung:** Sterne mitten im Absatz bevorzugen Zeilen, die wie ein Eintragsanfang beginnen (t-Galgen). Der Inhalt bleibt unberührt: Weder Zackenzahl noch Punkt hängen am Absatztext.
2. **Kosmologie und Rosetten:** Bei der Auflösung, die wir prüfen können, gibt es keinen Bezug zwischen Bildtyp und Text. Das passt zu M4 und M6 aus der ersten Runde.
3. **Offene Nachprüfung:** blinde Stern→Zeile-Zuordnung am Scan, besonders für f108v/f111r/f111v. Damit wäre der Vorbehalt bei A1 weg. Dazu eine bessere Positivkontrolle für A2b (mehrere Markerwörter, wirklichkeitsnähere Wortanteile).
