# Plan: Markiert das o-Präfix der Labels etwas? (vorregistriert, 24.11.2026)

Für einen einmaligen Rechenlauf in einem eigenen Strang. Der Planer hat nichts gerechnet. Schwellen stehen fest.

Vorher lesen: `bilder/ERGEBNIS.md` (ganz, besonders M1, M2a und „Folgetest abends“), `bilder/TESTPLAN.md` Abschnitt 4.0, `tierkreis/ERGEBNIS.md` (Drift), Memory `voynich-bilder-plan`, `voynich-tierkreis-befunde`, `voynich-zeilenanfang`.

## 1. Frage

Labels lassen sich als „Präfix o/ot/ok + Wort ohne eigenen o-Anlaut“ nachbauen (6 von 6 Kennzahlen). Ist das o- **ein Zeichen für die Betriebsart Beschriftung**, **ein grammatisches Anhängsel**, das auch im Fließtext regelhaft wechselt, oder **bloße Gewohnheit**? Entscheiden soll der Fließtext: Dort stehen dieselben Stämme mit und ohne o-.

Begriffe wie in `m1o.py`: Präfix ∈ {ot, ok, o, keins}, Stamm = Rest. Diese Zerlegung wird unverändert übernommen.

## 2. Was schon gerechnet ist (nicht wiederholen)

- M1: Kein Ziehmodell trifft die Labels, Lücke = o-Anlaut (Tierkreis 77 %, Pharma 53 %, Modelle ≤ 38 %).
- Zeilen-Erstwörter als Vorrat: o-Anlaut 13 %. Der Zeilenanfang erklärt das o- also nicht.
- m1o: Präfix + Wort ohne o/q-Anlaut trifft alles. Stämme nur zu 54–56 % im Fremdtext belegt (Zufallswörter 77–78 %).
- M2a: Das Label steht nicht im Absatz der eigenen Pharma-Reihe (exakt 4 gegen 9,8; unscharf 43 gegen 37,5). M2b, M2c, M2d ebenso null.
- M3b: Pflanzenteil und Platz hinterlassen keine Spur im Label.
- Drift: Der Rückgang von ot- durch den Tierkreis kommt auch bei Pharma-Labels vor, also Gewohnheit.

Neu sind hier: Echo auf **Stamm**-Ebene, die Bedingungen für o- im Fließtext, und die Vorhersage der Label-Quote aus dem Fließtext.

## 3. Abgleich mit veröffentlichten Arbeiten (frisch recherchiert 24.11.2026)

