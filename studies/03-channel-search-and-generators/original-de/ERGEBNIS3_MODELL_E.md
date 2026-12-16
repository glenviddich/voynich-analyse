# Plan 3: Modell E (Kopieren mit Häufigkeitsbindung), Ergebnis (24.11.2026)

Plan: `PLAN3_MODELL_E.md`. Generator `basis.GenE`, Skripte `skripte/u1_kalibrierung_e.py`, `u2_kalibrierung_e_stufe2.py`, Daten `daten/u1–u3*.json`.

## Kurzfassung
**Abbruchregel greift auch für E: Keine der 360 Konfigurationen hält den 9-Kennzahl-Abstand ≤ 9.** Kanalsuche 3 entfällt wie festgelegt.
Damit scheitern beide Kopier-Familien (D2: Schübe/Randmutation/Quellenalter; E: zusätzlich Bevorzugung häufiger Wörter) am selben Zielkonflikt. **Kein Kopiergenerator dieser Bauart erzeugt gleichzeitig Voynichs Oberfläche und Voynichs schwache Merkmals-Fernkopplung.**

## Zahlen
- **Stufe 1** (200 Konfigurationen, γ ∈ {0; 0,5; 1; 1,5; 2}, Kernschwelle c ∈ {0; 2; 5; 10}): 0 mit Abstand ≤ 9. Beste nach Gesamtverlust alle mit γ = 0, Abstand 10,7–15,1.
- **Stufe 2** (nachträglich, 160 Konfigurationen, γ ∈ {0,1 … 0,4}, c ∈ {0; 1; 2}): 0 mit Abstand ≤ 9.
- Kleinster Abstand je γ: 0 → 11,5 · 0,1 → 12,2 · 0,2 → 15,3 · 0,3 → 20,5 · 0,4 → 21,2 · 0,5 → 23,9.
- **Was kippt:** Mit Häufigkeitsbindung trifft E die Kopierdiagnose (γ 0,1: Median-Rang 39 wie Voynich) und senkt die Fernkopplung (γ ≥ 0,5: A1/A2/A9-S1 auf Voynich-Niveau). Dafür sammelt sich der Wortschatz global auf wenige Wörter: Dichte (gemischt) 3–8,5 Skaleneinheiten zu hoch, lokaler Kopierfaktor bricht ein (Abstand 3,7–7), Folgewort-Vorhersage zu leicht. Starrheit h2/h1 und TTR werden dabei sogar besser (Abstand 0,4–1,2 bzw. 0,1–0,9).
- Pareto-Front E (`u3_pareto_e.json`): Folgestruktur gut (Verlust 10,4) erst bei Abstand 14,6; bei Abstand 11,5 Verlust 21,2.

## Deutung
- Voynich hat drei Eigenschaften gleichzeitig: (1) benachbarte Wörter sind sich deutlich ähnlicher als zufällig (lokaler Faktor 1,65), (2) diese Ähnlichkeit sitzt im häufigen Kern (Median-Rang 39), (3) Merkmale der Wörter wandern trotzdem kaum über 2–6 Wörter weiter, und der gemischte Text ist nicht übermäßig dicht (0,153). Kopieren aus einem Fenster (D/D2) erzeugt (1), aber nicht (2)/(3). Kopieren mit Häufigkeitsbindung (E) erzeugt (2)/(3), aber zerstört (1) und die Dichte.
- Das spricht gegen „Selbstzitat aus den letzten Wörtern“ als alleinige Erklärung. Eher passt ein Verfahren, bei dem **Nachbarwörter aus derselben kleinen, wechselnden Teilmenge des Kernwortschatzes gezogen werden** (z. B. Zeilen- oder Abschnittsvokabular, Tabelle/Spalte, Silbenrad), ohne echtes Abschreiben. Das ist eine Vermutung, nicht gerechnet.
- Für die Kanalsuche heißt das: Es gibt derzeit kein Nullmodell, gegen das Merkmalskanäle prüfbar sind. Kanalsuche 1 bleibt für diese Kanäle **unentschieden**. Der Zeilenanfang-Befund (eigener Thread) ist davon unabhängig.

## Möglicher nächster Schritt (nicht gerechnet)
Generator F „lokales Teilvokabular“: Je Zeile (oder je Abschnitt von n Wörtern) wird ein kleines Teilvokabular aus dem Kern gezogen, Wörter der Zeile kommen daraus (mit Mutation) oder werden frisch gebaut; kein Kopieren aus dem Wortfenster. Prüfbar mit denselben Kalibrierskripten (u1 austauschen), ca. 30 Minuten bis zur Annahme oder Ablehnung.
