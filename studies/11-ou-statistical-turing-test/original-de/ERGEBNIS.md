# Ou-Prüfstand nachgerechnet (29.11.2026)

Gegenstand: Ou, Y. (2026), „A Statistical Turing Test for the Voynich Manuscript", Research Square, doi 10.21203/rs.3.rs-9755825/v1 (Preprint, nicht begutachtet). Volltext gelesen (`../recherche/o.pdf`), Code geklont: github.com/yangou2012/voynich_stt (öffentlich; `shared/corpus_utils.py` fehlt). Skripte `skripte/`, Daten `daten/`. 30 Läufe je Modell, Saaten wie bei Ou.

## Kurzfassung
1. **Ous Ergebnis ist repliziert.** Korpus auf 1 Token genau getroffen, Basiswerte M1–M6 exakt, alle 18 Modelle mit fast identischen Pass-Zahlen und Profilabständen.
2. **Der Prüfstand hat Konstruktionsfehler.** Die „Zipf-Anomalie" (Ous Hauptbefund) ist ein Schätzartefakt, M8 ist im Code wirkungslos, L7 ist kein GPT-2 small, sondern ein winziges, kaum trainiertes Modell, L2 ist kein Cardan-Gitter.
3. **Mit Ous eigener Paper-Definition von M1 (Ränge 1–500) und korrekter M8-Basis besteht L8b alle 8 Kennzahlen.** Die Schlagzeile „kein Modell schafft 8/8" hängt an den Fehlern.
4. **Unsere Modelle (D, D2, E, F, G, G je Currier, D je Abschnitt) schaffen nur 0–2/8.** Sie scheitern an Wortlängen, Zeichenentropie (= bekannte Starrheitslücke) und haben kein Currier-Signal. Der Prüfstand ist für sie trotz seiner Fehler aussagekräftig, weil sie an den intakten Kennzahlen scheitern.

## 1. Replikation
- **Korpus:** IT2a-n.txt (voynich.nu, Version 2a 25.06.2025). Ous Zahl 36.375 Tokens / 8.474 Typen entsteht nur, wenn `<->` (Lücke für Bild) **gelöscht** statt als Wortgrenze gelesen wird und `?` aus Wörtern gestrichen wird: 36.374 / 8.473, Mittel 5,248 Zeichen, längstes „Wort" 54 Zeichen (Ou-Tabelle: auch 54). Ous Korpus enthält also über Bildlücken verklebte Kunstwörter. Saubere Lesart (`<->` = Grenze): 36.988 / 8.007.
- **Basiswerte (Ou-Parser):** Steigung −0,8667 (Ou −0,867), R² 0,9021 (0,902), H1char 2,1618 (2,162), H1word 4,2263 (4,226), STTR 0,54989 (0,5499), nPMI 0,15217 (0,152). Exakt.
- **Modelle (Tab. 4 bei Ou, rechts unsere 30 Läufe):**

