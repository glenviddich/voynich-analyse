# Tierkreis f70v2–f73v: statistische Prüfung (ZL 3b, 23.11.2026)

Daten: ZL3b-n.txt (voynich.nu), 12 Seiten, 299 Figuren-Labels, 951 Ringtext-Wörter.
Skripte: `skripte/` (aufrufen aus `skripte/` mit ZL-Datei unter `../dl/ZL.txt` oder Pfad anpassen in parse.py).

## Fakten
| Test | Ergebnis |
|---|---|
| Labels je Zeichen | 30 (Widder/Stier je 15+15 auf hell/dunkel, Zwillinge 29 + 1 unbeschriftet). 10 Zeichen = 300 → Grad-/Tagesstruktur, **nicht** 28 Mondstationen |
| Ringaufteilung | meist 10/20 (bzw. 10+5 je Halbseite, 4+16+10) → dekan-kompatibel, aber 10er-Ring unterscheidet sich im Präfix nicht vom Rest |
| Anlaut Labels | 70 % o- (ot 28, ok 25, o 16, op/of 7) vs. 21 % im Rest-MS; q- fast nie (0,3 % vs 14,7 %) |
| Tagesnummer 1–30 im Label? | **Nein.** Gleiche Labels/Stämme/Endungen stehen *häufiger im selben Zeichen* als zufällig (ganzes Wort z=2,1; Stamm z=2,6; Endung-3 z=3,8). Zahlwörter müssten sich innerhalb eines Zeichens gerade nicht wiederholen |
| Nachbar-Labels im Ring ähnlicher? | kaum (Editdistanz 0,669 vs 0,679, p=0,08) |
| Labels im Ringtext derselben Seite | 28 vs. 23 auf fremden Seiten → Ringtext ist keine Namensliste der Figuren |
| Drift über die Zeichenfolge | ot-Anteil fällt von 50–80 % (Fische/Widder) auf 7–27 % (Löwe–Schütze); Labels mit ≥1 e steigen von 0–13 % auf 60–73 %. Gruppe Fische–Krebs vs Löwe–Schütze p=0,002 (Seitenpermutation) |
| Ringtext | zeigt diese Drift **nicht** → Labels haben eigene Erzeugungsgeschichte |
| Bruchstelle | zwischen f72r3 (Krebs) und f72v3 (Löwe) = Vorder-/Rückseite desselben Faltblatts |

