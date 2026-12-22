# Pflanzen-Puzzle: Plan (21.12.2026, vor der Bildkodierung geschrieben)

Idee (Denis): Die Kräuterbilder sind aus mehreren Pflanzen zusammengesetzt. Lassen sich Wurzel, Blatt und Blüte
über alle Seiten neu zusammenpuzzeln, sodass echte Pflanzen herauskommen?

## Kodierung
Wurzel (R) getrennt vom Oberteil (Blatt L, Blüte F): Ausschnitte, gemischte Reihenfolge, keine Seitennummer sichtbar.
Erst alle Wurzeln, dann alle Oberteile. Ein Bewerter (Claude). Unklar = "x", fällt aus der Wertung.
- L: lin (schmal/lanzettlich/grasartig), ova (ungeteilt oval), rund (rund/herz-/nierenförmig/Schild), pfeil,
     lap (gelappt/handförmig), fied (gefiedert/zusammengesetzt), fein (fein zerteilt)
- F: korb (Korbblüte/Distelkopf), glocke (Glocke/Röhre/Trichter), dolde (Dolde/Büschel), aehre (Ähre/Kolben/Traube),
     schale (einzelne offene Blüte 4-8 Blätter), frucht (Beere/Kapsel), keine
- R: faser (Faserbüschel), pfahl (Pfahl-/Rübenwurzel, auch gegabelt), knolle (Zwiebel/Knolle(n)), rhizom (waagrecht/kriechend),
     fremd (Tier, Block, abgehackter Stumpf, geometrisch)
- naht: 1 = sichtbarer Bruch zwischen Wurzel und Stängel (Stumpf, Kragen, Absatz), 0 = glatt

## Vergleichsliste
Rund 100 europäische Arzneipflanzen, wie sie in Kräuterbüchern um 1400 stehen, im selben Schema, aus Botanikwissen kodiert,
festgelegt vor der Auswertung.

## Prüfungen
- P0 Lösbarkeit: Vergleichsliste zerlegen, Wurzeln mischen, mit bester Zuordnung wieder zusammensetzen.
  Welcher Anteil kommt richtig zurück? Ohne und mit 20 % Kodierfehlern. Unter 50 % richtig = Puzzle auf diesem Weg nicht lösbar.
- P1 Passung: mittlere Passung Wurzel zu Oberteil (geglättetes log-Verhältnis aus der Vergleichsliste) der Seiten, wie sie sind,
  gegen 20.000 zufällige Wurzeltausche. Besser als Zufall = Pflanzen (teilweise) heil. Dazu Nachweisstärke mit echten Pflanzen.
- P2 Tauschregel: Passung bei Verschiebung um k Seiten (k = -8..8), Vorder-/Rückseite, gleiches Doppelblatt. Max-Statistik.
- P3 Wiederverwendung: Kräuter-Pharma-Paare (Stolfi) und Kräuter-Kräuter-Doppel: gleiche Oberteile mit anderer Wurzel?
"fremd" zählt in P1/P2 nicht mit (keine echte Pflanze hat so etwas).