| Modell | Ou Pass / D | nachgerechnet Pass / D | durchgefallen (nachger.) |
|---|---|---|---|
| L0 Gleichverteilung | 2/8 · 7,58 | 2/8 · 7,55 | M1–M6 |
| L1 Unigramm | 3/8 · 1,78 | 3/8 · 1,75 | M1 M3 M4 M6 M7 |
| L2 „Cardan" | 1/8 · 8,03 | 1/8 · 8,00 | M1–M7 |
| L3 Zeichen-Markov O1 | 3/8 · 2,79 | 3/8 · 2,76 | M1 M3 M4 M5 M6 |
| L3 O2 | 3/8 · 1,40 | 3/8 · 1,37 | M3–M7 |
| L3 O3 | 3/8 · 1,15 | 3/8 · 1,12 | M3–M7 |
| L3 O4 | 3/8 · 1,07 | 3/8 · 1,04 | M3–M7 |
| L3 O5 | 3/8 · 1,10 | 3/8 · 1,07 | M1 M3 M4 M6 M7 |
| L4 Wort-Markov O1 | 3/8 · 2,23 | 3/8 · 2,19 | M1 M3 M4 M6 M7 |
| L4 O2 | 3/8 · 2,41 | 3/8 · 2,46 | M1 M3 M4 M6 M7 |
| L4 O3 | 3/8 · 3,59 | 3/8 · 3,71 | M2 M3 M4 M6 M7 |
| L5 HMM | 0/8 · 8,84 | 1/8 · 9,36 | M1–M7 |
| L8 Abschnitts-Bigramm | 5/8 · 2,65 | 5/8 · 2,57 | M1 M3 M6 |
| **L8b interpoliert** | **7/8 · 1,25** | **7/8 · 1,30** | **nur M1** |
| L8c gleich große Blöcke | 2/8 · 2,20 | 3/8 · 1,89 | M1 M3 M5 M6 M7 |
| L8d geglättet | 3/8 · 1,61 | 3/8 · 1,67 | M1 M3 M4 M5 M6 |
| L6 LSTM (4 statt 15 Epochen) | 1/8 · 2,56 | 1/8 · 2,42 | M1–M7 |
| L7 „GPT-2" (decode repariert) | 1/8 · 5,73 | 1/8 · 6,07 | M1–M7 |
| L7 laut Code mit heutigem `transformers` (= Unigramm-Auffüllung) | – | 3/8 · 1,75 | wie L1 |

Alle 18 Modelle repliziert. LSTM: Steigung −1,098 (Ou −1,113), H1char 1,902 (1,910), STTR 0,442 (0,448). L7 repariert: Steigung −0,416 (Ou −0,427), H1char 3,02 (2,94), STTR 0,760 (0,740).

Kleine Abweichung bei L8c/L5: eigene Zuordnung $I → 5 Abschnitte (Ou nennt keine; seine Abschnittsgrößen 9.586/4.548/7.152/3.941/11.148 sind nicht reproduzierbar).

## 2. Fehler im Prüfstand
**Paper und Code weichen ab:** M1-Fit im Code über alle Ränge (Paper: 1–500); M2/M3 im Code ±0,10 (Paper: KS-Test); STTR mit überlappenden Fenstern (Paper: nicht überlappend); LSTM 15 Epochen/Dropout 0,2 (Paper 50/0,3); L7 6 Schichten × 256, 4,9 Mio. Parameter, von null trainiert (Paper: GPT-2 small, 117 Mio., feinjustiert).

**a) Zipf-Anomalie = Schätzartefakt** (`p1_zipf_artefakt.py`). Beim Fit über alle Ränge dominieren Tausende Hapax-Punkte. Wer aus der Häufigkeitsverteilung neu zieht, verliert Hapaxe, der Schwanz wird kürzer, die Steigung steiler. Das gilt für jeden Text:

| Text (N = 36.374) | Steigung alle Ränge: Text → Unigramm-Ziehung | Ränge 1–500: Text → Ziehung |
|---|---|---|
| Voynich (Ou-Parser) | −0,867 → −0,988 (Δ −0,12) | −0,914 → −0,902 (+0,01) |
| Voynich sauber | −0,903 → −1,013 (Δ −0,11) | −0,910 → −0,899 (+0,01) |
| Bibel Latein | −0,863 → −0,941 (Δ −0,08) | −0,867 → −0,851 (+0,02) |
| Bibel Hebräisch | −0,758 → −0,841 (Δ −0,08) | −0,762 → −0,749 (+0,01) |
| Bibel Italienisch | −1,017 → −1,079 (Δ −0,06) | −0,992 → −0,977 (+0,01) |
| Bibel Deutsch | −1,129 → −1,163 (Δ −0,03) | −1,006 → −0,992 (+0,01) |

Die Lücke wächst mit dem Hapax-Anteil, Voynich hat den höchsten (Ou-Parser: verklebte Wörter erhöhen ihn zusätzlich). Ous „Anti-Konzentrationsmechanismus" ist damit nicht belegt. Nebenbei: Bibel-Latein hat dieselbe Steigung wie Voynich (−0,863 vs −0,867), Hebräisch ist flacher; „flacher als jede Sprache" gilt nur für Ous zwei Kontrolltexte.

