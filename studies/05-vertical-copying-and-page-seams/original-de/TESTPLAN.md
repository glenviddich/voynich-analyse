# Quellenkarte: die Seite als Fläche statt als Zeichenstrom (Testplan 2, 24.11.2026)

Status: **Plan, noch nichts gerechnet.** Zweiter Ansatz neben `kanalsuche/TESTPLAN.md`, diesmal aus externer Literatur hergeleitet (Abschnitt 2). Ein Durchlauf, Festlegungen gelten vor dem ersten Ergebnis.

## 1. Idee
Alle unsere Modelle (A–F, D3, K) behandeln den Text als **eine Zeile ohne Ende**: Quelle einer Kopie = die letzten 10 Wörter. Auf dem Pergament ist das nächste Wort aber von zwei Seiten umgeben: links das Vorwort, **darüber die vorige Zeile**. Frage:
1. Schreibt der Schreiber von oben ab, und zwar am **physischen Ort** (gleiche Spalte), oder ist das nur ein Positionseffekt?
2. Wenn ja: Die obersten Zeilen einer Seite haben nichts über sich. Woher nehmen sie ihr Material? Die Antwort ist eine **Schreibreihenfolge der Seiten**, gemessen am Prozess statt am Thema.

Warum das trägt: Senkrechtes Abschreiben an der Spaltenposition geht nur, wenn der Text **auf genau diesen Seiten entstanden** ist. Beim Abschreiben einer Vorlage mit anderem Zeilenfall oder beim Chiffrieren eines Klartexts steht über einem Wort nichts, was mit ihm zu tun hat. Das wäre der bisher direkteste Test „erzeugt vs. übertragen" und er hängt an keiner Sprach- oder Chiffrenannahme.

