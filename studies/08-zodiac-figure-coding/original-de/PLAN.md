# Plan: Tierkreis-Nymphen neu kodieren und Bildbezug der Labels erneut testen (vorregistriert, 24.11.2026)

Für einen eigenen Strang. Der Planer hat nichts gerechnet und nichts kodiert. Schwellen stehen fest.

Vorher lesen: `bilder/ERGEBNIS.md` (M3, M3a), `bilder/TESTPLAN.md`, `bilder/KODIERBUCH_TIERKREIS.md`, `bilder/daten/zodiac_nymphen.csv`, `zodiac_scan.csv`, `bilder/daten/stolfi/`, `tierkreis/ERGEBNIS.md`, Memory `voynich-bilder-plan`, `voynich-tierkreis-befunde`.

## 1. Frage

Hängt irgendein Merkmal eines Tierkreis-Labels an einem sichtbaren Merkmal der Figur, neben der es steht? M3a blieb „nicht entscheidbar“, weil kein Bildmerkmal die Zulassung schaffte (Stolfi gegen Scan-Kodierung κ 0,13–0,39). Dieser Plan repariert zuerst die Kodierung und wiederholt dann den Test genau einmal.

## 2. Was schon gerechnet ist (nicht wiederholen)

- M3a-Erkundung ohne Zulassung: max z 2,31, Gesamt-p 0,64. Kleinste Einzelwerte Blick × Auslaut p 0,022, Krone × Auslaut p 0,03. Die Positivkontrolle (Treue 70 %) fand den Effekt in 100 % der Läufe.
- Verschobene Zuordnung (± 1, ± 2 Plätze) bessert das κ nicht. Der Fehler ist die Definition („Schweif“ gegen „Stiel“), nicht die Zuordnung.
- Gradstruktur 30 je Zeichen, Wiederholungen häufiger innerhalb eines Zeichens, Drift der Präfixe, Ringe ohne Präfix-Unterschied.
- Gradtabellen gegen Nymphen-Merkmal: extern von den Autoren zurückgezogen (voynich.site, 25.10.2026). Nicht wiederholen.

Die beiden Erkundungs-Einzelwerte (Blick, Krone gegen Auslaut) sind die einzigen Vorab-Hinweise. Sie bekommen **keinen** eigenen Test, sonst würde aus der Erkundung eine Hypothese gemacht. Sie gehen nur über den Gesamttest ein.

## 3. Abgleich mit veröffentlichten Arbeiten (frisch recherchiert 24.11.2026)

