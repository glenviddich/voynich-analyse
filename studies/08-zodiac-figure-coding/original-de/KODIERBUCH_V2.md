# Kodierbuch v2 Tierkreis-Nymphen (EINGEFROREN nach Pilot, 24.11.2026)

Einmal geschärft nach dem Pilot (36 Nymphen, K1/K2, κ siehe `daten/pilot_kappa.json`). Danach keine Änderung mehr (Plan §7.3).
Hash und Zeitstempel: `daten/kodierbuch_v2.sha256`.

## Bildmaterial
Je Nymphe ein Ausschnitt aus dem Yale-Scan in voller Auflösung (`ausschnitte/<Kennung>.jpg`).
Der Ausschnitt ist **gedreht: die Außenseite des Kreises liegt oben.** Rote Dreiecke am Rand zeigen die Bildmitte.

**Zielfigur** = die Figur, deren **Rumpfmitte** der Bildmitte (Schnittpunkt der Dreieck-Linien) am nächsten liegt.
Ist keine Figur erkennbar, oder liegen zwei Rumpfmitten so nah gleich weit von der Bildmitte, dass der Unterschied kleiner als ein Zehntel der Bildbreite ist: alle Merkmale `?`, Notiz „keine Zielfigur".
Ist die Figur stark verblasst, nur die erkennbaren Merkmale kodieren, den Rest `?`.
Andere Figuren im Ausschnitt nicht beachten. Text im Bild nicht beachten.

**Oben/unten, Scheitel, Schulter** beziehen sich auf die **Körperachse** der Figur (Kopf = oben), nicht auf die Bildkante. Links/rechts beim Blick dagegen auf das Bild.

Fehlend/unsicher immer `?` (außer `gefaess`, siehe dort). Lieber `?` als raten.

## Stern, Zacke, Schnur (gilt für die drei Stern-Merkmale)
- **Sternkörper** = Mittelteil mit den normal langen Zacken.
- Eine **Schnur** ist ein Strich, der vom Sternkörper ausgeht und **mindestens doppelt so lang** ist wie die übrigen Zacken (auch wenn er wie eine verlängerte Zacke aussieht). Kürzer = gewöhnliche Zacke.
- Eine Schnur zählt **nicht** als Zacke bei `strahlen`.

## Merkmale

| Merkmal | Werte | Entscheidungsregel |
|---|---|---|
| `halteschnur` | j / n / ? | `j`: Eine Schnur (siehe oben) führt vom Sternkörper zur Hand der Figur oder endet höchstens einen Sterndurchmesser vor ihr. `n`: Die Hand fasst den Sternkörper oder eine normal lange Zacke, oder die Hand ist weg vom Stern und keine Schnur führt zu ihr. `?`: Das Ende der Linie ist verdeckt (Gefäß, Bildrand, Verblassung), oder sie endet am Gefäßrand und eine Hand ist nicht zu sehen. |
| `freier_schweif` | j / n / ? | `j`: Eine Schnur (oder geschwungene Linie) vom Sternkörper endet frei, also **nicht** an einer Hand und nicht verdeckt (Schweif, Schnörkel ins Leere, ins Textband). `n`: keine solche Linie. `?`: Ende verdeckt oder am Gefäßrand. Unabhängig von `halteschnur`: beides kann `j` sein. |
| `stern_lage` | ueber / schulter / darunter / ? | Mitte des Sterns gegen die Figur, entlang der Körperachse: über dem Scheitel (Oberkante des Kopfes **einschließlich** Kopfbedeckung) = `ueber`; zwischen Scheitel und Schulterlinie (Linie durch beide Schulteransätze) = `schulter`; unter der Schulterlinie = `darunter`. Liegt die Sternmitte näher als ein halber Sterndurchmesser an einer dieser Grenzen: `?`. |
| `strahlen` | Zahl / ? | Zahl der Zacken des Sternkörpers, **ohne** Schnur. Nur eintragen, wenn alle Spitzen sicher erkennbar sind. Stern angeschnitten, blass, oder eine Zacke von Hand/Körper verdeckt: `?`. |
| `gefaess` | j / n | Figur steht oder sitzt sichtbar in Fass, Zuber, Wanne oder Röhre (Rand oder Körper des Gefäßes gezeichnet, Figur reicht hinein). Ein Gegenstand nur **neben** der Figur zählt nicht. Im Zweifel `n`. |
| `kleid` | j / n / ? | `j`: Stoff bedeckt mindestens die Hälfte des Rumpfs (Brust bis Bauch). Nur ein Tuchzipfel, eine Schulter oder ein Band am Bauch = `n`. Nackt oder nur Haare = `n`. |
| `kopf` | bloss / bedeckt / ? | Krone, Reif, Kranz, Hut, Haube, Kappe oder Schleier = `bedeckt`. Reine Frisur, Zopf, offenes Haar = `bloss`. `bedeckt` nur, wenn eine **Kante** (Rand, Krempe, Band, Zacken, Schleiersaum) gegen Haar oder Stirn zu sehen ist. Farbig gefüllte Kopfform oder Umriss ohne solche Kante: `?`. |
| `blick` | rechts / links / frontal / ? | Richtung des **Gesichts**, nicht des Körpers, im gedrehten Ausschnitt (Bildseiten). `frontal`: beide Augen zu sehen und die Nase im mittleren Drittel des Gesichts. Sitzt die Nase im äußeren Drittel oder am Gesichtsrand, oder ist nur ein Auge zu sehen: die Seite, zu der die Nase zeigt. (Auswertung: rechts = im Uhrzeigersinn, links = gegen.) |
| `brueste` | j / n / ? | `j`: Weibliche Brüste gezeichnet (auch als zwei Bögen/Punkte, auch auf das Kleid gezeichnet). `n`: Rumpf nackt und sichtbar, aber keine Brust gezeichnet. `?`: Rumpf verdeckt (Kleid ohne Brustbögen, Gefäß, Arm) oder nicht erkennbar. |
| `arm_frei` | huefte / hinten / ausgestreckt / am_stern / ? | Lage der Hand, die **nicht** den Stern hält. `huefte`: Hand liegt an oder neben Hüfte, Taille, Bauch, Brust oder Oberschenkel, auf der Vorder- oder Außenseite des Körpers (auch locker herabhängend). `hinten`: Hand hinter dem Körperumriss, am Gesäß oder Rücken. `ausgestreckt`: Arm deutlich vom Körper weg gestreckt oder erhoben (Hand mindestens eine Handlänge vom Körper entfernt). `am_stern`: ebenfalls am Stern oder an der Schnur. `?`: Hand nicht sichtbar (Gefäß, Bildrand), oder **keine** Hand hält den Stern. |

