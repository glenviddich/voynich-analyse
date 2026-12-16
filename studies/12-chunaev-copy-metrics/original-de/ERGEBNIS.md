# Modelle D–G gegen Chunaevs Kopier-Kennzahlen (15./16.12.2026)

Bezug: Chunaev, arXiv 2612.21159 (13.12.2026). Code nicht veröffentlicht → Nachbau aus Formeln (Abschn. 3–4) und Tabellen 4/5.
Skripte `skripte/ct.py` (Modell), `run_ct.py` (Lauf 1), `run_ct2.py` (Lauf 2: Mischung). Daten `daten/c1_original.json`, `daten/c2_gemischt.json`.
Env: `KS_ALT` (Ordner mit parse.py, runs.pkl, slots.pkl; runs/slots neu erzeugt mit tierkreis/skripte/s1.py, s2.py), `KS_ZL`, `KS_BIB` (christos-c/bible-corpus).

## Nachbau
- Pro Token: S_t = (1−π)·P_bg + π·Σ_j κ(t−j)·φ_r(j,t). Zeichen-Bigramm mit add-0,25 (BO=2), Fenster W=250 Tokens rückwärts, Filter ED=3/BL=6/Jaccard 0,15, LCP/LCS-Blockregeln, κ exponentiell und über die behaltenen Kandidaten normiert, Halbwertszeit 2–500 mit Prior um 50, φ mit α=0,5, λ=1, Gate a=b=1, EM 30 Runden, Pruning nach Runde 15 (c_min = 0,1 % der Trainingstokens).
- Vereinfacht: ε-Terme weggelassen, W fest 250, ein Pruning-Schritt statt Grob/Fein.
- Messung auf den letzten 20 %, Training auf den ersten 80 %. Voynich = ZL, Absatztext (P-Loci), 36.825 Wörter. Sprachen = Bibel, gleich lang, aus 5.000er-Blöcken gleichmäßig verteilt. Modelle D, D2, E, F, G, G_Currier je 5 Saaten, auf Voynichs Seiten/Zeilen gelegt.

**Eichung an Voynich (gegen Chunaev EVA, BO=2):**

| | exakt | Edit | Gewinn nats/Token | Halbwertszeit | aktive Regeln | Wortinneres | Zeilenanfang−Mitte | Zeilenende−Mitte |
|---|---|---|---|---|---|---|---|---|
| Chunaev | 0,396 | 0,347 | 3,03 | 323 | 84 | 0,496 | −0,122 | −0,162 |
| Nachbau | 0,400 | 0,381 | 3,13 | 236 | 94 | 0,432 | −0,128 | −0,152 |

Sprachen-Edit: Nachbau 0,029–0,126, Chunaev 0,015–0,089 (Hebr./Arab. bei uns höher, Bibeltexte ohne Vokale). → Nachbau trifft Chunaev ausreichend.

## Ergebnis 1: D–G gegen Voynich (Mittel aus 5 Saaten)

| Text | exakt | Edit | Gewinn | Halbwertszeit | Wortinneres | Zeilenrand Anfang/Ende |
|---|---|---|---|---|---|---|
| **Voynich** | 0,400 | **0,381** | 3,13 | **236** | 0,43 | **−0,13 / −0,15** |
| D | 0,453 | 0,230 | 4,63 | 42 | 0,42 | 0,00 / 0,00 |
| D2 | 0,419 | 0,254 | 4,42 | 50 | 0,40 | 0,00 / 0,00 |
| E | 0,509 | 0,220 | 3,34 | 57 | 0,29 | 0,00 / 0,00 |
| F | 0,580 | 0,154 | 3,47 | 60 | 0,27 | 0,00 / 0,01 |
| G | 0,518 | 0,222 | 3,96 | 59 | 0,37 | 0,00 / 0,00 |
| G_Currier | 0,471 | 0,228 | 4,66 | 56 | 0,42 | 0,00 / 0,00 |
| Sprachen (13) | 0,37–0,74 | 0,03–0,13 | 4,3–5,9 | 93–163 | 0–0,11 | – |

**Alle unsere Modelle fallen durch:**
1. Edit-Masse zu niedrig: 0,15–0,25 statt 0,38. Sie liegen zwischen Sprache und Voynich.
2. Viel zu kurzreichweitig: Halbwertszeit 42–60 Tokens statt 236 (Sprachen 93–163). Altbekannter D-Fehler („kopiert zu beständig nah“), jetzt mit fremdem Maß bestätigt.
3. Kein Zeilenrand-Effekt (alle ≈ 0), Voynich −0,13/−0,15.
4. Wortinneres: D, D2, G_Currier treffen 0,42 ungefähr, E/F nicht.
5. Currier: Voynich Edit A 0,373 / B 0,374, also kein A/B-Unterschied. Unsere Modelle ebenfalls nicht, darum hier kein Fehler (passt zu Chunaev: Currier nicht signifikant, Hand und Thema schon; Hand/Thema hier nicht gerechnet).

