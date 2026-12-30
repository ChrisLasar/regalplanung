# Vorentwurf für drei mobile Regale

Das breite, flache Modul **M1** nimmt den großen Behälter auf der hinteren Stellfläche **C3** auf. Das schmale Modul **M2** steht seitlich auf der vorderen Fläche. Der Bereich direkt vor M1 bleibt frei, damit der Behälter vom Gang aus erreichbar ist. **M3** nutzt den Platz rechts vom Wasserspeicher. Der Vorentwurf legt Außenmaße für die weitere Prüfung fest. Er ist keine Baufreigabe.

[Entwurfsblatt als PDF](Vorentwurf.pdf) · [DXF R12 für CAD](Vorentwurf.dxf) · [SVG-Vorschau](Vorentwurf.svg) · [Aufmaß](../Messpunkte/Messpunkte.md)

## Aufteilung und Außenmaße

Alle Außenmaße in mm, Breite × Tiefe × Höhe. Die Höhe schließt Rollen und deren Befestigung ein. Rollen, Bremshebel und Griffe dürfen beim Verfahren nicht über den geprüften Umriss hinausragen. Die Lage der Flächen zueinander ist im Entwurfsblatt schematisch.

| Modul | Stellfläche | Außenmaß (Entwurf) | Nutzung und Platzbedarf |
|---|---|---|---|
| M1, Behälterregal | C3, links hinter der vorderen Fläche | 1020 × 460 × 1250 | Behälter quer in ein tief liegendes Fach. Auf C3 bleiben in der Tiefe insgesamt 40 mm außerhalb des Modulrahmens. Zugang von vorne über den freigehaltenen Teil von C1/C2. |
| M2, schmales Regal | C1/C2, seitlich neben dem Zugang zu M1 | 550 × 320 × 900 | Für schmale Vorräte. Die Aufstellung darf die Entnahme aus M1 nicht behindern. |
| M3, Vorratsregal | C4, rechts vom Speicher | 650 × 550 × 1100 | Tieferes Regal mit Bedienung vom Gang. Stellposition unter Vorbehalt: Einbauten oberhalb und Zugang zur Wartungsfront können die Fläche begrenzen. |

Für M1 ist eine lichte Öffnung von **980 × 425 × 455 mm** (Breite × Tiefe × Höhe) das Entwurfsziel. Gegenüber dem Behälter bleiben nominell insgesamt 30 mm in der Breite, 25 mm in der Tiefe und 25 mm in der Höhe. Das ist eine Passmaßprüfung. Die Lage der Griffe, der Auszug vor der Fachöffnung und der Platz für die Hände sind noch nicht überprüft. Versteifungen und Vorderkanten dürfen die lichte Öffnung nicht verkleinern. Die übrigen Fachhöhen bleiben offen.

M2 kann zuerst aus dem Weg gefahren werden, falls es die Ausfahrt von M1 einschränkt. M3 wird bei Wartung der rechten Seite vollständig entfernt. Diese Reihenfolge betrifft das **Verfahren**. Die Fächer bleiben im geparkten Zustand von vorne erreichbar. Die Parkpositionen müssen den Zugang zu Absperrungen und elektrischen Trennstellen freihalten.

## Rechnerische Vorprüfung des Transports

Das [Rastermodell](transportmodell.py) prüft nur die Grundrisse. Es nutzt die gemessene Geometrie **A1 bis A4** für die erste Kurve und die bekannten Eckmaße **B1 bis B4** für die zweite Kurve. Im Modell sind die Öffnungen 820 mm breit. Die Türen und Flure sind als gerade Wandkanten mit freien Ausläufen dargestellt. Der Abstand zwischen D2 und der Wand auf der Seite von D3 ist in B nicht festgelegt. Dafür wurden drei angenommene Abstände geprüft.

| Modellprüfung | M1 | M2 | M3 |
|---|---|---|---|
| Kurve A, Rechteck 930 × 1085 mm mit Türversatz | Weg gefunden | Weg gefunden | Weg gefunden |
| Kurve B, 1000 mm Tiefe, je 0, 150 und 400 mm angenommener Abstand von D2 zur Wand auf der Seite von D3 | Weg in allen drei Modellen gefunden | Weg in allen drei Modellen gefunden | Weg in allen drei Modellen gefunden |

