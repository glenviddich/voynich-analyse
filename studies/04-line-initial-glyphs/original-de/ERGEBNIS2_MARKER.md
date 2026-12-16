# Zeilenanfang-Marker abtrennen: Ergebnis (gerechnet 24.11.2026)

Plan: `zeilenanfang/PLAN.md` (vorregistriert). Skripte `skripte/mcore.py` (Kern: Daten, Umbruch, Zeichenmodell, Mischung), `skripte/mtests.py` (T3, T4), `skripte/m1_null.py` … `m6_t2.py`; Ausgaben `skripte/m*.out`, Daten `daten/m*.json`.
Pfade per Umgebung: `KS_ZL` (ZL 3b), `KS_BIB` (Bibel-XML, liegt jetzt in `zeilenanfang/bib/`), `KS_ALT` (runs.pkl/slots.pkl für Modell D), `KS_SKRIPTE` (kanalsuche/skripte), `M_OUT`.

## Kurzfazit

| Test | Ergebnis | Urteil nach Plan |
|---|---|---|
| Schritt 0 | 1.983 Paare, O/E 0,518 | bestanden |
| **T1** Zusatz-Anteil | Δπ = **0,199** (KI 0,171–0,228), Null-Max 0,026, p < 0,0005; Kontrollen sauber | **Lager Z bestätigt** |
| **T3** Vermeidung am Zusatz? | O/E markiert-markiert **1,29**, unmarkiert 0,51, gemischt 0,40, p 0,99 | nicht bestätigt; formal **nicht entscheidbar** (Positiv 2 nur 17 %). Richtung spricht **gegen** die Vorhersage |
| **T4** Richtung | S = 148 gegen Null 70 (99,5 % bei 97), p < 0,0005; Positiv 3 100 % | **gerichtete Folge bestätigt** |
| T2 (Erkundung) | Abgetrennter Rest sieht aus wie ein Binnenwort; Anomalie −15 Punkte (Kontrollen −1 bis −2) | kein Urteil, nur Bericht |

Kurz gesagt: Rund **jeder fünfte Zeilenanfang** (Mitte-Zeilen) ist „ein Zeichen + ein gewöhnliches Wort“, weit über dem, was die Wortbildung im Binnentext hergibt. Das zusätzliche Zeichen ist vor allem **y, o, d, t, s** (bei q nie). Die senkrechte Selbstvermeidung (O/E 0,52) **sitzt aber nicht** bei diesen Zusatz-Fällen, sondern bei den übrigen Erstwörtern. Die Folge der Erstzeichen von Zeile zu Zeile ist **gerichtet**, und zwar über eine reine Häufigkeitsdrift im Absatz hinaus. Erkundend zeigt sich ein Kreislauf {d,o} → q → {y,ch,sh} → {d,o} in allen drei Händen.

## Abweichungen vom Plan (ausdrücklich)

1. **Vorschau beim Funktionstest:** Beim Prüfen des Codes lief T1 einmal auf den echten Daten (Δπ 0,199), bevor Null und Kontrollen gerechnet waren. Danach wurde an Modell, Ordnung, Glättung, Klassen und Schwellen nichts mehr geändert.
2. **Hauptmenge** mit „Erstwort sicher lesbar“ (Plan §4): 1.972 Zeilen statt 1.983, 1.963 lesbare Mitte-Paare für T3/T4. Schritt 0 ist mit der alten Definition gerechnet (1.983).
3. **Ordnung/Glättung:** 4-Gramm mit Witten-Bell wie im Plan festgelegt, nichts an Kontrollen nachgestellt (keine Variante gerechnet).
4. **Bootstrap** über Seiten mit festen Wort-Likelihoods (Modelle nicht neu trainiert).
5. **Klassen:** Voynich wie Plan (y, o, d, s, sh, ch, t, p, q, k, l, Rest gepoolt). Latein/Deutsch: Anfangsbuchstaben mit ≥ 30 Fällen einzeln, sonst Rest.
6. **„Trifft f“ (Positiv 1)** = Mittel der 100 Läufe im Band f ± 0,05. Zusätzlich angegeben: Anteil der Einzelläufe im Band (überall 100 %).
7. **„Anschlagen“** (Positiv 1 bei f = 0,10) = Δπ über dem 99,5-%-Quantil der Umbruch-Null.
8. **Positiv 3** im Plan nicht im Detail festgelegt; gerechnet: jede Zeile bekommt ein Zusatzzeichen, zyklisch durch die 6 häufigsten Anlaute, Start je Absatz zufällig, 30 % zufällig ersetzt.
9. **T3-Erwartungswerte** exakt analytisch statt per Monte Carlo (gleiche Permutation wie `c1d`: Seite × Positionsklasse).
10. **Modell D:** runs.pkl/slots.pkl neu erzeugt mit `tierkreis/skripte/s1.py`, `s2.py` (der alte `alt`-Ordner lag nicht in den Projektdateien). Bibel (christos-c/bible-corpus) neu geladen.
11. **Nicht vorregistriert, nachträglich:** Drift-Gegenprobe zu T4 (`m5b_drift.py`), T4 ohne Absatz-Zeile 2 (`m5c`), Gruppenkreis (`m5d`, Gruppen erst nach Ansicht der Asymmetrien gebildet). Das ist reine Erkundung.
12. **§10 Bildprüfung** nicht gemacht: braucht zwei blinde menschliche Kodierer.
13. T2-Teil C: 50 Umbrüche (Plan nennt keine Zahl).