## Einordnung
- Labels verhalten sich wie im Bausteinstrom-Modell: lokale Abwandlung naher Wörter + langsame Drift. Keine feste Tabelle (Gradsterne, Steine, Tagesheilige), die aus einer Vorlage abgeschrieben wurde – eine echte Liste aus 300 Eigennamen hätte keine Drift und keine Häufung innerhalb eines Zeichens.
- Mondstationen (Manazil, Alfonsinische Tafeln): 28 Stationen à 12°51' passen nicht zur 30er-Zählung; Figurenzahl und Sterne folgen Graden. Kein sinnvoller Statistiktest ohne gesicherte Lesereihenfolge.
- Monatsnamen (Lateinschrift, später nachgetragen, 15. Jh.): Debatte Okzitanisch vs. nordostfranzösisch, ungelöst ([Stolfi](https://ic.unicamp.br/~stolfi/voynich/99-02-16-month-names), [ciphermysteries](https://ciphermysteries.com/tag/occitan), [Voynich Ninja](https://www.voynich.ninja/printthread.php?tid=5299)). Sagen über den Ursprungstext nichts, nur über einen späteren Besitzer.
- Bildparallelen mit 30 Figuren/Sternen pro Zeichen: Gradastrologie (z. B. Lapidario Alfons X., [Ninja-Thread](https://www.voynich.ninja/printthread.php?tid=2091)), deutsch/schweizerische Bäder-Hypothese ([ciphermysteries](https://ciphermysteries.com/2017/07/22/zodiac-bath-hypothesis)) – beide ungetestete Bildvergleiche, kein Textbezug.

## Offen / nächster sinnvoller Schritt
- Drift-Test auf Pflanzen-/Bio-Labels: gleiche Kurve? Dann ist sie Schreib-Gewohnheit, kein Inhalt.
- Lesereihenfolge: Ringstartmarker (ZL-Kommentare) mit Kopier-Asymmetrie (Quelle→Kopie) prüfen.

---
# Folgeprüfungen (23.11.2026, später)

## 1. Drift: Tierkreis-Eigenheit oder Schreibgewohnheit? (`b1.py`)
Rangkorrelation Merkmal ~ Seitenfolge, Permutation der Seitenreihenfolge.

| Kapitel | ot-Anlaut 1.→2. Hälfte | e-haltig 1.→2. Hälfte |
|---|---|---|
| Tierkreis-Labels | 48→14 % (ρ −0,79, p 0,003) | 19→58 % (ρ +0,73, p 0,011) |
| Pharma-Labels | 22→13 % (ρ −0,64, p 0,011) | 18→19 % (n.s.) |
| Bio-Labels | 21→17 % (n.s.) | n.s. |
| Tierkreis-Ringtext | n.s. | n.s. |
| Kräuter-Fließtext | konstant 4 % | 19→29 % (p<0,001, = bekannter Currier-A→B-Effekt) |

→ Rückgang von ot- gibt es auch bei den Pharma-Labels = allgemeine Label-Gewohnheit. Der starke e-Anstieg ist nur bei den Tierkreis-Labels zu sehen. Teilweise Gewohnheit, teilweise Tierkreis-eigen.

## 2. Lesereihenfolge über Kopier-Asymmetrie (`b2.py`)
Kalibrierung an Fließtext (Richtung bekannt): Paare naher Kopien (Editdistanz 1, Fenster 10 Wörter), 3.383 Paare. Einfügen vs. Löschen −0,026, 95 %-KI [−0,059; +0,006]; Ringtexte zeigen +0,033, also das andere Vorzeichen.
→ **Der Kopierprozess hinterlässt keine erkennbare Richtung.** Für die Labels (Uhrzeigersinn +0,07, Gegenrichtung −0,05 bis −0,14, nur 28–99 Paare) lässt sich deshalb nichts ablesen. Die Methode taugt nicht. Ergebnis negativ.

## 3. Kapitelübergreifend: sind Text und Bild vermischt? (`b3.py`, `b4.py`)
Seiten ≥40 Wörter (219), Profil aus Zeichen-Trigrammen, Kosinus.
- 1-NN sagt das Bildkapitel zu 84 % richtig vorher (Zufall 36 %). Lässt man aber dieselbe Lage weg, sind es nur noch 55 % (Zufall 32 %). Bei gleicher Hand und fremder Lage: 55 % gegenüber 47 % Zufall.
- **Lage schlägt Kapitel:** Bei gleicher Hand und gleichem Kapitel ähneln sich Seiten derselben Lage stärker in 163 von 179 Fällen.
- Mit Hand kontrolliert, nur fremde Lagen: Seiten gleichen Kapitels sind sich in 70 % der Fälle ähnlicher (p<0,001). Getragen wird das von Hand 1 (Kräuter vs. Pharma, 77/94 bzw. 16/16) und Hand 4 (Tierkreis 12/12). **Bei den Händen 2, 3 und 5 verschwindet der Kapiteleffekt**: Hand 2 Kräuter +0,017 (13/20), Hand 3 Sterne −0,089 (1/24), Hand 5 Kräuter −0,076 (0/4).
- Kräuterseiten, deren textlich nächster Nachbar in einem anderen Kapitel liegt: f26r→f76v (Bio, 0,91), f31r→f108v (Sterne), f41v/f48r→f105r (Sterne), f46r/f57r/f66v→f66r (Text), f94v→f85r1, f95v1→f106v, f17v/f90r2/f90v1/f96r→Pharma. Insgesamt 34 von 219 Seiten.
- Phrasen (Wort-3-Gramme auf mehreren Seiten): 76 kapitelübergreifend, bei zufälliger Kapitelzuordnung wären 94 zu erwarten. Phrasen bleiben also eher im Kapitel. Die übergreifenden Paare folgen der Currier-Sprache (Bio–Sterne 23, beide B), nicht dem Bildinhalt.

**Einordnung:** Der Text ist in erster Linie nach Schreiber und Lage (Produktionseinheit) gegliedert, erst in zweiter Linie nach Bildkapitel. Bei Hand 1 und 4 hängt der Text am Kapitel. Bei Hand 2, 3 und 5 lesen sich Kräuterseiten wie Bio-, Sterne- oder Textseiten derselben Hand. Für diese Hände passt „Text und Bild unabhängig“ besser als „ein Kapitel = ein Inhalt“. Beweis ist das keiner: Hand, Lage und Kapitel sind stark miteinander verknüpft, und Hand 3/5 stehen auf wenigen Seiten.

---
# Eigener Schlüssel pro Schreiber/Lage? (Nomenklator, Alberti-Prinzip, Drehscheibe), 23.11.2026
Hypothese: Die Gliederung nach Schreiber und Lage entsteht, weil jede Einheit einen eigenen Schlüssel oder ein eigenes Codebuch hatte. Alberti (1467) zählt hier nur als Prinzip. Einheiten: 5 Schreiber ($H), 18 Lagen ($Q), Fließ- und Ringtext.

| Test | Ergebnis |
|---|---|
| Gemeinsamer Wortschatz (`c1/c2`, gleich große Stichproben) | Fremde Einheit deckt 38–39 % der Tokens ab, die andere Hälfte derselben Einheit 48–49 %. Gut 80 % des Wortschatzes sind also über die Grenzen hinweg gleich. |
| Eigener Zeichenschlüssel (`c2`, Hill-Climb über Zeichentausch) | Echte Paare gewinnen im Mittel +0,4 bis +0,5 Prozentpunkte (max. +4). Kontrolle: eine künstlich verschlüsselte Hälfte fällt auf 0–2 % Abdeckung, und der Algorithmus holt sie meist auf ~48 % zurück. **→ kein eigenes Zeichenalphabet pro Schreiber oder Lage** |
| Eigenes Codebuch (`c3`, Wörter ≥5× in der Einheit und nirgends sonst) | Schreiber 1: 2,2 % der Tokens (Zufall 0,4 %). Schreiber 2–5: n.s. Lagen: 0 bis 2 % (nur Lage H p=0,03 bei 17 Tests). Innerhalb der Kräuterseiten Schreiber 1 13 % und Schreiber 2 10 % eigene Wörter = bekannter Currier-A/B-Unterschied. **→ Dialekt-/Stilunterschiede ja, getrennte Codebücher nein**: Bei eigenem Nomenklator müsste der Großteil der Wörter exklusiv sein. |
| Drehscheibe, Schlüssel pro Zeile neu (`c3/c4`) | Rohtest überall „signifikant“, aber das ist der bekannte Zeilenpositions-Effekt. Bereinigt sind die Werte uneinheitlich und schwach, kein Schreiber zeigt eine feste Periode. |
| Drehscheibe, fortlaufender Schlüssel (`c5`, Transinformation Wort j ↔ j+Abstand) | Die Kurven fallen nach Abstand 1 und laufen dann flach. Signifikante lokale Gipfel: 2 von 56 Tests (Lage N bei 3, Lage T bei 8), zufällig wären etwa 3 zu erwarten. **→ keine Periode** |

**Einordnung:** Schreiber und Lagen teilen denselben Wortschatz und dasselbe Zeichensystem. Sie unterscheiden sich in Häufigkeiten und in einigen Lieblingswörtern, wie es Dialekte, Schreibgewohnheiten oder Themen erzeugen. Das widerlegt Schlüssel, die den Text spürbar verändern (Zeichenschlüssel, getrenntes Codebuch, periodische Scheibe). Nicht ausgeschlossen ist ein *gemeinsamer* Nomenklator für alle, aber der wurde im alten Chat schon fürs ganze Buch verworfen. Die Gliederung nach Lage lässt sich einfacher mit dem Kopiermodell erklären: Wörter werden aus den jüngsten ~10 Wörtern abgewandelt, deshalb ähnelt Text, der in einem Durchgang geschrieben wurde, sich selbst.

---
# Historische Chiffren einzeln und kombiniert (23.11.2026)
Methode: Die Verfahren werden auf echten lateinischen Text angewendet (Beda, Historia ecclesiastica, ~42k Wörter, The Latin Library; Kontrolle Caesar, Bellum Gallicum). Danach werden die Kennzahlen mit Voynich (ZL, 36k Wörter, ch/sh/cth/ckh/cph/cfh als je ein Zeichen) verglichen. Skripte `d1.py` (Tabelle in `d1.out`), `d2.py` (Bustrophedon).
Kennzahlen: h2/h1 = Vorhersagbarkeit des nächsten Zeichens (klein = starr), Nahkopien = Anteil Wörter mit einem Wort aus den letzten 10, das sich um genau 1 Zeichen unterscheidet. Wdh = gleiches Wort direkt hintereinander. PosB = Bindung der Zeichen an Wortanfang/-mitte/-ende.

| | h2/h1 | Wortlänge | Nahkopien | Wdh | PosB |
|---|---|---|---|---|---|
| **Voynich** | **0,58** | **4,5** | **27,5 %** | **0,8 %** | **0,18** |
| Latein (Beda / Caesar) | 0,85 / 0,84 | 6,1 | 3,7 % | 0,0 % | 0,04 |

| Verfahren | ausgeschlossen? | Begründung (Zahl) |
|---|---|---|
| Caesar-Verschiebung, Atbasch, Kama-Sutra, Fantasiealphabet (Notae, Litterae ignotae) | **ja** (Sonderfälle der einfachen Ersetzung, schon im alten Chat) | Jede 1:1-Ersetzung lässt alle Kennzahlen unverändert: h2/h1 bleibt 0,85, Voynich hat 0,58. Simuliert und bestätigt: alle vier Zeilen identisch mit Latein. |
| Homophone Ersetzung | **ja** | Homophone *erhöhen* die Entropie: h1 von 3,95 auf 6,10, h2/h1 bleibt 0,85, Nahkopien fallen auf 1,1 %. Voynich zeigt das Gegenteil. |
| Polybios-Quadrat | **ja** | Wortlänge verdoppelt sich auf 12,2 (Voynich 4,5), das Alphabet schrumpft auf 5 bzw. 10 Zeichen (Voynich ~25–44), Nahkopien 0,8 %. |
| Skytale / Zeichen-Transposition | **ja** | Zerstört die Wortstruktur: h2/h1 0,98, PosB 0,00. Voynich ist hoch strukturiert (0,58 / 0,18). |
| Rückwärtsschrift (ganzer Text) | **nein, aber bedeutungslos** | Spiegeln ändert keine Kennzahl (0,85 → 0,85). Ist Voynich gespiegelt, bleibt dasselbe Rätsel. |
| Bustrophedon (Zeilen abwechselnd gespiegelt) | **ja** | Dann müsste q in jeder zweiten Zeile am Wortende stehen. Real: q am Wortanfang 15,1 % bzw. 15,4 %, am Wortende in beiden Zeilenarten 0,00 % (27.351 Wörter, erste Absatzzeile ausgenommen). Auch die Wortreihenfolge kippt nicht: Übergang „y-Wort → q-Wort“ zu umgekehrt 1,50 vs. 1,39. |
| Anagramm, zufällig | **ja** | h2/h1 0,99, PosB 0,00. Struktur weg. |
| Anagramm, feste Sortierregel | **teilweise passend, dennoch nein** | Bester Einzelkandidat für die Starrheit: h2/h1 0,62, PosB 0,13. Aber Nahkopien nur 4,3 % statt 27,5 %, Wortlänge 6,1 statt 4,5, keine direkten Wiederholungen. Erklärt die Kopierstruktur nicht. |
| Zahlen / Gematrie (Wortsumme als Zahlwort, griechisches Muster) | **ja als Text-Chiffre** | Strukturell erstaunlich nah: h2/h1 0,56, PosB 0,25, Nahkopien 36,5 %. Aber Gematrie ist nicht umkehrbar: 11.820 lateinische Wortformen ergeben nur 1.016 Zahlwerte. Voynich hat 7.579 Wortformen, TTR 0,29 statt 0,09, Wortlänge 4,5 statt 2,6. Mit Homophonen (Kombi) steigt TTR auf 0,67, aber die Nahkopien fallen auf 9,8 %. |
| Vokalstriche (Notae, Bonifatius-Prinzip: a=i, e=ii …) | **ja** | Wortlänge 11,5, h1 1,86, h2/h1 1,02. Passt nirgends. |
| Nomenklator (früh) | **ja** (alter Chat, ganzes Buch; heute zusätzlich je Schreiber/Lage) | Siehe Abschnitt „Eigener Schlüssel“: gut 80 % gemeinsamer Wortschatz, 0–2 % einheitseigene Wörter. |

**Kombinationen** (Schichtung auf Beda):
| Kombi | h2/h1 | Länge | Nahkopien | Urteil |
|---|---|---|---|---|
| sortiert + homophon | 0,70 | 6,1 | 1,2 % | nein: Homophone machen die Starrheit kaputt |
| Notae + sortiert | 0,65 | 11,5 | 6,6 % | nein: Länge |
| Polybios (getrennt) + sortiert | 0,47 | 12,2 | 1,6 % | nein: Länge, Alphabet 10 |
| Skytale + sortiert | 0,70 | 4,5 | 6,0 % | nein: Nahkopien |
| Gematrie + homophon | 0,61 | 2,6 | 9,8 % | nein: Länge, nicht umkehrbar |
| aus dem alten Chat: 108 Pipelines aus Epochenverfahren | – | – | – | nein |

**Gegenprobe mit dem Kopiermodell** *(überholt, siehe Korrektur im nächsten Abschnitt: die 27,5 % sind überwiegend Wortraum-Dichte, nicht lokales Kopieren)*: Kein umkehrbares Verfahren und keine Kombination kommt über 6,6 % Nahkopien. Voynich hat 27,5 %, Latein 3,7 %. Eine Chiffre bildet die Ähnlichkeiten des Klartexts nur ab, sie erzeugt keine neuen. Außerdem erzeugt keine davon direkte Wortwiederholungen (Voynich 0,8 %, alle Chiffren ≤ 0,1 %). Die Kopierstruktur muss also vor oder neben einer etwaigen Verschlüsselung entstanden sein: Entweder war der Klartext selbst extrem formelhaft, oder der Text wurde erzeugt und nicht verschlüsselt.
**Nicht geprüft:** ein formelhafter Klartext (Rezept- oder Tabellenlatein) statt Erzählprosa als Ausgangsmaterial. Das wäre der faire nächste Test, weil er die Nahkopien des Klartexts hebt.

*Hinweis:* In `parse.py` wurden Wörter an Zeichnungslücken (`<->`, 627 Stellen) verklebt. Behoben, alle Kernergebnisse erneut gerechnet. Abweichungen ≤ 3 Prozentpunkte, keine Aussage hat sich geändert.

---
# Formelhafter Klartext als Ausgangsmaterial (23.11.2026, spät)
Klartexte: Apicius (Kochrezepte, 7,7k Wörter), Cato *De agri cultura* (Anweisungen/Rezepte, 15,7k), Columella Buch 12 (Konservierrezepte, 15,7k). Dazu eine **künstliche** Gradtabelle im Lapidario-Stil (12 Zeichen × 30 Grad, bewusst extremes Formelwerk, nur als Obergrenze). Darauf jeweils: Klartext, Sortier-Anagramm, Notae+sortiert, Polybios+sortiert, Gematrie, Gematrie+Homophon. Skripte `d3.py`, `d4.py`, `d5.py`, Tabelle `d5.out`.

**Neue Kontrolle:** Wie viele Nahkopien gäbe es, wenn man die Wortreihenfolge mischt? Dieser Wert misst die *Wortraum-Dichte*, also wie viele Wortformen sich nur um ein Zeichen unterscheiden. Erst der Rest geht aufs *lokale* Kopieren.

| | TTR | Dichte (gemischt) | Nahkopien | lokal × |
|---|---|---|---|---|
| **Voynich** | **0,29** | **18,0 %** | **27,5 %** | **1,52** |
| Beda Prosa | 0,47 | 3,5 % | 3,7 % | 1,06 |
| Cato Klartext | 0,34 | 4,5 % | 6,2 % | **1,39** |
| Apicius / Columella Klartext | 0,24 / 0,38 | 5,1 / 4,4 % | 5,6 / 4,5 % | 1,10 / 1,01 |
| beste Kombi bei TTR 0,2–0,4 (Cato Notae+sort) | 0,30 | 9,2 % | 10,0 % | 1,09 |
| Gematrie (alle Klartexte) | 0,08–0,09 | 36–40 % | 37–40 % | ~1,0 |
| Kunst-Tabelle Klartext / sortiert | 0,01 | 11,6 / 12,1 % | 20,0 / 20,8 % | 1,72 |

**Ergebnis:**
1. **Korrektur zum vorigen Abschnitt:** Die 27,5 % Nahkopien bei Voynich stammen größtenteils aus dem dichten Wortraum. Gemischt bleiben 18,0 % übrig, lokal liegt der Faktor bei 1,52. Formelhafter Klartext schafft eine ähnliche lokale Häufung: Cato erreicht 1,39, die Kunst-Tabelle 1,72. **Das lokale Kopieren allein schließt eine Chiffre also nicht aus.** Rezeptlatein erklärt es zu großen Teilen.
2. Was keine Kombination schafft: **ein dichter Wortraum (18 %) bei großem Wortschatz (TTR 0,29) zugleich.** Bei einem Wortschatz wie Voynich (TTR 0,2–0,4) liegt die Dichte höchstens bei 9,2 %, also halb so hoch, und das mit doppelter Wortlänge. Die Dichte von Voynich erreicht man nur mit winzigem Wortschatz (Gematrie TTR 0,09, nicht umkehrbar; Kunst-Tabelle TTR 0,01).
3. Damit bleibt der *Wortbau* als harter Befund: viele kurze Wortformen, die sich um ein Zeichen unterscheiden, und trotzdem viele verschiedene Formen. Das passt zu einem Baukastensystem (Präfix/Kern/Suffix, vgl. ~37 Bausteine) und nicht zu einer Buchstaben-Chiffre auf Latein.

**Grenzen:** Die Klartexte sind lateinisch. Eine Sprache mit kurzen, stark flektierten Wörtern und kleinem Lautinventar wäre dichter. Das ist nicht getestet, weil die Sprachkandidaten im alten Chat schon einzeln geprüft wurden. Die Kunst-Tabelle ist erfunden und dient nur als Obergrenze.

---
# Bogenreihenfolge (24.11.2026, nachts) — `e1.py`, `e2.py`, `e3.py`
Bifolien aus ZL-Angaben ($Q = Lage, $B = Bogen in der Lage). 50 Bögen mit ≥150 Wörtern, Profil aus Zeichen-Trigrammen.

- **Die heutige Bindung ist nicht zufällig.** Der Pfad durch die Bögen ist kürzer als bei zufälliger Reihenfolge: Hand 1 (26 Bögen) p=0,001, Hand 3 (8) p=0,03, Hand 2 (11) p=0,09.
- **Innerhalb einer Lage lässt sich die Reihenfolge nicht zurückrechnen:** Benachbarte Bögen sind sich nicht ähnlicher als entferntere (0,825 vs. 0,846).
- **Bootstrap-stabile Bogenpaare über Lagengrenzen** (Hand 1, mindestens 28 von 30 Wiederholungen): f1+f8 ↔ f42+f47 (30/30), f3+f6 ↔ f17+f24 (28/30), f18+f23 ↔ f44+f45 (29/30), f27+f30 ↔ f49+f56 (28/30). Außerdem eine Pharma-Gruppe aus f87+f90 (Kräuter), f88+f89, f93+f96, f99+f102 und f100+f101.
- **Einordnung:** Das sind Kandidaten für *gemeinsame Schreibdurchgänge*. Ein Nachweis falscher Bindung ist es nicht: Bögen aus einem Durchgang können ganz regulär in verschiedenen Lagen gelandet sein. Prüfbar wird das erst mit Bildmerkmalen (Tinte, Pflanzentyp, Farbe) derselben Paare. Dafür braucht es Bilder bzw. Denis' Bildbewertung.

# Sprachtest Wortraum-Dichte — `f1.py`, `f2.py`
Korpora: Koran Suren 2–9 (unvokalisiert, ~25k Wörter), dieselben Suren als *Rasm* (Grundform ohne diakritische Punkte, wie in frühen Handschriften), Hebräisch Gen+Ex (WLC, unpunktiert, 36k). Mittelniederdeutsch, Hawaiianisch und Maori ließen sich nicht laden (Wikimedia hat abgeblockt, Rate-Limit). **Nicht getestet.**

| | h2/h1 | Länge | TTR | Dichte (gemischt) | Nahkopien | lokal × | PosB |
|---|---|---|---|---|---|---|---|
| **Voynich** | **0,58** | **4,48** | **0,29** | **18,2 %** | **27,5 %** | **1,51** | **0,18** |
| Latein Beda / Cato | 0,85 / 0,83 | 6,1 / 5,4 | 0,47 / 0,34 | 3,5 / 4,2 % | 3,7 / 6,2 % | 1,06 / 1,49 | 0,04 |
| Arabisch unvokalisiert | 0,80 | 4,25 | 0,32 | 8,4 % | 10,2 % | 1,21 | – |
| Arabisch Rasm | 0,91 | 4,25 | 0,30 | 12,9 % | 14,7 % | 1,14 | – |
| Hebräisch unpunktiert | 0,82 | 3,79 | 0,29 | 9,1 % | 12,7 % | 1,40 | – |
| Arabisch unvok. + sortiert | 0,65 | 4,25 | 0,31 | 8,4 % | 9,9 % | 1,17 | 0,13 |
| **Arabisch Rasm + sortiert** | **0,67** | **4,25** | **0,24** | **18,7 %** | **20,0 %** | 1,07 | **0,16** |
| Hebräisch + sortiert | 0,66 | 3,79 | 0,26 | 12,3 % | 15,7 % | 1,28 | 0,15 |

**Ergebnis:**
1. Konsonantenschriften liegen bei Wortlänge und Dichte 2–3× näher an Voynich als Latein (Dichte 8–13 % statt 3,5–4 %), bei gleichem Wortschatz. Pur fallen sie aber bei der Starrheit durch (0,80–0,91 statt 0,58). Weil eine 1:1-Ersetzung die Starrheit erhält, scheidet „Arabisch/Hebräisch + einfache Ersetzung“ aus.
2. **Arabischer Rasm mit sortierten Buchstaben** ist das am besten passende Modell, das wir bisher gerechnet haben: Dichte 18,7 % (Voynich 18,2 %), Länge 4,25, Positionsbindung 0,16, Starrheit 0,67. Abstriche: Starrheit noch 0,09 zu hoch, lokaler Faktor 1,07 statt 1,51, Wortschatz etwas kleiner (0,24).
3. **Gegenprobe, ob Voynich wirklich sortiert ist** (`f2.py`): Unter der besten festen Zeichenordnung halten 86 % der Zeichenpaare die Ordnung ein, aber nur 58,5 % der Wörter sind komplett geordnet (Latein 63 % / 13 %, sortierter Text 100 %). **Voynich ist stark geordnet, aber nicht sortiert.** Eine reine Sortier-Anagrammierung ist damit ausgeschlossen. Was bleibt: eine feste Reihenfolge von Positionen im Wort mit Ausnahmen, also eine Slot-Grammatik.
4. Einordnung: Kein Hinweis auf Arabisch als Klartext. Gezeigt ist nur, dass ein Abjad-artiger Klartext (Konsonanten, keine Vokale, wenige Grundzeichen) mit einer Ordnungsregel Voynichs Statistik *ungefähr* nachbildet und Latein das nicht kann. Rasm und Sortieren verlieren beide Information: Lesbar wäre so ein Text nur mit Kontext. Crowe 2022 (konkrete Zuordnung) bleibt widerlegt.

# Vokale weglassen + Chiffrierung (Denis' Idee „wrdn = werden“) — `g1.py`
Latein (Beda, Cato), Vokale a e i o u y gestrichen, Varianten: alle Vokale weg / Anfangsvokal bleibt / Vokale weg + sortiert. Eine anschließende 1:1-Chiffre ändert an den Kennzahlen nichts. Deutsch nicht getestet, weil Project Gutenberg gerade in Wartung war und kein Korpus zu laden war. Das Prinzip ist dasselbe.

| | h2/h1 | Länge | TTR | Dichte | lokal × | PosB | zusammengefallene Wortformen |
|---|---|---|---|---|---|---|---|
| **Voynich** | **0,58** | **4,48** | **0,29** | **18,1 %** | **1,52** | **0,18** | – |
| Beda ohne Vokale | 0,88 | 3,27 | 0,33 | 29,7 % | 1,02 | 0,04 | 37 % |
| Beda Anfangsvokal bleibt | 0,81 | 3,62 | 0,36 | **16,2 %** | 1,02 | 0,10 | 30 % |
| Beda ohne Vokale + sortiert | 0,71 | 3,27 | 0,24 | 33,9 % | 1,01 | 0,12 | 60 % |
| Cato ohne Vokale | 0,85 | 2,91 | 0,22 | 36,5 % | 1,06 | 0,06 | 39 % |
| Cato Anfangsvokal bleibt | 0,78 | 3,20 | 0,25 | 23,9 % | 1,06 | 0,11 | 31 % |

**Ergebnis:** Vokale wegzulassen erzeugt sofort den dichten Wortraum. Mit Anfangsvokal ist die Dichte praktisch gleich (16,2 vs. 18,1 %). Damit ist das neben dem Abjad die zweite einfache Erklärung für die Dichte. Zwei Haken: (1) Die Wörter werden zu kurz (3,2–3,6 statt 4,5), Voynich-Wörter enthalten also mehr als ein Konsonantengerüst. (2) Die Starrheit bleibt bei 0,78–0,88 statt 0,58. Selbst Sortieren bringt nur 0,71. **Vokallos + 1:1-Chiffre ist damit ausgeschlossen.** Vokallos + Ordnungsregel + Auffüllung (etwa Füllzeichen oder Vokalandeutung wie e/ee/i/ii) bleibt als Modellfamilie offen, ist aber noch nicht gebaut.

# Vokallos + feste Ordnung + Vokalmarker, 19 Sprachen (24.11.2026) — `h1.py`, `h1.out`
Korpus: Bibel-Parallelkorpus (christos-c/bible-corpus, GitHub), je die ersten 20.000 Wörter. Gleicher Inhalt in allen Sprachen, damit fairer Vergleich. Sprachen: Latein, Deutsch, Niederländisch, Englisch, Französisch, Italienisch, Spanisch, Tschechisch, Polnisch, Griechisch, Hebräisch, Arabisch (naheliegend) sowie Türkisch, Finnisch, Ungarisch, Albanisch, Maori, Indonesisch, Vietnamesisch (nicht naheliegend). Hawaiianisch, Suaheli und Baskisch fehlen im Korpus.
Modelle (eine nachgeschaltete 1:1-Chiffre ändert nichts): M0 Klartext · M1 vokallos, Anfangsvokal bleibt · M2 Vokale → Marker e (vorn) / i (hinten) an Ort und Stelle · M3 Konsonanten fest sortiert + Vokalanzahl als e-Lauf nach dem 1. Konsonanten · M4 Konsonanten sortiert + e/i-Markerblock nach dem 1. Konsonanten.
Voynich (20k Wörter): h2/h1 0,58 · Länge 4,31 · TTR 0,30 · Dichte 19,8 % · PosB 0,18.

**Beste 10 (Abstand zu Voynich, kleiner = näher):** Arabisch M3 3,4 · Hebräisch M3 3,8 · Deutsch M4 4,1 · Latein M4 4,1 · Niederländisch M4 4,2 · Tschechisch M4 4,2 · Arabisch M4 4,3 · Ungarisch M4 4,3 · Polnisch M4 4,5 · Hebräisch M4 4,5. Zum Vergleich der Klartext M0: 5,9 bis 10,7.

**Ergebnis:**
1. Die Modellfamilie bringt Wortlänge, Dichte und Positionsbindung in fast *jeder* Sprache in den Voynich-Bereich (Dichte 15–23 %, PosB 0,14–0,17). Sie trennt die Sprachen also kaum: Semitisch liegt knapp vorn, Deutsch, Latein und Tschechisch dicht dahinter. **Eine bestimmte Sprache zeigt dieser Test nicht an.**
2. **Die Starrheit bleibt die harte Grenze:** In keiner der 95 Kombinationen kommt h2/h1 unter 0,73. Voynich hat 0,58. Vokalmarker plus Sortieren schließen nur etwa die Hälfte der Lücke zum Klartext (0,76–0,84). Der Voynich-Wortbau ist also noch deutlich regelhafter, als es Konsonantensortierung plus Vokalmarker erzeugen.
3. Was die restliche Starrheit erzeugen könnte (nicht getestet): Ein festes Schema von Positionen, in dem jede Position nur aus einer kleinen, eigenen Zeichengruppe besetzt wird, etwa Präfix, Galgenzeichen, e-Lauf, Endung. Das wäre eher ein Silben- oder Codierschema als eine Buchstabenschrift.
4. Schwäche: Bibeltext hat einen kleinen Wortschatz (TTR 0,12–0,32, Voynich 0,30). Die europäischen Sprachen liegen beim TTR daher zu niedrig.

---
# Positionstabelle (Slot-Grammatik) und Silbenabbildung (24.11.2026) — `s1.py` … `s6.py`
## 1. Slot-Grammatik aus Voynich (`s1`, `s2`)
Glyphen-Token: ch, sh, cth, ckh, cph, cfh als je ein Zeichen, e/ee/eee und i/ii/iii als Läufe. Beste feste Reihenfolge, dann benachbarte, sich ausschließende Zeichen zu Slots zusammengelegt → **19 Slots**:
`q | p | sh | f | ch | cth/cph/c | o | t/k/ckh | e | ee/eee | s | d | a | l | i | r | y | ii | n/m/g`
- **57 %** aller Wörter durchlaufen die Tabelle genau einmal (jeder Slot höchstens einmal, nur vorwärts). 35 % brauchen zwei Durchläufe, 7 % drei, unter 1 % vier oder fünf.
- Ein Durchlauf ist damit eine natürliche Baueinheit: **1.686 Typen**, die 37 häufigsten decken 55,6 % ab (vgl. altes Ergebnis „~37 Bausteine“). Häufigste: ol, y, or, o, l, che, chedy, s, d, daiin, k, chy, ody …

## 2. Sind die Durchläufe Silben? (`s3`, 16 Sprachen, Bibelkorpus, Silbe = Konsonanten + Vokalgruppe)
| | Einh./Wort | Inventar | Top10 | Top37 | Top100 | Kopplung innen/über Wortgrenze |
|---|---|---|---|---|---|---|
| **Voynich-Durchläufe** | 1,52 | 1.454 | 29 % | 57 % | 77 % | **1,85 / 2,03 = 0,91** |
| Latein-Silben | 2,05 | 1.754 | 19 % | 39 % | 61 % | 4,61 / 2,28 = 2,01 |
| Deutsch | 1,50 | 1.691 | 20 % | 39 % | 61 % | 1,75 |
| Italienisch | 1,87 | 898 | 24 % | 51 % | 77 % | 2,41 |
| Albanisch | 1,65 | 1.477 | 29 % | 55 % | 74 % | 2,13 |
| Griechisch | 1,84 | 1.342 | 28 % | 53 % | 73 % | 2,21 |
| (alle 16 Sprachen) | 1,36–2,28 | 270–2.725 | | | | **1,55–2,74** |

- **Inventar und Häufigkeitsverteilung passen zu Silben.** Albanisch, Griechisch, Italienisch, Spanisch und Indonesisch liegen fast deckungsgleich mit Voynich.
- **Die Leerzeichen verhalten sich aber nicht wie Wortgrenzen.** In jeder Sprache hängen Silben innerhalb eines Worts 1,5- bis 2,7-mal stärker zusammen als über die Wortgrenze. Bei Voynich ist es umgekehrt (0,91). Gegenprobe `s4`: Setzt man in den Sprachen die Leerzeichen zufällig neu, sinkt das Verhältnis auf 0,99–1,01. **Voynichs Leerzeichen sehen aus wie zufällig gesetzte Lücken in einem Strom von Einheiten**, passend zum alten Befund „Bausteinstrom über Wortgrenze gekoppelt“.

## 3. Wie stark hängen benachbarte Einheiten zusammen? (`s5`, `s6`)
Verzerrungsfrei gemessen: Transinformation benachbarter Einheiten minus Wert nach Mischen.
| Strom | Überschuss-Kopplung (bit) |
|---|---|
| **Voynich-Durchläufe** | **0,52** |
| Silben, 8 Sprachen | 1,28–1,85 |
| Silben mit Vokalen auf e/i reduziert | 0,96–1,46 |
Homophone Silbencodes lassen sich so nicht prüfen, weil die Rohwerte mit dem Inventar steigen (Schätzfehler). Deshalb hier nur die bereinigte Spalte.

**Ergebnis:**
1. Voynich-Wörter lassen sich sauber in Einheiten zerlegen, die bei Anzahl und Häufigkeit wie Silben aussehen.
2. Als Silbenschrift für eine der 16 Sprachen taugen sie trotzdem nicht. Die Einheiten hängen untereinander nur etwa ein Drittel so stark zusammen wie echte Silben (0,52 vs. ≥ 0,96 bit, auch nach Vokalreduktion), und die Leerzeichen tragen keine Wortgrenzen-Information.
3. Um das mit einer Silbenschrift zu erklären, müsste man die Silbenfolge zusätzlich verwürfeln. Dann wäre der Text aber auch für den Schreiber nicht mehr lesbar. **An dieser Stelle ist der Ansatz „Klartext-Silben → Slot-Tabelle“ für mich ausgereizt.**
4. Was die Daten stützen: ein Strom aus ~1.500 Bausteinen mit schwacher Nachbarschaftsbindung, lokalem Abwandeln und zufällig gesetzten Lücken. Das ist das Bausteinstrom-Modell aus dem alten Chat, jetzt mit einer expliziten Slot-Tabelle.

**Grenzen:** Die Zerlegung in Durchläufe hängt an *einer* Slot-Tabelle. Andere Zerlegungen (Stolfi: Kruste/Mantel/Kern, Zattera) sind nicht gerechnet. Bibeltext ist formelhafter als die meisten Texte und eher stärker gekoppelt, das vergrößert den Abstand etwas.

## 4. Gegenprobe mit anderen Zerlegungen (`s7`, `s8`)
| Zerlegung | Einh./Wort | Inventar | Kopplung innen/über | Überschuss (bit) |
|---|---|---|---|---|
| Z1 Slot-Durchläufe | 1,52 | 1.454 | 0,91 | 0,49 |
| Z2 silbisch (a, o, y, e*, i* als Vokalkerne) | 1,64 | 2.314 | 0,71 | 0,71 |
| Z3 Schichten Kruste/Mantel/Kern (*an Stolfi angelehnt, nicht seine exakte Definition*) | 2,47 | 840 | 1,50 | 0,99 |
| Z4 Kontrolle: feste 2er-Stücke | 2,26 | 416 | 3,90 | 1,35 |
| *Sprachen, Silben* | 1,4–2,3 | 270–2.725 | 1,55–2,74 | 1,28–1,85 |
| *Sprachen, feste 2er-Stücke* | 2,3–3,2 | 288–438 | 4,03–6,69 | 1,67–2,08 |

**Ergebnis:**
- Je feiner man zerlegt, desto stärker hängen die Teile innerhalb eines Worts zusammen. Das ist mechanisch und gilt für Sprachen genauso (Z4).
- Bei *jeder* Zerlegung liegt Voynich an oder unter dem unteren Rand der Sprachen. Bei den silbenartigen Einheiten (Z1, Z2) klar darunter: Leerzeichen ohne Grenzwirkung, Kopplung halb so stark. Bei mechanischen 2er-Stücken nur knapp darunter (3,90 vs. 4,03 bei Albanisch; Überschuss 1,35 vs. ≥ 1,67). Für Z3 gibt es kein Gegenstück in Sprachen, daher lässt sich der Wert nicht einordnen.
- **Der Befund „schwache Kopplung“ ist also robust in der Richtung, seine Stärke hängt aber von der Zerlegung ab.** Die Aussage „Leerzeichen sind keine Wortgrenzen“ gilt sicher nur für silbenartige Einheiten.
- Damit ist die Linie „Positionstabelle → Silben → Sprache“ abgeschlossen. Ein weiterer Zerlegungs-Test würde nur Feinheiten verschieben.

*Einordnung zur Literatur (Hinweis aus der Literaturrecherche im Projekt, Quelle von mir nicht selbst geprüft):* Zattera (2022) beschreibt ein Modell mit 12 Slots, das 86,6 % der Wörter abdeckt. Meine Tabelle hat 19 Slots und deckt 57 % ab. Das ist strenger gemessen (genau ein Durchlauf, höchstens ein Zeichen pro Slot) und rein aus der Zeichenreihenfolge abgeleitet. Für die Silbentests ist das egal, weil mehrfache Durchläufe als eigene Einheiten zählen. Rozanova & Temerev (2026, Preprint) zeigen, dass ein einfacher Kopiergenerator die Kopplung Wortende → nächster Wortanfang (~0,2 bit) und ~70 % Einzelwortformen verfehlt. Das passt zu unserem Befund, dass reine Kopiermodelle die Wortraum-Dichte nicht vollständig erklären.

---
# Literaturbefunde selbst nachgeprüft (24.11.2026) — `k1`–`k5`, `z1`, `n1`
Grundlage: Recherche-Notiz `/mnt/project-files/recherche/ki-ansaetze.md`. Die Preprint-Zahlen dort stammen aus Abstracts, ich habe sie nicht im Volltext geprüft.

## 1. Benchmarks selbst gemessen (`k1`, je 20k Wörter, Sprachen = Bibelkorpus)
| | Einzelformen (Anteil an Wortformen) | Rand-MI (letztes Zeichen → 1. Zeichen Folgewort, minus gemischt) | Folgewort vorhersagbar | Wort-MI (Überschuss) |
|---|---|---|---|---|
| **Voynich** | **68 %** | **0,160 bit** | **1,2 %** | **0,15** |
| Latein / Deutsch / Italienisch | 61 / 48 / 54 % | 0,033 / 0,082 / 0,068 | 5,9 / 7,3 / 6,8 % | 0,38 / 0,75 / 0,83 |
| Hebräisch / Arabisch | 59 / 61 % | 0,090 / 0,088 | 3,2 / 3,1 % | 0,50 / 0,50 |
| Griechisch / Albanisch | 54 / 53 % | 0,139 / 0,113 | 12,0 / 13,3 % | 1,06 / 0,77 |
→ **Die Literaturwerte bestätigen sich** (Rozanova/Temerev: 70 %, 0,2 bit, < 1 %). Voynich hat mehr Einzelformen, die stärkste Randkopplung und die schwächste Wortfolge-Bindung aller Vergleichstexte.

## 2. Kopiergeneratoren, kalibriert gegen 9 Kennzahlen (`k2`–`k5`)
Baustein-Inventar = Voynich-Durchläufe mit ihren Häufigkeiten (vorgegeben). Getestet wird der **Prozess**. Kennzahlen: Starrheit h2/h1, Länge, TTR, Dichte, lokaler Kopierfaktor, Einzelformen, Rand-MI, Folgewort, Wort-MI. Gesamtabstand = Summe skalierter Abweichungen (kleiner = besser).

| Modell | Starrheit | TTR | Dichte | lokal × | Einzelformen | Rand-MI | Gesamtabstand |
|---|---|---|---|---|---|---|---|
| **Voynich** | **0,556** | **0,29** | **0,16** | **1,61** | **0,68** | **0,147** | – |
| A Wort-Kopie (Timm/Schinner-artig) | 0,624 | 0,34 | 0,20 | 1,32 | 0,64 | **0,004** | 13,1 |
| B Baustein-Strom, zufällige Leerzeichen | 0,638 | 0,43 | 0,19 | 1,34 | 0,82 | 0,022 | 16,5 |
| C B + Anschlussregel | 0,646 | 0,43 | 0,21 | 1,30 | 0,81 | 0,138 | 13,1 |
| **D Wort-Kopie + Anschlussregel an der Wortgrenze** (q 0,8, Mutation 0,8, K 10) | 0,644 | 0,37 | 0,20 | **1,68** | **0,66** | **0,147** | **7,8** |
| E D + Anschlussregel auch im Wort | 0,648 | 0,36 | 0,22 | 1,55 | 0,63 | 0,339 | 16,7 |
| F D + frische Wörter aus Zatteras Slot-Grammatik | 0,613 | 0,29 | 0,14 | 1,74 | 0,53 | 0,197 | 8,2 |

**Ergebnis:**
- Modell A verfehlt die Randkopplung (0,004), genau wie Rozanova/Temerev es für Self-Citation zeigen. **Bestätigt.**
- **Modell D trifft die drei Werte, an denen die Literatur Kopiermodelle scheitern sieht, gleichzeitig:** Randkopplung 0,147 (exakt), Einzelformen 66 % (68), lokales Kopieren 1,68 (1,61), Folgewort 1,9 % (1,2). Nötig ist dafür nur eine Zusatzregel: *Das nächste Wort (frisch oder kopiert) wird passend zum letzten Zeichen des Vorworts gewählt*. Das ist eine Schreibgewohnheit, keine Grammatik.
- Einschränkung: Die Anschlusstabelle ist aus Voynich geschätzt (ca. 25 Endzeichen × Anfangsbausteine). D *beschreibt* den Prozess, es *erklärt* nicht, woher die Tabelle kommt.
- **Offen bleibt die Starrheit:** Alle Generatoren liegen bei 0,61–0,65 statt 0,556. Selbst Zatteras Grammatik (F) bringt nur 0,613 und kostet dafür Einzelformen. Die Starrheit sitzt also in den Wortformen selbst, in einer Wortbildung, die strenger ist als „Slot-Folge erster Ordnung“. Weitere Generator-Varianten verschieben nur noch Zielkonflikte. **Abbruch hier.**

## 3. Zattera 12 Slots vs. unsere Tabelle (`z1`)
Nachgebaut aus Zattera 2022, Fig. 2: 0{q,s,d} 1{o,y} 2{l,r} 3{t,k,p,f} 4{ch,sh} 5{cth,ckh,cph,cfh} 6{e,ee,eee} 7{s,d} 8{o,a} 9{i,ii,iii} 10{d,l,r,m,n} 11{y}.
- Auf ZL 3b: **80,8 % der Tokens regulär**, 14,9 % trennbar (zwei reguläre Teile), 4,3 % unstrukturiert. Zattera selbst meldet 86,6 % / 10,4 % / 3,0 % auf seiner Mehrheits-Transkription. Die Differenz liegt wohl an der Transkription.
- Unsere 19-Slot-Tabelle (jedes Zeichen genau ein Slot, ein Durchlauf): 56,5 %. Zattera erlaubt o, y, s, d, l, r an 2–3 Stellen. Das entspricht Vorsilbe (Slots 0–2), Kern (3–6) und Endung (7–11) und deckt deshalb viel mehr ab. **Zatteras Modell ist die bessere Beschreibung.** Unsere „zwei Durchläufe“ entsprechen großteils seinem Muster Vorsilbe + Wort.
- Einzelformen: regulär 50 %, trennbar 80 %, unstrukturiert 87 %. Die trennbaren Wörter tragen also den Großteil der Einzelformen, passend zu „Leerzeichen ≠ Wortgrenze“.

## 4. Nomenklator mit 2 Schlüsseln, Arabisch/Hebräisch (`n1`)
Klartext-Wortformen werden nach Häufigkeitsrang auf Voynich-Formen abgebildet (Codebuch). Damit bekommt der Nomenklator die Voynich-Einzelwortstatistik praktisch geschenkt. Schlüssel 2 = Voynich-Form mit 1 Zeichen Abstand. Varianten: N1 ein Schlüssel, N2 zwei Schlüssel zufällig, N3 + 50 % Verschreiber, N4 + Schlüsselwahl passend zum Vorwort.
| | lokal × | Rand-MI | Folgewort | Wort-MI | Gesamtabstand |
|---|---|---|---|---|---|
| **Voynich** | **1,64** | **0,147** | **1,3 %** | **0,11** | – |
| Arabisch N1 / N2 / N3 / N4 | 1,04 / 1,20 / 1,11 / 1,11 | 0,007 / 0,002 / −0,003 / 0,024 | 3,2 / 1,3 / 0,6 / 1,1 % | 0,48 / 0,14 / 0,04 / 0,12 | 20,6 / 11,3 / 14,9 / 13,4 |
| Hebräisch N1 / N2 / N3 / N4 | 0,91 / 1,13 / 1,13 / 1,11 | 0,005 / 0,004 / 0,002 / 0,035 | 3,3 / 1,5 / 0,9 / 1,1 % | 0,49 / 0,12 / 0,04 / 0,14 | 20,5 / 13,6 / 12,3 / 10,9 |
| Latein N1–N4 (Kontrolle) | 1,01–1,08 | 0,001–0,040 | | | 12,6–20,7 |
**Ergebnis:** Zwei Schlüssel plus Verschreiber treffen Folgewort und Wort-MI. Sie scheitern aber an **lokalem Kopieren (≤ 1,20 statt 1,64)** und an der **Randkopplung (≤ 0,04 statt 0,15)**, selbst wenn der Schlüssel passend zum Vorwort gewählt wird. Arabisch und Hebräisch schneiden dabei nicht besser ab als Latein. Ein Codebuch ordnet ähnliche Formen den Klartextwörtern unabhängig von ihren Nachbarn zu, deshalb entsteht keine lokale Ähnlichkeit. **Der 2-Schlüssel-Nomenklator ist damit für uns raus.** Zhang/Sheng hatten ihn nur für Arabisch/Hebräisch offen gelassen. Unser Ausschluss stützt sich auf zwei Kennzahlen, die in ihrem Abstract nicht vorkommen.

## Gesamtstand
Das am besten passende Modell ist ein **Abschreib-Prozess mit Anschlussregel an der Wortgrenze** (Modell D, Abstand 7,8). Danach folgen Zattera-Generator F (8,2), dann Nomenklator und Chiffren (≥ 10,9). Ungeklärt bleibt die Starrheit der Wortformen.

## Woher kommt die Starrheit h2/h1? (24.11.2026)

Ziel: Erklären, warum Voynich h2/h1 = 0,556 hat, alle Generatoren aber 0,61–0,65. r gemessen auf EVA-Zeichen mit Wortrand (^/$); r hängt von der Stichprobengröße ab, daher nur bei gleicher N verglichen. Skripte t1–t10.

**Zerlegung (t1, t2, t3)**
- Typen statt Token: Voynich 0,652, Modell D 0,670 → der Bau der Wortformen ist im Modell fast richtig; die Lücke liegt im Token-Gebrauch.
- Bit je Übergang (Voynich / D): Wortende 0,68 / 1,61, innerhalb Baustein 1,94 / 2,23, Bausteinfuge 4,38 / 5,12. Voynich-Wortenden sind fast festgelegt.
- Starrheit nach Häufigkeit der Wortform: Einmalwörter 0,67 → 2–4× 0,60 → 5–19× 0,56 → 20–99× 0,46 → 100+× 0,32. Gefälle gibt es auch in Latein (0,83→0,51), Deutsch (0,81→0,47), Hebräisch, Arabisch – aber dort auf viel höherem Niveau. Ohne die Top-10-Wörter steigt Voynich auf 0,576, ohne Top-300 auf 0,640.
- Kopieren aus der gesamten Vorgeschichte (Zipf-Kopf, Modell D2): r 0,61–0,66, zerstört lokales Kopieren und Randkopplung → kein Ausweg.

**Denis' Idee: Zeichenbeschränkung / Schreibzwänge (t4, N=2500)**
- Zeichenvorrat je Hand 20–22, h1 3,82–3,87 → kein begrenzter Vorrat.
- Zeilenränder: m am Zeilenende 34 ‰ (Mitte 2 ‰), g nur am Ende, p am Anfang 19 ‰ (7 ‰). Randwörter sind aber WENIGER starr (Anfang 0,55, Ende 0,57, Mitte 0,52); ohne Ränder wird der Text starrer. → Zeilenzwänge existieren, erklären die Starrheit nicht.
- Starrheit ungleich: Currier A 0,558, B 0,515; Hand 1 0,555, Hand 2 0,504, Hand 3 0,522; Lage M (Bio) 0,473, Lage T 0,517.

**Warum B / Lage M enger (t5, t7)**
- Typen(1200): A 0,649, B 0,628, M 0,599 → Wortbau enger. Top-20-Anteil M 33 % (sonst 21–28 %) → zusätzlich mehr Kernwiederholung.
- Endung -dy: A 7 %, B 24 %, M 30 %. Übergänge im Baustein: A 1,98, B 1,71, M 1,51 bit. Weniger Fugen je Wort. Wortanfang kaum verschieden.

**Denis' Idee: Kernwort bedeutet je Anzahl pro Zeile/Absatz etwas anderes (t8, t9)**
- Null: Wörter derselben Seite zufällig auf deren Zeilen verteilt (200×).
- Nachbarn und Zeilenposition bei 1× vs ≥2× pro Zeile gleich (z < 2,5, ein Ausreißer 3,1 bei 24 Tests) → kein Zähl-/Mengensignal.
- Häufung pro Zeile nur bei chol, or, qokeedy, qokeey (z 2–4,6).
- Doppelungen folgen der Anschlussregel Wortende→Wortanfang: daiin 11 statt 30 (n→d Faktor 0,58), aiin 0 statt 8, qokeedy 18 statt 7 (y→q 1,66). Ausnahme chol: 24 statt 8 bei Faktor 1,1; 20 von 22 auf Kräuterseiten Currier A → eher lokales Abschreiben, notiert.

**Generatoren (t6, t10)**
| Modell | r | TTR | Einzelformen | lokal | Rand-MI | Gesamtabstand |
|---|---|---|---|---|---|---|
| Voynich | 0,556 | 0,290 | 0,684 | 1,61 | 0,147 | – |
| D (bisher bestes) | 0,644 | 0,371 | 0,656 | 1,68 | 0,147 | 7,8 |
| K, Kern 30 Wörter | 0,49–0,55 | 0,07–0,10 | 0,39–0,43 | ~1,0 | 0,06–0,11 | 32–40 |
| K, Kern 300 | 0,55–0,60 | 0,16–0,23 | 0,47–0,56 | 1,1–1,3 | 0,09–0,12 | 17–23 |
| K, Kern 3000 | 0,59–0,63 | 0,24–0,32 | 0,52–0,63 | 1,2–1,6 | 0,09–0,12 | 10–15 |
| D3 (regelhafte Enden + Fugen) | 0,58–0,60 | 0,35 | 0,66 | 1,35–1,43 | 0,08–0,11 | 8,5 |

Kern-Generator: Starrheit nur bei zu wenigen Wortformen → Zielkonflikt. D3 halbiert die Lücke (0,09 → 0,03–0,04) ohne Formenverlust, verliert aber Randkopplung und macht Wörter zu lang (5,2 statt 4,8).

**Stand:** Die Starrheit hat zwei Quellen: (1) regelhafte Wortenden und Bausteinfugen (gut die Hälfte, mit D3 nachgebaut), (2) ein kleiner, extrem starrer, oft wiederholter Kernwortschatz (daiin, chol, chedy, ol …), am stärksten in Currier B / Lage M. Kein Generator trifft beides zusammen mit Randkopplung und lokalem Kopieren. Zeichenbeschränkung, Zeilenzwänge und anzahlabhängige Bedeutung von Kernwörtern ausgeschlossen. Linie hier beendet: weiteres Feintuning wäre Parameterfummelei.