Der Rechenlauf verwendet 20 mm Verschiebeschritte, 5° Drehschritte und einen Aufschlag von 15 mm je Modulseite. Bei jedem Schritt prüft er auch die Zwischenposition. Ein gefundener Weg ist geometrisch in beiden Richtungen nutzbar. Das Modell prüft weder die reale Lage des Heizkörpers und der Türblätter noch den zusammenhängenden Weg zwischen den Kurven. Die **tatsächliche Durchfahrt ist damit nicht bestätigt**. M1 muss beim Wenden die Türöffnung mitnutzen: Sein Grundriss hat eine Diagonale von rund 1119 mm. Es lässt sich im modellierten Treppenhausrechteck nicht vollständig innerhalb der Wände um 90° drehen.

Die Rampe an D1 muss 60 mm Höhenunterschied überbrücken. Als Rechenbeispiel ergeben 600 mm waagerechter Rampenlauf 10 % Steigung. Das ist keine Rampenspezifikation. Vor der Auswahl sind Platz in der Kurve, Auflage und Sicherung der Rampe, Bodenfreiheit beim Überfahren der Kanten und Rollkraft in beiden Richtungen zu prüfen.

## Zwei Holzvarianten und Kostenrahmen

Die beiden Varianten nutzen dieselben Außenmaße. Alle Holzteile bleiben unbehandelt. Die Beträge sind **Planungsansätze in Euro, keine Händlerangebote**. Sie gelten zusammen für M1 bis M3 und schließen Rampe, eventuelle Rollbrücken, Zuschnittservice und Versand nicht ein.

| Position | A: Holzrahmen mit Plattenböden | B: Sperrholzplatten mit offenen Fronten |
|---|---:|---:|
| Holz für Rahmen und Böden beziehungsweise Seiten und Böden | 80–130 € | 120–190 € |
| Verbindungen und Aussteifung | 30–55 € | 45–75 € |
| Zwölf Rollen einschließlich Feststellern | 90–150 € | 120–180 € |
| **Summe der Ansätze** | **200–335 €** | **285–445 €** |

Bei A bilden Holzrahmen und verstärkte Fachböden die Tragstruktur. Die Vorderpfosten müssen neben der lichten Fachöffnung liegen. Bei B halten durchgehende Seitenwände die Fachböden. Die Aussteifung sitzt jeweils an der Rückseite, damit die Fachöffnung frei bleibt. Für die Materialauswahl zählen das tatsächliche Eigengewicht, der Lastnachweis und die Befestigung der Rollen. Der Kostenvergleich ersetzt keinen dieser Nachweise.

## Was vor dem Bau zu prüfen bleibt

- **Transport und Rampe:** Reale Hindernisse auf den modellierten Weg übertragen. Insbesondere prüfen, wo die gemessenen 900 mm Restbreite am Heizkörper liegen und wie Türblatt, Griff, Schwellenkante und Rampe den Bewegungsraum begrenzen. Die Türmaße sind bekannt und werden nicht erneut angefordert.
- **Rollen und Gitter:** Die Rollenbahnen für M1 und M2 einzeichnen. Wenn sie das Gitter oder eine Öffnung kreuzen, sind Auflager, Punktlast und eine geeignete Rollfläche zu prüfen. Die Maschenmaße allein belegen keine Tragfähigkeit.
- **Konstruktion und Last:** 30 kg je Fachboden und vorläufig höchstens 80 kg brutto je Modul als getrennte Grenzen behandeln. Eigengewicht, Lastverteilung auf den Rollen, Steifigkeit der Böden, Kippsicherheit, Bremsen und Rollkraft für den beladenen Zustand prüfen. Schwere Gegenstände unten einordnen.
- **Stellplatz und Wartung:** Den geraden Zugriff auf M1 und die Höhe über M3 prüfen, falls dort Einbauten hineinragen. Die Parkpositionen mit der Wartungsfläche H05 abgleichen. Falls die Zwischenposition neben dem alten Regal nicht reicht, zuerst das alte Regal entfernen und die fertigen Module bis dahin im Zielraum lassen.