**b) M8 (Currier) ist wirkungslos.** Ous Basis 62,1 % ist nicht reproduzierbar; derselbe Klassifikator (TF-IDF + logistische Regression, 5-fach) trennt A/B-Folios zu 95,1 % (nur bekannte A/B: 96,4 %). Im Code wird synthetischer Text in Stücke geschnitten, die vorderen bekommen Etikett A, die hinteren B, und nur ein **einseitiger** Abfall von < 5 Punkten gegenüber 62 % wird verlangt. Ein stationäres Modell landet bei der Mehrheitsquote (~63 %) und besteht. Deshalb bestehen bei Ou fast alle Modelle M8. Mit korrekter Basis 95 % bestehen nur L5, L8, L8b, L8d.

**c) M7 nur halb tauglich.** Ous veröffentlichte Bezugsmatrix ist die Gleich-Block-Matrix (Abstand zu unserer 0,0001), also konsistent. Zufällig gemischter Voynich-Text fällt durch (MAD 0,084): M7 erkennt Drift bei gleichem Wortschatz. Aber Gleichverteilung L0 und Zeichen-Markov O1 bestehen, weil ihre JS-Werte zufällig ähnlich hoch liegen. Ous Satz „jeder stationäre Generator fällt bei M7 durch" widerspricht seiner eigenen Tabelle (L0 besteht).

**d) L7 ist kein GPT-2 small.** Code: 6 Schichten × 256, 4,9 Mio. Parameter, von null trainiert, 10 Epochen à 14 Schritte = 140 Optimierungsschritte. Das Modell lernt kaum etwas (H1char 3,0 statt 2,16: fast Buchstabensalat); „mehr Parameter helfen nicht" ist damit nicht gezeigt. Zusätzlich: Mit heutigem `transformers` (5.24) setzt `tokenizer.decode()` zwischen jedes Zeichen ein Leerzeichen (Probe `'f a c h y s   y k a l'`), der Code findet 0 Wörter und füllt mit `random.choices(Voynich-Wörter)` auf (= Unigramm, 3/8). Mit repariertem decode treffen wir Ous veröffentlichte L7-Werte; Ou hatte also vermutlich eine Bibliotheksversion ohne diesen Effekt. Der Code ist so nicht stabil reproduzierbar.

**e) L2 ist kein Cardan-Gitter.** Code: 1–3 zufällige Stücke aus den 200 häufigsten 2–4-Gramm verkettet. Die im Paper beschriebene 36×18-Tafel mit 6×3-Gitter gibt es im Code nicht. „Rugg quantitativ widerlegt" ist damit nicht gedeckt.

**f) Folge: L8b schafft 8/8.** Mit M1 nach Paper-Definition (1–500) und M8 mit korrekter Basis: L8b 8/8, L8 6/8, L8d 4/8, alle übrigen ≤ 3/8. Im sauberen ZL-Setting (s. u.) dasselbe: L8b besteht mit M1-500 und Gleich-Block-M7 ebenfalls alle 8. L8b zieht aber nur echte Voynich-Wörter je Abschnitt (Ou räumt das ein); 8/8 heißt also „Wortschatz je Abschnitt + halbe Bigramme reichen für diese 8 Kennzahlen", nicht „Entstehung erklärt".

## 3. Unsere Generatoren dagegen
Kopf-an-Kopf-Setting: ZL 3b, Fließtext-Loci, `<->` = Wortgrenze (so sind D–G kalibriert), 34.560 Tokens. Ous Modelle hier neu trainiert (`b1_zl_sauber.json`), unsere aus `kanalsuche/skripte/basis.py` (`b2_unsere.json`). Tokens < 2 Zeichen verworfen wie bei Ou.

