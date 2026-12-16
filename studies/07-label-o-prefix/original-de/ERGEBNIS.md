# Ergebnis: Markiert das o-Präfix der Labels etwas? (Lauf 24.11.2026)

Plan: `opraefix/PLAN.md` (vorregistriert). Skripte `opraefix/skripte/`, Daten `opraefix/daten/`. ZL 3b, Seed 20261124, 2.000 Permutationen.
## Kurzfassung

- **P3 bestätigt: Das o- der Labels ist label-eigen.** Der Fließtext derselben Hand sagt für die Pharma-Label-Stämme höchstens 28 % o-Präfix voraus (als Zeilenanfang gelesen), echt sind 53 %. Im Tierkreis (nur beschreibend) 61 % gegen 77 %.
- **P1 nicht bestätigt:** Die Label-Stämme kehren im Text der eigenen Seite bzw. des eigenen Absatzes nicht mit anderem Präfix wieder. Tierkreis klares Nein, Pharma formal nicht entscheidbar (Kontrolle zu grob).
- **P2 kein reines Urteil:** Im Fließtext von Hand 1 hängt o- an allen vier Faktoren. Echt und gut belegt ist nur der **Anschluss ans Vorwort** (Fuge, auch ohne Zeilenanfänge). Der größte Anteil (Seite/Thema) ist nicht als Inhalt deutbar, weil die Negativkontrolle (Kopiertext Modell D) denselben Seiteneffekt in 100 % der Läufe zeigt: Er kommt aus örtlicher Klumpung beim Schreiben.
- **Erkundung:** Die hohe o-Quote haben alle Label-Typen, die an einer Figur stehen (52–77 %), freistehende Wörter (L0) nicht (21 %). Label-Stämme sind im Text besonders „präfixfreudig“.

**Lesart:** o- ist im Fließtext ein Anschlussphänomen (abhängig vom Ende des Vorworts, nach -o gemieden, nach -y oft durch qo- ersetzt). Labels haben kein Vorwort und tragen trotzdem viel mehr o- als selbst ein Zeilenanfang. Das passt am besten zu **„o- = Kennzeichen der Betriebsart Beschriftung an einer Figur“** (oder Schreibkonvention dafür), nicht zu einem Namen, der im Text wiederkehrt, und nicht zu bloßer Fortsetzung der Textgewohnheit. Eine Bedeutung („der/die“, Artikel) ist damit nicht gezeigt, nur die Funktion als Kennzeichen.

## Schritt 0: Nachrechnen (`s0_nachrechnen.py`, `daten/s0.json`) — bestanden

| | n | o-Anlaut | ot | ok | o | keins |
|---|---|---|---|---|---|---|
| Tierkreis (Lz) | 299 | 76,6 % | 27,8 | 25,4 | 23,4 | 23,4 |
| Pharma (Lf+Lc) | 234 | 52,6 % | 16,7 | 16,7 | 19,2 | 47,4 |

Alle Abweichungen ≤ 0,4 Punkte. Weiter.

## P1 Stamm-Echo (`p1_stammecho.py`, `daten/p1.json`, Zusatz `p1_pk_nachweis.py`/`p1_pk_nachweis.json`)

Treffer = Stamm eines Label-Worts (Zerlegung m1o) kommt als Stamm eines Textworts (Präfix qot/qok/qo/ot/ok/o/keins abgezogen) vor, Stämme < 3 Zeichen raus. Zählung je Label-Wort wie M2a. Schwelle je Teil 0,0025.

| Teil | eigen | Vergleich | p | Positivkontrolle (Plan) | Urteil Teil |
|---|---|---|---|---|---|
| A Pharma, Label ↔ Absatz der eigenen Reihe (32 Reihen auf 12 Seiten, 162 Label-Stämme) | 10 | 11,0 fremde Absätze derselben Seite (0,91×); 9,3 andere Seiten | 0,65 (Null 1) / 0,46 (Null 2) | 33,5 % | **nicht entscheidbar** |
| B Tierkreis, Label ↔ Ringtext derselben Seite (12 Seiten, 300 Label-Stämme) | 38 | 37,6 bei vertauschten Seiten (1,01×) | 0,50 | 100 % | **nein** |

