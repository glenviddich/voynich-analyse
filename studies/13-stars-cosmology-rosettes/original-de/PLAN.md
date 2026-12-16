# Wort-Bild-Test II: Sterne (Q20), Kosmologie, Rosetten – vorregistrierter Plan

Stand 16.12.2026, geschrieben **vor** jeder Rechnung Text gegen Bild. Bekannt beim Schreiben (nur Bestandsaufnahme, `skripte/q20.py`): Zahl der Sterne je Seite und deren ZL-Merkmale (Punkt/Zacken/Schweif), Zahl der Absatzanfänge. Keine Textkennzahl wurde gegen ein Sternmerkmal gerechnet.

Bezug: `bilder/TESTPLAN.md` (M2c, M4, M6 schon gerechnet, alle null), `bilder/ERGEBNIS.md`, Memory `voynich-bilder-plan`, `voynich-opraefix`, `voynich-tierkreis-kodierung`.

## 1. Was extern schon gemacht ist (Recherche 16.12.2026)

| Thema | Stand | Quelle |
|---|---|---|
| Q20 Sterne je Seite, Schweif, Farbe | rein beschreibend; 324 Sterne, Farbe meist abwechselnd rot/hellgelb, Schweife fast überall außer f103, f116; auf f108v, f111r, f111v passen Sterne nicht zu Absätzen | [voynich.nu Q20](http://voynich.nu/q20/index.html), [Pelling 2016](https://ciphermysteries.com/2016/01/24/the-book-hidden-inside-voynich-quire-20) |
| „Falsche“ Sterne auf f111r/f111v | Zandbergen 2016 / Pelling: Mehrheit sehe „unecht“ aus, evtl. über freistehende y gemalt; Hypothese, nicht getestet | [Pelling 2010](https://ciphermysteries.com/2010/09/28/the-voynich-manuscripts-paragraph-stars-explained), Pelling 2016 |
| Schweif = „y“ für *ytem* | Hypothese, kein Test | Pelling 2016 |
| f68r1/f68r2 Sternlabels | Bax 2014: 64 „Sternnamen“, ot-Anlaut; Anton 2015: 88 Sterne = 88 Sternbilder („Zufall“); keine Statistik gegen Bild | [Bax](https://stephenbax.net/?p=1163), voynich.ninja tid 66 |
| Rosetten | nur Bilddeutungen (Brewer & Lewis 2024, Blogs); incrediblecrab: Foldout-Registrierung, kein Text-Bild-Test | [GitHub incrediblecrab](https://github.com/incrediblecrab/voynich-manuscript) |
| Text vor Zeichnung | Wort vor Zeichnungs-Lücke endet wie Zeilenende (I 0,79) – Lage, nicht Inhalt | incrediblecrab DRAWING-GAP, Steckley & Steckley 2024 (arXiv 2404.13069) |

**Nicht gefunden:** irgendein Test mit Null, ob Q20-Sterne Textgrenzen markieren oder ob ein Sternmerkmal mit dem Absatz zusammenhängt. Beides wäre neu.

## 2. Daten

- Text: ZL 3b (`bilder/text/dl/ZL.txt`). ZL notiert vor jeder Sternzeile einen Kommentar „Light/Dark star, dotted, N points, tail“; der Stern gehört zur folgenden Zeile. 1084 Textzeilen Q20, 322 Sterne, 285 Absatzanfänge (`<%>`), davon 268 mit Stern; 54 Sterne stehen an Zeilen mitten im Absatz (vor allem f108v, f111r, f111v), 17 Absatzanfänge ohne Stern.
- Bild Quelle 1: ZL-Kommentare (Zandbergen). Quelle 2: eigene blinde Kodierung aus Yale-IIIF-Scans (Manifest 2002046), Kodierer sieht nur Stern-Ausschnitte, nie Text.
- Bekannt vorab: „dotted“ wechselt auf fast allen Seiten streng ab (Folge D.D.D…). Das ist eine Schmuckfolge, kein Inhaltsmerkmal. Zackenzahl 7/8 wechselt unregelmäßig innerhalb der Seiten → einziger brauchbarer Kandidat für ein Inhaltsmerkmal.

## 3. Bestätigende Tests (★, je p < 0,005 einseitig wo gerichtet; Seed 20261216)

### A1 ★ Markieren Sterne Textgrenzen?

Frage: Sehen Zeilen, an denen mitten im Absatz ein Stern steht, textlich wie Absatzanfänge aus?

- Einheit: Zeilen, die in ZL **kein** Absatzanfang sind (Absatzmitte). Gruppe S = mit Stern, Gruppe U = ohne Stern, gleiche Seite.
- Kennzahlen (vorher festgelegt): (k1) Anteil Zeilen mit Galgen am Anfang (erstes EVA-Zeichen in p, t, k, f); (k2) Länge der Vorzeile in Glyphen geteilt durch den Median der Zeilenlängen der Seite (kurze Vorzeile = Absatzende).
- Statistik: Für k1 Differenz S−U, für k2 Differenz U−S (Absatzanfänge haben kurze Vorzeilen). Beide in z-Werte gegen die Null, Prüfgröße = Maximum der beiden z.
- Null: Sternmarken innerhalb jeder Seite über die Absatzmitte-Zeilen permutieren, 10 000×.
- Kalibrierung (beschreibend, zeigt die Richtung): k1 und k2 für echte Absatzanfänge gegen Absatzmitte in Q20.
- **Positivkontrolle:** Echte Absatzanfänge mit Stern als „Absatzmitte“ umetikettieren und unter die Sternzeilen mischen, Anteil echter Anfänge unter den Sternzeilen φ = 30/50/70 %, gleiche Zahl S-Zeilen wie echt (54), 200 Läufe. Mindesteffekt φ = 50 %; Nachweisquote < 80 % ⇒ Urteil „nicht entscheidbar“.
- **Negativkontrolle:** S zufällig aus U ziehen, 200 Läufe, Falsch-positiv-Quote ≤ 1 %.
- Empfindlichkeit (nicht bestätigend): Stern eine Zeile nach oben/unten verschoben (Sterne sitzen oft zwischen zwei Zeilen); nur f108v/f111r/f111v.
- Lesart: ja ⇒ Sterne zeigen Einheiten, die der Schreiber nicht als Absatz gesetzt hat (Bild weiß vom Text). Nein bei ausreichender Nachweisquote ⇒ diese Sterne sind vom Text unabhängig verteilt (Schmuck/Füllung).

### A2 ★★ Hängt die Zackenzahl am Absatz?

- Einheit: Absatzanfänge mit Stern, Zackenzahl 7 oder 8 (Quelle 1), Angabe sicher. Absatz = Zeilen bis zum nächsten Absatzanfang.
- **Zulassung:** Quelle 2 (blinder Scan-Kodierer) für eine geschichtete Stichprobe von mindestens 100 Sternen auf mindestens 8 Seiten. Zugelassen nur bei Cohens κ (7 gegen 8) ≥ 0,70 und Variation 7/8 auf ≥ 3 Seiten. Sonst A2 nur Erkundung, Urteil „nicht entscheidbar“.
- **A2a Merkmale:** Familien (i) erstes Zeichen {p, t, k, f, Rest}, (ii) Anlautklasse erstes Wort (bcommon), (iii) Auslautklasse erstes Wort, (iv) Absatzlänge {1–2, 3, 4+ Zeilen}. Transinformation Miller-Madow-korrigiert, Prüfgröße = Maximum über die vier Familien. Null: Zackenzahl innerhalb der Seite permutieren, 10 000×.
- **A2b Wortschatz:** mittlerer Kosinus (Worthäufigkeiten) zwischen Absätzen gleicher Zackenzahl minus ungleicher, nur Paare derselben Seite. Gleiche Null.
- **Positivkontrolle:** Anlautklasse des ersten Worts mit Treue 60/70/80 % von der Zackenzahl bestimmen lassen (A2a); bei A2b je Absatz ein Marker-Wort je Klasse mit Treue 60/70/80 % einsetzen. Mindesteffekt 70 %.
- Störgröße: Zackenzahl könnte mit der Seite (Maler-Tag) gehen; deshalb nur innerhalb der Seite.

## 4. Erkundung (p < 0,01, beschreibend gemeint)

- **E1 Punktfolge:** Wie streng wechselt „dotted“? Liegen die Brüche der Folge (DD, ..) an Absätzen mit auffälligem Text (erstes Zeichen, Länge)? Nur Liste, n klein.
- **E2 Sterne ohne Absatz / Absätze ohne Stern:** Verteilung der Abstände zwischen Sternen auf f108v/f111r/f111v (gleichmäßig wie Füllung?) gegen die Abstände echter Absatzanfänge.
- **E3 Diagrammtyp Kosmologie:** Einheiten = Kreisdiagramme der Hand 4 (f67r1, f67r2, f67v1, f67v2, f68r1, f68r2, f68r3, f68v1, f68v2, f68v3, f69r, f69v, f70r1, f70r2). Mittelbild am Scan kodiert: Sonne / Mond / Sterne / Sonstiges (vor der Textrechnung eingefroren). Textähnlichkeit (Glyphen-Trigramm-Kosinus aller Wörter je Diagramm) innerhalb gleichen Typs minus zwischen Typen; Null = Typen über Diagramme permutiert, 10 000×. Nachweisgrenze per Einpflanzung (gemeinsames Wort je Typ in 10/20/40 % der Wörter).
- **E4 Rosetten:** Je Rosette Bildbestandteile am Scan kodieren (Röhren, Bauten/Türme, Stern-/Blütenmitte, Strahlen). Label-Kennzahlen (o-Anlaut, ot vs ok, Hapax) je Rosettentyp; exakte Permutation über 9 Rosetten. Nur Zahlen, kein Urteil (n = 9; kleinstes p ≈ 1/126).
- **Nicht im Plan:** f68r-Sternlabels gegen Q20-Absatzwörter (M2c, null), Zwölferkreise (M4, null), Nachbar-Rosetten (M6, null). Bio Ln gegen Lt: Nachweisquote 26 % liegt an n = 110 Labels und lässt sich nicht nachbessern; ausgelassen. f68r-Sternlabels gegen Sternaussehen: Zuordnung Label ↔ Stern fehlt in ZL (nur Petersen-Nummern); ausgelassen.

## 5. Ablage

Skripte `wortbild/skripte/`, Daten `wortbild/daten/`, Ausschnitte `wortbild/ausschnitte/`, Bericht `wortbild/ERGEBNIS.md`. Jeder Befund sofort in Memory (`voynich-wortbild-sterne`).