## Ankerbeispiele (Bio-Lage f78r, keine Testfiguren)
- `anker/A1.jpg`: kopf = bloss (Frisur), blick = links, kleid = n, brueste = j.
- `anker/A2.jpg`: kopf = bedeckt (roter Reif/Kranz, Kante sichtbar), blick = links, kleid = n.
- `anker/A3.jpg`: Zielfigur = rechte Figur mit Lockenkopf: kopf = bloss, blick = frontal (Nase im mittleren Drittel), gefaess = j (Becken).
Für Stern-Merkmale gibt es in der Bio-Lage keine Anker; die Regeln oben gelten wörtlich.

## Ausgabeformat
CSV mit Kopfzeile:
`id,halteschnur,freier_schweif,stern_lage,strahlen,gefaess,kleid,kopf,blick,brueste,arm_frei,notiz`

## Änderungen gegenüber dem Entwurf (einmalige Schärfung nach Pilot)
Pilot-κ(K1,K2): gefaess 1,0; kleid 1,0; kopf 1,0; blick 0,55; freier_schweif 0,44; halteschnur 0,42; arm_frei 0,0; stern_lage/strahlen/brueste nicht berechenbar (ein Wert bzw. fast alles `?`).
1. Schnur gegen verlängerte Zacke: Längenkriterium (≥ 2× übrige Zacken). Schnur zählt nicht bei `strahlen`.
2. Linienende verdeckt oder am Gefäßrand: `?` bei beiden Schweif-Merkmalen.
3. Körperachse statt Bildkante für oben/Scheitel/Schulter; Scheitel inkl. Kopfbedeckung; Grenztoleranz halber Sterndurchmesser.
4. Blick: Drittel-Regel für Dreiviertelansicht.
5. Freie Hand: herabhängend am Oberschenkel = `huefte`; keine Hand am Stern = `?`; Schwelle für `ausgestreckt`.
6. Brüste: nackter Rumpf ohne Brust = `n`; auf das Kleid gezeichnet = `j`.
7. Kleid: Hälfte-des-Rumpfs-Schwelle. Kopf: Kante nötig für `bedeckt`.
8. Zielfigur: Rumpfmitte, „gleich nah" = Unterschied < 1/10 Bildbreite; verblasst = Erkennbares kodieren. Gefäß: nur wenn Figur darin, Zweifel `n`.
