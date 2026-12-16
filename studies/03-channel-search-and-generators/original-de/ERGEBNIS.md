# Kanalsuche: Ergebnis (24.11.2026)

Durchgeführt nach `TESTPLAN.md`, ein Durchlauf. Skripte: `skripte/` (Reihenfolge s0 … s13), Rohdaten: `daten/` (volle Kanal-Tabelle `daten/kanal_tabelle.csv`, Nullmodell `daten/s2_null.json.gz`).

## Kurzfassung

1. **Formal „Signal“ in rund 150 Kanälen, aber kein Hinweis auf eine Botschaft.** Gegen Modell D liegt Voynich in fast jedem Merkmalskanal weit daneben: Folge-Information über 2–6 Wörter (S1) bei nur rund 9 % des D-Werts, Vokal/Konsonant-Wechsel (S2) deutlich über D. Das repliziert in allen Hälften (Currier A/B, Hand 1/Rest).
2. **Dieses globale Muster ist unspezifisch.** Ein D mit schwächerem Kopieren (q = 0,6 oder K = 40) erzeugt es genauso (137–150 von 156 Kanälen) wie ein D mit eingepflanzter Merkmals-Chiffre (136–149). Ein reiner D-Kontrolltext zeigt 0 von 156. Gefunden ist also ein **Fehler von Modell D: D kopiert über 2–10 Wörter viel zu beständig**. Ob da zusätzlich ein Kanal drinsteckt, kann dieser Prüfstand nicht trennen.
3. **Ein echter Einzelbefund: Zeilenanfänge (C1).** Das erste Token jeder Zeile wechselt von Zeile zu Zeile auffällig zwischen zwei Gruppen ({d, o, s, sh, ch, l} gegen {q, y, t, p, k …}). Getestet gegen Zeilen-Permutation innerhalb der Seite (unabhängig von D): p = 0,001 im Ganzen und in allen vier Hälften, bleibt ohne Absatz-Erstzeilen. Das erste Wort wiederholt die Vorzeile seltener als erwartet (15 statt 28,8). Modell D zeigt nichts davon. Der Effekt sitzt nur zwischen direkt benachbarten Zeilen (Lag 1), Lag 2–6 knapp nicht signifikant.
4. **Kein lesbarer Text.** Der Löser findet in keinem der 7 festgelegten Kanäle mehr Wörterbuchdeckung als in der eigenen gemischten Folge (0,01–0,09). C1 mit Spanisch erfüllt formal das Treffer-Kriterium gegen Zeilen-Permutationen, aber Markov-Ersatzfolgen mit gleichem Zeilenwechsel erreichen dieselbe Deckung. Der „Treffer“ ist also nur der Gruppenwechsel selbst (Abschnitt 6).
5. **Nachweisgrenzen:** Merkmals-Chiffren auf Zattera-Slots und Endungen werden bis ε = 0,4 / δ = 1/2 sicher erkannt (100 %), Änderungs-Chiffre immer, Erstes-Token-Chiffre und Akrostichon nur bis ε = 0,2 bei δ = 1 (bei δ = 1/2: 40 % bzw. 60 %). Erkannt wird fast nur über S2; S1 *sinkt* durch eine eingepflanzte Chiffre.

**Urteil nach Abschnitt 7 des Plans:** Signal (C1 sauber, der Rest als D-Fehler erklärt), formaler Treffer bei C1/Spanisch durch Gegenprobe erklärt, also kein lesbarer Kanal. Ein „sauberes Nein“ ist nicht möglich: erstens gibt es Signale, zweitens erreichen P1a und P3 die 90 % bei ε ≤ 0,2, δ ≥ 1/2 nicht. Für den Rest gilt: **unentschieden**, weil das Nullmodell D für Folgestatistik nicht taugt.

## 1. Vorbereitung (Schritt 0)

