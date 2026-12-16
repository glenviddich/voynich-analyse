# chol chol auf Kräuterseiten – Ergebnis (24.11.2026)

## Kurzfassung
1. **Doppelung ist mehr als Häufigkeit (S1 ja):** 32 Doppelungen der chol-Familie auf 95 Kräuter-A-Seiten gegen 10,4 erwartet (Faktor 3,1, p < 0,001), nur in der Zeile, nicht senkrecht. **Aber** die Negativkontrolle schlägt an: Ein reiner Kopiergenerator (Modell D) erreicht Faktor ≥ 1,5 in 65 % der Läufe. Nach Plan ist die Doppelung damit als lokales Kopieren erklärbar. Voynich (3,1) liegt allerdings über allen 100 D-Läufen (max. 2,4).
2. **Kein Bildbezug der Doppelung (S2):** Gesamt-p 0,60. Für „fremdartige Wurzel“ ist das ein **Nein** (Nachweis bei Ratenverhältnis 3 zu 87 %). Für „mehrere Blatttypen“ und „Blüte/Frucht“ **nicht entscheidbar** (Nachweisgrenze schlechter als 5, nur Erkundung).
3. **Alter Wurzel-Befund bestätigt (S3):** chol-Familie auf Seiten mit fremdartiger Wurzel 5,9 statt 8,6 je 100 Wörter (−32 %), einseitig p = 0,0028 bei Permutation innerhalb der Lage, Currier A, 82 Konsens-Seiten. Schwelle 0,005 unterschritten. Positivkontrolle: 100 % Nachweis schon bei 20 % Absenkung. Vorbehalt: dieselben Seiten wie früher, neue Bildkodierung (zwei Claude-Kodierer), keine neuen Seiten.


Plan: `PLAN.md` (unverändert abgearbeitet). Skripte `skripte/`, Daten `daten/`. Seed 20261124. Text ZL 3b, Gegenprobe IT2a (Takahashi; RF1b auf voynich.nu nicht unter `RF1b-n.txt` erreichbar, 404). Altes Repo `glenviddich/voynich-analyse` war lesbar (öffentlich).

## S0 Bestand (`s0_bestand.py`, `daten/doppelungen.csv`, `daten/s0.json`)
- Alle Fließtext-Doppelungen der chol-Familie (gleiches Wort direkt hintereinander, beide Wörter sauber): 44, davon 1 über Zeichnungslücke (f93v), 0 mit Komma. **Hauptmaß: 43 Ereignisse auf 31 Seiten.**
- Exakt chol chol: 24 (Plan: 24 ✓), sauber 23; auf Kräuter-A 19 (Plan 20 ± 2 ✓).
- Nach Wort: chol 23, chor 7, shol 6, shor 3, cheol 2, sheol 2.
- Abschnitt: Kräuter A 32, Pharma A 4, Sterne B 5, Text A 1, Tierkreis 1. **Alle 32 Kräuter-Fälle in Currier A.**
- IT2a bestätigt 37 von 43.
- Abbruchregel 1 (< 15) greift nicht.

## S1 Doppelung gegen Häufigkeit (`s1_haeufigkeit.py`, `daten/s1.json`)
95 Kräuter-A-Seiten, 8.030 Wörter, Null = Wörter innerhalb der Seite neu auf die Plätze verteilt, 5.000 Permutationen.

| Wortklasse | Zeile beob/erw | Verh. | p | senkrecht beob/erw | Verh. | p |
|---|---|---|---|---|---|---|
| chol-Familie | 32 / 10,4 | **3,07** | 0,0002 | 14 / 11,8 | 1,19 | 0,29 |
| chol allein | 19 / 5,4 | 3,54 | 0,0002 | 8 / 6,1 | 1,32 | 0,26 |
| chor allein | 6 / 2,3 | 2,58 | 0,028 | 1 / 2,6 | 0,38 | 0,93 |
| daiin | 6 / 17,5 | 0,34 | 1,00 | 24 / 20,0 | 1,20 | 0,20 |
| weites Maß (Familie, Editabstand ≤ 1) | 73 / 31,9 | 2,29 | 0,0002 | – | – | – |

(p = 0,0002 ist die Untergrenze 1/5001.) **Schwelle erreicht (≥ 1,5 und p < 0,005): Die Doppelung ist mehr als die chol-Dichte der Seite.** Nur in der Zeile, nicht senkrecht. daiin meidet die Doppelung (Anschlussregel). Überschuss E je Seite in `s1.json`.