## Ergebnis 2: Gegenprobe Mischung (Wörter global gemischt, lokales Kopieren zerstört)

| Text | exakt Orig/Misch | Edit Orig/Misch | Gewinn Orig/Misch | ΔGewinn (= lokal) |
|---|---|---|---|---|
| **Voynich** (5 Mischungen) | 0,400/0,338 | **0,381/0,417** | 3,13/2,63 | **0,49** |
| Sprachen (13) | +0,10…+0,20 | ≈ gleich | – | **1,06–2,82** (Vietn. 1,06, sonst ≥1,54) |
| D / D2 | +0,18 / +0,16 | ≈ gleich | – | 3,05 / 2,88 |
| E / G / G_Currier | +0,12 / +0,13 / +0,13 | ≈ gleich | – | 1,36 / 1,80 / 2,29 |
| F | +0,04 | ≈ gleich | – | 0,52 |

**Befunde (neu, so nicht bei Chunaev):**
- **Die 34,7 % „abgewandelte Kopien“ sind kein lokales Kopieren.** Gemischter Voynich-Text hat sogar etwas mehr Edit-Masse (0,417 vs 0,381). Die Größe misst, wie dicht der Wortschatz in Ein-Block-Abwandlungen liegt (viele Nachbarformen wie daiin/aiin/dain). Lokal ist nur der exakte Anteil (+0,06) und der Gewinn (+0,49 nats). Chunaevs Surrogat-Vergleich zählt nur den Gesamtgewinn (Voynich schlägt alle Mischungen, bei uns ebenso 3,13 > 2,63), die Edit-Masse vergleicht er nur mit Sprachen.
- **Voynich wiederholt lokal schwächer als jede der 13 Sprachen** (ΔGewinn 0,49 vs 1,06–2,82). Vorsicht: Bibeltexte, Gattung nicht Kräuter/Rezept.
- **Zeilenrand-Effekt ist eine Eigenschaft der Wortformen, nicht des Kopierens.** Kopiermasse aus dem gemischten Text auf die Originalposition zurückgelegt: Zeilenanfang −0,14, Zeilenende −0,15 (5 Mischungen, Spanne −0,13…−0,16), praktisch gleich wie im Original. Wörter am Zeilenrand sind schlicht schwerer aus irgendeinem anderen Wort ableitbar (seltene/abweichende Formen, vgl. [[voynich-zeilenanfang]]: ~20 % Zusatzzeichen am Zeilenanfang). Chunaevs Lesart „Kopie fällt an Zeilenrändern“ ist damit nicht gestützt; „Zeile = Funktionseinheit“ bleibt richtig, aber über die Wortformen.
- F kommt der Voynich-Lokalität am nächsten (ΔGewinn 0,52, exakt +0,04), verfehlt aber Edit-Masse (0,15) und Halbwertszeit (60).

## Folgerung
- Lokale Kopiermodelle (D–G, vermutlich auch Timm; Chunaev: Timm Halbwertszeit 159, Edit 0,288) setzen am falschen Ende an: Voynich braucht einen **dichten, abwandlungsreichen Wortschatz mit schwacher, weitreichender Wiederholung** und **eigenen Wortformen an Zeilenrändern**, nicht starkes Nah-Kopieren.
- Für Chunaev-Kritik (mögliche Notiz/Ninja-Beitrag): Mischungs-Gegenprobe für Edit-Masse und Zeilenrand. Vorher seinen Volltext ganz lesen (Abschn. 5.6–9 und Anhänge nicht gelesen, evtl. hat er das schon).

## Grenzen
Nachbau, nicht sein Code. Ein Fenster (250), eine Bigramm-Ordnung. Sprachen = Bibel. Voynich-Folioreihenfolge evtl. verbunden (Singulionen), betrifft Lokalität über Seitengrenzen. Hand/Thema nicht gerechnet. Keine Signifikanztests über die 5 Saaten/Mischungen hinaus (Streuung Edit ±0,01, ΔGewinn klar getrennt).

## Nachtrag 16.12.2026: Volltext gegengelesen (PDF, pdftotext)
- Chunaev räumt selbst ein, dass seine Surrogat-Zählungen nur den Gesamtgewinn betreffen und Editieren nicht isolieren (5.6.1). Bei IterLearn schreibt er, dass dichte, ähnliche Wortschätze nach Mischung weiter Kopierkandidaten finden. Naibbe hat Edit 0,309, „not specific to Voynich“ (5.1). Als künftige Arbeit nennt er „exact-copy-only vs exact-plus-edit“.
- **Nicht im Paper:** die Edit-Masse gemischter Texte (unsere 0,417 vs 0,381) und eine Mischungsprobe für den Zeilenrand. Den Zeilenrand liest er als Kopiereffekt, der Currier stützt (Abschn. 6, Fazit). → Punkt 1 bei ihm qualitativ angedeutet, aber nicht beziffert; **Punkt Zeilenrand = Wortform ist neu.**
- Kein Code- oder Datenlink gefunden.