- **0a Daten/Modell D:** ZL 3b (13.05.2025) von voynich.nu, Parser `tierkreis/skripte/parse.py`. Fließtext (Loci P*, Cc): 223 Seiten, 4.191 Zeilen, 36.825 Wörter, 325 Absatzanfänge (`@` im Locus). `slots.pkl`/`runs.pkl` mit `s1.py`/`s2.py` neu erzeugt (19 Slots, 57,3 %, 1.686 Lauftypen, wie in Memory). Modell D in `basis.py` gleichwertig zu `k3.genD` neu geschrieben (schneller, zustandsbehaftet für Chiffren). Abstand zu Voynich auf den 9 Kennzahlen (wörtliche Kopie aus k1/k2/sig in `altstats.py`): 7,7 / 8,0 / 7,5 (Soll 7–9, k3.out 7,8). **Bestanden.**
- **0b Löser:** Bibelkorpus 8 Sprachen + Beda (Latin Library, 5 Bücher, 77k Wörter). Löser = simuliertes Abkühlen auf 4-Gramm-Log-Likelihood + Emissionsterm (homophon erlaubt). Beda mit einfacher Ersetzung, 8.000 Zeichen: **99,9 % richtig**, Wörterbuchdeckung 0,515 (gemischt 0,02), mit falschem Modell (Deutsch) 0,087. Zwei Fehlversuche vorher (Hill-Climbing ohne Emissionsterm kollabiert auf „tetete“).
- **0c Literatur (15 min):** Kein veröffentlichter Test zu Wort-Merkmals-, Änderungs-Kanal oder Akrostichon gefunden. Nahe dran: voynich.ninja-Faden April 2026 (JoJo_Jost: erste Glyphe der Zeile statistisch anders als alle anderen Positionen, auch ohne Seiten-Erstzeilen), CEUR 3313 (Absätze beginnen meist mit Galgen, p), Morningstar 2001 (Galgen als Nullen: verworfen), Timm/Schinner (Selbstzitat). Laut Koordinator: Trithemius-Beitrag der Konferenz 2022 ungeprüft. Zhang/Sheng-Volltext nicht gelesen.

## 2. Umsetzungsentscheidungen (vor dem ersten Ergebnis festgelegt)

- 316 Kanäle: A1–A12 (9 + 12 + 66 + 60), B1–B6, C1–C10 (C4 als C4a = A2, C4b = A5, weil A1 des Absatz-Erstworts = C3), dazu für jeden Wort-Kanal die Variante `_innen` ohne Zeilen-Erst/-Letztwörter. Details im Kopf von `kanaele.py`.
- Familienschwelle über **z-Werte** gegen D (Mittel/SD der 200 D-Texte), nicht über Rohwerte: sonst bestimmen die Kanäle mit vielen Klassen das Maximum allein. Hauptfamilie 156 Kanäle, `_innen`-Familie 153, N2-Kanäle (C1–C4, C8) getrennt mit Bonferroni 0,05/6. Schwellen: S1 z > 3,14, S2 z > 3,50 (innen 3,04 / 3,47).
- D-Nulltexte mit 20 statt 100 Mischungen für die Mischungs-Grundlinie (Mittel bei ~37k Symbolen stabil; Rechenzeit). Voynich mit 100.
- Positivkontrollen: 10 Texte je Klartext und Zelle, also 20 je Zelle wie geplant (Beda + Genesis). Buchstaben nach Häufigkeitsrang auf Klassen nach Häufigkeitsrang in D.
- C9 (Abstände seltener Token) hat keinen D-Vergleich: D erzeugt keine Token unter 1 ‰. Nur beschreibend.

## 3. Positivkontrollen (Schritt 1): Nachweisgrenzen

Anteil erkannter Texte am Zielkanal (S1 oder S2 über Familienschwelle; P3: S1 gegen N2 mit Bonferroni oder S2 gegen D). 20 Texte je Zelle.

