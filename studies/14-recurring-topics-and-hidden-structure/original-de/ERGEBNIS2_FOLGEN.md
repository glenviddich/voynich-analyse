# Test V: sieht der Test durch wortauflösende Chiffren hindurch? (22.12.2026)

Plan: `PLAN.md`, Nachtrag 4 (eingefroren vor dem ersten Voynich-Lauf). Skripte `skripte/v_folgen.py`, `v2_gegenproben.py`; Daten `daten/v*.json`.

## Kurzfazit

**Eine Chiffre vom Typ Naibbe ist damit so gut wie raus, solange dahinter fortlaufender Text steht.** Der Test erkennt alle 14 Naibbe-Texte und schlägt bei keinem der 10 Generatortexte an. Voynich bleibt klar unter jedem Naibbe-Text.

| Text | C (1 = nichts) | z |
|---|---|---|
| 14 Naibbe-Texte (Latein, Italienisch, Deutsch, Französisch, Spanisch, Tschechisch, Englisch; 52er- und 78er-Deck; 4 davon mit 20 % Verschreibern) | **1,24–1,94** | 4,5–15,3 |
| **Voynich** | **1,10** | 2,7 (p 0,005; Schwelle 0,002) |
| Voynich, Currier A / B | 1,05 / 1,10 | 0,3 / 1,9 (verlangt: je > 2) |
| Voynich ohne Kurzwörter | **1,06** | 1,2 |
| Naibbe ohne Kurzwörter (6 Texte) | 1,21–1,69 | 3,7–11,4 |
| 10 Generatortexte (D, H5) | 0,89–1,08 | ≤ 1,5 |

## Idee und Methode
- Löst eine Chiffre die Wortgrenzen auf, gibt es keine Themenwörter mehr. Häufige Klartextfolgen erzeugen aber weiter Paare benachbarter Chiffrenwörter, die an weit entfernten Stellen wiederkehren.
- Gezählt: Paare im Abstand 1–6 in der Zeile, die auf Seiten >= 8 auseinander wiederkehren.
- Null: innerhalb der Seite werden nur Wörter mit gleichem ersten und letzten Glyph getauscht. Seitenwortschatz und Randkopplung bleiben exakt gleich.
- C = Überschuss direkt benachbarter Paare gegen den Überschuss im Abstand 4–6. So zählt bloße Klumpung nicht mit.

## Was im Voynich trotzdem da ist
- Benachbarte Paare kehren 1,21-mal so oft wieder wie in der Null (z 9), bei allen drei Haupthänden (z 4–5). Rund ein Drittel bis die Hälfte davon ist Klumpung, die auch über größere Abstände bleibt.
- Der stärkste Einzelposten ist „or aiin“ (441 gegen 145 erwartete Seitenpaare), dazu ol chedy, ol shedy, s or, ol aiin. Diese Paare stehen auch zusammengeschrieben im Text (olchedy 40×, oraiin 33×, olaiin 52×). Das sind also vermutlich **getrennt geschriebene Einzelwörter**, keine Wortfolgen.
- Hält man die ersten zwei und letzten zwei Glyphen fest, bleiben 1,02–1,06. Bei Naibbe bleiben 1,07–1,25.

## Grenzen
- Geprüft ist **eine** wortauflösende Chiffre (Naibbe, Nachbau aus Studie 12). Stärkere Mehrfachschreibung, eine zusätzliche Umstellung der Buchstaben oder Klartext ohne normale Buchstabenfolgen (Kürzel, Listen) könnten das Signal verbergen.
- Verschreiber: Bei 40 % werden 4 von 4 Texten erkannt (z > 2,88), bei 60 % noch 2 von 4.
- Voynichs p von 0,005 ist kein glattes Nichts. Der Rest erklärt sich durch die getrennten Wörter, aber diese Gegenprobe war nicht vorab festgelegt.
- Der Zeilenrand (erstes und letztes Wort) ist ausgenommen.
- Kummervold (arXiv 2612.17262) berichtet mit anderer Methode, dass Naibbe benachbarte Wörter „verrät“. Naibbe war bei uns außerdem schon an anderen Kennzahlen gescheitert (Studie 12).

## Zusammen mit Test W
Klartext, Buchstabentausch, Codebücher (bis 8 Schreibungen je Wort) und Naibbe-artige Chiffren hinterlassen alle eine Wiederholungsspur, die im Voynich fehlt. Übrig bleiben: eine Chiffre, die Buchstabenfolgen zusätzlich verwischt, Kürzel- oder Listeninhalt, oder ein Text ohne Inhalt. Beweisen kann das keine der drei Möglichkeiten.
