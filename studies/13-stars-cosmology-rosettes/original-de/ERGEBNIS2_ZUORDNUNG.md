# Nachprüfung A1: Stern → Zeile am Scan – Ergebnis (16.12.2026)

Plan: `PLAN2_ZUORDNUNG.md` mit zwei Nachträgen, alle vor der jeweiligen Auswertung eingefroren (`daten/plan.sha256`). Skripte `v_zuordnung.py`, `v_anker.py`, `v3_crops.py`, `v3_auswertung.py`. Daten `v_anker.json`, `kodierung_zeilen.csv`, `v3.json`.

## Kurzfassung

**A1 hält der Bildprüfung nicht stand. Der Befund wird von „ja (vorläufig)“ auf „nicht bestätigt“ herabgestuft.** Die meisten Sterne sitzen zwischen zwei Zeilen. Welche Zeile „ihre“ ist, legt also erst die Umschrift fest. Von den Galgen-Treffern aus A1 sitzen nur 2 eindeutig auf ihrer Zeile.

## Schritte

1. **Automatische Messung (V1): untauglich.** Die Zahl der erkannten Zeilen gleicht der ZL-Zahl nur auf 4 von 23 Seiten. Auch die lokale Verankerung an Absatzanfang-Sternen bringt nur 63 % Treffer (89 von 141), gefordert waren 80 %. Die Fehler sind symmetrisch (+1: 23, −1: 20). Nach der eigenen Regel ist V1 nicht entscheidbar.
2. **Blinder Kodierer (V3):** 96 anonymisierte Ausschnitte, nämlich 48 Sterne mitten im Absatz und 48 zufällige Absatzanfang-Sterne, mit roter Linie auf Sternhöhe (`KODIERBUCH_ZEILEN.md`). Der Kodierer (Claude, eigene Instanz) kannte weder Seite noch Fragestellung.
   - **Eichung bestanden:** Galgen an Absatzanfang-Sternen stimmt mit ZL zu 91 % überein (n 46).
   - **Lage:** Auch Absatzanfang-Sterne sitzen meist zwischen zwei Zeilen (34 zwischen, 12 auf). Bei den Sternen mitten im Absatz sind es 27 zwischen, 20 auf, 1 unklar.
   - **V3a (bestätigend):** Bei Sternen, die eindeutig auf einer Zeile sitzen, beginnt diese Zeile in 2 von 20 Fällen mit einem Galgen (10 % gegen 4,4 % Grundrate). p 0,22 → **nicht bestätigt**. Die Nachweisgrenze ist allerdings schwach: Erst ab 5 von 20 (25 %) wäre p < 0,005 erreicht, der A1-Effekt lag bei 17 %.
   - **V3b (beschreibend):** Bei Sternen zwischen zwei Zeilen hat die untere Zeile (ZL-Konvention „Stern gehört zur nächsten Zeile“) 5-mal einen Galgen, die obere 6-mal. Lässt man die 3 Fälle weg, deren obere Zeile ein Absatzanfang ist, berührt der Stern in 5 von 24 Fällen eine Galgenzeile. Erwartet wären 8,7 % (p 0,05).
   - **Die 8 A1-Treffer auf prüfbaren Seiten:** Eindeutig auf der Galgenzeile sitzen nur f107r.16 und f111r.34. Bei f103v.21 und f111v.32 steht der Stern zwischen einem Absatzanfang und der Galgenzeile darunter. Bei f108v.34 und f113r.48 liegt die Galgenzeile laut Kodierer **über** dem Stern. Dort hat ZL gegen die eigene Konvention die obere Zeile genommen, und das ist ausgerechnet die Galgenzeile. Bei f108r.11 und f111v.18 haben beide Nachbarn bzw. die untere Zeile einen Galgen.

## Lesart

Der A1-Effekt (p 0,0003) hängt wesentlich an der Zuordnung Stern → Zeile, und die ist bei den meisten Sternen eine Ermessensfrage. In mindestens zwei Fällen ist die Umschrift von ihrer Regel abgewichen, und zwar zur Galgenzeile hin. Dazu kommen zwei Fälle, die an einem Absatzanfang kleben. Übrig bleibt ein schwacher Hinweis: Sterne mitten im Absatz liegen etwas öfter neben einer Galgenzeile, als der Zufall erwarten lässt (p 0,05 bzw. 0,22). Ein belastbarer Bild-Text-Bezug ist das nicht. **Damit gibt es auch in den Sternen keinen gesicherten Wort-Bild-Bezug.** Gesichert bleibt nur das Beschreibende: Die Punktfolge ist Schmuck, und auf f108v/f111r/f111v sind die Sterne gleichmäßig im Absatztakt verteilt.

Vorbehalt: Ein einziger KI-Kodierer, n klein. Ein menschlicher Zweitkodierer der 96 Ausschnitte (`ausschnitte/zeilen/`, Bogen im selben Format) könnte V3 absichern. Das Urteil oben ändert sich dadurch aber nur, wenn V3a deutlich höher ausfällt.