Gesamturteil P1 nach Plan: **nicht bestätigt.** Im Tierkreis ist das ein klares Nein: Die Label-Stämme kehren im Ringtext der eigenen Seite nicht häufiger wieder als im Ring einer anderen Seite, obwohl schon 20 % echte Bezüge sicher gefunden würden. Bei Pharma ist das Ergebnis ebenfalls null (sogar leicht unter fremd), wegen der schwachen Kontrolle aber formal „nicht entscheidbar“.

Warum die Pharma-Kontrolle schwach ist (Zusatz, ändert kein Urteil): Die Null permutiert nur innerhalb der Seite, und die 12 Seiten haben nur 2–4 Reihen. Treffen die 20 % gepflanzten Reihen nur wenige Seiten, bleibt die Identitätszuordnung auf diesen Seiten in der Null zu oft erhalten, p kommt nicht unter 0,0025. Verteilt man denselben Anteil (20 % der Label-Wörter) über alle Reihen wie in der M2a-Kontrolle, findet der Test 100 %. Ein Echo, das alle Reihen ein wenig betrifft, wäre also aufgefallen; ein Echo, das nur in jeder fünften Reihe vollständig auftritt, nicht.

## P2 Wovon hängt o- im Fließtext ab? (`p2core.py`, `p2_lines.py`, `p2_voynich.py`, `p2_kontrollen.py`, `p2_kontrollen_rest.py`, `p2_zusatz_fuge_ohne_zeilenanfang.py`; Daten `p2_*.json`)

Vorkommen: Fließtext P/C/R je Hand, Zerlegung qot/qok/qo/ot/ok/o/keins, o = ot/ok/o. Zulässig: Stämme mit ≥ 5 o- und ≥ 5 anderen Formen. Position: 1 vor letzt vor 2 vor Mitte (Einwort-Zeile = 1, Zweiwort-Zeile: zweites = letzt). Lage: erste Absatzzeile (`<%>`), weitere, Ring (C/R). Anteil = Abweichungsrückgang Stamm-Modell → Stamm+Faktor (eigenes IRLS, kein statsmodels vorhanden), dazu df-korrigiert.

| Hand 1 (41 Stämme, 3.998 Vorkommen, Mindestmenge erreicht) | Stufen | CMI bit (Null) | p | Anteil | df-korr |
|---|---|---|---|---|---|
| Fuge | 23 | 0,134 (0,092) | 0,0005 | 4,5 % | 3,9 % |
| Position | 4 | 0,043 (0,029) | 0,0005 | 0,6 % | 0,5 % |
| Thema (Seite) | 113 | 0,382 (0,335) | 0,0005 | 7,5 % | 4,4 % |
| Lage | 3 | 0,025 (0,011) | 0,0005 | 1,1 % | 1,0 % |

Hand 4: nur 16 Stämme / 687 Vorkommen → nicht entscheidbar, beschreibend: Fuge 11,7 % (p 0,0005), Position 3,3 % (p 0,005), Thema 9,8 % (p 0,04), Lage 0,3 % (p 0,54).