## Methode (kurz)

- Daten ZL 3b, Zeilentabelle `zz.py`, Zerlegung in Glyph-Token (ch, sh, cth … ein Zeichen). 4.191 Zeilen, Binnenwörter (Position ≥ 3, nicht letztes Wort) 24.365.
- Zeichenmodell P_int: 4-Gramm über Token mit Wortrand (^ … $), Witten-Bell, nur auf Binnenwörtern trainiert, 10-fach kreuzvalidiert nach Seiten (Seed 20261124). Jedes Wort wird mit dem Modell bewertet, das seine Seite nicht gesehen hat.
- Erstwort w = g + r. Lager W: P(w | Anlaut g) = P_int(w) / P_int(Anlaut g). Lager Z: P_int(r) als ganzes Wort. Mischanteil π_g je Klasse per EM. Dasselbe auf Binnenwörtern (π_g^innen). Δπ_g = π_g − π_g^innen, Gesamt-Δπ = nach Erstwort-Häufigkeit gewichtet.
- Null: 2.000 Umbrüche (Wörter je Absatz kreisförmig verschoben, Wortzahl je Zeile bleibt), jeweils komplette Neuschätzung inkl. Modelltraining.

## T1: Wie viel Zusatz steckt im Zeilenanfang?

Gesamt: π (Erstwort) 0,233, Δπ **0,199**, Bootstrap-KI [0,171; 0,228]. Umbruch-Null: Mittel 0,004, SD 0,006, 99,5 % 0,021, Max 0,026 → p < 0,0005 (0 von 2.000).

| Zeichen | n | π Erstwort | π Binnen | Δπ | KI 95 % |
|---|---|---|---|---|---|
| y | 299 | 0,437 | 0,048 | **0,388** | 0,31–0,47 |
| o | 258 | 0,303 | 0,009 | **0,294** | 0,22–0,37 |
| d | 316 | 0,327 | 0,043 | **0,283** | 0,21–0,36 |
| t | 152 | 0,281 | 0,047 | **0,234** | 0,12–0,36 |
| s | 237 | 0,212 | 0,063 | **0,150** | 0,08–0,23 |
| ch | 79 | 0,161 | 0,019 | 0,142 | 0,01–0,30 |
| sh | 138 | 0,063 | 0,027 | 0,036 | −0,03–0,11 |
| q | 388 | 0,000 | 0,004 | −0,004 | −0,01–0,00 |
| p | 27 | 0,047 | 0,147 | −0,100 | −0,23–0,15 |
| k | 16 | 0,484 | 0,029 | 0,455 | −0,03–0,96 |
| l | 38 | 0,398 | 0,070 | 0,327 | −0,04–0,62 |
| Rest | 24 | 0,392 | 0,029 | 0,363 | 0,13–0,62 |

**Kontrollen:**
- Negativ: Latein 0,002 / 0,001, Deutsch 0,001 / 0,002, Modell D (20 Texte) −0,028 bis +0,014, Mittel −0,001. Alle ≤ 0,03 → Regel 2 greift nicht.
- Positiv 1 (eingesetztes Zeichen bei Anteil f): f 0,05 → 0,057; 0,10 → 0,105; 0,20 → 0,204; 0,40 → 0,397 (SD 0,01). 100 % der Läufe im Band, 100 % schlagen an → Regel 3 greift nicht.

**Urteil T1: Lager Z bestätigt** (Δπ ≥ 0,10, p < 0,005).

Auffällig: q-Anfänge sind nie Zusatz, sh kaum. Das widerspricht der alten Präfix-Probe `c1f` (dort sh am stärksten). Die Wortlisten-Probe zählte nur „Rest ist bekanntes Wort“; das Mischmodell wägt beide Lesarten gegeneinander ab. Bei sh ist „sh-Wort“ offenbar schon gut erklärt.

