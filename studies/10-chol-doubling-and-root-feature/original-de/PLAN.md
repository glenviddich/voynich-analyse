# Plan: „chol chol“ auf den Kräuterseiten gegen Pflanzentypen (vorregistriert, 24.11.2026)

Für einen einmaligen Rechenlauf in einem eigenen Strang. Der Planer hat nichts gerechnet. Schwellen stehen fest.

Vorher lesen: `tierkreis/ERGEBNIS.md` (Abschnitt Starrheit, t8/t9), `pflanzen/ERGEBNIS.md`, `pflanzen/VORREGISTRIERUNG.md`, `pflanzen/bildkodierung.csv`, `bilder/ERGEBNIS.md` (M3b), Memory `voynich-starrheit`, `voynich-pflanzen`, `voynich-bisherige-ansaetze`. Der alte Bildmerkmale-Test (chol ↔ Wurzel) liegt im Repository `glenviddich/voynich-analyse`. Ist es im Strang nicht eingebunden, wird nur mit `pflanzen/bildkodierung.csv` gearbeitet und das im Bericht gesagt.

## 1. Frage

„chol“ steht 24-mal doppelt hintereinander, erwartet wären 8. 20 von 22 Fällen liegen auf Kräuterseiten in Currier A. Hängt diese Doppelung an der Art der gezeichneten Pflanze, oder ist sie nur Folge davon, dass chol auf manchen Seiten häufig ist?

**Vorab-Warnung zur Größe:** Es geht um gut 20 Ereignisse auf vielleicht 15 bis 20 Seiten. Ein Test auf Pflanzentypen kann damit nur starke Effekte sehen. Der Plan misst deshalb zuerst, was überhaupt nachweisbar wäre, und urteilt nur innerhalb dieser Grenze.

## 2. Was schon gerechnet ist (nicht wiederholen)

- t8/t9: Häufung je Zeile nur bei chol, or, qokeedy, qokeey (z 2–4,6). Doppelungen folgen sonst der Anschlussregel Wortende/Wortanfang, Ausnahme chol (24 gegen 8 bei Faktor 1,1). Keine Zählbedeutung der Kernwörter.
- Alter Befund: chol-Familie seltener auf Wurzel-Seiten (p ≈ 0,01–0,02 nach A/B-Schichtung, Replikation an 17 Seiten ohne Aussage). Gilt als wacklig.
- M3b: Pflanzenteil-Typ der Pharma-Labels ohne Spur im Label, auch keine Entsprechung zum chol-Befund.
- Rezept-Hypothese Kräuterseiten: Bildteile gegen Absätze negativ (rho −0,02).
- Bildkodierung 123 Kräuterseiten, ein Bewerter, Merkmale Pflanzenzahl, Blatttypen, Blütentypen, Wurzel 0/1/2, Wasser.

Neu sind hier: Trennung von Doppelung und Häufigkeit, zweite Kodierung, und eine saubere dritte Prüfung des alten Wurzel-Befunds mit Schlussregel.

## 3. Abgleich mit veröffentlichten Arbeiten (frisch recherchiert 24.11.2026)

