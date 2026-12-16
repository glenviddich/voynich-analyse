# Quellenkarte: Ergebnis (Durchlauf 24.11.2026)

Plan: `TESTPLAN.md` (unverändert ausgeführt). Skripte und Rohausgaben: `skripte/` (`*.out`). Feste Saaten.

## Kurzurteil
| Teil | Ergebnis | Urteil nach Plan §8 |
|---|---|---|
| A Kontrollen | 4 Sprachen um 1. **Modell-D-Kontrollen verzerrt:** K-idx Mittel ≈ 1,05, 6 von 20 Intervallen über 1; K-phys Mittel 0,986, 2 von 20 Intervallen knapp unter 1 | **Abbruchregel greift** („Intervall einer Kontrolle nicht um 1 → Verfahren verzerrt, melden"). Teil A liefert kein Urteil. |
| A Positivkontrolle | D-2D v = 0,1 / 0,3 / 0,5 → V_phys 1,34 / 2,17 / 3,62, richtige Reihenfolge | Verfahren erkennt schon v = 0,1 klar |
| A Voynich (nur Diagnose) | V_phys **1,072 [1,003; 1,143]**, K-idx 1,034 [0,956; 1,113], K-rechts 1,075 [1,010; 1,137] | unter Schwelle 1,15; Hand 2 1,13, Hand 3 1,14, Hand 1 0,89. Höchstens schwaches senkrechtes Abschreiben, v ≈ 0,02 |
| B0 Eichung | AUC **0,702** [0,650; 0,750], Rang-1 27 % (Zufall 8,5 %) | trennscharf → B1 |
| B1 Seitenwechsel | 1 von 21 Tests nach Bonferroni signifikant: h3 innen Lv→Rr, Hand 3 (n = 4, p_Bonf 0,004), getragen von 2 Paaren | formal „Naht-Signal", aber dünn; sonst h1–h4 ≈ h0 |
| B2 Ketten | Glieder nicht stabil (Bootstrap-Mittel 10–18 %, fast keine Glieder ≥ 50 %); kein Abgleich mit Layfield/Davis | keine Schreibreihenfolge rekonstruierbar |
| C D-2D, v = 0,024 | Abstand 7,7 (gleiche Saat v = 0: 9,5; Saatstreuung ≈ ±1) | kein Gewinn, nur berichtet |

**Klartext:** Timms Eindruck „ähnliche Wörter stehen übereinander" ist zum größten Teil ein Effekt von Seite, Hand und Position, kein Abschreiben am Ort. Es bleibt ein kleiner Rest (V ≈ 1,07, etwa z = 3 gegen die D-Kontrollen), vor allem in Hand 2/3 bzw. Currier B. Der reicht nicht für „Text auf diesen Seiten entstanden". Formal ist Teil A wegen der Kontrollregel abgebrochen. Seitennähte tragen innerhalb einer Seite Information (B0), über echte Seitenwechsel aber fast keine: **Jede Seite beginnt im Wesentlichen neu.**

## 0. Vorarbeiten
- ZL 3b (`voynich.nu/data/ZL3b-n.txt`, Version 13/05/2025). Parser `qparse.py` (Erweiterung von `tierkreis/skripte/parse.py`): Loci P0/P1/Pb, Absatzanfang (`<%>`, `@`/`*`), Absatzende, Zeichnungslücke `<->`, Koordinaten K-phys/K-idx/K-rechts je Wort. **Ausgeschlossen:** Pt (Titel), Pc (zentriert), Pr (rechtsbündig), weil nicht linksbündig (Falle 4). Unlesbare Zeichen zählen als 1 Glyphe. Glyphenzählung = TOK aus `z1.py` (e-/i-Läufe als 1 Token, wie im Plan festgelegt).
- 4.080 Fließtextzeilen, 206 Seiten, 34.894 Wörter. 616 Zeilen mit Lücke → Hauptauswertung 3.464 Zeilen, 201 Seiten.
- `runs.pkl`/`slots.pkl` neu (s1, s2). **Modell D nachgerechnet: Abstand 8,11** (Rahmen 7–9, ok).
- Kontrolltexte: Beda (Hist. eccl. I–V, 76k Wörter), Cato (De agri cultura, 15,7k, füllt nur 1.527 Zeilen), Deutsch und Italienisch (bible-corpus). Alle in Voynichs Zeilenraster gegossen (gleiche Wortzahl je Zeile, gleiche Seiten-/Hand-/Absatz-Etiketten).

### Volltext-Blick (Plan Schritt 0)
- **Timm 2016, arXiv 1601.07435** (PDF gelesen): Takahashi-Transkription, Einbuchstabenwörter entfernt, **ganzes Buch als eine Folge** (Seitenwechsel überbrückt). Position = **Wortindex** {Zeile n, Position m}. Gemessen: Anteil **identischer** Wörter (Zusatztabellen Editdistanz 1) zu allen früheren Wörtern im Fenster 8 Zeilen. **Kein Nullmodell**, nur Rohanteile; Vergleich mit Koran/Poesie. Positionseffekt nur dadurch geprüft, dass Zeilenanfangs-/Endwörter weggelassen wurden („Muster bleibt"). → Unsere Lücke (physischer Ort, Positionsnull) war real.
- **Layfield & Davis 2026**, „Singulion Structure and the Voynich Manuscript", Digital Medievalist 19 (DOI 10.4000/16k0a): LSA (TF-IDF, SVD k = 75, Kosinus) auf 40-Wort-Blöcken, Einheit **ganze Seiten**, ZL 2a. Konjunkte Seiten (gleicher Bogen) ähnlicher (0,433) als gegenüberliegende (0,298), anders als in Vergleichshandschriften → Bögen einzeln beschrieben, Handschrift „out of order". Vorgeschlagene Folgen nur für Lage 13 (77|82, 78|81, 75|84, 76|83, 79|80) und Lage 20 (105|114, 104|115, 106|113, 107|112, 108|111, 103|116). Innen/außen: nicht behandelt. Schreibreihenfolge: nicht behauptet. Eigene Einschränkung der Autoren: Raum auf denselben Daten trainiert („circular").

## 1. Teil A – Kontrollen (`a1_kontrollen.py`, `a1.out`)
V = E(Δz=1, nah) / E(Δz=1, fern) gegen N-pos (200 Ziehungen), Bootstrap 1.000× über Seiten. Nah/fern: K-phys und K-rechts |Δx| ≤ 3 vs. 13–30 Glyphen; **K-idx Δidx = 0 vs. 3–6 Wörter** (Plan legt K-idx-Schwellen nicht fest; hier auf Wortbreite ≈ 5–6 Glyphen umgerechnet). Nur Paare im selben Absatz.

| Text | V K-phys | V K-idx | V K-rechts | Bilanz waag/senk/Rest % |
|---|---|---|---|---|
| Beda | 1,107 [0,912; 1,338] | 1,001 [0,819; 1,216] | 1,079 [0,869; 1,296] | −6 / 10 / 96 |
| Cato | 0,907 [0,740; 1,098] | 0,925 [0,764; 1,103] | 1,178 [0,951; 1,414] | 7 / 12 / 81 |
| Deutsch | 1,009 [0,918; 1,109] | 1,007 [0,907; 1,115] | 0,988 [0,890; 1,079] | 1 / 12 / 87 |
| Italienisch | 1,051 [0,940; 1,165] | 0,934 [0,810; 1,052] | 0,983 [0,898; 1,079] | 3 / 12 / 85 |
| 20× Modell D | Mittel 0,986 (sd 0,028; 0,935–1,035); 2/20 Intervalle < 1 (D_03, D_06) | Mittel ≈ 1,05; **6/20 Intervalle > 1** (D_07, 11, 14, 15, 16, 18) | Mittel ≈ 1,01; alle um 1 | ≈ 27 / 16 / 57 |
| D-2D v = 0,1 | **1,343** [1,270; 1,417] | 1,310 | 1,061 | 26 / 19 / 55 |
| D-2D v = 0,3 | **2,170** [2,041; 2,285] | 1,871 | 1,225 | 23 / 24 / 53 |
| D-2D v = 0,5 | **3,616** [3,389; 3,879] | 2,999 | 1,474 | 18 / 31 / 51 |

**Warum D verzerrt:** D kopiert aus den letzten 10 Wörtern. Das Wort mit gleichem Index eine Zeile höher liegt ≈ 9 Wörter zurück, also im Kopierfenster → K-idx zeigt ein falsches Senkrecht-Signal. In K-phys zieht das Kopieren über den Zeilenumbruch (Zeilenende oben → Zeilenanfang unten = großer Δx) leicht in die Fern-Klasse → V etwas unter 1. Folge: Ein reiner 1D-Kopierprozess erzeugt in diesem Verfahren V ≠ 1. Laut Plan heißt das Abbruch. Für einen neuen Lauf müsste die Null den Wortabstand im Strom mit abziehen (Paare nach Stromabstand schichten).
Auch die Bilanz A4 ist ohne Abzug der D-Basis nicht deutbar: reines D hat schon 16 % „senkrecht".

## 2. Teil A – Voynich (nur Diagnose; `a2_voynich.py`, `a2.out`)
**Karte E(Δz, Δx), K-phys, gegen N-pos** (Δz = 0 nur links; Spalte = Mitte der 3er-Klasse):
```
Δz\Δx   -30   -27   -24   -21   -18   -15   -12    -9    -6    -3     0     3     6     9    12    15    18    21    24    27    30
    0  1.52  1.55  1.50  1.70  1.66  1.58  1.72  1.73  1.51  2.05     .     .     .     .     .     .     .     .     .     .     .
    1  1.46  1.26  1.25  1.31  1.36  1.44  1.52  1.48  1.59  1.62  1.58  1.57  1.56  1.57  1.54  1.44  1.55  1.62  1.67  1.52  1.49
    2  1.43  1.21  1.41  1.26  1.34  1.38  1.40  1.40  1.49  1.48  1.43  1.48  1.45  1.44  1.41  1.38  1.34  1.30  1.31  1.37  1.28
    3  1.43  1.31  1.32  1.37  1.25  1.41  1.29  1.39  1.43  1.50  1.38  1.46  1.31  1.37  1.38  1.39  1.40  1.32  1.37  1.11  1.35
    4  1.58  1.14  1.35  1.25  1.27  1.36  1.39  1.30  1.38  1.42  1.36  1.28  1.41  1.47  1.24  1.30  1.31  1.24  1.27  1.36  1.32
    5  1.19  1.25  1.33  1.15  1.32  1.29  1.33  1.37  1.38  1.36  1.29  1.32  1.39  1.34  1.30  1.33  1.48  1.21  1.37  1.20  1.38
    6  1.26  1.36  1.20  1.21  1.29  1.47  1.28  1.29  1.39  1.22  1.33  1.38  1.28  1.32  1.34  1.33  1.37  1.29  1.22  1.15  1.32
    7  1.07  1.24  1.43  1.48  1.30  1.29  1.19  1.42  1.23  1.26  1.26  1.31  1.35  1.32  1.33  1.15  1.24  1.39  1.28  1.39  1.38
    8  1.24  1.20  1.18  1.31  1.11  1.11  1.39  1.35  1.31  1.10  1.33  1.36  1.22  1.33  1.32  1.26  1.30  1.24  1.23  1.29  1.51
```
Lesart: Die ganze Seite ist gegenüber „gleiche Hand, andere Seite" um Faktor 1,3–1,6 angereichert, fast flach in Δx. Ein Spaltengrat ist kaum sichtbar.

- **Rohraten Δz = 1:** nah 5,50 % vs. Null 3,50 % (E 1,57); fern 4,40 % vs. 3,00 % (E 1,47). Identisch: E 1,89 vs. 1,71.
- **A1/A2 V:** K-phys 1,072 [1,003; 1,143]; K-idx 1,034 [0,956; 1,113]; K-rechts 1,075 [1,010; 1,137]. Nur identische Wörter: 1,10 [0,93; 1,29]; genau 1: 1,06 [0,98; 1,14]. K-phys ≈ K-rechts > K-idx, aber Unterschied innerhalb der Intervalle.
- **Gegen D-Kontrollen:** Voynich 1,072 liegt etwa 3 sd über dem D-Mittel (0,986) und über dem D-Maximum (1,035). Interpolation über die Positivkontrolle: **v ≈ 0,024** (rund 2 % der Kopien von oben).
- **N-seite:** V gegen N-seite 1,088 [1,011; 1,173]. Gesamtüberschuss Δz = 1 gegen N-seite 1,23, gegen N-pos 1,50 → gut die Hälfte des „darüber"-Überschusses ist Seitenwortschatz, der Rest Nähe (Δz klein), kaum Spalte.
- **A3 Abklingen:** E nah 1,59 (Δz 1) → 1,42 → 1,44 → 1,33 → 1,31 → 1,30 → 1,28 → 1,28 (Δz 8). V je Δz: 1,085 / 1,065 / 1,064 / 1,02 / 1,01 / 1,00 / 0,98 / 1,02 → Spaltenrest nur bis Δz ≈ 3. Waagerecht E je Wortabstand d = 1…10: 1,56 / 1,72 / 1,62 / 1,74 / 1,55 / 1,56 / 1,50 / 1,33 / 1,22 / 1,26.
- **A4 Bilanz** (Überschuss-Treffer): waagerecht 2.056 (11 %), senkrecht 2.512 (14 %), Rest der Seite 13.535 (75 %). Achtung: reines D hat 16 % senkrecht, Voynich liegt darunter → kein Senkrecht-Überschuss in der Bilanz.
- **A5 Untergruppen (V K-phys):** Hand 1 0,89 [0,78; 1,01]; **Hand 2 1,13 [1,01; 1,25]**; **Hand 3 1,14 [1,00; 1,29]**; Hand 4/5 zu klein. Currier A 0,91 [0,79; 1,04], **Currier B 1,13 [1,05; 1,22]**. Bild: Kräuter 0,97, Bio 1,16 [1,03; 1,30], Sterne 1,12 [1,00; 1,27], Pharma 0,84 [0,68; 0,98].
- **A6 Absatzgrenze** (letzte Zeile Absatz → erste Zeile nächster): K-phys 1,20 [0,96; 1,45], K-idx 1,21 [1,00; 1,44], K-rechts 0,77 [0,59; 0,95] → unsicher; erste Absatzzeilen sind eigen gebaut (Galgen, Länge), daher wenig deutbar. **Mit Lückenzeilen:** K-phys 1,067 [1,001; 1,133], praktisch wie ohne.

Einordnung nach §8 (nur diagnostisch): Bedingung „Senkrechtes Abschreiben" verfehlt (V < 1,15; Hand 2/3 knapp darunter; K-phys nicht klar schärfer als K-idx). Bedingung „Kein senkrechtes Abschreiben" knapp verfehlt (Intervall-Untergrenze 1,003). Ergebnis also: **höchstens ein schwacher Spaltenrest in B-Händen, v ≈ 2 %.** Hand 1 / Currier A zeigt nichts.

## 3. Teil B – Nahtstellen (`b_naht.py`, `b.out`, `b_check.py`, `b2_kette.py`, `b2.out`)
Einheit = Blattseite (Paneele zusammengefügt), 191 Einheiten mit Fließtext. S(X→Y) = Anteil ähnlicher Paare zwischen den letzten 3 Zeilen X und den ersten 3 Zeilen Y. Ohne Spaltengewicht (A ohne Signal).

**B0 Eichung:** 133 Seiten ≥ 12 Zeilen. AUC **0,702** [0,650; 0,750], Rang-1 27,1 % (Zufall 8,5 %). Hand 1 0,65, Hand 2 0,69, Hand 3 0,81. → ≥ 0,60, B1 läuft. (Obergrenze; enthält Seitenwortschatz.)

**B1 echte Seitenwechsel** (Kandidaten gleiche Hand, h0 = Zufallsseite gleicher Hand + Lage; Permutation 5.000×; Bonferroni 7 Hypothesen × 3 Hände = 21):

| Hypothese | Hand 1 (n, AUC, p_Bonf) | Hand 2 | Hand 3 |
|---|---|---|---|
| h1 recto→verso | 53, 0,61, 0,063 | 20, 0,55, 1 | 12, 0,67, 0,41 |
| h2 Lesefolge | 41, 0,45, 1 | 12, 0,61, 1 | 11, 0,62, 0,105 |
| h3 innen Lv→Rr | 26, 0,48, 1 | 9, 0,72, 1 | **4, 0,73, 0,004** |
| h3 innen Rr→Lv | 26, 0,62, 1 | 9, 0,50, 1 | 4, 0,30, 1 |
| h3 außen Rv→Lr | 26, 0,45, 1 | 9, 0,59, 1 | 4, 0,23, 1 |
| h3 außen Lr→Rv | 26, 0,56, 1 | 9, 0,50, 1 | 4, 0,36, 1 |
| h4 gleicher Bogen | 314, 0,54, 0,38 | 120, 0,52, 1 | 72, 0,52, 1 |

Der einzige Treffer (Hand 3, h3 innen) beruht auf 4 Paaren, davon tragen zwei: **f94v→f95r** (S 0,081; ist zugleich Lesefolge, Lagenmitte; Pool nur 2 Seiten) und **f103v→f116r** (S 0,055, AUC 1,0). f105v→f114r liegt sogar unter dem Pool. Richtung: S(X→Y) gegen S(Y→X) ohne durchgängiges Muster. → Formal „Naht-Signal", sachlich nicht belastbar. Fast-Treffer h1 recto→verso Hand 1 (p 0,003 roh, 0,063 Bonferroni): Vorder- und Rückseite eines Blatts teilen leicht mehr, als passt zu „Blatt in einem Zug beschrieben", aber nicht signifikant.

**B2 Ketten** (formal ausgelöst; gierig + 2-opt, 30× Bootstrap über Nahtzeilen):
- Hand 1 (106 Seiten): Glieder = heutige Lesefolge 1,0 % (Zufall 0,8 %), gleiches Blatt 3,8 % (0,9 %), gleicher Bogen 7,6 % (2,9 %). Stabilität im Mittel 10 %, kein Glied ≥ 50 %. Stabile Bogenpaare aus e1–e3: 1 Kettenglied von 4 Paaren.
- Hand 2 (42): gleiches Blatt 12 % (2,4 %), gleicher Bogen 20 % (7 %); Stabilität 16 %, kein Glied ≥ 50 %. Layfield/Davis Lage 13: 40 % benachbart (Zufall 40 %).
- Hand 3 (29): gleicher Bogen 21 % (9 %); Stabilität 18 %; stabil nur f103v→f116r (53 %), f65v→f108r (53 %). Layfield/Davis Lage 20: 23 % benachbart (Zufall 33 %).
- → Ketten bevorzugen gleiches Blatt / gleichen Bogen etwa 2–3× über Zufall (passt zu Layfield/Davis „konjunkte Seiten ähnlich", hier über Hand-gleiche Kandidaten), aber **keine stabile Reihenfolge**, und ihre Lage-13/20-Folgen werden nicht gestützt.

## 4. Teil C – D-2D (`c_gegenprobe.py`, `c.out`)
v aus A1 interpoliert = 0,024 (nur diagnostisch, A formal abgebrochen). D-2D v = 0,024: Abstand **7,70** (r 0,643, L 5,18, TTR 0,355, Dichte 0,194, loc 1,72, Einzelformen 0,645, Rand-MI 0,146, Folgewort 1,9 %, Wort-MI 0,162). Gleiche Saat mit v = 0: 9,52; D sonst 7,8–8,1. Unterschied liegt in der Saatstreuung → D-2D bringt nichts. Kein Raster.

## 5. Urteil je Zeile aus §8
| Zeile | erfüllt? |
|---|---|
| Senkrechtes Abschreiben am Ort | nein (V 1,07 < 1,15; Hände 2/3 1,13/1,14; Kontrollen nicht alle um 1) |
| Nur Wortindex, nicht Ort | nein (K-idx 1,03 enthält 1, K-phys knapp darüber) |
| Kein senkrechtes Abschreiben | knapp nein (Untergrenze 1,003), Positivkontrolle v = 0,1 klar erkannt |
| Naht-Signal | formal ja (1/21, Hand 3, n = 4), sachlich zu dünn |
| Kein Naht-Signal trotz Eichung | sachlich zutreffend für h1, h2, h4 und Hände 1/2 |
| Unentschieden | — |
| **Verfahrensregel** | **Teil A abgebrochen: Modell-D-Kontrollen nicht um 1 (K-idx +5 %, K-phys −1,4 %)** |

## 6. Was daraus folgt
1. Timms „Wörter übereinander" ist im Kern Seiten-/Hand-/Positionseffekt (Karte flach). Ein Spaltenrest von etwa 2 % Kopien existiert höchstens in Currier B / Hand 2–3, nicht in Hand 1.
2. Modell D bleibt 1D; D-2D ist keine Verbesserung.
3. Seiten hängen über ihre Nahtstellen kaum aneinander. Leichte Bevorzugung gleiches Blatt/gleicher Bogen, keine rekonstruierbare Schreibreihenfolge.
4. Falls nachgeschärft wird (neuer Plan, nicht dieser): Null nach Stromabstand schichten (Wortabstand im Fließtext), damit 1D-Kopieren nicht als Senkrecht-Signal zählt; dann A für Currier B allein wiederholen.
