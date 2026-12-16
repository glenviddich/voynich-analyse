# Kanalsuche: Steckt die Botschaft neben dem Generator? (Testplan, 24.11.2026)

Status: **Plan, noch nichts gerechnet.** Entworfen nach Durchsicht von Memory, `tierkreis/ERGEBNIS.md`, `recherche/ki-ansaetze.md`.
Ausführung: ein Durchlauf, alle Festlegungen unten gelten VOR dem ersten Blick auf Ergebnisse. Nichts nachjustieren.

## 1. Idee in drei Sätzen
Alle bisherigen Tests haben gefragt: „Welches Verfahren erzeugt die *Oberfläche* (Wortformen, Kopien, Ränder)?" Antwort steht: Modell D. Nie gefragt wurde: **Trägt irgendein schmaler Kanal *innerhalb* dieser Oberfläche eine Zeichenfolge mit Sprachstruktur**, während der Rest Füllwerk nach Schreibgewohnheit ist?
Das ist die Familie „ein Wort = ein Buchstabe (oder weniger), Rest Nullen": Trithemius-artige Wortwahl-Chiffren, Merkmals-Chiffren (nur ein Slot zählt), Änderungs-Chiffren (die *Abwandlung* gegenüber dem Vorwort ist das Zeichen), Akrosticha.

## 2. Warum das neu ist und zu den Befunden passt
- Verworfen sind Verfahren, bei denen der Klartext die **ganze** Wortform bestimmt (Ersetzung, homophon, Polybios, Nomenklator 1/2 Schlüssel, Silbencode, Naibbe). Die scheitern alle an lokalem Kopieren (≤1,2 statt 1,64) und Rand-MI (≤0,04 statt 0,15), weil der Klartext die Nachbarschaft nicht ähnlich macht.
- Ein Kanal-Verfahren hat dieses Problem nicht: Kopieren, Anschlussregel, Starrheit, dichte Wortformen kommen aus der Füllgewohnheit (= Modell D), nur wenige Bit pro Wort sind festgelegt. Zhang/Sheng 2026 lassen genau das offen („reine Wortklassen-Kodierung gleich gut wie Kopierprozess", „kurze versteckte Botschaft möglich") – laut Abstract, Volltext ungelesen.
- Kapazität reicht: ~38.000 Wörter × 1 Buchstabe ≈ 6.000 lateinische Wörter, rund 25 je Seite. Für Pflanzenname plus ein paar Eigenschaften genug.
- Nicht in unseren Notizen. Nächste Verwandte dort: „Autokey pro Wort" (alter Chat, anderes Prinzip: Schlüssel im Wort), Schlüsselkandidaten f57v/f1r/f116v, Tagesnummern in Labels. **Literatur gezielt zu Änderungs-/Merkmalskanal nicht geprüft** → Schritt 0c.