**Kontrollen** (Zeilenstruktur Hand 1, lateinischer Bibeltext bzw. Modell D):
- Positiv, wörtliche Regeln (deterministisch): Fuge 100 %, Position 100 %, Thema 100 %, frei → „nichts“ 100 %. Verwechslung Fuge/Position 0 % → Abbruchregel 3 greift nicht, keine Zusammenlegung.
- Empfindlichkeit, verrauschte Regeln (60/20 %): Fuge 100 %, **Position nur 2 % (49 von 50 als Fuge erkannt)**, Thema 82 %, frei 100 %. Eine schwache Zeilenanfangs-Regel wird also als Fuge verbucht (die Fuge-Stufe „^“ enthält den Zeilenanfang). Deshalb Zusatz: Ohne alle Zeilenanfänge bleibt die Fuge in Hand 1 voll erhalten (Anteil 4,6 %, p 0,0005), Position verschwindet (p 0,036). Der Fuge-Effekt ist also echter Anschluss, nicht verkappter Zeilenanfang.
- **Negativ Modell D: Thema schlägt in 100 % der 100 Läufe an (erlaubt ≤ 5 %). Kontrolle verfehlt.** Ursache: D kopiert aus den letzten Wörtern, gleiche Stämme mit gleichem Präfix klumpen örtlich, und die Seite fängt diese Klumpung ein. Der Thema-Faktor misst damit nicht Inhalt, sondern Nähe im Schreibfluss.
- Der erste Kontroll-Lauf wurde nach 30 min Zeitlimit abgebrochen (nach „verrauscht thema“); Werte aus der Konsolenausgabe übernommen, Rest mit eigenem Seed in `p2_kontrollen_rest.py`.

**Beschreibung Fuge (Hand 1, zulässige Stämme):** nach -o nur 12,6 % o- (78 % nackt), nach -y 21,5 % o- aber 25,9 % q-Formen, nach -r 31 % o-, Zeilenanfang 34,7 % o- und 32,7 % q-. Das o- wechselt also mit qo- und nackter Form je nach Wortfuge (passt zu Smith & Ponzi, y.q).

**Urteil P2 nach Plan:** Keiner der vier reinen Fälle. Alle Faktoren signifikant; größter Anteil Thema, der aber wegen der verfehlten Negativkontrolle nicht als „Inhalt“ gelesen werden darf, und Fuge/Position sind nicht unauffällig. Belastbar: **o- ist im Fließtext (auch) ein Anschlussphänomen**, dazu örtliche Klumpung. Für Inhalt gibt es keinen Beleg.

## P3 Sagt der Fließtext die Label-Quote voraus? (`p3_vorhersage.py`, `daten/p3.json`)

Modell: Logit wie P2 (Stamm + Fuge + Position + Seite + Lage) am ganzen Fließtext derselben Hand. Damit seltene Stämme vorhersagbar sind, sind Stamm-Effekte (Stämme mit ≥ 2 Vorkommen) mit Ridge gegen die Anlaut-Klasse des Stamms geschrumpft, fehlende Stämme bekommen das Klassenmittel (wie im Plan). Bootstrap über Stämme, 2.000.

| | echte Quote | (a) wie Zeilenanfang | (b) Textmitte ohne Vorwort | Label-Stamm im Fließtext der Hand | Urteil |
|---|---|---|---|---|---|
| Pharma (Hand 1, bestätigend) | 52,6 % | 28,3 % (99,5-%-Rand 33,3) | 22,1 % (Rand 26,2) | 40 % | **bestätigt: o- ist label-eigen** |
| Tierkreis (Hand 4, nur beschreibend, P2-Mindestmenge verfehlt) | 76,6 % | 61,1 % (Rand 67,2) | 45,6 % (Rand 51,9) | 52 % | über dem Rand in beiden Lesarten (beschreibend) |

Die Erwartung des Planers trifft zu. Auffällig: Im Tierkreis kommt die Zeilenanfang-Lesart näher heran (61 %), weil Hand 4 schon im Ringtext viel o- schreibt (36 % gegen 16 % bei Hand 1) und am Zeilenanfang noch mehr. Ganz erklärt wird die Label-Quote aber auch dort nicht.

## Erkundung (`erkundung.py`, `daten/erkundung.json`)

**E1 o-Anlaut je Label-Typ** (Wilson-95-%-Intervall; Vergleich Fließtext und Zeilen-Erstwörter derselben Hand, gewichtet nach Händen der Labels):