## T3: Hängt die senkrechte Vermeidung am Zusatz?

Markiert = Posterior Zusatz > 0,5 (951 von 4.146 lesbaren Erstwörtern). O/E „gleiches Erstzeichen wie Vorzeile“ (Null Seite × Position):

| Gruppe | Paare | O/E | O/E mit Null in Markier-Klasse |
|---|---|---|---|
| beide unmarkiert | 1.199 | 0,51 | 0,48 |
| gemischt | 656 | 0,40 | 0,51 |
| beide markiert | 108 | **1,29** | 0,83 |

D = O/E(uu) − O/E(mm) = −0,78; Null (Markierung in Seite × Anfangszeichen permutiert) Mittel −0,47 → p 0,99. Positiv 2 (Zusatz f = 0,20, meidet das Zeichen der Vorzeile) schlägt nur in **17 %** an (D im Median 0,84, p im Median 0,038): Mit 2.000 Permutationen in Seite × Anfangszeichen ist der Test zu schwach.

**Urteil T3: nicht bestätigt, formal nicht entscheidbar** (Regel 4). Inhaltlich weist der Befund in die **Gegenrichtung**: Zwei Zusatz-Zeilen übereinander meiden einander nicht (O/E 1,29 bzw. 0,83), die Vermeidung steckt bei den gewöhnlichen Erstwörtern. Das passt schlecht zu „Marker mit Abstimmung“ und besser zu einer Wahl des ganzen Erstworts mit Blick auf den Rand darüber. Vorsicht: nur 108 Paare beide markiert.

## T4: Richtung (Zählung oder Abwechslung?)

Prüfgröße S = Σ (N_ab − N_ba)² / (N_ab + N_ba) über alle Zeichenpaare, 1.963 Mitte-Paare. S = **148,5**, Null (Absatz je mit ½ umgedreht, 2.000) Mittel 70,3, 99,5 % 97,0 → **p < 0,0005**. Positiv 3 (Reihung): 100 % Treffer.

Stärkste Asymmetrien: d→q 104 / 56, o→q 104 / 59, q→y 57 / 29, q→ch 48 / 24, d→t 45 / 22, y→d 81 / 49, o→s 27 / 11, q→sh 44 / 25.

**Urteil T4: gerichtete Folge bestätigt.**

**Erkundung (nicht vorregistriert):**
- Drift im Absatz: In Absatz-Zeile 2 beginnen nur 7,6 % mit q, später 16–22 %; d und o sind in Zeile 2 häufiger. Das erzeugt allein schon etwas Richtung. Null, die die Drift erhält (Erstzeichen in Sprache × Abschnitt × Zeilennummer bzw. Seite × Zeilennummer permutiert): S-Mittel 84 bzw. 91, 99,5 % 110 bzw. 118 → beobachtet 148, p < 0,0005. Ohne Absatz-Zeile 2 als Vorzeile: S 127 gegen Null 68 (p < 0,0005). Die Richtung ist also **mehr als Drift**.
- Gruppenkreis (Gruppen nach Ansicht gebildet: A = {d, o}, Q = {q}, Y = {y, ch, sh}): A→Q 208 / Q→A 115, Q→Y 149 / Y→Q 78, Y→A 213 / A→Y 169. Ein Kreislauf A → Q → Y → A. In jeder Hand: Hand 1 (A) 101/52, 65/34, 118/90; Hand 2 (B) 80/51, 63/31, 49/33; Hand 3 (B) 17/9, 12/7, 34/30.
- Transinformation Erstzeichen ~ Zeilennummer: 0,079 bit gegen Null 0,042, p < 0,0005 (das ist die Drift oben).
- Dreierfolgen: I(a;c|b) = 0,472 bit gegen Markov-1-Ersatz 0,378 ± 0,021, p 0,001. Es gibt also Abhängigkeit über zwei Zeilen hinweg, die Markov-1 nicht erklärt. Vorbehalt: Markov-1-Ersatz enthält keine Drift.

Bedeutung: Eine reine „Abwechslung fürs Auge“ wäre symmetrisch. Gefunden ist eine bevorzugte Laufrichtung. Das ist keine feste Zählung (Wiederholungen und Störungen sind häufig), eher eine weiche Rotation zwischen drei Anfangsgruppen.

## T2 (Erkundung): Sieht die Zeile nach dem Abtrennen normaler aus?