| Quelle | Was dort steht | Gelesen | Folge |
|---|---|---|---|
| Stolfi, [Notes 040](https://ic.unicamp.br/~stolfi/voynich/Notes/040/html/f70v2.htm), Tabellen je Seite | Je Nymphe: bekleidet, Brüste, Kopfbedeckung, Fass-Verzierung, Sternposition, Strahlenzahl, „t“ für Schweif. Auf einer Seite ausdrücklich: Innere Nymphen halten den Stern „am Schweif“. Keine Statistik gegen Labels. 10 von 12 Seiten. | Tabellen liegen in `bilder/daten/stolfi/` | Einzige menschliche Kodierung. Für Stolfi ist „Schweif“ auch die Halteschnur. Das neue Kodierbuch trennt beides. |
| Brindley 2026, [Zenodo 19372575](https://zenodo.org/records/19372575), Arbeitspapier v5 | Labels an gleicher Gradposition teilen über die Zeichen hinweg kein Präfix (p 0,235) und kein Suffix (p 0,378). Ring**texte** unterscheiden sich (innen mehr -ey, außen mehr -al, p 0,026 / 0,018). „Figur-Ikonographie kodiert nichts“ steht als Fazit ohne Zahlen zur Methode. Bildauswertung durch ein einzelnes Bildmodell, bei Kräuterseiten nur 38 % Wiederholgenauigkeit der Einzelmerkmale. | Volltext nach Stichwörtern | Externes Null ohne nachvollziehbare Kodierung. Ersetzt den Test nicht. Ring bleibt Schicht in der Null. |
| [voynich.ninja Faden 5817](https://www.voynich.ninja/printthread.php?tid=5817), 14.06.2026 | Vorherrschende Präfixe je Seite, ohne Test, ohne Bildmerkmale. | Eröffnungsbeitrag, Antworten nur mit Anmeldung | Seite als Schicht. |
| voynich.site, Gradtabellen | Rückzug nach Null, die Ringhälften erhält. | Projektnotiz | Null erhält Seite × Ring × Ringhälfte. |
| Vorabdruck [academia.edu 180128705](https://www.academia.edu/180128705) | Label-Muster nach Label-Typ, laut Suchauszug kein Bildmerkmal. | nicht lesbar | keine |

Nicht gefunden: eine veröffentlichte Rechnung Label-Merkmal gegen Nymphen-Merkmal mit Permutations-Null und geprüfter Kodierung. Gezielte Suche nach Katalogen von Gheuens, Ponzi oder VViews ergab keinen weiteren Merkmalsdatensatz.

## 4. Teil A: Neue Kodierung

### A1 Bildmaterial

Je Nymphe ein Ausschnitt aus Yale-IIIF in **voller Auflösung** (nicht 800 px wie bisher; Strahlen und Hände waren daran vermutlich nicht zu erkennen). Kennung = Seite, Band, Uhrzeigerposition wie in `zodiac_nymphen.csv`. Die Kodierer bekommen nur Ausschnitt, Kennung und Kodierbuch. Keine Umschrift, keine Hypothese.

### A2 Prüfung der Zuordnung Label ↔ Figur

Vor allem anderen: 36 Nymphen (3 je Seite, zufällig, Seed 20261124) von einem Kodierer am ganzen Seitenbild gegen `zodiac_nymphen.csv` prüfen. **Abbruch**, wenn mehr als 3 von 36 falsch zugeordnet sind. Dann erst die Zuordnung reparieren und neu einfrieren.

### A3 Kodierbuch v2 (Entwurf, nach Pilot einmal änderbar)

Jedes Merkmal mit Entscheidungsregel. Ankerbeispiele kommen aus den Nymphen der Bio-Lage (Q13), damit keine Testfigur zum Eichen dient.

| Merkmal | Werte | Regel |
|---|---|---|
| `halteschnur` | j / n / ? | Vom Stern führt eine gezeichnete Linie zur Hand der Nymphe oder endet höchstens einen Sterndurchmesser davor. |
| `freier_schweif` | j / n / ? | Vom Stern geht eine Linie aus, die **nicht** an der Hand endet. |
| `stern_lage` | über Kopf / Schulterhöhe / darunter / ? | Sternmitte gegen Scheitel und Schulter. |
| `strahlen` | Zahl / ? | Nur zählen, wenn alle Spitzen erkennbar. Ausgewertet als ≤ 7 gegen ≥ 8. |
| `gefaess` | j / n | Figur steht in Fass oder Zuber. |
| `kleid` | j / n / ? | Kleidung bedeckt den Rumpf. |
| `kopf` | bloß / bedeckt / ? | Krone, Hut, Haube oder Schleier = bedeckt. Reine Frisur = bloß. |
| `blick` | cw / ccw / frontal / ? | Richtung des Gesichts, nicht des Körpers. |
| `brueste` | j / n / ? | Wie bisher, zum Vergleich mit Stolfi. |
| `arm_frei` | Hüfte / hinten / ausgestreckt / am Stern / ? | Freie Hand, vereinfacht aus dem alten Merkmal. |

Der Ring (innen/außen) ist kein Merkmal, sondern Schicht.

### A4 Ablauf

1. **Pilot:** 36 Nymphen (3 je Seite), zwei unabhängige Claude-Kodierer K1 und K2. Danach darf das Kodierbuch **einmal** geschärft werden. Dann einfrieren (Zeitstempel, SHA-256).
2. **Hauptkodierung:** alle Nymphen, K1 und K2 neu und unabhängig, auch die Pilotfiguren.
3. **Menschliche Gegenprobe:**
   - Stolfi für `kleid`, `brueste`, `kopf`, `strahlen` und für `halteschnur ODER freier_schweif` (das entspricht seinem „t“).
   - **Denis** für eine Stichprobe von 72 Nymphen (6 je Seite): Bogen mit Ausschnitt und Ankreuzfeldern für alle Merkmale, geschätzt 30 bis 40 Minuten. Der Strang stellt den Bogen bereit und rechnet weiter, ohne zu warten.

### A5 Zulassung eines Merkmals (alle drei Bedingungen)

1. κ(K1, K2) ≥ 0,70 über alle Nymphen, „?“ als fehlend.
2. κ(Konsens K1/K2, Mensch) ≥ 0,60. Mensch = Stolfi, wo vorhanden, sonst Denis' Stichprobe. Liegt für ein Merkmal noch keine menschliche Kodierung vor, läuft es als **vorläufig** mit, und das Urteil trägt diesen Zusatz.
3. Streuung: Der seltenere Wert macht innerhalb der Schichten (Seite × Ring) auf mindestens 6 Seiten je mindestens 15 % aus.

Ausgewertet werden nur Figuren, bei denen K1 und K2 übereinstimmen.

Zwei Claude-Kodierer machen korrelierte Fehler, das κ zwischen ihnen ist eher zu hoch. Deshalb ist Bedingung 2 Pflicht für ein endgültiges Urteil.

## 5. Teil B: Tests (je p < 0,005, zwei bestätigende Tests)

### B1 Gesamttest Bildmerkmal gegen Label

Unverändert `bilder/skripte/m3core.py`: Maximum der standardisierten Transinformation über alle Kombinationen aus zugelassenem Merkmal und Label-Familie (die sechs Familien aus M3). Null: Labels innerhalb Seite × Ring × Ringhälfte permutiert, 5.000 Läufe.

**Bestätigt (Bildbezug)**, wenn Gesamt-p < 0,005. **Nein**, wenn nicht und die Positivkontrolle für jedes zugelassene Merkmal ≥ 90 % erreicht. Sonst nicht entscheidbar.

### B2 Label-Zwillinge

Unabhängig von jeder Annahme, wo im Wort etwas kodiert wäre: Paare von Nymphen mit gleichem oder fast gleichem Label (Abstand ≤ 1 Zeichen) innerhalb derselben Seite. Prüfgröße: mittlere Übereinstimmung der zugelassenen Merkmale bei Zwillingspaaren minus die bei zufälligen Paaren derselben Seite und desselben Rings. Null: Permutation wie B1.

Nur rechnen bei mindestens 30 Zwillingspaaren, sonst Erkundung. **Bestätigt**, wenn p < 0,005.

### Erkundung

- Einzelwerte je Merkmal × Familie, als Tabelle ohne Urteil.
- Stamm nach Abtrennen von o/ot/ok (Zerlegung aus `m1o.py`) als siebte Familie.
- Nachprüfung Brindley: -ey innen, -al außen in den Ringtexten.

## 6. Kontrollen und Nachweisgrenze

- **Positiv:** Für jedes zugelassene Merkmal wird eine Kopplung an eine vorhandene Anlaut- und eine Auslautklasse eingepflanzt, Treue 60 / 70 / 80 %, je 200 Läufe. Berichtet wird die kleinste Treue mit ≥ 90 % Nachweis.
- **Negativ:** Kodierung einer anderen Seite gleicher Bauart auf die Labels gelegt. Darf in höchstens 1 % der Läufe anschlagen.

## 7. Abbruchregeln

1. A2: mehr als 3 von 36 falsch zugeordnet. Zuordnung reparieren, dann weiter.
2. Nach A5 **weniger als zwei** Merkmale zugelassen (vorläufige zählen mit): Abbruch. Urteil „mit Bildkodierung nicht entscheidbar“, die Linie wird geschlossen. Kein drittes Kodierbuch.
3. Das Kodierbuch wird nach dem Einfrieren nicht mehr geändert, die Tests laufen einmal.
4. Positivkontrolle unter 90 % bei Treue 70 %: ein Nein wird zu „nicht entscheidbar“.

## 8. Erwartung des Planers (vorab notiert)

Eher ein Nein. Pharma war mit hoher Nachweisquote negativ, die M3a-Erkundung lag bei p 0,64, und Brindleys Papier findet ebenfalls nichts. Der Wert dieses Laufs liegt darin, aus „offen“ ein belastbares Nein oder einen echten Treffer zu machen.

## 9. Was von Denis gebraucht wird

Die Stichprobe von 72 Nymphen ankreuzen (Bedingung A5.2 für die Merkmale ohne Stolfi-Gegenstück: `stern_lage`, `gefaess`, `blick`, `arm_frei`, und die Trennung `halteschnur` / `freier_schweif`). Ohne sie bleiben diese Merkmale „vorläufig“.

## 10. Ablage

`tierkreis-kodierung/ERGEBNIS.md`, `KODIERBUCH_V2.md`, Kodierungen und Hashes unter `daten/`, Skripte unter `skripte/`. Memory `voynich-bilder-plan` ergänzen: κ je Merkmal, zugelassene Merkmale, Urteil B1 und B2, Nachweisgrenze. Auch bei Abbruch.
