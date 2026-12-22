# Neue Spuren: fünf Tests, vorab festgelegt (22.12.2026)

Festgelegt, bevor irgendeine Prüfgröße am Voynich gerechnet wurde. Text: ZL 3b, Fließtext (P*, Cc), Parser zeilenanfang/skripte/zz.py.
Für keinen der fünf Tests fand sich bei uns oder in der Websuche vom 22.12. eine Vorarbeit in dieser Form (Suche nicht erschöpfend).
Signifikanz je Test p < 0,002 (0,01 / 5). „Nein“ nur, wenn die Positivkontrolle in >= 90 % anschlägt, sonst „nicht entscheidbar“.

## W Wortpaar-Gedächtnis (Hauptfrage: kehren Themen wieder?)
Behandelt ein Text wiederkehrende Themen, kommen Wörter, die auf einer Seite zusammenstehen, auch auf weit entfernten Seiten wieder zusammen vor.
Lokales Kopieren, Drift, Schreiber und Lage können das NICHT erzeugen, wenn sie in der Null erhalten bleiben.
- Seiten >= 40 Wörter. Matrix Seite x Worttyp (kommt vor / nicht), Typen auf >= 2 Seiten.
- Block = bis zu 6 aufeinanderfolgende Seiten gleicher Hand und gleichen Kapitels.
- T = Summe über Seitenpaare (>= 8 Seiten auseinander, verschiedene Blöcke) von C(gemeinsame Typen, 2).
- Null: Tauschverfahren (curveball) innerhalb des Blocks und innerhalb der Formklasse (erstes Glyph, letztes Glyph, Länge <=3/4-5/6+).
  Erhalten bleiben: Typenzahl je Seite und Formklasse, Seitenzahl jedes Worts je Block. 1000 Läufe, z und p.
- Zweite, strengere Formklasse als Pflichtprobe: erste zwei Glyphen, letzte zwei Glyphen.
- Positivkontrollen auf Voynich-Seitenlängen: Culpeper (Kräuterbuch), Bibel lat./dt., Apicius; dazu mit 30 % und 50 % zufällig verschriebenen Wörtern.
- Negativkontrolle: eigene Generatoren (D, H5), gleiche Seitenlängen; darf nicht anschlagen.
- Ja = beide Formklassen p < 0,002 und in Currier A und B je z > 2.

## F Feinformen der Zeichen (versteckter zweiter Kanal?)
v101 (GC2a) unterscheidet Varianten, die EVA zusammenwirft (z. B. Häkchen von sh). Tragen sie Information?
- Zuordnung EVA-Glyph -> v101-Zeichen über wortgleiche Zeilen. Gruppen mit >= 200 Nebenvarianten.
- F1: Transinformation Variante <-> EVA-Worttyp gegen Permutation innerhalb (Seite x linkes/rechtes Nachbarglyph x Wortposition).
- F2: Transinformation mit der Variante des nächsten gleichen Zeichens gegen Permutation innerhalb der Seite.
- Ja (Buchstabenwert) = F1 p < 0,002 nach Max-Korrektur. Nur F2 = Schreibrhythmus, keine Botschaft.

## Q Feste Mengen je Zeile (Vers, Formular, Quote)
- Je Merkmal (enthält / beginnt mit / endet auf Glyph) Varianz der Anzahl je Zeile / Nullmittel. Null: Wörter der Zeilenmitte innerhalb der Seite gemischt, Randwörter fest.
- Nur Zeilen in Absatzmitte. Gesucht: UNTERstreuung. Max-Korrektur. Gegenprobe Latein, auf gleiche Zeilenbreite umbrochen (Breitenzwang!).
- Positivkontrolle: Merkmal in 30 % der Zeilen auf genau 1 gebracht.

## A Alphabetische Ordnung (Glossar, Kräuterbuch)
- Absatz-Erstwörter Q20 (Hand 3) und Seiten-Erstwörter Kräuter: gleiches erstes Glyph (a) roh, (b) nach Abzug des Galgens bei Nachbarn. Null: Permutation im Kapitel x Hand.
- Gegenprobe gegen Drift: zweites Wort desselben Absatzes. Ja = p < 0,002 und Überschuss deutlich größer als beim zweiten Wort.
- Positivkontrolle: gleiche Glyphen, sortiert, 50 % verwürfelt.

## G Gradtabellen der Astrologie gegen Tierkreis-Labels
- Tabellen: männlich/weiblich, hell/dunkel/rauchig/leer (Lilly 1647, Skyscript), ägyptische Bezirke, Dekane. Label-Merkmale: Anlaut ot/ok/sonst, enthält e, Endung, Länge.
- Startpunkt und Richtung unbekannt: je Zeichen Maximum über alle Drehungen und beide Richtungen, Summe über Zeichen; Null: Labels im Ring gemischt, gleiches Maximum. Max-Korrektur über 16 Kombinationen.
- Andere haben Nymphen-MERKMALE gegen männlich/weiblich geprüft und zurückgezogen; hier geht es um den Text der Labels.