| Typ | n | o-Anlaut | KI | ok/ot | Fließtext | Zeilen-Erstwort |
|---|---|---|---|---|---|---|
| Lz Tierkreis-Nymphen | 299 | 76,6 | 71,5–81,0 | 53,2 | 37,0 | 19,0 |
| Lt Bio-Röhren | 47 | 74,5 | 60,5–84,7 | 55,3 | 22,6 | 9,4 |
| Ls Sterne | 76 | 64,5 | 53,3–74,3 | 40,8 | 37,0 | 19,0 |
| fRos Rosetten | 137 | 64,2 | 55,9–71,8 | 32,1 | 37,0 | 19,0 |
| Ln Bio-Nymphen | 63 | 57,1 | 44,9–68,6 | 39,7 | 22,6 | 9,4 |
| Lf Pflanzenteil | 194 | 52,6 | 45,6–59,5 | 32,5 | 16,2 | 17,9 |
| Lc Gefäß | 40 | 52,5 | 37,5–67,1 | 37,5 | 16,2 | 17,9 |
| L0 sonstige (ohne fRos) | 160 | 21,2 | 15,6–28,2 | 7,5 | 25,6 | 13,3 |

Jeder Label-Typ, der an einer Figur oder einem Ding steht, liegt weit über dem Fließtext seiner Hand (Faktor 2–3). Nur L0 (freistehende Wörter, Schlüsselfolgen, Randnotizen) liegt auf Fließtext-Niveau oder darunter. Die Quote folgt also der Art des Labels: o- gehört zu „Wort an einer Figur“, nicht zu „kurzes Einzelwort“.

**E2 Muster o[tk]…al** (erstes Label-Wort): Lz 15/299 = 5,0 % (KI 3,1–8,1), Ln 1/63, Ls 1/76 = 1,3 %. Der Vorabdruck nennt 49/386 = 12,7 % gegen 0/83. Mit ZL 3b kommen wir auf weniger als die Hälfte, und die Sterne sind nicht null. Das Muster ist im Tierkreis etwas häufiger als bei den Sternen, aber die starke Trennung des Vorabdrucks reproduziert sich nicht (Zählung dort vermutlich auf anderer Transkription oder mit anderen Label-Grenzen; Volltext weiter nicht lesbar).

**E3 Paradigma:** Label-Stämme, die im Fließtext derselben Hand vorkommen, tragen dort **mehr** verschiedene Präfixe als gleich häufige Nicht-Label-Stämme: Tierkreis 1,94 gegen 1,51 (Band 1,37–1,65, n 81), Pharma 2,24 gegen 1,79 (Band 1,58–2,02, n 66), beide außerhalb von 1.000 Ziehungen. Label-Stämme sind also besonders „präfixfreudige“ Stämme, also Stämme, die im Text ohnehin mit wechselnden Anlauten stehen.

**E4 ot gegen ok nach erstem Glyph des Stamms:** Tierkreis-Labels MI 0,079 bit (Null 0,032, p 0,009): vor a eher ot (40:28), vor y eher ok (8:2), ch nur ot (5:0). Im Ringtext von Hand 4 keine Kopplung (p 0,14). Pharma umgekehrt: Labels ohne Kopplung (p 0,33), Fließtext Hand 1 stark (p 0,0005; vor e ok 179:65). Kein einheitliches Bild; die Wahl ot/ok folgt im Label nicht derselben Regel wie im Text.

## Abweichungen vom Plan

1. P1 Positivkontrolle Teil A wie vorgeschrieben (20 % der Reihen vollständig) nur 33,5 % → Pharma-Teil „nicht entscheidbar“ (Regel 4). Zusatzrechnung ohne Einfluss aufs Urteil.
2. P2-Implantat-Stärke war im Plan nicht festgelegt: Hauptfassung wörtlich deterministisch, verrauschte Fassung als Empfindlichkeit.
3. P2-Kontrollen: erster Lauf nach Zeitlimit abgebrochen, Rest nachgerechnet (siehe oben).
4. P3-Modell auf allen Stämmen mit Ridge-Schrumpfung statt nur den P2-Stämmen, sonst wären 60 % der Label-Stämme nicht vorhersagbar.
5. P2/P3 Hand 4 nur beschreibend (Abbruchregel 2).
