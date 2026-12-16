# Ergebnis Kanalsuche 5: Kanalsuche gegen gelockerte G-Null (24./25.11.2026)

**Kurz:** Kein lesbarer Kanal. G behebt den alten D-Fehler bei der Fernfolge (S1) weitgehend, aber Voynich wechselt in Wortbau-Kombinationen (Zattera-Slots) häufiger als G (S2), und das sitzt fast nur in **Currier B**. Ein einziger Kanal repliziert in allen vier Hälften (A12.2-3-10_innen), der Löser findet darin nichts. Urteil nach Plan 1, Abschnitt 7: **Signal an einer Stelle, kein Treffer; sonst unentschieden** (Kontrollen unter 90 %).

**Achtung, nachträgliche Abweichung:** Die Null ist gelockert (Abstand ≤ 11 statt ≤ 9, Punkt nach Sicht gewählt, siehe Nachtrag in `PLAN5_MISCHMODELL_G.md`). Alles hier ist explorativ.

## Methode
- Null N1 = 200 G-Texte (`basis.GPAR`: pF 0,2, q 0,9, mutD 0,9, K 30, e 0,5, Np 1000, a 0,7, m 30, n 15, r_new 0,3, mutF 0,3, betaF 1; Saaten 10000+i), auf Voynichs Seiten/Zeilen zugeschnitten. Voynich-Messung aus Lauf 1 (`s3_voynich.json`).
- Familien ohne Kalibrierkanäle A1, A2, A9, B1 (+ `_innen`); A3/A4 eingeschränkt; C1 nicht neu bewertet; N2-Kanäle wie Lauf 1.
- Schwellen (95 % des max z über die Familie): Haupt S1 z > 3,63, S2 z > 3,27; innen S1 z > 3,56, S2 z > 2,87.
- 900 Positivkontrollen mit G als Träger (10 je Klartext Beda/Genesis und Zelle), Hälften A/B und Hand 1/Rest gegen 100 G-Texte für die 25 stärksten Prüfkanäle über Schwelle, M4 (4 Neustarts, 5 Nulltexte, 8 Sprachen) auf dem Signal-Kanal.
- Skripte `skripte/k5_*.py`, Daten `daten/k5_*.json` (Nulltexte als `k5_null.json.gz`). Laufzeit ca. 2,5 Std.

## Zahlen
**Gesamtbild gegen G (301 Prüfkanäle):** Median S1(Voynich)/S1(G) = **0,92** (gegen D: 0,09) → die Fernfolge passt jetzt. S1 unter G-Mittel in 57 %, **S2 über G-Mittel in 87 %**.
**Über Schwelle:** 83 Prüfkanäle, davon 76 nur über S2; Gruppen A12 (52), A11 (26), A3 (2), A7 (2), A10 (1). Einzelslots A10.x: keiner über Schwelle (max zS2 3,2 bei Slot 4). Das Muster steckt also in Slot-Kombinationen, am häufigsten mit Slot 0 und 3.
**S1-Treffer (7):** alle mit Slot 7 (A11.3-7 z 3,7; A12.0-3-7 4,1; A12.0-3-7_innen 5,1; A12.0-6-7_innen 4,2; A12.1-3-7 3,7; A12.1-3-7_innen 4,2; A12.1-6-7_innen 3,8). Hälften (nur A12.0-3-7_innen gerechnet): p 0,93 in A, 0,02 in B → nicht repliziert.
**Kalibrierkanäle (nur zur Info, z S1/S2):** A1 4,5/3,2 · A1_innen 8,4/3,3 · A2 −3,4/−1,1 · A9 −2,3/0,7 · B1 2,1/−2,8.

**Hälften (25 Kanäle, S2 p < 0,01):** Currier A 2/25, **Currier B 25/25**, Hand 1 2/25, Rest 25/25. → Der S2-Überschuss ist ein **B-Effekt** (Falle 1 des Plans: Dialekt), keine Eigenschaft des ganzen Texts.
- **Signal (alle 4 Hälften p = 1/101):** nur **A12.2-3-10_innen** (n 22 Klassen, S2 0,029 gegen G −0,008, z 4,9; S1 = G). Ohne `_innen` ebenfalls über Schwelle (zS2 4,3), Hälften dort nicht gerechnet (nicht unter den Top 25).
- A12.0-3-10 nur in A/B, A12.2-3-9_innen nur in Hand 1/Rest → kein Signal nach Plan.

**M4 auf A12.2-3-10_innen:** Voynich-S4b liegt in allen 8 Sprachen **unter** dem Maximum der 5 G-Nulltexte (z. B. Latein 0,019 vs 0,030, Spanisch 0,019 vs 0,040, Hebräisch 0,055 vs 0,069) und auf Höhe der eigenen Mischung (S4b_sh 0,010–0,051). Kein Treffer, Markov-Gegenprobe daher nicht nötig. Proben sind Buchstabensalat (Latein „cnianietnoetininniodvie…“).

**Nachweisgrenzen (Kontrollen gegen G, Anteil erkannt):**
| Schema | ε0 δ1 | ε0 δ½ | ε0,2 δ1 | ε0,2 δ½ |
|---|---|---|---|---|
| P1a (A1) | 1,00 | 1,00 | 1,00 | 1,00 |
| P1b (A11.3-6) | 1,00 | 1,00 | 1,00 | 0,55 |
| P1c (A4) | 1,00 | 0,95 | 1,00 | **0,00** |
| P2 (B2) | 0,15* | 1,00 | 0,00* | 1,00 |
| P3 (C1) | 1,00 | 1,00 | 1,00 | 0,45 |
*P2 bei δ 1 bläht die Wörter auf (Abstand bis 3345) und ist als Kontrolle unrealistisch, wie in Lauf 1. Bei δ ⅓ fällt fast alles unter 30 %. → 90 %-Kriterium verfehlt (P1b, P1c, P3 bei ε 0,2/δ ½).

## Deutung
1. Mit G ist die alte Großabweichung weg: Fernfolge (S1) liegt bei Voynich im G-Band. Was übrig bleibt, ist ein **Wechselüberschuss benachbarter Wortformen in Currier B**, den G (auf den ganzen Text kalibriert) nicht hat. Das ist ein Modellfehler mit Ort (Sprache B), kein Kanal.
2. Der eine replizierte Kanal (A12.2-3-10_innen) trägt keine lesbare Folge.
3. Ein sauberes Nein geht nicht: Null gelockert, Kontrollen unter 90 %. **Unentschieden** mit Nachweisgrenze „≥ ½ Buchstabe je Wort, ε ≤ 0,2“ nur für P1a sicher.
4. Nächster sinnvoller Schritt wäre ein G je Currier-Sprache (A und B getrennt kalibriert) und dann nur die B-Hälfte prüfen. Nicht gerechnet.
