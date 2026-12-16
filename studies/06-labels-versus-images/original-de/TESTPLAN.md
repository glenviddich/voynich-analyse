# Bildteile außer Pflanzen: Deutungsvorschläge und Testplan

Stand 24.11.2026. Entwurf für einen einmaligen Rechenlauf (Opus-Thread). Pflanzenbestimmung läuft separat im Thread „Voynich-Pflanzen identifizieren" und wird hier nicht angefasst.

Bezug: `tierkreis/ERGEBNIS.md`, `kanalsuche/ERGEBNIS.md`, `quellenkarte/ERGEBNIS.md`, `recherche/ki-ansaetze.md`, Memory `voynich-tierkreis-befunde`, `voynich-kanalsuche`, `voynich-quellenkarte`, `voynich-bisherige-ansaetze`.

---

## 1. Grundidee

Der Text ist nicht lesbar, die Bilder schon. Also die Bilder als bekannte Struktur nehmen und fragen, ob die **Labels** (kurze Wörter direkt an Bildelementen) von dieser Struktur wissen. Das ist die einzige Stelle im Buch, an der Wort und Gegenstand eins zu eins nebeneinander stehen.

Zwei Lager, zwischen denen der Plan entscheiden soll:

- **N (Namen):** Labels benennen das Ding daneben. Dann gilt: Wortschatz hängt an der Objektklasse, gleiche Dinge tragen gleiche Labels, Labels tauchen im Text daneben wieder auf, Bildmerkmale lassen sich aus dem Label vorhersagen.
- **R (Register):** Labels sind derselbe Wortstrom wie der Fließtext, nur in der Betriebsart „einzeln stehendes Wort". Dann erklärt Position/Hand/Seite alles, und kein Bildmerkmal hinterlässt eine Spur.