## Nachtrag 1 zu W (vor dem ersten Blick auf Voynich, nur an Kontrollen geeicht)
- Die ursprüngliche Prüfgröße (alle Wortpaare) fällt durch: Generator D schlägt an (z 7), weil formähnliche Wörter gemeinsam schwanken. Die strenge Formklasse bewegt nur 2–4 % der Einträge und hat keine Trennschärfe.
- Neu (W2): nur Typen auf 2–22 Seiten; nur Wortpaare, die kein einziges Glyph-Bigramm (samt Wortanfang und -ende) teilen. Formklasse normal. Strenge Klasse nur zur Information.
- Eichung, 40 Nullläufe: Latein z 4,5 und 14,8, Culpeper 8,9, Culpeper mit 50 % Verschreibern 1,6 (nicht erkannt); Generator D 0,9 und 2,0, H5 −1,6.
- Ja = p < 0,002 (>= 1000 Nullläufe) und z > 2 in A und B getrennt. Zusätzlich wird z gegen 10+ Generatorläufe gestellt.

## Nachtrag 2: Abstoßung der -n-Wörter (aus der Erkundung zu Q, vor der Prüfung festgelegt)
- Fund an Absatzmitte-Zeilen ohne Bildlücke: zwei Wörter auf -n (daiin, aiin, okaiin …) stehen seltener direkt nebeneinander als gemischt (O/E 0,77). Nachträglich gefunden, braucht unberührte Daten.
- Prüfmenge: alle bisher ausgelassenen Zeilen (erste und letzte Zeile des Absatzes, Zeilen mit Bildlücke), Wörter ohne Zeilenrand.
- Null 1: Wörter der Seite gemischt. Null 2 (entscheidend): nur zwischen Wörtern mit gleichem ersten Glyph gemischt, die Anschlussregel bleibt erhalten.
- Bestätigt = O/E < 1 mit p < 0,005 einseitig in Null 2, auch ohne identische Wortpaare. Nebenprüfung: ch-Anlaut (Null: gleiches letztes Glyph).
- Gegenprobe: je 10 Texte aus D und H5 auf gleichem Zeilenbau.

## Nachtrag 3: W gegen Chiffren mit Mehrfachschreibung (Eichung, Voynich-Wert ist bekannt und bleibt unverändert)
- Wortcodes mit k = 1, 2, 4, 8 festen Schreibungen je Klartextwort (Formen aus dem Voynich-Wortschatz) und die Naibbe-Chiffre. Klartexte: Latein ab Wort 200.000, Culpeper, Deutsch ab 300.000, Apicius.
- Lesart: Erkennt der Test eine Chiffre bei z > 2,88, ist sie mit solchen Klartexten durch W ausgeschlossen.

## Nachtrag 4: Test V für wortauflösende Chiffren (nach Eichung an 11 Kontrolltexten, vor dem ersten Blick auf Voynich)
- Idee: Löst eine Chiffre Wortgrenzen auf, sieht man keine Themenwörter mehr, aber häufige Klartextfolgen erzeugen weiter wiederkehrende FOLGEN benachbarter Chiffrenwörter.
- Prüfgröße: Wiederholungen des Paars (w_i, w_i+k) in der Zeile auf Seiten >= 8 auseinander, k = 1–6, ohne Doppelungen und Randwörter.
- Null: innerhalb der Seite nur Wörter mit gleichem ersten und letzten Glyph getauscht. Seitenwortschatz und Randkopplung bleiben exakt erhalten.
- Eichung: Naibbe k1 1,36–1,67-fach (z 12–27), ab k3 nahe 1. Generator D 1,2–1,4 über ALLE Abstände (Klumpung), H5 ~1.
- Entscheidungsgröße gegen Klumpung: C = ln(Verhältnis k1) − Mittel ln(Verhältnis k4–k6), z und p aus den Nullläufen.
- Ja (Sprachspur) = C p < 0,002 und C > 0 in A und B getrennt mit z > 2. Nein nur, wenn Naibbe in >= 90 % der Läufe (andere Klartexte, Decks, 20 % Verschreiber) über p < 0,002 liegt.
- Ein Ja allein beweist keine Sprache: Eine Grammatik des Wortinneren über die Randglyphen hinaus kann es auch erzeugen. Dann folgen Gegenproben je Hand und mit engerer Formklasse.
- Vorarbeit: Kummervold (arXiv 2612.17262) meldet, dass Naibbe benachbarte Wörter „verrät“ (Z 5,66), mit anderer Null und ohne Fernwiederholung.