## 2. Was es extern schon gibt (Recherche 24.11., nur Abstracts/Suchtreffer, nichts nachgerechnet)
| Quelle | Aussage | Lücke, die wir füllen |
|---|---|---|
| Timm 2014 ([arXiv 1407.6639](https://arxiv.org/abs/1407.6639)), Timm & Schinner 2020 | Eindruck „ähnliche Wörter stehen übereinander", daraus Wortgitter und Selbstzitat-Modell | Eindruck + Gitter, kein Test gegen Positionseffekte |
| „Co-Occurrence Patterns in the Voynich Manuscript" ([arXiv 1601.07435](https://arxiv.org/abs/1601.07435)) | Laut Suchtreffer: erhöhte Chance, dass ein Wort dem an gleicher Position der Vorzeile gleicht; Fenster 8 Zeilen | Position = Wortindex; nicht physischer Ort; Positionseffekt nicht abgezogen (Volltext ungelesen) |
| Feaster 2022 ([CEUR 3313/12](https://ceur-ws.org/Vol-3313/paper12.pdf)) | Wortbau hängt messbar davon ab, wie weit rechts in der Zeile und wie weit unten im Absatz | **Störgröße:** gleiche Spalte ⇒ ähnliche Wörter auch ganz ohne Abschreiben |
| Stafford 2022 ([CEUR 3313/13](https://ceur-ws.org/Vol-3313/paper13.pdf)) | Galgen hängen an Absatz-/Zeilenposition, je Schreiber verschieden | dito, Absatzanfänge getrennt behandeln |
| Steckley & Steckley 2024 ([arXiv 2404.13069](https://arxiv.org/abs/2404.13069)) | Wortverteilung hängt an Zeilenrand und an der Pflanzenzeichnung | Zeilen mit Zeichnungslücke getrennt auswerten |
| Davis & Layfield 2026 (Digital Medievalist, [Pressebericht](https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds)) | Seitenähnlichkeit per LSA spricht gegen heutige Lagenordnung; innere Bogenseiten ähneln sich | Ganze-Seiten-Ähnlichkeit = bei uns Hand+Lage (ERGEBNIS b3/b4, e1–e3). Wir messen stattdessen die **Nahtstelle** Seitenende→Seitenanfang, mit Richtung |
| Stolfi Notes 052/053 | Seitenfolge über seltene gemeinsame Wörter (Bio-Teil) | themenbasiert, ohne Kalibrierung |

Nicht gefunden (kurze Suche, kein Beweis fürs Fehlen): senkrechtes Abschreiben in physischen Koordinaten mit abgezogenem Positionseffekt; Schreibreihenfolge aus Nahtstellen.
Eigener Stand dazu: Model D ist 1D (K=10). `e1–e3`: Bogenreihenfolge per Trigramm-Profil in der Lage nicht rekonstruierbar, 4 stabile Bogenpaare. `b2`: Kopierrichtung über Edit-Asymmetrie nicht messbar.

## 3. Daten und Code
- ZL 3b: `https://www.voynich.nu/data/ZL3b-n.txt`. Seitenkopf liefert `$Q` Lage, `$B` Bogen, `$H` Hand, `$L` Currier, `$I` Bildtyp.
- `tierkreis/skripte/parse.py` **erweitern**, nicht ersetzen: je Zeile zusätzlich Absatzanfang (`<%>`, Locus `@P`/`*P`), Absatzende (`<$>`), Zeichnungslücke (`<->`) mit Position. Nur Loci `P*` (Fließtext in Zeilen).
- Tokenisierung `TOK` aus `z1.py`. Modell D: `k3.genD` (q 0,8, mut 0,8, K 10); `runs.pkl`/`slots.pkl` fehlen im Ordner → `s1.py`, `s2.py` neu laufen lassen. Kennzahlen `k2.allstats`, `k2.dist`.
- Kontrolltexte: Beda, Cato (The Latin Library), Deutsch + Italienisch aus `christos-c/bible-corpus` (GitHub raw).
- Ablage: `/mnt/project-files/quellenkarte/skripte/`, `ERGEBNIS.md`. Feste Zufallssaat.

**Koordinaten je Wort** (alle drei rechnen):
- K-phys: Glyphen-Offset vom Zeilenanfang = Summe der Token aller Wörter davor + 1 je Leerzeichen. Näherung für den Ort auf dem Blatt (Zeilen sind linksbündig; keine Pixeldaten).
- K-idx: Wortnummer von links.
- K-rechts: Glyphen-Offset vom Zeilenende.
Zeilen mit Zeichnungslücke: Hauptauswertung ohne sie, Nebenauswertung mit (Lücke = unbekannte Breite).

**Ähnlichkeit:** zwei Wörter (je ≥ 2 Token) gelten als ähnlich bei Token-Editdistanz ≤ 1. Identisch und „genau 1" getrennt ausweisen.

## 4. Teil A – Quellenkarte
Für jedes Zielwort und jede Quellposition (Δz Zeilen höher, Δx Spaltenabstand): Rate R(Δz, Δx) = Anteil ähnlicher Paare. Δz = 0…8; Δx in Klassen zu 3 Glyphen von −30 bis +30 (bei Δz = 0 nur links, zusätzlich nach Wortabstand 1…10).

**Nullmodelle**
- N-pos (Hauptnull): Quellzeile ersetzt durch eine Zeile **einer anderen Seite** derselben Hand und Currier-Sprache, mit gleicher Rolle im Absatz (erste Zeile / Folgezeile), 200 Ziehungen. Enthält Feaster-Positionseffekt und Dialekt, aber kein Abschreiben.
- N-seite: Quellzeile = Zeile derselben Seite mit Abstand > 8. Trennt „gleiche Seite" von „direkt darüber".
- Überschuss E = R / R_null.

**Kennzahlen**
- A1 **Spaltentreue V** = E(Δz=1, |Δx| ≤ 3) / E(Δz=1, |Δx| > 12), gegen N-pos. Bootstrap über Seiten (1.000×), 95-%-Intervall.
- A2 V in K-phys, K-idx, K-rechts. Welche Koordinate ist am schärfsten?
- A3 Abklingen: E an der Spalte für Δz = 1…8; waagerecht E nach Wortabstand 1…10.
- A4 Bilanz: Summe der Überschuss-Treffer (R − R_null)·n waagerecht (Δz=0), senkrecht (Δz=1–3, |Δx| ≤ 6), restliche Seite. Anteile in %.
- A5 alles getrennt nach Hand 1/2/3, Currier A/B, Bildtyp.
- A6 Absatzgrenze: gilt V auch von der letzten Zeile eines Absatzes zur ersten des nächsten? Und über Zeichnungslücken?

**Kontrollen (Pflicht)**
- Beda, Cato, Deutsch, Italienisch und 20 Modell-D-Texte in Voynichs Zeilenraster gegossen (gleiche Wortzahl je Zeile). Erwartung V ≈ 1. Liegt das Intervall einer Kontrolle nicht um 1: Verfahren verzerrt → **Abbruch, melden**.
- Positivkontrolle D-2D: wie D, aber mit Wahrscheinlichkeit v ∈ {0,1; 0,3; 0,5} kommt die Kopierquelle aus der Zeile darüber, nächstliegende Spalte. Muss V > 1 zeigen und v in der richtigen Reihenfolge. Daraus Schätzung von v für Voynich (Interpolation über A1 und A4).

## 5. Teil B – Schreibreihenfolge über Nahtstellen
Nahtwert S(X→Y) = Zahl ähnlicher Wortpaare zwischen den letzten 3 Zeilen von X und den ersten 3 Zeilen von Y, geteilt durch die Zahl möglicher Paare; Variante mit Spaltengewicht aus A3, falls A ein Signal zeigt.

- **B0 Eichung (zuerst!):** Jede Seite mit ≥ 12 Zeilen in der Mitte durchschneiden. Echte Fortsetzung gegen Scheinfortsetzungen (Anfänge anderer Seiten gleicher Hand + Currier-Sprache, bevorzugt gleiche Lage). Kennzahl AUC und Trefferquote Rang 1. **Ist AUC < 0,60: Teil B endet hier mit „nicht trennscharf".** Sonst ist B0 die Obergrenze für B1.
- **B1 echte Seitenwechsel**, je Hand, Kandidaten nur gleiche Hand. Geprüfte Reihenfolgen (aus Blattnummer, `$Q`, `$B`; Bogen = Blatt L vorn + Blatt R hinten in der Lage):
  - h1 Vorderseite → Rückseite desselben Blatts
  - h2 heutige Lesefolge (Rückseite → nächstes Blatt)
  - h3 gleiche Bogenfläche, aufgeschlagen: innen L-verso → R-recto; außen R-verso → L-recto (beide Richtungen einzeln)
  - h4 gleicher Bogen, irgendeine Seite
  - h0 zufällige Seite gleicher Hand und Lage (Basis)
  Je Hypothese AUC gegen h0, Permutations-p (5.000×), Bonferroni über Hypothesen × Hände.
- **B2 nur bei Signal in B1:** je Hand die Kette mit maximalem Gesamt-Nahtwert (gierig + 2-opt), 30× Bootstrap über Zeilen. Abgleich mit heutiger Bindung, mit unseren stabilen Bogenpaaren (f1+f8↔f42+f47, f3+f6↔f17+f24, f18+f23↔f44+f45, f27+f30↔f49+f56) und mit Davis/Layfield (nur soweit aus Volltext belegbar).
- Richtung ergibt sich aus der Naht selbst: S(X→Y) gegen S(Y→X).

## 6. Teil C – eine Gegenprobe am Generator (kein Feintuning)
D-2D mit dem in A geschätzten v, sonst unveränderte D-Parameter: 9 Kennzahlen + Gesamtabstand (D: 7,8). Nur berichten. Kein Parameter-Raster.

## 7. Ablauf
0. Daten, Parser-Erweiterung, Pickles, D nachrechnen (Abstand 7–9, sonst Abbruch). 20 Minuten Volltext-Blick in arXiv 1601.07435 und Davis/Layfield: was genau wurde gemessen? Notieren, Plan nicht ändern.
1. Kontrollen und Positivkontrolle für Teil A.
2. Teil A auf Voynich.
3. B0, dann ggf. B1, B2.
4. Teil C.
5. Ablage.
Rechenaufwand: Paarvergleiche innerhalb 8 Zeilen, ~38k Wörter, mit Nullziehungen unter 10 Minuten je Skript, wenn Ähnlichkeit über einen Index (Wort → Nachbarformen) statt paarweise gerechnet wird.

## 8. Was welches Ergebnis bedeutet
| Ergebnis | Bedingung | Bedeutung |
|---|---|---|
| **Senkrechtes Abschreiben am Ort** | V-Intervall > 1 und V ≥ 1,15 gegen N-pos, in mind. 2 von 3 Händen; K-phys schärfer als K-idx; Kontrollen um 1 | Text ist auf diesen Seiten entstanden, der Schreiber sah beim Schreiben nach oben. Übertragung aus Vorlage mit anderem Zeilenfall und jede Klartext-getriebene Chiffre müssten das zusätzlich erklären. Stärkstes Argument bisher für „erzeugt". Einschränkung: zeilengetreue Abschrift einer so erzeugten Vorlage bleibt möglich. |
| **Nur Wortindex, nicht Ort** | V > 1 in K-idx, nicht in K-phys | eher Gewohnheit „n-tes Wort der Zeile" als Hinsehen. Schwächer, notieren. |
| **Kein senkrechtes Abschreiben** | V-Intervall enthält 1 gegen N-pos, Positivkontrolle bei v = 0,1 erkannt | Timms Eindruck ist Positionseffekt (Feaster). D bleibt 1D. Sauberer Negativbefund. |
| **Naht-Signal** | B0 AUC ≥ 0,60 und eine Hypothese h1–h4 signifikant über h0 | Schreibreihenfolge messbar; h3/h4 > h2 hieße: bogenweise vor dem Binden beschrieben. |
| **Kein Naht-Signal trotz Eichung** | B0 ≥ 0,60, h1–h4 ≈ h0 | Jede Seite beginnt neu, ohne Bezug zur vorigen. Auch das ist ein Befund über den Prozess. |
| Unentschieden | Positivkontrolle v = 0,1 nicht erkannt bzw. B0 < 0,60 | so berichten, nicht als Ausschluss. |

Fallen: (1) Positionseffekt täuscht Abschreiben vor → nur N-pos zählt. (2) Seiten-Wortschatz → N-seite. (3) K-phys ist Näherung; Glyphenbreiten verschieden → Klassenbreite 3, nicht feiner. (4) Kurze Schlusszeilen von Absätzen verschieben nichts, weil linksbündig; zentrierte Titelzeilen (Locus `Pt`) ausschließen. (5) Hand, Lage, Bildtyp hängen zusammen → immer innerhalb Hand vergleichen.

## 9. Ablage (Denis' Regel)
`/mnt/project-files/quellenkarte/ERGEBNIS.md` mit Methode, Karten (Tabelle Δz × Δx), V je Koordinate/Hand, Bilanz, B0/B1-Tabellen, Urteil je Zeile aus Abschnitt 8. Memory `voynich-quellenkarte` nachtragen, auch bei Abbruch.

## Geparkt, mit Grund
Bild-Anker Kräuter↔Pharma: Stolfi listet 9 sichere Bildpaare (f1v, f18v, f19r, f23r, f32v, f37v, f47v ↔ f102; f48r, f48v ↔ f89v3) plus f39r ↔ f95r2 ([Report 091](https://ic.unicamp.br/~stolfi/voynich/Notes/091/report/report_091.html)). Wäre ein Bedeutungstest mit äußerem Anker. Nicht im Plan, weil die Zuordnung „Pflanze Reihe/Spalte → Label in ZL" Bildarbeit braucht und N = 9 wenig Trennschärfe hat; in Foren informell ohne Erfolg versucht. Kandidat für später, mit Denis' Bildbewertung.
