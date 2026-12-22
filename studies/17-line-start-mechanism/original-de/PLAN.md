# Plan: Erklärt EIN Zusatzzeichen den ganzen Zeilenanfang? (22.12.2026, vor der Rechnung eingefroren)

Frage: Ist das erste Wort einer Zeile ein gewöhnliches Wort, vor das manchmal ein Glyph gesetzt wurde, und sonst nichts?

Vier Mechanismen, je Hand getrennt: gewöhnliches Wort (N), **Zusatz** (Glyph + gewöhnliches Wort, A), **Auswahl** (gewöhnliche Wörter, nach Erstglyph bevorzugt, S), **Tausch** (erstes Glyph ersetzt, R). Wortmodell: Zeichen-4-Gramm aus dem Zeileninneren. Schätzung auf einer Seitenhälfte, Bewertung auf der anderen, 20 Aufteilungen; 99-%-Spanne aus Ziehen ganzer Seiten.

Regeln je Hand (Hauptmenge: Absatzmitte, ab 3. Zeile, ohne letzte):
1. **Zusatz ist dabei:** Vollmodell besser als Vollmodell ohne Zusatz (Untergrenze > 0) und Zusatzanteil >= 10 %.
2. **Zusatz allein reicht nicht:** Vollmodell besser als „nur Zusatz“ (Untergrenze > 0).
3. **Zusatz allein reicht:** Regel 1 ja, Regel 2 nein, mindestens 90 % des Gewinns, Passung der ersten zwei Glyphen >= 0,7.
4. **Tausch ist dabei:** Vollmodell besser als ohne Tausch (Untergrenze > 0) und Tauschanteil >= 15 %.
5. **Rest unerklärt:** Passung des Vollmodells (erste zwei Glyphen) < 0,7.
Gesamturteil: gilt für alle, wenn alle drei Hände gleich urteilen.
Wiederholung mit denselben Regeln: 2. und letzte Absatzzeilen; Umschrift IT2a. Gegenprobe: zweites Wort der Zeile. Erste Absatzzeile nur Bericht.

Eichung (360 künstliche Fälle, `daten/eichung.txt`): Die Regeln 1, 2, 4 trennen die Mechanismen fast fehlerfrei. Regel 3 erkennt reinen Zusatz bei 50 und 80 % immer, bei 20 % nur in 17 bis 67 % der Fälle; ein „reicht nicht“ kommt dort nie fälschlich. Die Zusatzbedingungen „Anteil >= 10 / 15 %“ wurden nach Ansicht der Eichung ergänzt, vor den echten Daten.

Vorwissen: Studie 04 (gleiche Zeilen, einfacheres Modell) fand rund 20 % Zusatz und keinen Zusatz bei q. Die Zeilen sind also nicht unberührt; neu ist der Vergleich der Mechanismen. Aus demselben Grund erwarte ich eher „reicht nicht“.