Lesart „weites Maß“: zwei Familienwörter mit Editabstand ≤ 1 direkt hintereinander (z. B. chol chor), Trenner Punkt oder Komma.

### Negativkontrolle Modell D (`s1d_negkontrolle.py`, `daten/s1d_negkontrolle.json`)
D (kanalsuche/basis.GenD, q 0,8, mut 0,8, K 10) auf die Zeilenstruktur der 95 Seiten gelegt; „Familie“ = D-Typen auf denselben Häufigkeitsrängen wie die 8 chol-Formen (Ränge 1, 2, 5, 12, 42, 45, 74, 96). 100 Läufe, je 300 Permutationen.
- Verhältnis ≥ 1,5 in **65 %** der Läufe (zulässig 5 %), mit zusätzlich p < 0,005 in 43 %. Median 1,65, 95-%-Quantil 2,15, Maximum 2,39.
- **Plan-Regel greift: Ein reiner Kopiergenerator erreicht die Schwelle 1,5 regelmäßig. Die Doppelung ist damit als lokales Kopieren erklärbar.** Die Schwelle 1,5 trennt nicht zwischen „Kopieren“ und „eigener Vorgang“.
- Nebenbefund ohne Urteil: Voynich (3,07) liegt über allen 100 D-Läufen. D kopiert also weniger eng als Voynich bei diesen Wörtern; das passt zu ERGEBNIS2 der Kanalsuche (Voynich kopiert vor allem häufige Kernwörter).

## Bildmerkmale und Zulassung (`z_zulassung.py`, `daten/merkmale.json`)
Zweitkodierung B: blinder Claude-Kodierer (Subagent, nur Bilder Yale IIIF 1000 px, ohne Text und ohne Erstkodierung), 123 Seiten, `daten/bildkodierung_B.csv`, SHA-256 `3be20985…ae479` (`bildkodierung_B.sha256`). 50 Bilder kamen beim ersten Laden als HTTP-500-Fehlerseiten an und wurden neu geladen und nachkodiert. f94v/f95r1/f95r2 sind ein Faltblatt (alle UNSICHER). Zusatzmerkmal `staengel` (0 einfach / 1 verzweigt) für Merkmal 7.

| Merkmal | Maß | Wert | zugelassen | Konsens-Seiten |
|---|---|---|---|---|
| 1 Wurzel fremdartig (=2) | κ | 0,81 | ja | 112 (A 46 / B 51 ja) |
| 2 Wurzel deutlich (≥1) | κ | 0,49 | nein (fast alle Seiten ja: 122/120) | – |
| 3 mehrere Blatttypen | κ | 0,63 | ja | 114 (13/14 ja) |
| 4 Blüte/Frucht | κ | 0,94 | ja | 122 (115/114 ja, fast konstant) |
| 5 Bildteile (Rang) | Spearman | 0,76 | ja | Mittel der Ränge |
| 6 Komplexität Brindley gegen teile | Spearman | 0,18 (n 72) | nein | – |
| 7 Stängel verzweigt Brindley gegen B | κ | 0,21 (n 69) | nein | – |

Vorbehalt: A und B sind beide Claude. Die hohen κ-Werte können zum Teil gemeinsame Sehgewohnheit desselben Modells sein. Brindleys Bildmodell stimmt mit uns praktisch nicht überein (0,18 / 0,21), wie Brindley selbst für Wurzelmerkmale warnt.

## S2 Überschuss-Doppelung gegen Pflanzentyp (`s2s3.py`, `daten/s2s3.json`)
91 Kräuter-A-Seiten mit mindestens einem Merkmal. Überschuss E je Seite aus S1. Null: Merkmalszeilen innerhalb der Lage vertauscht, 5.000 Permutationen, Prüfgröße max |z|.

| Merkmal | z chol-Familie | p einzeln | z daiin | p daiin |
|---|---|---|---|---|
| Wurzel fremdartig | 0,03 | 0,97 | 1,81 | 0,06 |
| mehrere Blatttypen | 0,91 | 0,39 | −0,02 | 0,98 |
| Blüte/Frucht | 0,47 | 0,65 | 0,28 | 0,78 |
| Bildteile (Rang) | 1,21 | 0,25 | −0,07 | 0,94 |

**Gesamt-p 0,60 → nicht bestätigt.**

Positivkontrolle (eingepflanzte Doppelungen auf Merkmalsseiten, 200 Läufe × 1.000 Permutationen, Nachweis = Gesamt-p < 0,005):