| Schema (Kanal) | ε=0 δ=1 | ε=0 δ=½ | ε=0 δ=⅓ | ε=0,2 δ=1 | ε=0,2 δ=½ | ε=0,2 δ=⅓ | ε=0,4 δ=1 | ε=0,4 δ=½ | ε=0,4 δ=⅓ |
|---|---|---|---|---|---|---|---|---|---|
| P1a erstes Token (A1) | 1,00 | 1,00 | 0,10 | 1,00 | **0,40** | 0,05 | 1,00 | 0,00 | 0,00 |
| P1b Slots 3+6 (A11.3-6) | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 0,80 |
| P1c Endung (A4) | 1,00 | 1,00 | 0,95 | 1,00 | 1,00 | 0,25 | 1,00 | 0,50 | 0,20 |
| P2 Änderung (B2) | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 |
| P3 Akrostichon (C1) | 1,00 | 1,00 | 0,45 | 1,00 | **0,60** | 0,10 | 0,80 | 0,00 | 0,05 |

- Erkannt wird fast nur über **S2**. S1 sinkt bei jeder Merkmals-Chiffre (z −5 bis −15), weil das Zurückweisen von D-Vorschlägen das Kopieren stört. Nur P2 hebt S1 (z 50–1400).
- **Abstand zu Voynich (9 Kennzahlen, Mittel aus 6 Texten):** P1a 7,9–12,0 (≤ 9 bei δ ≤ ½ oder ε = 0,4), P1b 8,9–16,4, P1c 9,8–18,6, P3 7,9–9,7 (durchweg verträglich), **P2 14–9.070**: meine Umsetzung lässt Wörter über Kopie-von-Kopie mit Einfügungen endlos wachsen; P2 ist damit als Text unrealistisch und als Kontrolle zu leicht. Statistisch mit Voynich verträglich (≤ 9): Akrostichon in jeder Zelle, Erstes-Token-Chiffre bei dünner Besetzung.
- **M4-Kontrolle** (`s9_m4_kontrolle.py`, Latein-Modell, 4 Neustarts): siehe Abschnitt 6.

## 4. Kanäle auf Voynich (Schritt 2)

Volle Tabelle aller 316 Kanäle: `daten/kanal_tabelle.csv` (Klassen, Länge, h1, h2/h1, h3/h2, I1, S1, S2, jeweils D-Mittel, z, p gegen D, N2-p).

**Gegen N1 (Modell D), Hauptfamilie 156 Kanäle:**
- S2 über Schwelle: **150**, S1 über Schwelle: **2** (B1, B4; ebenso B1_innen, B4_innen). `_innen`: 147 / 2.
- Median zS1 = −17,6, Median zS2 = +12,3. S1 von Voynich ist im Median **9 % des D-Werts** (z. B. A1 0,028 gegen 0,140; A2 0,015 gegen 0,481; A9 0,012 gegen 0,369; C7 0,010 gegen 0,317).
- Nicht über S2-Schwelle: A10.1, B1–B4, C5.
- B1/B4 (Folge der Änderungsoperation „gleich/ersetzt/eingefügt/gelöscht/neu“): S1 0,010 gegen D 0,003 (z 10,9). Voynich kopiert in **Schüben**, D kopiert gleichmäßig (q fest). Nur 5 bzw. 11 Klassen, h1 < 2,5, für M4 ungeeignet.

**Gegen N2 (Zeilen-/Absatz-Permutation in der Seite, 1.000×, Schwelle p < 0,0083):**

| Kanal | S1 | p(S1) | S2 | p(S2) | Urteil |
|---|---|---|---|---|---|
| C1 Zeilen-Erst-Token | 0,025 | 0,009 | **0,109** | **0,001** | über Schwelle (S2) |
| C2 Zeilen-Letzt-Token | −0,007 | 0,85 | 0,012 | 0,21 | – |
| C3 Absatz-Erst-Token | 0,122 | 0,34 | 0,081 | 0,023 | – |
| C4a Absatz-Erstwort Endung | 0,807 | 0,062 | 0,051 | 0,21 | – |
| C4b Absatz-Erstwort Galgen | −0,397 | 0,70 | 0,008 | 0,73 | – |
| C8 Wörter je Zeile | **0,293** | **0,001** | −0,010 | 1,0 | über Schwelle (S1), Layout |