Markierte Erstwörter: 426 von 1.972 (21,6 %). Referenz Binnenwörter: Länge 4,94 EVA-Buchstaben, Überraschung 2,21 bit/Zeichen, Anomalie-Rate 28,1 %.

| Maß | Erstwort vorher → nachher | Pos. 3, gleiche Prozedur | Umbruch (50×), gleiche Prozedur |
|---|---|---|---|
| Länge markierter Wörter | 6,00 → **4,98** | 5,81 → 4,52 | 5,84 → 4,58 |
| Überraschung (bit/Zeichen) | 3,25 → **2,18** | 3,67 → 2,61 | 4,78 → 3,04 |
| JSD Anlaut gegen Binnen (bit) | 0,163 → **0,094** | 0,008 → 0,007 | 0,007 → 0,007 |
| Anomalie-Rate alle Erstwörter | 48,0 % → **33,1 %** (−15, KI −17 bis −13) | 29,6 % → 27,3 % (−2) | 32,0 % → 31,2 % (−1) |
| Timm: Wort 2 Teilstück von Wort 1, alle | 3,7 % → 3,3 % | 2,1 % → 2,0 % | 2,1 % → 2,1 % |
| dito, nur markierte | 3,1 % → 1,2 % | 2,8 % → 1,4 % | 2,6 % → 1,4 % |

Lesart: Nach dem Abtrennen haben die markierten Erstwörter genau Binnenlänge und Binnen-Überraschung; bei den Kontrollen bleibt der Rest kürzer bzw. auffälliger. Die Anlaut-Abweichung der Zeilenanfänge sinkt um gut 40 %, der Rest bleibt (q-reiche, unmarkierte Anfänge). JoJo_Josts Anomalie-Effekt ist mit Kontrolle nachgebaut (−15 statt −1 bis −2 Punkte). **Timms Zweitwort-Effekt** (3,7 % gegen 2,1 %) hängt **nicht** am Zusatzzeichen: Das Abtrennen senkt ihn kaum mehr als in den Kontrollen.

## Abgleich mit veröffentlichten Arbeiten

- Timm 2014/2016: Die Zusatz-These (68 % y/o/d/s) ist bestätigt und jetzt mit Null und Kontrolle beziffert: ~20 % der Mitte-Zeilenanfänge, Träger y, o, d, t, s. Timms Zweitwort-Effekt ist ein eigener, davon unabhängiger Effekt.
- JoJo_Jost (voynich.ninja 5644): Anomalie-Senkung nachgebaut, mit Kontrollen (−15 gegen −1/−2 Punkte).
- Nicht gefunden (öffentlich lesbar): Schätzung des Zusatz-Anteils mit Null, Trennung Zusatz ↔ senkrechte Vermeidung, Richtungstest der Erstzeichenfolge.
- **Nachtrag 24.11. spät:** Der „Vertical Impact Effect“ ist gefunden: tavie, Voynich Day 2024, Zusammenfassung voynich.ninja tid 4343 (08.08.2024). Senkrechte Vermeidung (o-o, q-q) und Paarvorlieben (q-ch, q-sh, y-o, d-q) sind dort seit 2024 beschrieben, ohne Nullmodell und ohne Richtungstest. Siehe `PLAN3_KREIS.md`, `ERGEBNIS3_KREIS.md`.

## Deutung

1. Das **Zusatzzeichen ist real** (y, o, d, t, s vor einem gewöhnlichen Wort), aber es ist **nicht der Träger** der senkrechten Vermeidung.
2. Die senkrechte Vermeidung und die gerichtete Rotation betreffen das Erstzeichen der **gewöhnlichen** Erstwörter mindestens genauso. Zwei Mechanismen am linken Rand also: (a) gelegentlich ein vorgesetztes Zeichen, (b) eine Auswahl des Zeilenanfangs, die vom Rand darüber abhängt und eine Vorzugsrichtung hat (d/o → q → y/ch/sh → d/o).
3. Eine strenge Zählung ist das nicht (zu viel Wiederholung und Störung). Eine weiche Rotation, wie man sie von einer Schreibregel oder einer Tabelle mit Zeilenwechsel erwarten könnte, bleibt offen.

## Offene Punkte

- Gruppenkreis A → Q → Y → A ist nachträglich gefunden. Nächster Schritt wäre ein eigener vorregistrierter Test (z. B. an Hand 1 festlegen, an Hand 2/3 prüfen).
- T3 mit stärkerem Test wiederholen (Positiv 2 nur 17 %), etwa mit Null in Seite × Anfangszeichengruppe.
- Bildprüfung §10 (Abstand des Zusatzzeichens) braucht zwei menschliche Kodierer.