| Merkmal | Verhältnis 2 | 3 | 5 |
|---|---|---|---|
| Wurzel fremdartig | 6,5 % | **86,5 %** | 100 % |
| mehrere Blatttypen | 2,5 % | 14,5 % | 58,5 % |
| Blüte/Frucht | 0 % | 1,5 % | 71,5 % |

Urteil nach Plan: **Wurzel: Nein** (ein Effekt ab Ratenverhältnis 3 wäre zu 87 % gefunden worden). **Blatttypen, Blüte: nicht entscheidbar wegen zu weniger Ereignisse** (Nachweisgrenze schlechter als 5, Abbruchregel 4: nur Erkundung). Bildteile ist ein Rangmerkmal, dafür war keine Positivkontrolle vorgesehen.

Erkundung weites Maß (`e_weit_s2.py`): Gesamt-p 0,79, ebenfalls nichts.

## S3 Dritte und letzte Prüfung chol ↔ Wurzel (`s2s3.py`)
Merkmal „Wurzel fremdartig“ (zugelassen, κ 0,81), Konsens-Seiten, nur Currier A Kräuter, Anteil der 8 chol-Formen an allen Wörtern je Seite, einseitig, innerhalb Lage, 5.000 Permutationen.

- 82 Seiten, davon 30 mit fremdartiger Wurzel: **5,87 gegen 8,63 je 100 Wörter, Differenz −2,76, p = 0,0028.**
- Positivkontrolle (Absenkung um 20/30/40 %, 200 Läufe): 100 / 100 / 100 % Nachweis.
- **Urteil nach Schlussregel: p < 0,005 in alter Richtung → Befund bestätigt.**

Einordnung (Erkundung, `e_s3_sens.py`, ändert das Urteil nicht):

| Kodierung | Seiten | Wurzel | je 100 Wurzel / Rest | p |
|---|---|---|---|---|
| Konsens A+B (Hauptlauf) | 82 | 30 | 5,87 / 8,63 | 0,0028 |
| nur A (pflanzen/bildkodierung.csv) | 91 | 32 | 5,69 / 8,44 | 0,0016 |
| nur B (blinde Zweitkodierung) | 91 | 37 | 6,09 / 8,42 | 0,0066 |
| Claude Okt. „Wurzel betont“ (altes Repo) | 85 | 42 | 6,56 / 8,69 | 0,028 |
| Kimi „Wurzel betont“ (altes Repo) | 85 | 54 | 6,83 / 9,04 | 0,036 |

Die enger gefasste Definition „fremdartig“ trennt schärfer als das alte „betont“. Vorbehalte: (1) Es sind dieselben Seiten wie im alten Test, also keine Replikation an neuen Seiten, sondern eine neue, zuverlässigere Bildkodierung (κ 0,81 statt 0,57). (2) Beide neuen Kodierer sind Claude; ein menschlicher Bewerter fehlt weiterhin. (3) Brindleys unabhängiges Bildmodell stimmt mit uns nicht überein und taugt nicht als Gegenprobe.

## Erkundung (`e_erkundung.py`, `daten/erkundung.json`)
- Lage: mittlere relative Zeilenposition 0,48, nur 2 am Zeilenanfang, 1 am Ende. Über alle Absatzzeilen verteilt.
- Dreifachfolgen: 2 (f8v.8 chol chol chol, f47r.7 chol chol chol). Nach der Doppelung folgt am häufigsten daiin (4×).
- Bögen: 11 der 32 Kräuter-Doppelungen liegen auf dem stabilen Bogenpaar f1+f8 ↔ f42+f47 (9,7 % der Wörter). Dort sind aber auch 3,1 erwartet (hohe chol-Dichte); Überschussfaktor 3,6 gegen 2,9 im Rest. Kein eigener Effekt erkennbar.
- chol-Dichte je 100 Wörter: Blatttypen 1 / ≥ 2: 7,3 / 8,5; Blüte 0 / 1: 11,9 / 7,0 (nur 7 Seiten ohne Blüte); Bildteile Spearman −0,09.

## Urteile auf einen Blick
| Test | Urteil |
|---|---|
| S0 | 43 saubere Ereignisse, weiter |
| S1 | eigener Vorgang über Seitendichte hinaus (3,1), aber durch lokales Kopieren erklärbar (D-Kontrolle) |
| S2 Wurzel | Nein (Nachweisgrenze Verhältnis 3) |
| S2 Blatt, Blüte | nicht entscheidbar (Nachweisgrenze > 5) |
| S3 chol ↔ Wurzel | bestätigt, p 0,0028 |