C8 ist Seitenlayout (Zeilen neben Zeichnungen sind kürzer, Nachbarzeilen ähnlich lang). D-Texte bekommen die Zeilenlängen per Zuschnitt und zeigen denselben Wert (0,297). Kein Befund über den Text.

**C10 Tierkreis** (294 Labels in Ringreihenfolge, 12 Zeichen, gegen Mischung): A1 p = 0,30, A2 p = 0,96, A5 p = 0,80. Nichts.

**M3 (beschreibend):** in der CSV. Kein Kanal mit h2/h1 einer Buchstabenfolge auffällig.

## 5. Hälften-Replikation (Schritt 3)

**N1-Kanäle** (`s6_haelften_n1.py`, 22 Kanäle: alle S1-Treffer, Top 10 S2, Grundkanäle; gegen 100 D-Texte auf dieselben Seiten zugeschnitten): Jeder S2-Kanal liegt in allen vier Hälften (A, B, Hand 1, Rest) über **allen** 100 D-Texten (p = 1/101), Ausnahmen nur A2 (p 0,04/0,05 in A bzw. H1), C6/C7 in A und H1 (p 0,09–0,25). B1 repliziert in allen Hälften (p = 1/101), B4 in drei von vier. Formal also **Signal** in fast allen Kanälen.

**N2-Kanäle** (`s6_haelften_n2.py`):

| | Currier A | Currier B | Hand 1 | Rest | ohne Absatz-Erstzeilen |
|---|---|---|---|---|---|
| C1 S2 | 0,114 (p 0,001) | 0,119 (p 0,001) | 0,115 (p 0,001) | 0,113 (p 0,001) | 0,107 (p 0,001) |
| C1 S1 | p 0,46 | p 0,05 | p 0,67 | p 0,035 | p 0,028 |
| C8 S1 | p 0,001 | p 0,001 | p 0,001 | p 0,001 | – |

Sukhotin-Gruppen von C1 in allen Hälften fast gleich: {o, d, s, ch, l} (+ y, sh in B) gegen den Rest (q, t, p, k, f …).

**Gegenproben C1** (`s7_c1_gegenprobe.py`): Derselbe N2-Test auf 5 D-Texten: S2 −0,018 bis −0,032, p = 1,0 (Test selbst unverzerrt). Abhängigkeit vom Zeilenende der Vorzeile: Übertrag MI 0,011 bit (p 0,005), von Zeilenanfang zu Zeilenanfang 0,111 bit (p 0,005). Die Anschlussregel über den Zeilenumbruch erklärt es also **nicht**; der Zusammenhang läuft senkrecht von Anfang zu Anfang. Ganzes Erstwort gleich wie in der Vorzeile: 15 mal, erwartet 28,8 (p 0,007): Zeilenanfänge vermeiden Wiederholung. O/E-Matrix: nach p/t-Anfang folgen d/o/y (1,4–1,6), q→q 0,31, p→p 0,31, d→d 0,58.

## 6. Löser M4 (Schritt 4)

Festgelegt: die 5 geeigneten Kanäle (8–40 Klassen, h1 ≥ 2,5) mit höchstem zS1 (A1, C7, A9, A11.0-11, A11.0-6), dazu C1 (Signal unter N2) und A12.0-5-10 (stärkster S2-Kanal) als Stellvertreter. Die übrigen ~145 S2-„Signale“ nicht, weil sie als D-Fehler erklärt sind (Abschnitt 7) und 8 Sprachen × 150 Kanäle nicht rechenbar sind.