| Quelle | Was dort steht | Gelesen | Folge |
|---|---|---|---|
| Zandbergen, [voynich.nu Labels](https://voynich.nu/extra/labels.html) | ok/ot-Anlaut 52 % (Tierkreis), 32 % (Pharma). Kein Nullmodell, keine Deutung des o-. | früher ganz gelesen (Projektnotiz) | Ausgangszahlen, bei uns repliziert. |
| [voynich.ninja Faden 5817](https://www.voynich.ninja/printthread.php?tid=5817), 14.06.2026 | Vorherrschendes Präfix je Tierkreis-Seite in drei Gruppen (ot/ok im Winter und Frühling, ol/or/oe später, y/yk beim Schützen). Reines Zählen ohne Test. Gibt Pellings Vorschlag wieder, ok/ot stehe für den arabischen Artikel al- bei Sternnamen. | Eröffnungsbeitrag. 8 Antworten nur mit Anmeldung. | Deckt sich mit unserer Drift. Die Artikel-These ist nur aus zweiter Hand belegt. Seite als Schicht in jeder Null. |
| Vorabdruck [academia.edu 180128705](https://www.academia.edu/180128705), 2026 | Laut Suchauszug: Muster o[tk]…al in 49 von 386 Nymphen-Labels, in 0 von 83 Stern-Labels, über 100 Testfamilien nacheinander. | **nicht lesbar** (Zugriff verweigert), nur Suchauszug | Zahlen ungeprüft. In Erkundung E2 mit eigenen Daten nachzählen. |
| Brindley 2026, [Zenodo 19372575](https://zenodo.org/records/19372575), Arbeitspapier v5 | Tierkreis-Labels an gleicher Gradposition teilen über die Zeichen hinweg weder Präfix (p 0,235) noch Suffix (p 0,378). Bildkodierung durch ein einzelnes Bildmodell. | Volltext nach Stichwörtern | Kein Positionsschema. Passt zu unserem Befund, ersetzt den Test hier nicht. |
| Stolfi 1997, Wortkarten | Die meisten Labels im Text auffindbar, aber unscharf und ohne Null. | nur Suchauszug (Projektnotiz) | P1 macht es auf Stamm-Ebene mit Null. |
| Smith & Ponzi, Wortfugen, zitiert bei Feaster 2022 ([CEUR 3313 paper12](https://ceur-ws.org/Vol-3313/paper12.pdf)) | Bestimmte Folgen Wortende/Wortanfang sind über- oder unterhäufig (y.q, n.q). Feaster führt das auf Positionseffekte zurück. | über Feaster | In P2 sind Vorwort-Ende und Zeilenposition getrennte Faktoren. |

Nicht gefunden: ein Test, ob o-Formen und nackte Formen desselben Stamms im Fließtext nach Umgebung, Position oder Thema wechseln. Auch keine Rechnung zur Frage, ob das o- der Labels aus dem Fließtext vorhersagbar ist. Eine gezielte Suche nach Arbeiten von Emma May Smith zum o-Präfix blieb ohne Treffer.

## 4. Daten und Festlegungen

- ZL 3b, `bilder/text/dl/ZL.txt`, Parser `bilder/skripte/bparse.py`, Label-Typen wie M0.
- Fließtext je Hand getrennt (Tierkreis Hand 4, Pharma Hand 1), wie in M1.
- Seed 20261124, 2.000 Permutationen.
- Drei bestätigende Tests (P1, P2, P3), je p < 0,005.

## 5. Schritt 0: Nachrechnen

Muss wieder herauskommen: 299 Tierkreis-Labels, o-Anlaut 77 %, Präfixverteilung Tierkreis ot 28 / ok 25 / o 23 / keins 23 %, Pharma 17 / 17 / 19 / 47 %, je ± 2 Punkte. **Abbruch**, wenn nicht.

## 6. Bestätigende Tests

### P1 Stamm-Echo: Nennt der Text das Ding mit anderem Präfix?

Wie M2a (gleiche Reihen, gleiche Zuordnung Reihe/Absatz, gleiche beiden Nullen), aber verglichen wird der **Stamm**. Ein Treffer ist jedes Textwort, dessen Stamm nach Abzug von Präfix ∈ {qot, qok, qo, ot, ok, o, keins} gleich dem Label-Stamm ist. Stämme unter 3 Zeichen zählen nicht.

Zweiter Teil für den Tierkreis: Label-Stämme eines Zeichens gegen den Ringtext derselben Seite, Null = Seiten vertauscht.

**Bestätigt (Label = Name, der im Text mit anderem Präfix wiederkehrt)**, wenn eigen > fremd mit p < 0,005 in mindestens einem der beiden Teile (Bonferroni, also je 0,0025). **Nein**, wenn nicht und die Positivkontrolle ≥ 90 % erreicht.

### P2 Wovon hängt o- im Fließtext ab?

Stämme, die in derselben Hand mindestens 5-mal mit o-Präfix (o, ot, ok zusammen) und mindestens 5-mal nackt oder mit anderem Präfix vorkommen. Für jedes Vorkommen: o ja/nein. Vier Faktoren:
1. **Fuge:** letztes Zeichen des Vorworts (oder Zeilenanfang),
2. **Position:** Platz in der Zeile (1, 2, Mitte, letztes),
3. **Thema:** Seite,
4. **Lage im Absatz:** erste Zeile oder nicht.

Prüfgröße je Faktor: bedingte Transinformation zwischen o und Faktor, gegeben den Stamm. Null: o-Werte innerhalb des Stamms permutiert, für Fuge und Position zusätzlich innerhalb der Seite. Berichtet wird der Anteil erklärter Abweichung je Faktor (logistische Regression, Stamm als fester Effekt).

**Urteil:**
- Fuge trägt (p < 0,005 und größter Anteil): o- ist ein Anschlussphänomen.
- Position trägt: Zeilenmechanik.
- Thema trägt bei unauffälliger Fuge und Position: o- hängt am Inhalt.
- Nichts trägt und die Positivkontrollen finden alles: freie Variation.

Vier Faktoren, deshalb je p < 0,00125.

**Mindestmenge:** mindestens 40 solche Stämme mit zusammen mindestens 1.500 Vorkommen. Sonst „nicht entscheidbar“ und nur beschreiben.

### P3 Sagt der Fließtext die Label-Quote voraus?

Das Modell aus P2 (nur am Fließtext derselben Hand angepasst) sagt für jedes Label die Wahrscheinlichkeit des o-Präfixes vorher. Umgebung des Labels in zwei festen Lesarten: (a) wie ein Zeilenanfang, (b) wie ein Wort ohne Vorwort mitten im Text (Fuge = Mittel über alle Vorwort-Enden). Für Label-Stämme, die im Fließtext fehlen, gilt der Mittelwert ihrer Anlaut-Klasse.

**Bestätigt (o- ist label-eigen)**, wenn die echte Quote (Tierkreis 77 %, Pharma 53 %) in beiden Lesarten über dem 99,5-%-Rand der Modellvorhersage liegt (Bootstrap über Stämme). **Widerlegt (gewöhnliches Verhalten)**, wenn eine Lesart die Quote auf ± 5 Punkte trifft.

Erwartung des Planers, vorab notiert: P3 wird bestätigt, weil schon die Zeilen-Erstwörter nur 13 % erreichen. Der Erkenntnisgewinn liegt bei P1 und P2.

## 7. Erkundung

- **E1 Rangfolge der Label-Typen:** o-Anlaut (nicht nur ok/ot) je Typ (Lz, Lf, Lc, Ls, Ln, Lt, L0, fRos) mit Intervall, jeweils gegen den Fließtext derselben Hand. Frage: Folgt die Quote der Art des Labels (Wort an einer Figur gegen Überschrift oder Schlüsselfolge)? L0 lag bei ok/ot nur bei 8 %.
- **E2:** Muster o[tk]…al in Nymphen- gegen Stern-Labels nachzählen (Vorabdruck: 12,7 % gegen 0).
- **E3 Paradigma:** Wie viele verschiedene Präfixe trägt ein Label-Stamm im Fließtext, verglichen mit gleich häufigen Nicht-Label-Stämmen derselben Hand?
- **E4:** Präfixwahl ot gegen ok im Label gegen erstes Zeichen des Stamms.

## 8. Kontrollen und Nachweisgrenze

- **P1 positiv:** In 20 % der Reihen wird der Label-Stamm mit zufällig gezogenem anderem Präfix in den eigenen Absatz gesetzt. Nachweis ≥ 90 % nötig für ein Nein.
- **P2 positiv:** Lateinischer Text auf Voynich-Zeilen, o- nach vier Regeln eingepflanzt: nach Vokal-Auslaut (Fuge), am Zeilenanfang (Position), an einer festen Wortliste auf der Hälfte der Seiten (Thema), zufällig bei 30 % (frei). Jede Regel je 50 Texte. Der richtige Faktor muss in ≥ 90 % gewinnen.
- **P2 negativ:** Modell-D-Text: Faktor Thema darf nicht über 5 % der Läufe anschlagen.

## 9. Abbruchregeln

1. Schritt 0 scheitert.
2. P2-Mindestmenge verfehlt: P2 und P3 nur beschreibend.
3. P2-Positivkontrolle verwechselt Fuge und Position in mehr als 20 % der Läufe: Beide werden zu einem Faktor „Anschluss/Position“ zusammengelegt. Das ist die einzige erlaubte Änderung.
4. Jede Positivkontrolle unter 90 % macht ein Nein zu „nicht entscheidbar“.
5. Ein Durchlauf. Die Zerlegung Präfix/Stamm wird nicht nachgestellt.

## 10. Ablage

`opraefix/ERGEBNIS.md`, Skripte `opraefix/skripte/`, Daten `opraefix/daten/`. Memory `voynich-bilder-plan` ergänzen oder eigene Notiz `voynich-opraefix`: Methode, Zahlen, Urteil je Test, auch bei Null.