Bisher spricht bei uns mehr für R (Drift der Tierkreis-Labels, Häufung im selben Zeichen, Ringtext ist keine Namensliste). Zandbergen (voynich.nu, „Some special properties of labels", Stand 11.09.2026) hält dagegen: Labels sind fast alle Einzelformen (Hapax 80 % Tierkreis, 89 % Pharma), meiden die Kernwörter, und das könne kein Kopiermodell. Diese Behauptung ist prüfbar und bisher von niemandem gegen ein Nullmodell gerechnet. Da setzt Modul 1 an.

## 2. Was extern schon erledigt ist (nicht wiederholen)

Frisch recherchiert am 24.11.2026. Forum- und Blogquellen sind als solche markiert.

| Thema | Stand | Quelle | Folge für uns |
|---|---|---|---|
| Label-Statistik | Hapax 80 %/89 %, Top-Wort 5×/3×, nur 13 gemeinsame Typen Tierkreis↔Pharma, Anlaut ok/ot 52 %/32 %. Kein Nullmodell. | [voynich.nu/extra/labels.html](https://voynich.nu/extra/labels.html) (ganz gelesen) | M0 repliziert, M1 liefert das fehlende Nullmodell |
| Gradtabellen (männlich/weiblich nach al-Biruni) gegen Nymphen-Merkmal | Erst p 0,0088, am 25.10.2026 von den Autoren selbst **zurückgezogen** (p 0,63 gegen Null, die Ringhälften erhält). Übrig: Halbring-Struktur bei Fische/Widder/Stier, zwei Innenringe laufen gegen die Richtung. | [voynich.site](https://voynich.site/en/hypotheses/what-we-know/) (nicht begutachtet, Übersichtsseite gelesen) | Bildmerkmal gegen Gradtabelle nicht wiederholen. Lehre: Null muss Ring und Ringhälfte erhalten. |
| Andalò di Negro, Grad-Astrologie gegen Nymphen-Posen | Kein Treffer | [Pelling 2016](http://ciphermysteries.com/2016/02/10/the-voynich-zodiac-section-a-block-paradigm-match) (Blog) | dito |
| Tierkreis-Embleme | Armbrust-Schütze nur in deutschsprachigen Handschriften nach ca. 1400; Lauber-Werkstatt Hagenau als Kandidat umstritten; für den Echsen-Skorpion kein enger Vorläufer | [Ponzi bei Bax](https://stephenbax.net/?p=1755), [Pelling 2018](https://ciphermysteries.com/2018/09/10/voynich-zodiac-gemini-and-the-workshop-of-diebold-lauber), Voynich Ninja (Forum, nur Suchergebnis gelesen) | Ikonographie, kein Rechentest |
| Rosetten | Brewer & Lewis 2024 (Social History of Medicine 37/3): Beischlaf/Empfängnis, Hartlieb-Bezug. Dazu Karten-, Kosmos- und Zelt-Lesung ([CEUR 3313](https://ceur-ws.org/Vol-3313/paper2.pdf)). Alles Bilddeutung ohne Textbezug. | [The Conversation](https://theconversation.com/for-600-years-the-voynich-manuscript-has-remained-a-mystery-now-we-think-its-partly-about-sex-227157) (nur Zusammenfassung gelesen) | kein trennscharfer Test möglich, siehe M6 |
| f68r3 | Sieben Sterne am Mond = Plejaden (Stolfi), Label als „Taurus" gelesen (Ponzi/Bax), von Bax selbst als nicht belastbar eingestuft | [Stolfi](https://ic.unicamp.br/~stolfi/voynich/Notes/040/html/f68r3.htm), [Bax](https://stephenbax.net/?p=803) | Einzelwort-Lesung, kein Test |
| Pharma-Gefäße | Albarello-Vergleich passt in der Form nicht, für die verzierten Gefäße keine gute Parallele; Stolfi: einfache Gefäße zuerst | Voynich Ninja Thread 406 (Forum), [Stolfi Note 094](https://www.ic.unicamp.br/~stolfi/voynich/work/Notes/094/Note-094.txt) | Ikonographie |
| Q13 | Zwei Teile (Becken-Seiten / Röhren-Seiten, Claston/Pelling), keine passende Bäderhandschrift gefunden | [Pelling 2009](https://ciphermysteries.com/2009/06/18/q13-and-voynich-balneology-sources), [2021](https://ciphermysteries.com/2021/07/24/heres-how-i-plan-to-crack-the-voynich-manuscript-2021) (Blog) | M5 prüft die Zweiteilung am Text |
| Labels im Fließtext | Stolfi 1997: meiste Labels im Text auffindbar, aber nur mit unscharfem Abgleich und ohne Null | [Stolfi](https://ic.unicamp.br/~stolfi/voynich/97-12-10-word-maps) (nur Suchergebnis) | M2 macht das mit Null und zeilengenau |

Nicht gefunden: irgendeine veröffentlichte Rechnung „Label-Merkmal gegen Bildmerkmal" mit Permutations-Null, und irgendein Test der 12er-Diagramme f67r1/f67r2 gegen die Tierkreis-Seiten. Das wäre neu.

## 3. Deutungsvorschläge je Bildteil

Kurz, mit Parallelen um 1400. Alles Arbeitshypothesen. Wo ich eine Parallele nur aus dem Gedächtnis kenne und heute nicht frisch belegt habe, steht **(G)**.

**Klammer über alle Teile:** Die Abfolge Kräuter, Himmelsdiagramme, Tierkreis, Bad, Arzneigefäße, Rezeptteil entspricht dem Bauplan eines astromedizinischen Hausbuchs. Die Gattung ist im deutschen Raum ab etwa 1400 greifbar (Iatromathematisches Hausbuch, Volkskalender: Monatsregeln, Tierkreiszeichen, Aderlass- und Baderegeln, Planetenkinder) **(G)**. Pelling kommt über die Lauber-Werkstatt auf denselben Vorlagentyp. Das erklärt die Zusammenstellung, sagt aber nichts über den Text.

**Tierkreis (f70v2–f73v):** Mittelbilder im Stil deutscher Kalender-Medaillons (Armbrust-Schütze, Zwillinge als Paar in Zeittracht). Beginn mit Fische = Jahresanfang im März. 30 Figuren je Zeichen = Grade (bei uns schon gezählt). Vorlagentyp für „eine Figur je Grad": Pietro d'Abano / Astrolabium planum (bei uns geprüft, kein Treffer), Lapidario Alfons' X. mit Gradrädern **(G)**. Die Zuber bei Fische/Widder/Stier passen zu Baderegeln je Zeichen. Widder und Stier je 15+15 auf hell/dunkel: Halbmonate oder Tag/Nacht, ungeklärt.

**Astronomie/Kosmologie (f67–f70, f57v):** f67r1 und f67r2 sind 12-geteilt (Monate oder Lunationen), f68r1/r2 Sonne und Mond mit beschrifteten Sternen (29 und 24), f68r3 Mond mit Plejaden und 8 Sektoren, f68v3 mit T-O-Karte. Vorlagentyp: Computus-Räder und Rotae in der Art von Isidor/Sacrobosco, Windrosen **(G)**. Wolkenband-Ränder wie in französischen Kosmos-Miniaturen (Oresme, Velinskas Parallele) **(G)**.

**Rosetten-Faltblatt:** Neun verbundene Kreise, T-O-Karte in der Ecke, Bauten mit Schwalbenschwanz-Zinnen (Oberitalien/Alpenraum) **(G)**. Lesungen: Karte, Kosmos-Schema, Anatomie (Brewer & Lewis). Ehrlich: Mit unseren Mitteln nicht zu entscheiden, es fehlt Wiederholung im Bild.

**Bäder/Bio (Q13, f75–f84):** Frauen in Becken, dazu Röhren und organartige Gebilde. Parallelen: De balneis Puteolanis (bei uns geprüft, kein Treffer), Bademägde der Wenzelsbibel **(G)**, alchemistische Bad-Bilder (Buch der heiligen Dreifaltigkeit, um 1410–19) **(G)**, Frauenheilkunde (Brewer & Lewis). Stolfi hält nur f78v für sicher „Bad", den Rest eher für Anatomie. Mein Vorschlag: zwei Stoffe in einer Lage, Baderegeln und Körpersäfte. Das ist die prüfbare Aussage (M5).

**Pharma (f88–f89, f99–f102):** Reihen aus Gefäß, Pflanzenteilen mit je einem Label, Absatz daneben. Das ist der Aufbau eines Rezepts: Gefäß = Zubereitung, Teile = Zutaten, Absatz = Anweisung. Parallele im Aufbau: Antidotarium Nicolai, Circa instans **(G)**; für die verzierten Gefäße gibt es keine gute Bildparallele. Prüfbare Aussage: Zutaten-Labels stehen im Absatz derselben Reihe (M2a).

---

## 4. Testplan

### 4.0 Daten und Regeln für alle Module

**Text:** ZL 3b (`https://voynich.nu/data/ZL3b-n.txt`, am 24.11.2026 erreichbar). Parser `tierkreis/skripte/parse.py` wiederverwenden. **Achtung:** dessen Seitenmuster `f\d+…` überliest die Rosetten-Seite `fRos` (161 Einträge). Vor dem Lauf erweitern.

**Label-Bestand (gezählt 24.11.2026):**

| Typ | Inhalt | n | Seiten |
|---|---|---|---|
| Lz | Tierkreis-Nymphen | 299 | 12 |
| Lf | Pharma, Pflanzenteile | 194 | 15 |
| Lc | Pharma, Gefäße | 40 | 12 |
| Ls | Sterne f67r2, f68r1–r3 | 76 | 4 |
| Ln | Bio, Nymphen | 63 | 8 |
| Lt | Bio, Röhren | 47 | 10 |
| L0 | Sonstige (f67r2, f66r, f49v, f69r, fRos 137 …) | 160 + 137 | |
| Ri/Ro | Ringsegmente Astro | 142 | |

**Bildkodierung:** Erstquelle Stolfis Seitentabellen (`https://ic.unicamp.br/~stolfi/voynich/Notes/040/data/<Seite>`, erreichbar; Tierkreis je Nymphe: Band, Uhrposition, Handhaltung, Strahlenzahl, Schweif) und die ZL-Kommentare (bekleidet/nackt, Zuber je Ring). Zweitkodierung aus den Beinecke-Scans (IIIF `https://collections.library.yale.edu/manifests/2002046`, erreichbar) nach festem Kodierbuch, blind gegen die Label-Statistik. Zugelassen wird ein Merkmal nur bei Cohens κ ≥ 0,7 zwischen beiden Quellen und wenn es auf mindestens 3 Seiten innerhalb der Seite variiert. Kodierung als CSV einfrieren (Zeitstempel), **bevor** M3 gerechnet wird.

**Label-Merkmale (fest):** Anlautklasse {ot, ok, o+Rest, y, ch/sh, d, s, Rest}, Auslautklasse {y, dy, al/ar/am, ol/or, aiin/ain, Rest}, Länge in Glyphen, enthält e, Zahl der Wörter, Stamm (Label ohne o/ot/ok/y-Anlaut).

**Abgleich-Stufen für „gleiches Wort":** (a) exakt, (b) Editdistanz ≤ 1 auf Glyphen (ch, sh, cth, ckh, cph, cfh je ein Zeichen), (c) gleicher Stamm. Alle drei berichten, bestätigend zählt nur (a) und (b).

**Null grundsätzlich als Permutation der echten Daten**, geschichtet nach Seite (Tierkreis: Seite × Ring × Ringhälfte). Modell D ist als Null für Folgestruktur untauglich (Kanalsuche) und wird nur in M1 als eine von mehreren Vergleichsgrößen benutzt.

**Positivkontrolle je Modul Pflicht:** eingepflanzter Effekt in den echten Labels, Trefferquote über 200 Läufe. Liegt die Nachweisquote beim genannten Mindesteffekt unter 80 %, lautet das Ergebnis „nicht entscheidbar", nicht „nein". (Lehre aus Kanalsuche und Quellenkarte.)

**Mehrfachtests:** Sechs bestätigende Tests (unten mit ★), jeder bei p < 0,005, zusammen Fehlerrate etwa 3 %. Alles andere ist Erkundung und wird so beschriftet.

**Seed fest, Skripte nach `bilder/skripte/`, Zwischendaten `bilder/daten/`, Bericht `bilder/ERGEBNIS.md`.**

---

### M0 Bestandsaufnahme und Replikation

Zandbergens Zahlen nachrechnen: Hapax-% und gewichtetes Top-Wort (3/6, 2/6, 1/6) für 299 Lz und 234 Lf+Lc; gemeinsame Typen Lz ↔ Pharma (soll 13). **Abbruchregel:** Abweichung über 3 Prozentpunkte oder mehr als ±2 Typen heißt Parserfehler, erst beheben.

Zusätzlich je Label-Typ: Anteil, der im Fließtext überhaupt vorkommt (exakt), mittlerer Häufigkeitsrang im Fließtext, Anteil der 50 häufigsten Fließtext-Wörter unter den Labels.

### M1 Register oder Namen: woher kommt die flache Verteilung? ★

**Frage:** Lässt sich Zandbergens Befund (viele Einzelformen, keine Kernwörter, o-Anlaut) durch reines Ziehen aus dem vorhandenen Wortvorrat erzeugen?

**Vergleichsmodelle, je 1000 Ziehungen von 299 (bzw. 234) Wörtern aus Text derselben Hand:**

1. Token-Ziehung (Fließtext, zufällige Stellen)
2. Typ-Ziehung (jede Wortform gleich wahrscheinlich, also ein „Lexikon")
3. Mischung λ·Typ + (1−λ)·Token, λ per Anpassung
4. Absatz-Erstwörter
5. Zeilen-Erstwörter und Zeilen-Letztwörter
6. Token-Ziehung nur aus Wörtern ohne q-Anlaut
7. Modell D mit geleertem Kopierpuffer je Label (`kanalsuche/skripte/basis.py`, `GenD`)

**Kennzahlen:** Hapax-%, gewichtetes Top-Wort, Anteil Top-50-Kernwörter, Anteil o-Anlaut, Anteil im Fließtext belegter Formen, mittlere Länge.

**Urteil:** Ein Modell „trifft", wenn die echten Labels in allen sechs Kennzahlen im 95-%-Band liegen. Trifft Modell 1, 4, 5, 6 oder 7, ist Zandbergens Einwand gegen Kopiermodelle erledigt (Lager R). Trifft nur 2 oder 3 mit λ ≥ 0,8, verhalten sich Labels wie aus einer Wortliste gezogen, das stützt N. Trifft keins, ist die Lücke selbst der Befund, mit Angabe der Kennzahl, an der es hängt.

**★ Bestätigend:** Hapax-% der echten Lz gegen das beste positionsbasierte Modell (4–6), zweiseitig.

### M1b Weiß das Label, an was für einem Ding es hängt? ★★

Die sauberste Stelle im ganzen Buch: zwei Objektklassen **auf denselben Seiten, von derselben Hand**.

- **Pharma:** Gefäß-Label (Lc, 40) gegen Pflanzenteil-Label (Lf, 194), 12 gemeinsame Seiten.
- **Bio:** Nymphen-Label (Ln, 63) gegen Röhren-Label (Lt, 47), gemeinsame Seiten f75v, f77r, f77v, f82r, f82v, f83v, f84r.

**Methode:** Naive-Bayes auf den Label-Merkmalen plus Glyphen-Bigrammen, eine Seite weglassen, AUC. Null: Klassen innerhalb der Seite tauschen, 5000×.

**Störgröße:** Das Gefäß-Label steht immer am Reihenanfang. Kontrolle: auf f100r, f100v, f101v gibt es keine Gefäß-Labels; dort das erste Lf je Reihe als „Reihenanfang ohne Gefäß" nehmen und prüfen, ob der Klassifikator es fälschlich als Gefäß einstuft. Tut er das, misst er Position, nicht Ding.

**★ Erfolg (je Paar ein bestätigender Test):** AUC ≥ 0,65, p < 0,005, und die Positionskontrolle schlägt nicht an. **Positivkontrolle:** Klassenmarke mit Treue 60/70/80 % in den Auslaut einpflanzen; Mindesteffekt 70 %.

**Erkundung dazu:** Sind die Tierkreis-Nymphen-Labels (Lz) den Bio-Nymphen-Labels (Ln) ähnlicher oder den Stern-Labels (Ls)? Abstand der Label-Mengen (Trigramm-Kosinus) minus Abstand der Fließ-/Ringtexte derselben Seiten, Bootstrap über Seiten. Hände verschieden, deshalb nur Erkundung.

### M2 Label-Echo: steht das Label im Text daneben?

**M2a Pharma, reihengenau ★.** Einheit = Reihe: Gefäß-Label, Pflanzenteil-Labels, danach der Absatz (so steht es in ZL, Beispiel f88r: Einträge 1–6 Labels, 7–11 Absatz). Zuordnung Reihe ↔ Absatz aus der ZL-Reihenfolge ableiten und an drei Seiten am Scan gegenprüfen.
Kennzahl: Treffer der Reihen-Labels im eigenen Absatz minus Mittel der Treffer in den anderen Absätzen derselben Seite. Null: Absätze innerhalb der Seite permutieren, 5000×. Zweite Null: Absätze derselben Hand auf anderen Pharma-Seiten.
**Erfolg:** eigene Reihe mindestens doppelt so viele Treffer wie fremde, p < 0,005 auf Stufe (a) oder (b). **Positivkontrolle:** je Absatz k seiner Wörter als Pseudo-Labels setzen, Anteil echter Bezüge 10/20/40 %; Mindesteffekt 20 %.
Bedeutung bei Erfolg: erste harte Wort-Bild-Text-Kopplung, Absatz redet über die gezeichneten Zutaten. Bei sauberem Nein: Absatz und Reihe hängen nicht über die Label-Wörter zusammen.

**M2b Bio.** Ln/Lt-Labels gegen den Fließtext derselben Seite, Null: Seiten innerhalb Q13 permutieren. Erkundung (n klein).

**M2c Sterne.** 76 Ls und 299 Lz gegen die Absatz-Erstwörter im Sterne-Teil Q20 (Zandbergen: nächster Verwandter der Labels). Anreicherung gegenüber gleich vielen zufälligen Q20-Wörtern mit gleichem Anlaut. Erkundung.

**M2d Bild-Anker Kräuter ↔ Pharma** (bei uns geparkt, hier passend). ZL-Kommentare nennen rund 15 Paare („Same plant as f102r1[3,2]", Petersen/Stolfi/FSG), dazu Stolfi Report 091 (9 Paare). Für jedes Paar: Steht das Label des Pharma-Teils auf der verknüpften Kräuterseite, besonders als erstes Wort? Null: Paarungen unter Kräuterseiten derselben Hand permutieren. Position [Reihe, Spalte] ↔ Label an den Scans prüfen, nur für diese Paare. n ≈ 15–20, also nur ein starker Effekt nachweisbar; Nachweisgrenze mit ausweisen. Erkundung. Keine Pflanzenbestimmung, die bleibt im Pflanzen-Thread.

Tierkreis-Ringtext gegen Labels ist erledigt (28 gegen 23) und entfällt.

### M3 Bildmerkmal gegen Label ★

**M3a Tierkreis.** Merkmale je Nymphe: Ring, Ringhälfte, bekleidet, im Zuber, Brüste sichtbar, Kopfbedeckung/Krone, Stern mit Schweif, Strahlenzahl, Blick-/Laufrichtung, Handhaltung (Stolfi-Klassen).
Statistik: Transinformation (Miller-Madow-korrigiert) zwischen jedem zugelassenen Bildmerkmal und jeder Label-Merkmalsfamilie. Null: Labels innerhalb Seite × Ring × Ringhälfte permutieren, 5000×; ein einziger p-Wert über das Maximum aller Kombinationen.
Die Schichtung ist Pflicht: Zuber und Kleidung sitzen bei Fische/Widder/Stier, genau dort ist auch ot- häufig. Ohne Schichtung misst man die bekannte Drift.
**★ Erfolg:** p < 0,005 über das Maximum **und** gleiche Richtung in beiden Hälften (Fische–Krebs, Löwe–Schütze), sofern das Merkmal in beiden variiert. **Positivkontrolle:** Merkmal mit Treue 60/70/80/90 % in Anlaut bzw. Auslaut einpflanzen; Mindesteffekt 70 %.

**M3b Pharma ★.** Je Pflanzenteil: Wurzel / Blatt / Blüte / ganze Pflanze / unklar; je Gefäß: schlicht / verziert; Platz in der Reihe. Gleiche Statistik, Schichtung nach Seite. Schließt an den alten wackligen Befund an (chol-Familie seltener auf Wurzelseiten).

**Nicht im Plan:** Bildmerkmal gegen Gradtabellen. Extern gerechnet und zurückgezogen (Abschnitt 2).

### M4 Zwölfer-Kreise als Kalender-Anker

f67r1 trägt 12 Ringsegment-Wörter (Ri), f67r2 12 Rand-Labels plus 12 Sektor-Absätze. Wenn eins davon Monate oder Zeichen benennt, muss es in fester Kreisordnung zu den 10 erhaltenen Tierkreis-Seiten passen.

**Methode:** Ähnlichkeit S[i, j] = Anreicherung von Segment i (Wörter, Stufen a–c) im Wortbestand der Tierkreis-Seite j (Labels + Ringtext) gegenüber den anderen neun Seiten. Für jede der 12 Drehungen und beide Richtungen die Summe über die 10 Seiten in Kalenderfolge; Kennzahl = Maximum der 24 Werte. Null: die 12 Segmente zufällig umordnen, 10 000×. Getrennt für f67r1-Ri, f67r2-Labels, f67r2-Absätze (drei Tests, Erkundung, p < 0,01).

**Positivkontrolle:** je Tierkreis-Seite ein Wort aus deren Bestand als Segment einsetzen, 4/6/8 von 10 richtig.
**Bei Treffer:** zehn Wort-Zeichen-Paare als Krippe; dann, und nur dann, lohnt der Blick auf die Monatsnamen der späteren Hand. Erwartung ehrlich: gering. Die Rand-Labels von f67r2 fangen sechsmal mit yk- an, das sieht nach Reihe aus, nicht nach zwölf Namen. Kostet aber Minuten.

### M5 Bio-Lage: zwei Stoffe oder einer?

Q13 ist eine Hand, eine Lage, Currier B. Die Störgrößen, die im Tierkreis-Bericht alles überdeckt haben, fallen hier weg.

Seiten kodieren: Becken-Seite / Röhren-Organ-Seite / gemischt (Claston-Teilung als Vorgabe, am Scan prüfen). Kennzahl: mittlere Textähnlichkeit (Worthäufigkeiten und Glyphen-Trigramme, Kosinus) innerhalb des Bildtyps minus zwischen den Bildtypen, **ohne Paare vom selben Bogen**. Null: Bildtyp über die Seiten permutieren, wobei Seiten eines Bogens zusammenbleiben.

**Abbruchregel:** Sind Bildtyp und Bogen deckungsgleich (jeder Bogen nur ein Typ), ist der Test nicht entscheidbar. Dann nur beschreiben.
Dazu beschreibend: Liegt die hohe Kernwort-Wiederholung der Lage (Top-20-Anteil 33 %, Memory `voynich-starrheit`) auf Becken- oder auf Röhren-Seiten?

Erkundung, weil nur 20 Seiten und 5 Bögen.

### M6 Rosetten und T-O-Karten: nur beschreiben

Kein Test mit Trennschärfe, das gehört vorher gesagt.

- Die drei Felder der T-O-Karte auf f68v3 und der auf dem Rosettenblatt nebeneinanderstellen. Gleiche oder ähnliche Wörter im gleichen Feld? Bei 2 × 3 Feldern ist das eine Beobachtung, keine Statistik.
- Die 137 Einzelwörter des Rosettenblatts mit M0-Kennzahlen neben die anderen Label-Typen stellen. Verhalten sie sich wie Labels oder wie Fließtext?
- Ähneln sich benachbarte Rosetten im Text mehr als entfernte? Bei 9 Einheiten nur als Zahl berichten.

---

## 5. Reihenfolge, Aufwand, Abbruch

1. Parser erweitern, M0 (Replikation). Stimmt die nicht, Stopp.
2. M1, M1b, M2a, M2c: reine Textrechnung, zusammen unter einer Stunde.
3. Bildkodierung Pharma (194 Teile, 40 Gefäße) und Tierkreis (Stolfi-Tabellen einlesen, Lücken am Scan), κ bestimmen, CSV einfrieren.
4. M3a, M3b, M2d.
5. M4, M5, M6.

Rechenzeit insgesamt klein (unter 1000 Labels). Der Aufwand steckt in der Bildkodierung. Wird die zu teuer, zuerst M3b (einfache Merkmale), M3a nur mit den Merkmalen aus Stolfi und ZL.

## 6. Was am Ende dastehen soll

Eine Tabelle mit den sechs bestätigenden Tests (M1, M1b Pharma, M1b Bio, M2a, M3a, M3b): Kennzahl, p, Nachweisquote der Positivkontrolle, Urteil ja / nein / nicht entscheidbar. Danach die Erkundungen.

Lesart der Gesamtbilanz:

- **Alles nein bei ausreichender Nachweisquote:** Labels sind Register, kein Bildbezug. Damit wäre der letzte Ort, an dem man einen Inhalt direkt hätte greifen können, leer, und die Bilder sind vom Text unabhängig erzeugt.
- **M1b oder M3 ja:** Das Label trägt Information über das Ding. Dann ist der nächste Schritt eine Tabelle Merkmal ↔ Label-Baustein und der Versuch, sie auf den Fließtext zu übertragen.
- **M2a ja:** Absatz und Bildreihe gehören inhaltlich zusammen. Dann den Pharma-Teil als Rezeptsammlung mit bekannten Zutaten-Positionen behandeln.

Jeder Befund, auch jedes Nein, geht mit Methode und Zahlen in Memory (`voynich-bilder-plan` fortschreiben).
