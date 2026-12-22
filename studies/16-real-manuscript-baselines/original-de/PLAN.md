# Listen, Rezeptbücher und echte Zeilen: Plan (22.12.2026, nachts)

Vergleichsmaterial: 38 Kochrezept-Handschriften des 15./16. Jh. (CoReMA Graz, Originalzeilen, Kürzel und Auflösung), rund 25 lateinische Handschriften (CREMMA-Medieval-LAT, HTRomance, HTR Winter School 2025).
Schon gesehen (Erkundung, zählt nicht als Bestätigung): `rand.py` für Voynich und dieses Material.

## 1 Eichung von Test W und V an Rezeptbüchern und Listen (Voynich-Werte sind alt und bleiben)
Lesart: Was W oder V bei p < 0,02 (60 bzw. 200 Nullläufe) erkennt, ist als Inhalt hinter dieser Verschlüsselung ausgeschlossen. Was keiner erkennt, bleibt offen und muss in FINDINGS richtiggestellt werden.

## 2 Zeilenrand, Bestätigung an frischen Handschriften
Erkundung: Zeilenende des Voynich (L_end 235–857 mbit) überlappt mit echten Handschriften (bis 493), Zeilenanfang (L_anf 501–1391) liegt über allen Prosahandschriften (bis 285), senkrechte Meidung O/E 0,46–0,81 gegen meist ~1.
Frisch: Nürnberger Briefbücher Band 6–14 (1423–1441, maschinell gelesen), CREMMA Französisch (abbr), Dalimil-Chronik, DReMAR-Rechnungen.
Vorhersage, vorab: (a) keine frische Prosahandschrift erreicht L_anf >= 500; (b) mindestens eine erreicht L_end >= 235. (c) senkr O/E <= 0,6 mit z < −4 bei keiner.
Vers zählt nicht (Zeilenanfang = Versanfang). Voynich zusätzlich in zweiter Umschrift (IT2a).

## 3 Ist „m“ ein Kürzel?
- 3a Wofür steht es: Verfahren `kuerzel2.rang2`, Regel: >= 3 gemeinsame Stämme und >= 20 % der Stämme von m. An 90 frischen Kürzelzeichen trifft Platz 1 in 62 %, bei Vorsprung >= 1,58 in 41 von 48 (85 %).
  Aussage nur bei Vorsprung >= 1,58 in „alle Hände“ und gleichem Sieger in >= 2 der 3 Haupthände. Sonst „nicht entscheidbar“.
  Das in der Voynich-Literatur benutzte Verfahren (welche Endung fehlt am Zeilenende?) trifft an echten Handschriften nur in 4 von 45 Fällen.
- 3b Gedrängte Zeile: `gedraengt.py`. Echte Kürzel stehen auf etwas volleren Zeilen (36 von 51 positiv, 11 signifikant; ohne Längenkorrektur 46 von 51, 20 signifikant). Vorhersage Kürzel: d > 0, p < 0,01 je Lauf über alle Hände. Kein Treffer sagt nichts.

## 4 Test L: Anfangs- und Schlussformeln
`formel.py`, M = stärkste Anreicherung eines Worts in der ersten bzw. letzten Absatzzeile gegen andere Zeilen desselben Absatzes. Eichung: Anfang 11 von 14, Schluss 19 von 27 Rezeptbüchern mit >= 40 Rezepten bei p < 0,002.
Voynich: Gruppen Q20 (Hand 3, S), Kräuter Hand 1, Bad Hand 2, alle. Anfang mit p→t, f→k (auch in cph, cfh), weil diese Zeichen bekanntermaßen nur in ersten Zeilen stehen; roh nur zur Information.
Ja = p < 0,002 in einer Gruppe UND dasselbe Wort in beiden Hälften der Gruppe angereichert. Sonst keine Formel nachweisbar.
