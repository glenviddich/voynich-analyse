# Pflanzen-Puzzle: Ergebnis (21.12.2026)

Frage (Denis): Sind die Pflanzen aus mehreren zusammengesetzt, und lassen sie sich über alle Abbildungen neu zu echten zusammenpuzzeln?

## Kurz
1. **Schon versucht?** Die Vermutung „Wurzel von A, Blatt von B, Blüte von C“ ist alt. Teile vergleichen haben Leute auch schon (Mark Knowles, rund 108 Bildpaare, Voynich Ninja 2023). Ein Zurücktauschen zu echten Pflanzen haben wir in der Recherche nicht gefunden.
2. **Mit groben Formen nicht lösbar (P0).** 142 echte Arzneipflanzen zerlegt und wieder zusammengesetzt: rund 1 % der Wurzeln landet bei der richtigen Pflanze, der Wurzeltyp stimmt zu 44 % (Zufall 27 %). Zu 92 % der Oberteile passen mehrere Wurzeltypen.
3. **Voynich-Seiten: kein Tauschmuster (P1, P2).** Passung wie bei gewürfelten Wurzeln (p 0,60), auch keine Verschiebung um 1 bis 8 Seiten (p 0,75). P1 allein ist schwach: Bei 20 % Kodierfehlern würde der Test heile Pflanzen nur in 50 % der Fälle erkennen.
4. **Stärkster Hinweis gegen das Vertauschen innerhalb des Buchs (P3):** Bei 10 bekannten Bildpaaren Kräuterseite/Pharmateil sind in 8 Fällen Blatt und Wurzel auf beiden Seiten gezeichnet. In 6 davon passen Blatt UND Wurzel zusammen, in 2 passt das Blatt und die Wurzel ist unklar.
   Wer zusammengesetzt hat, tat es also vor oder bei der ersten Zeichnung. Siehe `bildtafel_kraeuter_pharma.jpg`.

## P3 im Einzelnen (Paare nach Stolfi Report 091 / ZL-Kommentaren, am Yale-Scan angesehen)
| Kräuter | Pharma | Blatt | Wurzel |
|---|---|---|---|
| f37v | f102r1 | gleich (rund, gekerbt) | gleich (Kragen, Beine), andere Farbe |
| f1v | f102r1 | gleich | gleich (Hügel), Details anders |
| f47v | f102r2 | gleich | gleich (Stümpfe oben) |
| f32v | f102r2 | gleich, dazu blaue Blüte | ähnlich (geknickt, lang auslaufend) |
| f19r | f102v1 | gleich (gefranst) | gleich (Kragen, Beine) |
| f96v | f99r | gleich (Pfeil), dazu Beeren | ähnlich (dick, behaart); auch f17v gehört dazu |
| f18v | f102r2 | fehlt im Pharmateil | gleich (Raupe) |
| f23r | f102r2 | fehlt im Pharmateil | gleich (Segmentrohr) |
| f48r | f89v2 | gleich (Finger) | unklar |
| f48v | f89v2 | gleich (gezackt) | unklar |
Drei weitere, als schwach oder fraglich markierte Paare (f51r, f90v1, f90v2) sowie weitere Fälle sind nicht gewertet.

Grenzen: Die Paare wurden wegen ihrer Ähnlichkeit ausgesucht, Fälle „gleiches Blatt, andere Wurzel“ fehlen daher eher in der Liste. Der Pharmateil kann von den Kräuterseiten abgezeichnet sein oder umgekehrt; das zeigt feste Einheiten, nicht echte Pflanzen. Ein Betrachter, nicht blind.

## P0 bis P2: Methode
120 Kräuterseiten (ohne f94v, f95r1, f95r2), Wurzel und Oberteil als getrennte, gemischte Ausschnitte, ein Bewerter (Claude). 7 Blatt-, 7 Blüten-, 4 Wurzeltypen plus „fremd“.
Verblindung nur teilweise: In den Wurzelausschnitten sind oft untere Blätter zu sehen.
Vergleichsliste: 142 Einträge aus Botanikwissen, nicht an einer Flora gegengeprüft (Plan sagte rund 100).
- Wurzeltypen: Faser 39, Knolle 21, Rhizom 17, Pfahl 15, fremd 25, unklar 3.
- Sichtbarer Absatz zwischen Wurzel und Stängel: 57 von 120 Seiten (Faser 23 %, Pfahl 67 %, Rhizom 65 %, fremd 68 %). Subjektiv kodiert.
- P1: n 89, Passung −0,306, Zufall −0,287 (SD 0,073), p 0,60. Nur Seiten ohne Absatz p 0,81, mit Absatz p 0,25.
- Nachweisstärke P1 (alle Pflanzen heil): 82 % ohne Fehler, 50 % bei 20 % Fehlern, 26 % bei 40 %.
- P2: Verschiebung −8 bis +8 Seiten, größtes z 1,40, p 0,75. Gleiches Doppelblatt (im Plan) wurde NICHT gesondert gerechnet.
- Austauschbar gleich gute Lösungen des Voynich-Puzzles: rund 10^88.

## Literatur
- Wikipedia und viele Überblicke: Pflanzen wirken zusammengesetzt; keine Prüfung.
- Mark Knowles, „Matching Plant Images Internally“, https://www.voynich.ninja/thread-4067.html: etwa 108 Paare, Bilder nur angemeldet sichtbar.
- Jorge Stolfi im selben Faden (2025, https://www.voynich.ninja/thread-4067-page-18.html): Skizzen von Marktware als gemeinsame Vorlage; bei den Kräuterseiten wurden fehlende Teile wie die Blüte von f1v erfunden oder aus anderen Kräuterbüchern ergänzt.
- „Different scribes, similar plants?“, https://www.voynich.ninja/thread-4266.html: gleiche Pflanze mehrfach, von verschiedenen Schreibern; ein Fall gleich „bis auf die Wurzel“.
- eduKate 2026: Die Komposit-These braucht Regeln, sonst erklärt sie alles.

## Was noch ginge
Stolfis Erklärung sagt voraus: Wurzel und Blatt sind verlässlich, die Blüte ist am ehesten erfunden. Man würde die doppelt gezeichneten Pflanzen nur über Wurzel und Blatt gegen Kräuterbücher um 1400 halten (Egerton 747, Egerton 2020) und die Blüte weglassen.

Dateien: `PLAN.md`, `skripte/`, `daten/` (Kodierung, Vergleichsliste, `puzzle.json`). Noch nicht im GitHub-Repo.