**Abweichung vom Plan (Rechenzeit):** 4 statt 50 Neustarts, 3 statt 20 Nulltexte je Kanal und Sprache (für C1: 3 Zeilen-Permutationen statt D). Voynich und Null gleich behandelt. Ein erster Lauf (`daten/s4_m4_v1_glaettungsfehler.json`) ist **verworfen**: Das 4-Gramm-Modell hatte nur add-k-Glättung, der Löser wich in unbekannte Kontexte aus (Lesungen wie „xxzxvz“). Zweiter Lauf mit interpolierter Glättung; Beda-Prüfung danach erneut bestanden (99,9 %, Deckung 0,515 gegen 0,023 gemischt).

**M4-Positivkontrolle** (`s9_m4_kontrolle.py`, Beda, Latein-Modell, 4 Neustarts; Deckung echt / gemischt):

| Kontrolle | ε=0 δ=1 | ε=0,2 δ=1 | ε=0 δ=½ |
|---|---|---|---|
| P1a erstes Token | **0,103** / 0,022 (Lesung „…navigati…“ erkennbar) | 0,052 / 0,022 | 0,022 / 0,023 |
| P1b Slots 3+6 | 0,031 / 0,026 | 0,027 / 0,027 | 0,030 / 0,029 |
| P3 Akrostichon | 0,072 / 0,028 | 0,023 / 0,025 | 0,020 / 0,021 |

Der Löser erkennt also nur dichte, rauschfreie Kanäle mit genug Klassen. Zum Vergleich echter Text mit einfacher Ersetzung: 0,515.

**Voynich, 7 Kanäle × 8 Sprachen** (`daten/s4_m4.json`): Deckung durchweg **0,01–0,09**, praktisch gleich der eigenen gemischten Folge (Beispiel Latein: A1 0,029 / 0,018, A11.0-11 0,041 / 0,038, C7 0,030 / 0,030, C1 0,038 / 0,026). Hebräisch und Arabisch liegen überall bei 0,06–0,09, auch gemischt (kurze Wörterbuchwörter). Die Lesungen sind Wiederholungsmuster wie „essesiesserssss“. Gegen die 3 D-Nulltexte liegt Voynich in 48 von 56 Fällen über dem Maximum; das ist dasselbe D-Problem wie in Abschnitt 4 (D-Folgen sind zu wiederholungsreich, ihre Lösungen decken schlechter) und kein Lesbarkeitsbefund. Für die N1-Kanäle wurde der Hälften-Test mit gleichem Schlüssel deshalb nicht mehr gerechnet.

**C1, formale Treffer-Prüfung** (`s12_c1_haelften_m4.py`): Schlüssel aus ganz C1, Deckung je Hälfte gegen 20 Zeilen-Permutationen. Spanisch liegt in beiden Teilungen über dem Null-Maximum (A 0,039 / 0,035, B 0,046 / 0,035, Hand 1 0,038 / 0,034, Rest 0,044 / 0,032), Tschechisch nur in Hand 1/Rest, Latein und Hebräisch nicht. **Formal nach Plan also ein Treffer** (C1, Spanisch). Klartextproben je Seite: `daten/s13_c1_markov.json` (Schlüssel d→d, o→r, y→a, q→e, s→s, t→o, p→i, sh→l, ch→n, k→t, l→m, f→y; f1r: „yssssaraddarlddlaadlrcanadnd“, f1v: „taddinerlo“, f2r: „tdecrsltdearl“).

**Gegenprobe dazu** (`s13_c1_markov.py`, nachträglich, nicht im Plan): Ersetzt man C1 durch Markov-Ketten 1. Ordnung mit denselben Übergängen, erreichen die genauso viel Deckung (Spanisch Mittel 0,038–0,041, Maximum 0,054–0,062; Voynich 0,038–0,046). Der Treffer kommt allein aus dem Gruppenwechsel benachbarter Zeilenanfänge, der CV-artige Ketten erzeugt. Inhalt: keiner. **Treffer damit zurückgezogen.** Deckung 4 % liegt ohnehin weit unter der Akrostichon-Kontrolle (7 %) und echtem Text (50 %).