| Modell | Pass | D | Steig. 1–500 (V −0,923) | H1char (V 2,084) | H1word (V 4,440) | STTR (V 0,515) | Längen KS-D | nPMI (V 0,147) | M7-Block | SD P(B) (V 0,272) |
|---|---|---|---|---|---|---|---|---|---|---|
| D | 1/8 | 3,66 | −0,883 | 2,447 | 3,235 | 0,536 | 0,166 | 0,213 | 0,099 | 0,087 |
| D2 | 2/8 | 3,82 | −0,870 | 2,467 | 3,126 | 0,587 | 0,171 | 0,157 | 0,104 | 0,086 |
| E | 1/8 | 2,51 | −0,992 | 2,363 | 3,893 | 0,513 | 0,177 | 0,122 | 0,038 | 0,084 |
| F | 2/8 | 2,84 | −1,108 | 2,096 | 4,562 | 0,410 | 0,222 | 0,086 | 0,097 | 0,078 |
| G (GPAR) | 1/8 | 2,72 | −0,951 | 2,327 | 4,015 | 0,511 | 0,204 | 0,063 | 0,047 | 0,074 |
| G je Currier (neu) | 0/8 | 2,61 | −0,961 | 2,322 | 4,070 | 0,494 | 0,183 | 0,077 | 0,047 | 0,081 |
| D je Abschnitt (neu) | 2/8 | 3,62 | −0,885 | 2,448 | 3,248 | 0,535 | 0,163 | 0,211 | 0,097 | 0,084 |
| zum Vergleich L8b | 6/8 | 0,63 | −0,914 | 2,082 | 4,495 | 0,512 | 0,004 | 0,131 | 0,037 | 0,260 |
| L3 Zeichen-Markov O4 | 2/8 | 1,87 | −0,922 | 2,083 | 4,595 | 0,564 | 0,016 | 0,107 | 0,098 | 0,077 |

Kein Lauf irgendeines Modells besteht alle 8 im selben Lauf.

Befunde:
- **Wortlängen (M5) fallen bei allen unseren Modellen durch** (KS-D 0,16–0,22, Voynich-Wörter liegen eng bei 4–6 Zeichen; D: 13 % Zweizeichenwörter statt 7 %, 5 % ≥ 12 Zeichen statt 0,1 %). Das stand so nie in unseren Abstandszielen. Neuer, klarer Mangel.
- **Zeichenentropie (M2) zu hoch** bei D/D2/E/G (2,32–2,47 statt 2,08) = die bekannte Starrheitslücke (h2/h1), hier in Ous Maß. F trifft M2, scheitert aber an Wortschatz (STTR 0,41).
- **Wortfolge-Entropie (M3) zu niedrig** bei D/D2 (3,1–3,2 statt 4,4): lokales Kopieren macht Folgewörter zu vorhersagbar. G/E nähern sich (3,9–4,1).
- **Kein Currier-Signal:** SD der vorhergesagten B-Wahrscheinlichkeit 0,07–0,09 statt 0,27 (L8b: 0,26). Selbst G je Currier (A-Seiten mit G_A-Parametern) bleibt flach; der Klassifikator nennt fast alles A (Anteil B 3–19 %). Die Parameter allein erzeugen keine A/B-Wortwahl; dafür bräuchte es eigene Bausteine je Sprache (vgl. G_B, ERGEBNIS9).
- **Positiv:** Mit Ränge-1–500-Steigung bestehen D, D2, E, G, G je Currier, D je Abschnitt M1 (F nicht). Unsere Modelle erzeugen neue Wörter, ihr Zipf-Kopf passt.
- Gegen Ous beste Modelle verlieren unsere klar. Ous Prüfstand misst aber andere Dinge als unsere Abstandsziele (Randkopplung, Einzelformen, lokales Kopieren), die Ous Modelle nie erfüllen (L8b kopiert nicht lokal). Beide Prüfstände zusammen: Kein bekanntes Modell schafft beides.

## 4. Offen / nicht gemacht
- LSTM nur 4 statt 15 Epochen (CPU 18 Min./Epoche); Werte trotzdem nah an Ou, Trainingsverlust schon nach 3 Epochen 0,69 nats/Zeichen (Auswendiglernen).
- Paper-KS-Variante von M2/M3 nicht gerechnet (nicht sinnvoll definiert: KS von 30 Werten gegen einen einzigen Voynich-Wert).
- Nächster Schritt mit Nutzen: Wortlängen-Fix für D/G (Bausteinzahl je Wort an Voynich anpassen) und Currier-eigene Bausteine, dann beide Prüfstände zusammen.
