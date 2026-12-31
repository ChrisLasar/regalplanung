# Vorentwurf für zwei KLT-Regale

Das breite, flache Regal ist für den möglichen Stellplatz von M1 vorgesehen, das schmale, tiefe Regal für den Stellplatz von M3. Beide Regale haben **drei Hauptfächer mit je zwei KLTs nebeneinander**. Ein herausnehmbarer Zwischenboden pro Fach verdoppelt bei Bedarf die Zahl der Plätze für niedrige KLTs.

## Fachhöhe und Zwischenboden

**Jedes Hauptfach erhält mindestens 430 mm lichte Höhe.** Die geforderten 80 mm über dem 280-mm-KLT sind ein Mindestmaß. Ein Fach mit genau 360 mm lichter Höhe lässt sich nicht wie gewünscht unterteilen: Zwei Ebenen brauchen zusammen bereits `2 × (147 + 50) = 394 mm`, noch ohne Zwischenboden.

| Nutzung eines Hauptfachs | Anordnung | Lichte Höhe je Ebene | Freiraum über dem KLT |
|---|---|---:|---:|
| Ohne Zwischenboden | Zwei 280-mm-KLTs nebeneinander | mindestens 430 mm | mindestens 150 mm |
| Mit Zwischenboden | Je zwei 147-mm-KLTs unten und oben | mindestens 200 mm | mindestens 53 mm |

Die Maßkette für das unterteilte Nennfach lautet **200 mm frei + 30 mm Zwischenbodenaufbau + 200 mm frei**. Die Unterkante des Zwischenbodens liegt nominal 200 mm über der unteren Auflage. Zum Aufbau zählen Platte, Verstärkung und alle nach unten ragenden Auflager oder Sicherungen. Die 30 mm sind ein Zielmaß für den Aufbau, keine festgelegte Plattendicke. Wenn ein tragfähiger Zwischenboden mehr Raum braucht, muss das Fach entsprechend wachsen. An der engsten Stelle müssen beide Teilfächer nach Einbau mindestens 197 mm frei bleiben.

Der Zwischenboden soll von vorne herausnehmbar und im Einsatz gegen Verschieben und Abheben gesichert sein. Ein Mittelpfosten oder eine feste Trennwand an der Front ist nicht vorgesehen. Jeder KLT soll einzeln nach vorne ausziehbar sein. Die Rechnung nimmt für beide KLT-Höhen je 600 × 400 mm Grundmaß an. Vor der Detailplanung den Griffzugang an zwei nebeneinanderstehenden KLTs einschließlich Deckeln und eventueller Überstände prüfen.

## Außenmaße und mögliche Stellplätze

| Regal und Stellplatz | Außenmaß B × T × H | KLT je Platz B × T | Lichtes Nennmaß B × T | Lichte Breite für das Sollspiel |
|---|---:|---:|---:|---:|
| Breit und flach, C3 | 1254 × 440 × 1610 mm | 600 × 400 mm | 1218 × 428 mm | 1215 bis 1221 mm |
| Schmal und tief, C4 | 854 × 640 × 1610 mm | 400 × 600 mm | 818 × 628 mm | 815 bis 821 mm |

**Je 5 bis 7 mm Spiel links, zwischen den KLTs und rechts.** Beide KLTs teilen sich die mittlere Fuge. Das ergibt zusammen 15 bis 21 mm zusätzlich zur Breite beider KLTs. Das Nennmaß setzt drei Fugen zu je 6 mm, zwei 18-mm-Wangen und eine 12-mm-Rückwand an. Ohne Trennsteg verteilen sich die Fugen je nach Position der KLTs. Die lichten Breiten gelten auch entlang des Einschubs und auf den Zwischenböden. Vor der Fertigung beide KLT-Höhen an ihrer jeweils breitesten Stelle einschließlich aller Überstände messen und das Fachmaß bei Bedarf anpassen.

Laut [Aufmaß](../Messpunkte/Messpunkte.md#c-endgültiger-stellplatz-nach-dem-austausch-r06) bleiben auf C3 in der Breite 46 mm und in der Tiefe 60 mm außerhalb des Korpus. Für C4 gelten nach Nutzerangabe 870 mm als verfügbare Breite am Stellplatz von M3. Daraus ergeben sich 16 mm seitliche Reserve insgesamt. Rollen und Beschläge müssen innerhalb des Außenmaßes bleiben.

Das [Rastermodell](transportmodell.py) findet für beide Grundrisse Wege durch Kurve A und die drei angesetzten Varianten von Kurve B. Das Modell prüft nur die Grundrisse. Montage und Zugriff in C3 sowie Ausfahrt über Gitter und D1-Rampe sind separat zu prüfen. Für C4 bleiben der Auszug der 600 mm tief eingeschobenen KLTs und der Wartungszugang am Speicher zu prüfen.

## Facheinteilung über dem Boden

Die Gesamthöhe von 1610 mm schließt Unterbau und gegebenenfalls Rollen ein. Der Entwurf setzt die unterste Ablageoberkante bei 150 mm an. Für jeden festen erhöhten Fachboden sind bis zu 60 mm Aufbau und für die Kopfplatte 18 mm angesetzt.

Die Ablageoberkanten liegen in beiden Regalen bei 150, 640 und 1130 mm über Boden. Von unten nach oben bleiben rechnerisch 430, 430 und 462 mm lichte Fachhöhe. Jedes Regal fasst sechs hohe oder bei vollständiger Unterteilung zwölf niedrige KLTs. Die Zwischenböden lassen sich auch nur in einzelnen Fächern einsetzen.

## Auflager und Last

Durchgehende Seitenwangen oder ein entsprechend ausgesteifter Rahmen tragen die festen Fachböden. Beim breiten Regal muss der herausnehmbare Zwischenboden die in der Maßtabelle angegebene lichte Breite mit dem vorgesehenen Aufbau überspannen. Falls ein zusätzliches Auflager nötig ist, darf es den Einschub nicht versperren. Die [Fachbodenrechnung für M1 und M3](Vorentwurf.md#fachbodenauflager-und-aussteifung) deckt das nicht ab.

Aus dem [Aufmaß, R02](../Messpunkte/Messpunkte.md#b06-bestandregal-rohre-speicher-und-gitter), kommen 30 kg als Auslegungsziel je belasteter Ablage, hier als Summe der beiden beladenen KLTs. Bei Unterteilung können damit bis zu 60 kg Zuladung pro Hauptfach als Prüflast zusammenkommen. Seitenwangen, Auflager und Unterbau müssen beide Ebenen gleichzeitig sowie einseitige Beladung abdecken. Die Werte sind keine freigegebene Fach- oder Gesamtlast. Bei einer mobilen Ausführung sind Kippsicherheit, Rollen und Ladungssicherung gesondert zu prüfen.
