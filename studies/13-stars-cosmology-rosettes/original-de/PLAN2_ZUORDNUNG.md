# Nachprüfung A1: Stern → Zeile aus dem Scan, ohne Text (vorregistriert 16.12.2026)

Anlass: A1 (`ERGEBNIS.md`) beruht auf der ZL-Zuordnung „Stern gehört zur folgenden Zeile“. Ein Umschreiber könnte einen Stern, der zwischen zwei Zeilen sitzt, unbewusst der Zeile zuschlagen, die wie ein Anfang aussieht (Galgen). Diese Prüfung ersetzt die fehlerhafte ±1-Empfindlichkeit aus dem Plan.

## Messung (ohne Textinhalt)

1. Sternmitte y: Spitzen der Tintenbreite im Sternband (`lage2.starpeaks`), halbe Auflösung der Yale-Vollscans. Sternband je Seite aus `daten/sternband.json`; für Seiten, deren Ausschnitte keine Sterne zeigten, wird das Band von Hand gesetzt (`daten/sternband_manuell.json`, vor der Zuordnung eingefroren).
2. Zeilenmitte y: Spitzen des Tintenprofils im Textband **ab 120 px rechts vom Textrand** (Breite 400 px). Das erste Wort der Zeile bleibt draußen, damit ein Anfangs-Galgen die Zeilenlage nicht verschiebt.
3. Zeilen-Nummerierung: Detektierte Zeilen werden der Reihe nach den ZL-Textzeilen der Seite zugeordnet. Nutzbar ist eine Seite nur, wenn die Zahl der detektierten Zeilen der ZL-Zeilenzahl gleicht und die Zahl der Sterne der ZL-Sternzahl.
4. Stern → Zeile: nächste Zeilenmitte. Als „zwischen zwei Zeilen“ gilt ein Stern, wenn die beiden nächsten Abstände sich um weniger als 20 % des Zeilenabstands unterscheiden.

## Prüfregeln

- **Gültigkeit:** Die Sterne, die ZL an Absatzanfänge setzt, müssen im Bild zu ≥ 80 % auf derselben Zeile landen (nur eindeutige Fälle). Sonst gilt die Messung als untauglich, Urteil „nicht entscheidbar“.
- **V1 (bestätigend, p < 0,005):** A1 neu mit der Bild-Zuordnung auf den nutzbaren Seiten. Zwischen-Sterne fallen heraus. Gleiche Statistik und Null wie A1 (max z aus Galgen-Anteil und Vorzeilenlänge, Permutation in der Seite, 10 000×).
- **V2 (beschreibend):** Übereinstimmung ZL ↔ Bild für die Sterne mitten im Absatz. Bei Abweichung: Hat ZL die Galgenzeile gewählt, wo das Bild die Nachbarzeile sieht? Bei den Zwischen-Sternen: Wie oft hat ZL die Galgenzeile genommen, gegen die Erwartung aus dem Galgen-Anteil der beiden Kandidatenzeilen?
- Lesart: Hält V1 und gleicht das Bild ZL, ist A1 fest. Bricht V1 zusammen, weil ZL Zwischen-Sterne zur Galgenzeile gezogen hat, war A1 ein Umschrift-Artefakt.

## Nachtrag vor der Auswertung (16.12.2026): Schritt 3 gescheitert, Ersatz

Bei der Zeilen-Nummerierung gleicht die Zahl der erkannten Zeilen der ZL-Zahl nur auf 4 von 23 Seiten (`v_zuordnung.py`). Auch die beste Einstellung, die nur nach Zeilenzahl gewählt wurde, schafft 9 von 23, auf wechselnden Seiten. Eine seitenweite Nummerierung ist also nicht verlässlich. Eine Zuordnung Stern ↔ Zeile wurde dabei noch nicht ausgewertet.

**Ersatz: lokale Verankerung.**
- Anker sind die Sterne, die ZL an einen Absatzanfang setzt. Für jeden anderen Stern gilt der nächstgelegene Anker auf derselben Seite (nach y).
- Bild-Zeilenversatz zum Anker = (Index der nächsten erkannten Zeile am Stern) − (Index der nächsten erkannten Zeile am Anker). Die Zeilenerkennung läuft wie in Schritt 2 mit Versatz 120 px, Breite 400 px und Mindestabstand 18 px.
- Zweite Schätzung: (y_Stern − y_Anker) / mittlerer Zeilenabstand der Seite, gerundet.
- Bild-Zeile = Anker-ZL-Zeile + Versatz. „Zwischen zwei Zeilen“: Abstandsregel aus Schritt 4, **oder** die beiden Schätzungen weichen voneinander ab.
- **Gültigkeit:** Jeder Absatzanfang-Stern wird einmal selbst als Zielstern gerechnet, mit dem nächsten *anderen* Anker. Er muss in ≥ 80 % der eindeutigen Fälle auf der ZL-Zeile landen.
- V1 und V2 bleiben wie oben. Seiten, deren Sternband keine Sterne zeigt (f112v), und Seiten mit falscher Sternzahl (f103r, f112r, f114r) fallen heraus.

## Ergebnis der lokalen Verankerung und Nachtrag 2 (16.12.2026, vor V3)

Die Gültigkeitsprüfung ist gescheitert. Nur 89 von 141 eindeutigen Absatzanfang-Sternen (63 %) landen auf ihrer ZL-Zeile, gefordert waren 80 %. Die Abweichungen sind symmetrisch (+1: 23, −1: 20), es ist also Rauschen der Zeilenerkennung und kein fester Versatz. Damit ist V1 nach der eigenen Regel **nicht entscheidbar**. Die automatische Messung ist zu grob.

**V3 (Ersatz): blinder Bildkodierer.** Je Stern ein Ausschnitt aus dem Vollscan: Stern plus Anfang von etwa fünf Textzeilen. Eine rote gestrichelte Linie läuft auf Höhe der Sternmitte durch den Text. Kodiert werden alle Sterne mitten im Absatz auf Seiten mit stimmender Sternzahl, dazu als Eichung gleich viele zufällige Absatzanfang-Sterne (Seed 20261216), gemischt und anonymisiert. Der Kodierer kennt weder Seite noch Fragestellung. Er gibt an:
- `lage`: Die rote Linie läuft durch eine Textzeile (`auf`), durch die Lücke zwischen zwei Zeilen (`zwischen`) oder `unklar`.
- `galgen_unten`: Hat die Zeile, die die rote Linie trifft (bei `zwischen` die Zeile direkt darunter), am linken Rand als ersten Buchstaben einen hohen Schleifenbuchstaben (Galgen)? `ja`/`nein`/`?`
- `galgen_oben`: dasselbe für die Zeile direkt darüber.

**Auswertung:**
- Eichung: Galgen-Anteil an Absatzanfang-Sternen nach dem Kodierer gegen ZL (87 %). Übereinstimmung mit ZL mindestens 80 %, sonst ist V3 untauglich.
- **V3a (bestätigend, p < 0,005, einseitig):** Bei den Sternen mitten im Absatz, die der Kodierer als `auf` einstuft, zählt der Galgen-Anteil der getroffenen Zeile. Er wird mit dem Galgen-Anteil der Absatzmitte-Zeilen ohne Stern verglichen (ZL, 4,4 %). Binomialtest. Hier hatte ZL keine Wahl.
- V3b (beschreibend): Bei `zwischen`-Sternen: Wie oft hat die untere Zeile (ZL-Konvention) einen Galgen, wie oft die obere?
