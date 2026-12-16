# Modell H5: H4 mit kurzen Teilen, Long Tail und stärkerer Anschlussregel (16.12.2026)

Frage: Lassen sich die Lücken von H4 (zu wenig Einzelformen, zu lange Wörter, schwache Randkopplung, Zipf zu steil) schließen, ohne die Starrheit wieder zu verlieren?

## Methode
- `genh4.py` mit drei neuen Stellschrauben (Standard aus, H4 unverändert):
  - **lam**: Längengewicht exp(−lam × Glyphenzahl) auf alle Tabellenteile, bevorzugt kurze Teile.
  - **n_tail, tail_mass**: Long Tail. n_tail zusätzliche seltene Präfixe und Suffixe, einmalig fest erzeugt (Tabellenteil ziehen, 1 Glyph tauschen oder streichen), Gewichte ~1/Rang, zusammen Anteil tail_mass.
  - **beta**: Exponent der Anschlussregel (Wortende → Wortanfang), auch bei Wiederverwendung.
- Inventar bleibt das externe Naibbe-Inventar.
- `h5_sieb.py`: Grobsieb, 300 Zufallspunkte, nur die 9 alten Kennzahlen. `h5_suche.py`: beste 8 Punkte mit je 3 **neuen** Saaten voll gemessen (9er + Chunaev). Ou-Prüfstand für die besten zwei, 10 Läufe. Die Parameter wurden nicht auf Ous Kennzahlen gewählt.
- Daten: daten/t7_h5_sieb_top60.json, t7_h5_suche.json, t7_h5a_ou.json, t7_h5b_ou.json.

## Ergebnis (Mittel über 3 neue Saaten)

| Modell | Starrheit r | Hapax | Randkopplung | Wortlänge | Typen | 9er-Abstand | exakt | Edit | ΔGewinn | Zeilenanf./-ende | Chunaev-Abstand |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Voynich | 0,569 | 0,696 | 0,143 | 4,77 | 7452 | 0 | 0,400 | 0,381 | 0,49 | −0,128/−0,152 | 0 |
| D (bisher bester 9er) | – | – | – | – | – | 7,8 | 0,453 | 0,230 | 3,05 | 0/0 | ~33 |
| H3a | 0,63 | 0,60 | 0,15 | 4,5 | ~7600 | 8,7–10 | – | – | – | – | 10,3–11 |
| H4a | 0,544 | 0,537 | 0,095 | 5,39 | 5643 | 10,3 | 0,393 | 0,363 | 0,51 | −0,080/−0,073 | 6,4 |
| **H5a** | 0,582 | 0,587 | 0,123 | **4,89** | 7156 | **5,6** | 0,364 | 0,362 | 0,39 | −0,088/−0,057 | 9,2 |
| **H5b** | **0,557** | 0,584 | 0,172 | 5,41 | 7276 | 6,7 | 0,356 | 0,360 | 0,59 | −0,088/−0,057 | 9,3 |

- H5a: v_near 0,2, p_new 0,5, k_cand 4, p_glyph 0,6, p_uni 0,6, lam 0,3, n_tail 1000, tail_mass 0,1, beta 1.
- H5b: v_near 0,2, p_new 0,4, k_cand 2, p_glyph 0,6, p_uni 0,6, lam 0, n_tail 300, tail_mass 0,1, beta 3.
- Rest wie H3a/H4a (Drift p_sec 0,9, p_rec 0,5, L_rec 3000, Lage; k_fit 16; alpha 1).

**Ou (10 Läufe):**

| Modell | bestanden | D | M2 Starrheit | Wortlängen KS | Zipf-Steigung |
|---|---|---|---|---|---|
| Voynich | – | – | 2,08 | – | – |
| H3a | 2/8 (M1, M4) | 2,04 | 2,44 | 0,20 | −0,89 |
| H4a | 1/8 (M2) | 1,52 | 2,09 | 0,085 | −1,05 |
| H5a | 3/8 (M1, M3, M4) | 1,60 | 2,22 | **0,052** | −0,93 |
| **H5b** | **4/8 (M1–M4)** | **1,32** | **2,11** | 0,083 | −0,94 |

Zum Vergleich aus Ous eigener Liste (unser Nachbau, 29.11.): bestes Profil L3 O5 mit 3/8 und D 1,10; meiste Bestandene L8 mit 5/8 und D 2,65.

## Folgerungen
1. **Bester 9er-Abstand aller unserer Generatoren**: 5,6 (H5a) auf neuen Saaten, vorher D mit 7,8. Wortlänge, Typenzahl und Randkopplung liegen jetzt im Ziel, Starrheit bleibt getroffen (0,56–0,58).
2. **Ou: 4/8 mit D 1,32** (H5b), vorher höchstens 2/8. Zipf, Starrheit (M2), M3 und M4 bestanden. Die Parameter wurden nur auf die 9 alten Kennzahlen gewählt, Ou ist also eine halbwegs unabhängige Probe.
3. **Was jeweils geholfen hat**: Long Tail und Glyph-Abwandlung heben Hapax und Typenzahl und machen Zipf flacher; Längengewicht holt die Wortlänge; beta 2–3 holt die Randkopplung. Ein kleiner Schwanz (10 % Masse) reicht.
4. **Chunaev-Abstand etwas schlechter als H4a** (9,2 statt 6,4): Halbwertszeit wieder am Anschlag (500), Zeilenende schwach (−0,057 statt −0,152), exakt etwas zu niedrig. H4a und H5 treffen nicht dieselben Dinge gleichzeitig.
5. **Weiter offen**: Hapax (0,59 statt 0,70), Wortlängen-KS besteht knapp nicht, Zeilenende, Halbwertszeit 236, M6, Abschnitts-/Currier-Signal (M7/M8).
6. Einordnung: H5 ist ein inhaltsloser Generator. Er zeigt, dass „schwache weitreichende Wiederverwendung + Abwandlungs-Echos + Drift je Lage + feste Affix-Tabelle mit seltenem Schwanz“ die Wortstatistik weitgehend erklärt. Das ist kein Beweis für Bedeutungslosigkeit und kein Entschlüsselungsansatz.

## Einschränkungen
- 300 Punkte im Sieb, Auswahl nach 9er-Abstand; die Tabellenwerte stammen aus neuen Saaten, trotzdem nur 3 je Punkt.
- Long Tail ist künstlich erzeugt (Glyph-Tausch nach Slot-Grammatik aus Studie 02), damit indirekt an Voynichs Glyphenklassen angelehnt.
