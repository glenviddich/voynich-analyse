# Vorregistrierung Bildkodierung Kräuterseiten (24.11.2026, vor Blick auf Textzahlen)

Bewerter: Claude (ein Bewerter, Scans Yale/Beinecke 800 px). Text-Statistik je Seite vorher NICHT angesehen.

Kodierung je Seite (Hauptpflanze; bei 2 Pflanzen Summe/Max):
- n_pfl: Zahl getrennter Pflanzen auf der Seite
- blatt_t: Zahl deutlich verschiedener Blattformen an derselben Pflanze (1, 2, 3 = 3+)
- bluete_t: Zahl verschiedener Blüten/Frucht-Typen (0, 1, 2 = 2+)
- wurzel: 0 = keine/unauffällig, 1 = deutliche Wurzel, 2 = fremdartig (Knolle/Tierform/überproportional, passt nicht zum Spross)
- wasser: 1 wenn Blatt/Wuchs auf Wasserpflanze deutet (schwimmendes Rund-/Schildblatt, Rhizom waagrecht)
- komposit = (blatt_t>=2) + (bluete_t>=2) + (wurzel==2)   [0..3]
- teile = blatt_t + bluete_t + (wurzel>0)

Hypothese "Bild = Rezept/Zutatenliste" sagt voraus (je einseitig):
H1 teile korreliert positiv mit Absatzzahl der Seite (ein Absatz je Zutat).
H2 komposit>=1 Seiten haben mehr Wörter als komposit=0.
Test: Spearman bzw. Mann-Whitney, Permutation innerhalb Currier-Sprache (A/B), alpha 0,05.
Null: kein Zusammenhang. Kontrolle: Seitenlänge hängt stark an Bildfläche, daher zusätzlich Zeilenzahl als Kovariate (partielle Rangkorrelation).
