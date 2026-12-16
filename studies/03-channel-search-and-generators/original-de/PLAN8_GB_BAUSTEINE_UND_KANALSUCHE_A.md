# Plan 8: G_B mit B-eigenen Bausteinen + Kanalsuche A gegen G_A (25.11.2026)

Status: **festgelegt vor dem Rechnen.** Auslöser `ERGEBNIS8_G_JE_SPRACHE.md`. Denis 25.11., 00:11: „alles was nötig ist, leg los“.

## Teil 1: Modell G_B (Bausteine nur aus B)
- Änderung gegenüber G: Bauinventar (Läufe/Bausteine je Wort, deren Häufigkeit, Bausteinzahl je Wort, Anschlussregel `condL`, Passungstabelle `FIT`) wird **nur aus den Wörtern der B-Seiten** gebaut, Zerlegung wie `alt/s2.py` (gleiche Slot-Grammatik aus dem Gesamttext). Schalter `KS_INV=B` in `basis.py`. Sonst G unverändert.
- Kalibrierung exakt wie Plan 7, Abschnitt 2 (gleiches Gitter, gleiche Ziele für B, 200 Zufallskonfigurationen mit neuer Saat 8008 + GPAR, 8 beste ≤ 11 mit 3 Saaten, Bestätigung mit 3 neuen Saaten).
- **Annahme streng** (Abstand ≤ 9, Folge ≤ 15, |Δ h2/h1| ≤ 0,05, beide Saatsätze), sonst **gelockert** (Abstand ≤ 11), sonst **Abbruch** (keine Kanalsuche B).
- Bei Annahme: Kanalsuche B genau nach Plan 7, Abschnitt 3.

## Teil 2: Kanalsuche A gegen G_A (gelockert angenommen, Plan 7)
- **Gelockerte Null**: G_A = pF 0,25, q 0,8, mutD 0,8, K 30, e 0,9, Np 1000, a 0,8, m 60, n 60, r_new 1,0, mutF 0,6, betaF 1 (Gesamtinventar), 9,4/9,4/0,592; streng knapp verfehlt.
- Ablauf wie Plan 7, Abschnitt 3, auf den A-Seiten: Voynich-Messung A, 200 G_A-Nulltexte, 900 Kontrollen, Familien ohne A1/A2/A9/B1 (+ `_innen`), A3/A4 eingeschränkt, C1 nicht bewertet.
- **Replikation in A** (A ist fast ganz Hand 1, daher kein Hand-Split): ungerade / gerade A-Seiten und erste / zweite Hälfte der A-Seiten (Textreihenfolge), ≤ 25 stärkste Prüfkanäle über Schwelle gegen 100 G_A-Texte. Signal = p < 0,01 in allen vier Teilen. M4 auf ≤ 5 Signalkanälen wie Plan 7.
- Urteile wie Plan 1, Abschnitt 7; ein Nein gilt nur gegen die gelockerte Null.