Ehrliche Erwartung: Trefferchance klein (meine Schätzung, kein Messwert: unter 10 %). Der Wert liegt auch im Nein: mit Positivkontrollen wird daraus eine bezifferte Obergrenze („kein Kanal mit ≥ x Buchstaben je Wort bei ≤ y % Rauschen"), die es so noch nicht gibt.

## 3. Daten und vorhandener Code
| Was | Wo | Hinweis |
|---|---|---|
| ZL-Umschrift 3b | `https://www.voynich.nu/data/ZL3b-n.txt` (24.11. erreichbar) | nach `skripte/../dl/ZL.txt`, Parser `tierkreis/skripte/parse.py` |
| Tokenisierung | `TOK` in `z1.py` (ch, sh, cth, ckh, cph, cfh, e-/i-Läufe je ein Zeichen) | überall diese, sonst nicht vergleichbar |
| Zattera-12-Slots | `z1.py` (`Z`, `regular`, `separable`) | |
| Modell D | `k3.py` `genD(q=0.8, mut=0.8, K=10, beta laut k3.out)`; braucht `runs.pkl`, `slots.pkl` | **Pickles liegen nicht im Projektordner** → mit `s1.py`/`s2.py` neu erzeugen |
| 9 Kennzahlen + Abstand | `k2.py` `allstats`, `dist` | Sollwert D: Abstand ≈ 7,8 |
| Klartexte | Bibelkorpus `christos-c/bible-corpus` (GitHub raw, lädt): Latein, Italienisch, Deutsch, Französisch, Spanisch, Tschechisch, Hebräisch, Arabisch. Latein zusätzlich Beda + Cato (The Latin Library, lud am 23.11.) | Leerzeichen entfernen, nur Buchstaben |
| Textauswahl Voynich | Fließtext (Loci `P*`, `Cc`), Seiten-, Absatz-, Zeilengrenzen behalten; Hand `$H`, Lage `$Q`, Currier `$L` aus Seitenkopf | Labels getrennt, nur für Kanal C |

Neue Skripte und Ergebnisse nach `/mnt/project-files/kanalsuche/` (`skripte/`, `ERGEBNIS.md`). Feste Zufallssaat je Skript.

## 4. Die Kanäle (fest, vor dem Lauf)
Jeder Kanal macht aus dem Text eine Symbolfolge. Klassen unter 0,5 % Anteil werden zu „Rest" zusammengelegt.

**A – Merkmalskanäle (ein Symbol je Wort, statisch)**
- A1 erstes Token · A2 letztes Token · A3 erste zwei · A4 letzte zwei
- A5 Galgen-Typ im Wort (t, k, p, f, cth, ckh, cph, cfh, keiner, mehrere)
- A6 Länge des e-Laufs (0–3) · A7 Länge des i-Laufs (0–3) · A8 A6×A7
- A9 Tokenzahl des Worts
- A10.0–A10.11 Wert je Zattera-Slot (leer = eigenes Symbol; nicht reguläre Wörter = „X")
- A11 alle Slot-Paare (66) · A12 Dreiergruppen Vorsilbe/Kern/Endung: je ein Slot aus {0,1,2}×{3,4,5,6}×{7..11} (60)

**B – Änderungskanäle (ein Symbol je Wort, dynamisch)**
Quelle eines Worts = das Wort unter den letzten K=10 (innerhalb der Seite) mit kleinster Token-Editdistanz, bei Gleichstand das nächste. Distanz 0 → „=", Distanz 1 → Symbol nach Variante, Distanz ≥2 → „N".
- B1 nur Operation {=, ersetzt, eingefügt, gelöscht, N}
- B2 neues Token (bei ersetzt/eingefügt) bzw. gelöschtes Token
- B3 Operation × Ort (Anfang/Mitte/Ende)
- B4 Operation × altes × neues Token
- B5 wie B2, Quelle aber = Wort direkt davor (K=1), Symbol = Menge der geänderten Zattera-Slots
- B6 wie B2, Quelle = Zeile darüber, Wortposition ±2 (senkrechtes Abschreiben, Timm)

**C – dünne Positionskanäle**
- C1 erstes Token jeder Zeile · C2 letztes Token jeder Zeile · C3 erstes Token jedes Absatzes
- C4 Absatz-Erstwort, reduziert auf A1/A2/A5 (die „namensartigen" Hapax-Wörter)
- C5 Folge aller Galgen im Text (nur die Galgen) · C6 Folge der e-/i-Lauflängen · C7 Wortlängenfolge · C8 Wörter je Zeile
- C9 Abstände zwischen seltenen Token (<1 ‰)
- C10 Tierkreis: je Zeichen die 30 Labels in Ringreihenfolge, Kanäle A1/A2/A5 (kurz, nur M1)

## 5. Prüfstand (für jeden Kanal gleich)
- **M1 Folge-Information:** I_k = Transinformation(s_t, s_{t+k}) minus Mittel aus 100 seiteninternen Mischungen, k = 1…8. Kennzahl **S1 = Σ I_k für k = 2…6** (k=1 separat berichten, dort wirkt die Anschlussregel). Zusätzlich einmal ohne Zeilen-Erst- und -Letztwörter rechnen.
- **M2 Vokal/Konsonant-Signatur:** Sukhotin-Algorithmus teilt die Symbole in zwei Gruppen. Kennzahl **S2 = Anteil gemischter Nachbarpaare minus Erwartung nach Mischen**. Buchstabenfolgen von Alphabetsprachen wechseln stark ab, Füllwerk nicht. (Abjad-Klartext zeigt das nicht → dort zählt nur M1/M4.)
- **M3 Entropieprofil:** Inventar, h1, h2/h1, h3/h2. Nur beschreibend.
- **M4 Löser** (nur für Kanäle mit 8–40 Klassen und h1 ≥ 2,5 bit, und nur für die 5 besten nach S1 sowie alle mit „Signal"): Hill-Climbing, Abbildung Klasse → Buchstabe, mehrere Klassen dürfen auf denselben Buchstaben; Bewertung mit Zeichen-4-Gramm-Modell je Sprache (aus leerzeichenfreiem Text, 8 Sprachen), 50 Neustarts. Kennzahlen: **S4a = Log-Likelihood je Symbol minus dasselbe für die gemischte Folge**; **S4b = Wörterbuchdeckung** (Anteil Zeichen in Treffern ≥5 Buchstaben, Wortliste aus zurückgehaltener Korpushälfte).

**Nullmodelle**
- N0 seiteninterne Mischung der Symbolfolge.
- N1 **Modell D**, 200 Texte, auf Voynichs Seiten-/Zeilenlängen zugeschnitten, durch dieselbe Kanal-Extraktion. Das ist die eigentliche Messlatte: was die Gewohnheit allein an Folgestruktur erzeugt. (M4: 20 Texte.)
- N2 für C1–C4, C8: Reihenfolge der Zeilen bzw. Absätze innerhalb der Seite permutiert (D kennt keine Zeilenränder).
- **Schwelle:** je Kennzahl das 95-%-Quantil des *Maximums über alle Kanäle* je N1-Text (familienweite Fehlerrate 5 %). Für N2-Kanäle entsprechend aus 1.000 Permutationen, Bonferroni über die N2-Kanäle.

**Positivkontrollen (Pflicht, sonst ist ein Nein wertlos)**
Klartext Beda (Latein) und Genesis deutsch, je ohne Leerzeichen. Träger = Modell D.
- P1 Merkmals-Chiffre: je Wort ein Buchstabe, kodiert in (a) erstem Token, (b) Zattera-Slots 3+6, (c) Endung. Umsetzung: D schlägt Wörter vor, bis eines die geforderte Klasse hat (max. 50 Versuche, sonst frei).
- P2 Änderungs-Chiffre: Buchstabe bestimmt, welches Token bei der Kopie eingefügt/ersetzt wird.
- P3 Akrostichon: Buchstabe im ersten Token der Zeile.
- Raster: Rauschen ε ∈ {0; 0,2; 0,4} (Wort zufällig statt kodiert) × Besetzung δ ∈ {1; 1/2; 1/3} (nur jedes δ-te Wort trägt). 20 Texte je Zelle.
- Auswertung: (i) Nachweisrate von S1, S2, S4 an den Schwellen; (ii) **Abstand der Kontrolltexte zu Voynich auf den 9 Kennzahlen** (`k2.dist`). Liegt P1/P2 bei ≤ 9 (D: 7,8), ist die Familie statistisch mit Voynich verträglich; liegt sie weit darüber, ist sie schon dadurch geschwächt. Beides notieren.

## 6. Ablauf
0. a) Daten laden, Pickles neu erzeugen, D nachrechnen: Abstand muss 7–9 sein, sonst **Abbruch und melden**. b) Korpora laden, 4-Gramm-Modelle bauen, Löser an Beda mit einfacher Ersetzung prüfen (muss lösen). c) 15 Minuten Literatur: gibt es Tests zu Änderungs-/Merkmalskanal oder Akrostichon (Timm/Schinner, voynich.ninja, Zhang/Sheng Volltext)? Nur notieren, Plan nicht ändern.
1. Positivkontrollen P1–P3 → Nachweisgrenzen-Tabelle.
2. Kanäle A, B, C auf Voynich: M1–M3 gegen N0/N1/N2. Volle Tabelle, **alle** Kanäle, auch die langweiligen.
3. Replikation jedes Kanals über der Schwelle in zwei Hälften: Currier A vs. B, zusätzlich Hand 1 vs. Rest.
4. M4 auf den festgelegten Kanälen, gleicher Schlüssel muss in beiden Hälften tragen.
5. Ergebnis ablegen (Abschnitt 8).

Rechenaufwand: M1–M3 Sekunden je Kanal; teuer ist nur M4 (begrenzt auf wenige Kanäle × 8 Sprachen × 20 Nulltexte). Kein Lauf über 10 Minuten nötig, wenn M4 je Kanal/Sprache einzeln gestartet wird.

## 7. Was welches Ergebnis bedeutet
| Ergebnis | Bedingung | Bedeutung |
|---|---|---|
| **Signal** | S1 oder S2 über familienweiter Schwelle, UND in beiden Hälften einzeln p < 0,01 gegen N1 | Dieser Kanal hat Folgestruktur, die Modell D nicht erzeugt. Noch keine Botschaft, aber konkreter Fehler von D mit Ort. Folgethread lohnt. |
| **Treffer** | Signal + S4b über dem Maximum aller N1-Texte in beiden Hälften mit demselben Schlüssel | Lesbarer Kanal. Klartextproben je Seite ausgeben, sofort melden, nicht interpretieren. |
| **Sauberes Nein** | kein Signal, UND Kontrollen bei ε ≤ 0,2, δ ≥ 1/2 zu ≥ 90 % erkannt | Familie „≥ ½ Buchstabe je Wort in einem der 150 Kanäle" ausgeschlossen, mit Zahlen. Stützt „erzeugter Text". |
| **Unentschieden** | kein Signal, Nachweisrate < 90 % | So berichten, **nicht** als Ausschluss führen. Nachweisgrenze angeben. |
| Nur Lag 1 auffällig | I_1 hoch, S1 nicht | Anschlussregel, bekannt. Kein Befund. |

Bekannte Fallen: (1) A/B-Dialekt und Lagen-Drift erzeugen langsame Schwankungen → deshalb seiteninterne Mischung und Hälften-Replikation. (2) Zeilenrand-Effekte (m/g am Ende, p am Anfang) → Lauf ohne Randwörter und N2. (3) Der Löser findet in allem „Wörter" → nur der Vergleich mit N1 zählt, keine Lesung von Hand schönreden. (4) Quelle der Kopie ist mehrdeutig → P2 misst, wie viel davon übrig bleibt. (5) 150 Kanäle = viele Tests → nur die Max-Schwelle gilt.

## 8. Ablage (Denis' Regel)
- `/mnt/project-files/kanalsuche/ERGEBNIS.md`: Methode, Nachweisgrenzen-Tabelle, volle Kanal-Tabelle (S1, S2, I_1, Schwellen, p), Hälften, Löser, Urteil je Zeile aus Abschnitt 7.
- Memory `voynich-kanalsuche`: Kernzahlen und Urteil, verlinkt mit `voynich-wortbau-generatoren`, `voynich-starrheit`. Bei Abbruch ebenfalls eintragen, mit Grund.
