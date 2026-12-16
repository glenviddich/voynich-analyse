# Naibbe-Nachbau und Modell H3 mit Wortschatz-Drift (16.12.2026)

Quelle Naibbe: Greshko, Cryptologia 50(6) 2026, 573–609, doi 10.1080/01611194.2025.2566408 (CC BY, epub von Denis). Tabellen 1–4 → `skripte/naibbe_tabellen.json`, Verfahren → `skripte/naibbe.py`. Läufe `run_naibbe.py`, Daten `daten/t4_naibbe.json`. H3: `genh.py` (p_sec/p_rec), Suche `h_suche.py` (H_DRIFT=1), Ou `ou_h.py` (OUH_PAR), Daten `daten/t5_*`.

## Naibbe-Nachbau
- Klartext ohne Groß-/Kleinschreibung, Diakritika, Ziffern, Satzzeichen, Leerzeichen; 23 Buchstaben (j→i, k→c, w→u, unsere Festlegung, das Paper nennt die Zuordnung in den gelesenen Teilen nicht).
- Standard-Aufteilung mit zwei Würfeln (47,2 % Unigramme / 52,8 % Bigramme), Tabelle je Buchstabe per Karte (52er: 20/8/8/8/4/4, 78er: 28/14/11/11/7/7), Unigramm → Wort, Bigramm → Präfix + Suffix, Bigramm gleich Unigramm-Wort → neu ziehen.
- Prüfung: Tabellenwerte aus Greshkos Beispiel stimmen (A Präfix β1 = <yt>, R Suffix β3 = <eeor>, M Unigramm α = <qokar>); ~4.470 Typen aus 20.000 Tokens (Paper: „often 4,500 or more“).

**Messung** (Bibel Latein + Italienisch, 52/78 Karten, je 2 Saaten, 36.825 Tokens):

| | exakt | Edit | Gewinn | Halbwertszeit | ΔGewinn (lokal) | 9er-Abstand |
|---|---|---|---|---|---|---|
| Voynich | 0,400 | 0,381 | 3,13 | 236 | **0,49** | 0 |
| Naibbe (8 Läufe) | 0,35–0,37 | 0,32–0,34 | 2,5–2,7 | 500 | **−0,03…0,07** | 16,9–18,0 |
| Chunaev Naibbe (Pliny) | 0,429 | 0,309 | 3,16 | 500 | Surrogate erreichen ihn 29–128/199 | – |

- Naibbe trifft Edit-Masse fast, hat aber **keine Nah-Wiederholung** (gemischt = original). Bestätigt Chunaevs Surrogat-Befund mit eigenem Nachbau.
- 9er-Abstand 17: verfehlt kurze Abwandlungs-Echos (loc 0,99 vs 1,58), **Randkopplung** (Wortende→Wortanfang 0,004 vs 0,143 bit) und Hapax (0,51 vs 0,70).
- **Aber:** Naibbe trifft die **Starrheit** h2/h1 (0,542 vs Voynich 0,569), die kein Generator von uns erreicht (alle 0,60–0,65). Und die Variantendichte (0,127 vs 0,151). Grund: feste Präfix-/Suffix-Tabellen nach Slot-Grammatik. → Hinweis für [[voynich-starrheit]]: Starrheit kommt aus einem festen, kleinen Affix-Inventar, nicht aus Kopieren.
- Voynich liegt bei der Nah-Wiederholung zwischen Naibbe (≈0) und Sprache/Wortcode (≥1,0). Eine Naibbe-artige Chiffre müsste zusätzlich kurze Echos und Randkopplung erzeugen (z. B. Wortwiederholung im Klartext + deterministische statt zufällige Aufteilung, wie Greshko 4.3 selbst andeutet).

## Modell H3 (H + Wortschatz-Drift)
Quelle für Wiederverwendung/Abwandlung: mit p_sec aus dem eigenen Abschnitt (Lage Q oder Hand H), mit p_rec aus den jüngsten L_rec Tokens, sonst global. 36 Zufallspunkte um den besten H-Punkt.
- Lage (Q) schlägt Hand (H) in allen besten Punkten.
- Bester 9er-Abstand 8,7–8,9 (H 10,8, D 7,8), Chunaev-Abstand 10,3–12 (H 10,7). Halbwertszeit bleibt 500 (Drift ist viel langsamer als Chunaevs Fenster 250, Voynich 236 kommt also von etwas anderem).

**Ou (10 Läufe):**

| Modell | bestanden | D | M2 Starrheit | Wortlängen KS | M7/M8 |
|---|---|---|---|---|---|
| Voynich | – | – | 2,08 | – | – |
| **H3a** (p_sec 0,9, p_rec 0,5, L_rec 3000, Lage) | **2/8** | **2,04** | 2,44 | 0,20 | nein |
| H3b (p_sec 0,6, p_rec 0,2, L_rec 1000) | 1/8 | 2,54 | 2,44 | 0,20 | nein |
| H (ohne Drift) | 1/8 | 3,32 | 2,42 | 0,20 | nein |
| D–G (29.11.) | 0–2/8 | 2,51–3,82 | 2,33–2,47 | 0,16–0,22 | nein |

H3a ist unser bester Generator auf Ous Prüfstand (kleinstes D). Besteht Zipf + M4. Ungelöst bleiben: Wortlängen, Starrheit, Abschnitts-/Currier-Signal (M7/M8), Zeilenende.

## Folgerungen
1. **Starrheit:** Naibbe zeigt den Weg, nämlich festes Affix-Inventar statt Glyph-Mutation. Nächster Modellschritt: H3 mit Wortbildung aus einer festen Präfix×Suffix-Tabelle (Slot-Grammatik) statt `fresh()`/`mutate_glyph`.
2. **Chiffren-Hypothese:** Naibbe in der veröffentlichten Form scheitert an Nah-Wiederholung und Randkopplung. Für eine Kritik bzw. einen Ninja-Beitrag geeignet (eigener Nachbau + Chunaev unabhängig).
3. Currier/Abschnitte: Drift über Lagen reicht nicht. Voynich braucht echte Unterschiede im Glyph-Inventar je Sprache (A/B), nicht nur andere Wortauswahl.