| Quelle | Was dort steht | Gelesen | Folge |
|---|---|---|---|
| Timm 2016, [arXiv 1601.07435](https://arxiv.org/pdf/1601.07435) | Zwei aufeinanderfolgende Wörter sind in 0,95 % der Fälle gleich (Koran 0,01 %). Ein Wort gleicht dem Wort an gleicher Stelle der Vorzeile in 0,99 %. Nennt chol/chor als eng verbundenes Paar. Keine Aufschlüsselung nach Wort, Seite oder Bild. | Volltext, Stellen geprüft | Wortgleichheit senkrecht (Vorzeile, gleiche Stelle) wird mitgezählt (S1). |
| Timm 2014, [arXiv 1407.6639](https://arxiv.org/pdf/1407.6639) | Ähnliche Wörter stehen gehäuft neben- und übereinander. Erklärung: Abschreiben mit Abwandlung. | Volltext, Stellen geprüft | Das ist die Gegenhypothese: Doppelung = lokales Kopieren ohne Bildbezug. |
| Brindley 2026, [Zenodo 19372575](https://zenodo.org/records/19372575), Arbeitspapier v5 | Texteigenschaften der Kräuterseiten hängen mit der Bildkomplexität zusammen (rho 0,60, n = 43). Bildbewertung durch **ein** Bildmodell. Wurzel-Einzelmerkmal nur zu 38 % wiederholgenau (75 % zweiwertig), Komplexität zu 62 %. Datei `all_visual_scores.json` abrufbar. Zu chol oder Doppelungen nichts. | Volltext nach Stichwörtern | Fremde Zweitkodierung für „Komplexität“ und „Stängelbau“. Warnung: Wurzel-Merkmale sind unzuverlässig. |
| Steckley & Steckley 2024 | Bestimmte Wörter häufen sich direkt vor und nach der Zeichnung (Layout). | Projektnotiz | S0 prüft, ob Doppelungen an Zeichnungslücken liegen. |
| Edwards, [„leaf words“](https://goodreads.com/author_blog_posts/24924189-voynich-reconsidered-leaf-words-revisited) (Blog) | Wörter neben Zeichnungen, 531 von 625 solchen Zeilen im Kräuterteil. | nur Suchauszug | wie oben |
| Sterneck u. a. 2021, [arXiv 2107.02858](https://arxiv.org/pdf/2107.02858v1.pdf) | Themen-Cluster folgen Schreiber und Bildteil, auf Seitenebene. | nur Suchauszug | Schreiber und Lage als Schichten. |
| voynich.ninja, [Faden 4944](https://www.voynich.ninja/archive/index.php/thread-4944-6.html) | Frage im Forum, ob jemand die Doppelwörter nach Abschnitten ausgezählt hat. Keine Daten. | nur Suchauszug | Lücke bestätigt. |

Nicht gefunden: irgendeine Auszählung exakter Doppelungen je Seite oder ein Test gegen Bildmerkmale der Pflanzen.

## 4. Daten und Festlegungen

- ZL 3b, `bilder/text/dl/ZL.txt`, Zeilentabelle `zeilenanfang/skripte/zz.py` (kennt Zeichnungslücken `<->`).
- Kräuterseiten nach ZL ($I=H), Hauptmenge Currier A.
- **chol-Familie** (fest): chol, chor, shol, shor, cheol, cheor, sheol, sheor.
- **Doppelung, Hauptmaß:** zwei gleiche Wörter der Familie direkt hintereinander in derselben Zeile, ohne Zeichnungslücke dazwischen, Leerzeichen sicher (Punkt, kein Komma).
- **Doppelung, weites Maß:** zwei Wörter der Familie mit Abstand ≤ 1 Zeichen direkt hintereinander.
- Seed 20261124, 5.000 Permutationen.
- Zwei bestätigende Tests (S2, S3), je p < 0,005.

## 5. S0 Bestand und Echtheit der Ereignisse

Liste aller chol-Doppelungen mit Seite, Zeile, Position, Zeichnungslücke ja/nein, unsicheres Leerzeichen ja/nein. Gegenlesen mit einer zweiten Umschrift (RF1b, sonst Takahashi), falls ladbar. Nachrechnen: 24 exakte chol-Doppelungen, 20 von 22 auf Kräuter-A-Seiten (± 2).

**Abbruch für den Doppelungs-Teil**, wenn nach Abzug von Lücken und unsicheren Leerzeichen weniger als 15 Ereignisse im Hauptmaß bleiben. Dann nur noch S3.

## 6. S1 Ist die Doppelung mehr als Häufigkeit? (Vorstufe, entscheidet über S2)

Null: Wörter innerhalb der Seite zufällig auf die vorhandenen Plätze verteilt (Zeilenlängen bleiben). Erwartete Zahl der Doppelungen je Seite und gesamt. Dazu getrennt: gleiche Zeile, und senkrecht (gleiche Stelle in der Vorzeile).

- Verhältnis beobachtet/erwartet **≥ 1,5 und p < 0,005**: Die Doppelung ist ein eigener Vorgang. Je Seite wird der **Überschuss** E = beobachtet − erwartet gebildet. Weiter mit S2.
- Sonst: Die Doppelung ist bloße Folge der chol-Dichte der Seite. S2 entfällt, Bericht sagt das klar. Weiter mit S3.

Vergleichswörter für S1 und S2: daiin und chor als eigene Doppelwörter. Sie zeigen, ob ein Ergebnis chol-eigen ist.

## 7. Bildmerkmale und ihre Zulassung

Kandidaten, vorab festgelegt:
1. Wurzel fremdartig (`wurzel` = 2) gegen Rest,
2. Wurzel deutlich (`wurzel` ≥ 1) gegen keine,
3. mehrere Blatttypen (`blatt_t` ≥ 2),
4. Blüte oder Frucht vorhanden (`bluete_t` ≥ 1),
5. Zahl der Bildteile (`teile`, als Rang),
6. Bildkomplexität 1–5 aus Brindleys `all_visual_scores.json` (falls ladbar und Seiten zuordenbar),
7. Stängelbau verzweigt gegen einfach aus derselben Datei.

**Zweitkodierung:** Ein blinder Claude-Kodierer kodiert alle Kräuterseiten neu nach `pflanzen/VORREGISTRIERUNG.md`, ohne Text und ohne die erste Kodierung. Zugelassen wird ein Merkmal bei κ ≥ 0,60 (für `teile` Rangkorrelation ≥ 0,60). Ausgewertet wird der Konsens. Für die Merkmale 6 und 7 gilt Brindleys Datei als Erstkodierung und die eigene Kodierung als Gegenprobe: Komplexität wird dafür nach `teile` angenähert, Stängelbau neu kodiert.

Die Wasserpflanze (nur f2v) ist kein Merkmal. Die 13 Konsens-Bestimmungen aus `bestimmungen_alt.md` sind zu wenige für einen Test und werden nur in der Ereignisliste vermerkt.

## 8. Bestätigende Tests

### S2 Überschuss-Doppelung gegen Pflanzentyp

Nur wenn S1 „eigener Vorgang“ ergibt. Je Seite der Überschuss E (Hauptmaß). Prüfgröße: Maximum der standardisierten Zusammenhangsmaße (Rangsummen bei zweiwertigen Merkmalen, Spearman bei Rängen) über alle zugelassenen Merkmale. Null: Merkmalsvektoren zwischen Seiten vertauscht, **innerhalb der Lage** (Quire), damit Lage und Schreiber erhalten bleiben. Seitenlänge geht als Gewicht in E schon ein.

**Bestätigt (Bildbezug der Doppelung)**, wenn Gesamt-p < 0,005 und das Vergleichswort daiin beim selben Merkmal nicht ebenfalls anschlägt (p > 0,05). **Nein** nur, wenn die Positivkontrolle bei Ratenverhältnis 3 mindestens 80 % erreicht. Sonst „nicht entscheidbar wegen zu weniger Ereignisse“.

### S3 Dritte und letzte Prüfung: chol-Familie seltener auf Wurzel-Seiten?

Gerichtet wie im alten Befund. Je Seite der Anteil der chol-Familie an allen Wörtern. Merkmal: `wurzel` = 2 gegen Rest (falls zugelassen, sonst `wurzel` ≥ 1). Einseitiger Permutationstest innerhalb Lage, nur Currier A.

- p < 0,005 in der alten Richtung: Befund bestätigt.
- p > 0,10: Befund wird in den Notizen von „wackelt“ auf **nicht repliziert** gesetzt und nicht wieder aufgenommen.
- Dazwischen: bleibt „schwacher Hinweis“, ebenfalls ohne weiteren Test.

## 9. Erkundung

- Lage der Doppelungen in Zeile und Absatz, Abstand zur Zeichnungslücke.
- Was steht vor und nach „chol chol“? Dreifachfolgen?
- Weites Maß (Abstand ≤ 1) mit denselben Rechnungen wie S1 und S2.
- chol-Dichte gegen alle zugelassenen Merkmale als Tabelle ohne Urteil.
- Verteilung über Bögen: Liegen die Doppelungs-Seiten auf denselben Bögen (stabile Bogenpaare aus `tierkreis/ERGEBNIS.md`)?

## 10. Kontrollen und Nachweisgrenze

- **Positiv S2:** Auf Seiten mit einem Merkmalswert werden zusätzliche Doppelungen eingepflanzt, sodass das Ratenverhältnis 2, 3 und 5 beträgt, je 200 Läufe. Berichtet wird das kleinste Verhältnis mit ≥ 80 % Nachweis. Das ist die Nachweisgrenze des Tests.
- **Positiv S3:** Anteil der chol-Familie auf Wurzel-Seiten um 20 / 30 / 40 % gesenkt. Nachweis ≥ 90 % bei 30 % nötig für die Schlussregel „nicht repliziert“.
- **Negativ:** Text aus Modell D auf die Seitenstruktur gelegt. S1 darf das Verhältnis 1,5 in höchstens 5 % der Läufe erreichen. Erreicht D es regelmäßig, ist die Doppelung als lokales Kopieren erklärt, und das steht dann als Ergebnis im Bericht.

## 11. Abbruchregeln

1. S0: weniger als 15 saubere Ereignisse. Doppelungs-Teil (S1, S2) entfällt.
2. S1 unter der Schwelle: S2 entfällt.
3. Kein Merkmal zugelassen: S2 und S3 entfallen. Urteil „mit dieser Bildkodierung nicht prüfbar“. Dann bleibt als nächster Schritt nur eine menschliche Kodierung.
4. Nachweisgrenze S2 schlechter als Ratenverhältnis 5: S2 wird gerechnet, aber ausdrücklich nur als Erkundung berichtet.
5. Ein Durchlauf. Die Wortfamilie, die Maße und die Merkmalsliste werden nicht nachgestellt.

## 12. Erwartung des Planers (vorab notiert)

S1 dürfte die Doppelung als eigenen Vorgang bestätigen (24 gegen 8 ist deutlich). Für S2 reicht die Zahl der Ereignisse wahrscheinlich nur für „nicht entscheidbar“ oder ein Nein bei sehr starken Effekten. Der sichere Ertrag ist S3: Der alte Wurzel-Befund wird entweder bestätigt oder endgültig abgelegt.

## 13. Ablage

`cholchol/ERGEBNIS.md`, Ereignisliste `cholchol/daten/doppelungen.csv`, Zweitkodierung `cholchol/daten/bildkodierung_B.csv` mit Hash, Skripte `cholchol/skripte/`. Memory `voynich-pflanzen` und `voynich-starrheit` ergänzen: Zahlen, Urteil je Test, Nachweisgrenze. Auch bei Abbruch.
