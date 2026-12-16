# Plan 5: Mischmodell G = D (lokales Kopieren) + F (Teilvokabular), dann Kanalsuche 5 – festgelegt vor dem Rechnen (24.11.2026)

Freigabe: Denis „Ja leg los“ (16:12), Ziel laut Koordinator: Oberfläche, Starrheit und Wortfolge gleichzeitig, als faires Nullmodell.

## Modell G (`basis.GenG`)
Je Wort: mit Wahrscheinlichkeit **pF** aus dem Teilvokabular des Abschnitts (F-Mechanik: Zipf-Pool Np/a, Teilvokabular m, Abschnitt n Wörter, Erneuerung r, Mutation mutF, Auswahlgewicht Zipf × Passung^betaF); sonst mit Wahrscheinlichkeit **q** Kopie aus den letzten K Wörtern (D-Mechanik mit mutD, Randmutation e); sonst frisches Wort mit Anschlussregel.
betaF = 0 schaltet die Passungsgewichtung im Teilvokabular ab (F war zu vorhersagbar).

Gitter: pF {0,2; 0,35; 0,5; 0,65}, q {0,3; 0,5; 0,7; 0,85}, mutD {0,8; 0,9; 1,0}, K {10; 20}, e {0; 0,5; 0,9}, Np {1000; 3000}, a {0,8; 1,0}, m {10; 20; 40}, n {10; 25; 60}, r {0,3; 0,6; 1,0}, mutF {0,3; 0,6}, betaF {0; 1}.

## Kalibrierung
Verlust wie Plan 3/4 (9 Kennzahlen, S1/S2 A1/A2/A9, S1 B1, Kopieranteil 31 %, Median-Rang 39). 240 Zufallskonfigurationen, die 5 besten unter Abstand ≤ 9 (nach Folge-Verlust) mit 3 Saaten.

## Abbruchregel (vorab)
**G wird angenommen, wenn eine Konfiguration im Mittel von 3 Saaten alle drei erfüllt:**
1. 9-Kennzahl-Abstand ≤ 9,
2. Folge-Verlust ≤ 15,
3. Starrheit h2/h1 auf ≤ 1,0 Skaleneinheiten (|Δr| ≤ 0,05).
Sonst Abbruch, Pareto-Front berichten, keine weitere Stufe.

## Kanalsuche 5 (nur bei Annahme)
Wie Plan 1 mit G als N1 (200 Texte) und als Träger der Positivkontrollen (900 Texte, 10 je Klartext und Zelle). Kalibrierkanäle A1, A2, A9, B1 (+ `_innen`) nicht auswertbar, A3/A4 eingeschränkt. Zeilenanfang (erstes Randzeichen) laut `zeilenanfang/ERGEBNIS.md` Sonderelement: C1 nicht neu bewertet. Voynich-Messung aus Lauf 1 wiederverwendet. Hälften: Prüfkanäle über Schwelle (höchstens 25) gegen 100 G-Texte. M4: höchstens 5 Signal-Prüfkanäle, 4 Neustarts, 5 Nulltexte, 8 Sprachen, Markov-1-Gegenprobe. Urteile wie Plan 1, Abschnitt 7.

## Nachtrag 24.11.2026, ~22 Uhr: NACHTRÄGLICHE ABWEICHUNG vom Plan (gelockerte Null)
Plan 5 und Plan 6 (Feinsuche) sind nach ihren Regeln **abgebrochen** (ERGEBNIS5, ERGEBNIS6). Denis hat danach („Locker mal“, 21:57) entschieden, Kanalsuche 5 trotzdem zu rechnen, mit **ausdrücklich gelockerter Null**:
- Abstandsregel nachträglich von ≤ 9 auf **≤ 11** gelockert. Folge-Verlust ≤ 15 und |Δ h2/h1| ≤ 0,05 bleiben.
- Null = stabiler Pareto-Punkt der Feinsuche (Mittel 3 Saaten: Abstand 10,6 / Folge-Verlust 13,1 / h2/h1 0,601): pF 0,2, q 0,9, mutD 0,9, K 30, e 0,5, Np 1000, a 0,7, m 30, n 15, r_new 0,3, mutF 0,3, betaF 1 (`basis.GPAR`, `genG_words`).
- Auswahl erfolgte **nach** Sicht der Ergebnisse → Kanalsuche 5 ist explorativ abgesichert, nicht vorregistriert im strengen Sinn. Ein Nein gilt nur gegen eine Null, die die Oberfläche um ~1,6 Abstandseinheiten verfehlt.
- Sonst alles wie oben (Abschnitt „Kanalsuche 5“): 200 G-Nulltexte (Saaten 10000+i), 900 Kontrollen (10 je Klartext und Zelle), Kalibrierkanäle A1, A2, A9, B1 (+ `_innen`) nicht auswertbar und **aus den Familien genommen** (Schwelle ohne sie), A3/A4 eingeschränkt, C1 nicht neu bewertet, Voynich-Messung aus Lauf 1, Hälften ≤ 25 Prüfkanäle gegen 100 G-Texte, M4 ≤ 5 Kanäle (4 Neustarts, 5 Nulltexte, 8 Sprachen, Markov-1-Gegenprobe).
- Hinweis: Kontrolle P1a liegt auf A1 (Kalibrierkanal) und P1c auf A4; sie messen weiter nur die Nachweisstärke gegen G, nicht Voynich.
- Skripte: `k5_null.py`, `k5_kontrollen.py`, `k5_auswertung.py`, `k5_haelften.py`, ggf. `k5_m4.py`.