## 7. Deutung

**Was der Lauf zeigt:**
- Modell D trifft die 9 Oberflächen-Kennzahlen, aber **nicht die Folgestruktur von Wortmerkmalen**. D kopiert über 2–10 Wörter so beständig, dass Merkmale (erstes Token, Endung, Galgen, Slots, Länge) 10× mehr Fernkopplung zeigen als in Voynich. Gleichzeitig kopiert Voynich in Schüben (B1). Das ist ein neuer, bezifferter Mangel von D mit klarer Stelle: Kopier-Gedächtnis und Kopierrate.
- Das globale Muster kann **nicht** als Kanal gelesen werden: Schwächer kopierendes D erzeugt es genauso (`s11_d_varianten.py`, nachträglich, als Gegenprobe gekennzeichnet: q 0,6 → 137 Kanäle, q 0,4 → 147, K 40 → 150; Abstand zu Voynich dabei 10,9 / 16,4 / 11,4). Eine eingepflanzte Merkmals-Chiffre tut dasselbe (`s10_globalmuster.py`: P1a 136, P1b 149). Voynich: 150. D rein: 0.
- **C1 ist der einzige Befund, der ohne D steht.** Zeilenanfänge wechseln zwischen zwei Gruppen und meiden Wiederholung, stärker als ein eingepflanztes lateinisches Akrostichon (S2 0,109 gegen 0,055 bei P3, ε = 0, δ = 1). Das passt zum voynich.ninja-Befund „erste Glyphe der Zeile ist anders“. Keine Botschaft nachgewiesen. Mögliche schlichte Ursachen, nicht geprüft: Schreibrhythmus (Zeilenanfang bewusst variiert), Layout (Zeilen links/rechts einer Zeichnung abwechselnd), Lesart der Zeilenreihenfolge in ZL bei geteilten Zeilen.

**Was der Lauf nicht zeigt:** Er schließt die Kanal-Familie nicht aus. Mit D als Null ist der Prüfstand für Merkmalskanäle blind, weil Voynich ohnehin über allen D-Texten liegt.

**Lohnende Folgethreads:**
1. **D nachkalibrieren auf Folgestruktur** (q, K, Schübe), Ziel: S1/S2 der Grundkanäle und B1 treffen, ohne die 9 Kennzahlen zu verlieren. Danach diese Kanalsuche mit dem neuen D wiederholen (alle Skripte liegen bereit, Laufzeit ca. 2 h).
2. **C1 Zeilenanfänge:** Ursache klären (Layout, geteilte Zeilen, Schreiber), Abgleich mit dem voynich.ninja-Faden, Trithemius-Beitrag 2022.

## 8. Rechenwege

| Skript | Inhalt | Laufzeit |
|---|---|---|
| s0_check.py | Daten, D-Abstand | 10 s |
| s0b_loeser.py | Löser-Prüfung Beda | 30 s |
| s1_kontrollen.py | 900 Kontrolltexte | ca. 75 min (4 Kerne) |
| s2_null.py | 200 D-Texte, alle Kanäle | ca. 60 min (3 Kerne) |
| s3_voynich.py | Voynich alle Kanäle, N2, C10 | 5 min |
| s4_m4.py | Löser | ca. 40 min |
| s5_auswertung.py | Schwellen, z, p | 10 s |
| s6_haelften_n1.py / s6_haelften_n2.py | Hälften | 25 / 3 min |
| s7–s13 | Gegenproben, Auswertung, C1-Löser je Hälfte, Markov-Gegenprobe | je 1–15 min |

Pfade über Umgebungsvariablen: `KS_ALT` (Ordner mit parse.py, runs.pkl, slots.pkl, labels.json), `KS_ZL` (ZL-Datei), `KS_BIB`, `KS_LAT` (Korpora). Saaten fest je Skript.
