# Modell H4: H3 mit fester Präfix×Suffix-Tabelle (16.12.2026)

Frage: Kommt Voynichs Starrheit (h2/h1 0,569) aus einem festen Affix-Inventar, wie bei Naibbe (0,542)? Und hält H3 seine übrigen Treffer, wenn die Wörter aus so einer Tabelle gebaut werden?

## Methode
- `genh4.py`: H3 (Drift p_sec/p_rec nach Lage, Abwandlungs-Echos v_near, Randformen) unverändert, nur der Wortbau ist neu:
  - Neues Wort: mit p_uni ein ganzes Tabellenwort, sonst Präfix + Suffix aus der Tabelle (Gewicht^alpha). Unter k_fit Kandidaten wird nach der Anschlussregel (Wortende → Wortanfang, wie D) gewählt.
  - Abwandlung: Wort in Präfix|Suffix zerlegen, eine Hälfte neu ziehen; mit p_glyph stattdessen Glyph-Abwandlung wie H.
- Zwei Inventare:
  - **naibbe**: alle 6 Naibbe-Tabellen (138 Präfixe, 138 Suffixe, 137 Ganzwörter), Gewicht = lat. Buchstabenhäufigkeit × 52er-Deck. Extern, nicht an Voynich angepasst.
  - **voy**: Voynich-Typen per Häufigkeit in Präfix|Suffix gespalten, oberste K je Seite. An Voynich angepasst, nur Obergrenze.
- `h4_suche.py`: 32 Zufallspunkte, dann beste 3 je Inventar + k_cand=4-Variante × 3 Saaten. Messung wie h_suche.py (9er-Abstand + Chunaev-Kennzahlen). Ou-Prüfstand (`ou_h.py`, OUH_GEN=h4) für den besten Punkt je Inventar, 10 Läufe.
- Daten: daten/t6_h4_suche.json, t6_h4_stufe2.json, t6_h4a_ou.json, t6_h4v_ou.json.

## Ergebnis (Mittel über 3 Saaten)

| Modell | Starrheit r | Hapax | Randkopplung | Wortlänge | 9er-Abstand | exakt | Edit | ΔGewinn | Zeilenanf./-ende | Chunaev-Abstand |
|---|---|---|---|---|---|---|---|---|---|---|
| Voynich | 0,569 | 0,696 | 0,143 | 4,77 | 0 | 0,400 | 0,381 | 0,49 | −0,128/−0,152 | 0 |
| H3a | 0,63 | 0,60 | 0,15 | 4,5 | 8,7–10 | – | – | – | – | 10,3–11 |
| **H4a** (naibbe, k_cand 4) | **0,544** | 0,537 | 0,095 | 5,39 | 10,3 | **0,393** | **0,363** | **0,51** | −0,080/−0,073 | **6,4** |
| H4a mit k_cand 2 | 0,549 | 0,532 | 0,063 | 5,51 | 11,8 | 0,386 | 0,338 | 0,46 | −0,076/−0,074 | 7,6 |
| H4v (voy, K 300) | 0,598 | 0,556 | 0,065 | 4,52 | 15,0 | 0,388 | 0,388 | 0,52 | −0,093/−0,060 | 7,5 |

H4a-Parameter: p_sec 0,9, p_rec 0,5, L_rec 3000, Lage, v_near 0,1, p_new 0,3, m_mut 0,1, k_cand 4, inv naibbe, alpha 1, p_glyph 0,6, k_fit 16, p_uni 0,47 (Rest wie H3a).

**Ou (10 Läufe):**

| Modell | bestanden | D | M2 Starrheit | Wortlängen KS | Zipf-Steigung |
|---|---|---|---|---|---|
| Voynich | – | – | 2,08 | – | – |
| H3a | 2/8 (M1, M4) | 2,04 | 2,44 | 0,20 | −0,89 |
| **H4a** | 1/8 (M2) | **1,52** | **2,09** | **0,085** | −1,05 |
| H4v | 1/8 (M1) | 2,31 | 2,26 | 0,20 | −1,01 |

## Folgerungen
1. **Feste Affix-Tabelle liefert die Starrheit.** Mit dem externen Naibbe-Inventar trifft H4a r 0,544 und Ous M2 2,09 (Voynich 2,08). Das hat bisher kein eigener Generator geschafft (alle 0,63–0,64 bzw. M2 2,33–2,47). Bestätigt D6: Starrheit kommt vom festen Bauteil-Inventar, nicht vom Kopieren.
2. **Chunaev-Kennzahlen am besten bisher**: Abstand 6,4 (H3 10,3, D–G 27–33); exakt, Edit, Lokalität fast auf Voynich-Wert.
3. **Ou-Profilabstand am kleinsten bisher (D 1,52)**, Wortlängen-KS halbiert (0,085). Pass-Zahl aber nur 1/8: Zipf wird zu steil (−1,05), M4 geht verloren.
4. **Preis**: zu wenig Hapax (0,54 vs 0,70), schwächere Randkopplung (0,095 vs 0,143), Wörter zu lang (5,4 vs 4,8; Naibbe-Wörter sind lang), Zeilenende weiter zu schwach. 9er-Abstand deshalb nicht besser als H3 (10,3 vs 8,7–10).
5. Das an Voynich angepasste Inventar (voy) ist **nicht** besser als das Naibbe-Inventar. Die Starrheit hängt also nicht an genau Voynichs Affixen, sondern an der Bauweise „wenige feste Teile, frei kombiniert“.
6. Kein Hinweis auf Klartext; H4 ist ein Generator ohne Inhalt. Es zeigt nur, dass Kopieren + feste Affix-Tabelle die meisten Kennzahlen gemeinsam treffen.

## Offen
- Hapax und Wortlänge: Tabelle mit kürzeren Teilen oder mehr seltenen Teilen (Long Tail).
- Randkopplung: Anschlussregel stärker gewichten.
- Zipf-Steigung, Zeilenende, M7/M8 (Abschnittssignal) weiter ungelöst.
