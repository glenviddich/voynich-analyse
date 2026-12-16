# Folgetests zur Chunaev-Messung (16.12.2026)

Denis: „alle 3“. Grundlage ERGEBNIS.md (Nachbau, geeicht). Skripte: zr.py (Test 1), hom.py (Test 3), genh.py + h_suche.py + ou_h.py (Test 2). Daten: daten/t1_*, t2_*, t3_*.

## Test 1: Woher kommt der Zeilenrand-Effekt?
Kopiermasse je Token aus dem Voynich-Fit, Zeilenrand minus Mitte.
- **Nach Worthäufigkeit geschichtet** (1×, 2–3×, 4–10×, 11–50×, >50×): Zeilenanfang (ohne Absatzanfang) roh −0,106 → **innerhalb der Klassen −0,011**. Zeilenende roh −0,152 → **−0,054**. Am Zeilenanfang stehen doppelt so viele Hapax (21 % vs 11 % in der Mitte) und weniger Allerweltswörter (32 % vs 50 % >50×).
- Absatz-Erstwörter: −0,40 (49 % Hapax, 29 % beginnen mit p).
- Zeilenanfang-Wörter, deren Rest nach dem ersten Glyph ein häufiges Binnenwort ist: +0,045 (kein Defizit). Das Defizit sitzt in den übrigen (−0,42; 53 % Hapax, oft Galgen t/p im Wort oder Einzelglyph y/o/s als eigenes Token).
- Zusatzglyph abschneiden (alle Zeilenanfänge mit „Glyph + häufiges Binnenwort“): −0,128 → −0,087, Kontrolle (gleich viele Binnenwörter beschnitten) ändert nichts. Endglyph am Zeilenende abschneiden: −0,152 → −0,137.
- Zeilenende: 15 % enden auf -m (Mitte 1 %), 23 % Hapax (Mitte 11 %). Rest −0,05 nach Häufigkeit, Herkunft offen.

**Fazit:** Chunaevs Zeilenrand-Effekt = seltene/eigene Wortformen am Zeilenrand. Unser Zusatzglyph erklärt einen Teil am Zeilenanfang (ca. ein Drittel), Rest = seltene, längere Formen. Stützt [[voynich-zeilenanfang]] mit unabhängigem Maß, aber nicht als alleinige Ursache.

## Test 3: Chiffren (Wortcode mit k Homophonen)
Naibbe-Code nicht ladbar (Zenodo sperrt automatischen Zugriff). Stattdessen: lat. Bibel (36.825 Wörter), jedes Lateinwort → k Voynich-Wortformen (rangtreu), je Vorkommen zufällig eine.

| k | Typen | exakt | Edit | ΔGewinn (lokal) |
|---|---|---|---|---|
| 1 | 7.885 | 0,517 | 0,211 | 1,18 |
| 2 | 10.200 | 0,409 | 0,234 | 1,01 |
| 4 | 12.843 | 0,302 | 0,250 | 0,82 |
| 8 | 15.646 | 0,205 | 0,228 | 0,52 |
| 16 | 18.657 | 0,129 | 0,204 | 0,40 |
| **Voynich** | **7.452** | **0,400** | **0,381** | **0,49** |

Voynichs schwache Lokalität erreicht ein Wortcode erst bei 8–16 Homophonen, dann aber mit doppeltem Wortschatz und halber exakter Kopiermasse. Kein k trifft alle drei. **Einfache und homophone Wortcodes fallen raus.** Naibbe (Buchstaben-Code, laut Chunaev Tab. 4): Mischungen erreichen seinen Gewinn oft (29–128/199) → praktisch keine Lokalität, also weniger als Voynich (0/199). Voynich liegt zwischen Sprache/Wortcode und Naibbe.

## Test 2: Modell H
Idee aus der Messung: Wortschatz wächst durch Abwandlung eines **global** gezogenen Worts (nicht aus dem Nahfenster), Wiederverwendung nach Häufigkeit, kurze **Abwandlungs-Echos** (Variante eines der letzten 10 Wörter, nie exakte Kopie), Anschlussregel wie D, Zusatzglyph am Zeilenanfang, Galgen am Absatzanfang, -m/seltene Formen am Zeilenende.
- Stufe 1 ohne Echos (30 Punkte): lokale ±1-Variantendichte fehlt (loc 1,0 statt 1,58). Voynich hat also **sehr kurze Abwandlungs-Echos, aber kaum exakte lokale Kopien**.
- H2 mit Echos (48 Punkte), beste 5 mit je 3 Saaten. Bester Punkt (v_near 0,2, p_new 0,5, m_mut 0,1, r_loc 0,05, L 500, k_cand 2, z 0,3, f_new 2, e_m 0,1):

| | exakt | Edit | Halbwertszeit | ΔGewinn | Zeilenanfang | Zeilenende | Chunaev-Abstand | 9er-Abstand |
|---|---|---|---|---|---|---|---|---|
| Voynich | 0,400 | 0,381 | 236 | 0,49 | −0,128 | −0,152 | 0 | 0 |
| **H** | 0,337 | 0,331 | 500 | **0,55** | **−0,107** | −0,044 | **10,7** | 10,8 |
| D | 0,453 | 0,230 | 42 | 3,05 | 0,00 | 0,00 | ~33 | 7,8 |
| G | 0,518 | 0,222 | 59 | 1,80 | 0,00 | 0,00 | ~27 | 10,6 |

(Chunaev-Abstand = Σ |Abw.|/Skala mit Skalen exakt 0,03, Edit 0,03, h 80, ΔGewinn 0,15, Rand je 0,04.)

- **Fortschritt:** H trifft Lokalität und Zeilenanfang, Edit fast. Chunaev-Abstand auf ein Drittel, alter Abstand gleich wie G.
- **Weiter offen:** Zeilenende (−0,04 statt −0,15; -m allein reicht nicht), Halbwertszeit (keine Abnahme, Voynich 236 → es fehlt eine langsame Drift des Wortschatzes über Seiten/Abschnitte), Starrheit h2/h1 0,64 statt 0,57 (wie alle Generatoren), Variantendichte 0,24 statt 0,15.
- **Ou (10 Läufe):** 1/8, D 3,32 (D–G 0–2/8, 2,5–3,8). Gleiche Lücken wie G: Wortlängen (KS 0,20), M2 Starrheit 2,42 statt 2,08, M7/M8 kein Abschnitts-/Currier-Signal (H hat keine Drift). Ou ist durch H nicht besser.

## Nächste Schritte (Vorschlag)
1. H + langsame Wortschatz-Drift je Abschnitt/Hand (sollte Halbwertszeit, M7, Currier bringen).
2. Zeilenende-Formen genauer ansehen (welche Typen, außer -m) und einbauen.
3. Starrheit bleibt die harte Nuss für alle Generatoren ([[voynich-starrheit]]).
