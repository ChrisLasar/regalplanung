# Vorentwurf für drei mobile Regale

Das breite, flache Modul **M1** nimmt den großen Behälter auf der hinteren Stellfläche **C3** auf. Das schmale Modul **M2** steht seitlich auf der vorderen Fläche. Der Bereich direkt vor M1 bleibt frei, damit der Behälter vom Gang aus erreichbar ist. **M3** nutzt den Platz rechts vom Wasserspeicher. Der Vorentwurf legt Außenmaße für die weitere Prüfung fest. Er ist keine Baufreigabe.

[Entwurfsblatt als PDF](Vorentwurf.pdf) · [DXF R12 für CAD](Vorentwurf.dxf) · [SVG-Vorschau](Vorentwurf.svg) · [Fahrwerk und Bodenfreiheit](Fahrwerk.md) · [Multiplex-Bodenplatte](Bodenplatte-und-Rollen.md) · [Rollenauswahl und Stückliste](Rollenauswahl.md) · [Geprüfte Herstellerartikel](Rollenmarkt.md) · [Holzunterrahmen als Vergleich](Unterrahmen-M1.md) · [Aufmaß](../Messpunkte/Messpunkte.md)

## Aufteilung und Außenmaße

Alle Außenmaße in mm, Breite × Tiefe × Höhe. Die Höhe schließt Rollen und deren Befestigung ein. Rollen, Bremshebel und Griffe dürfen beim Verfahren nicht über den geprüften Umriss hinausragen. Die Lage der Flächen zueinander ist im Entwurfsblatt schematisch. M1 und M3 sind mit 1700 mm Gesamthöhe als Prüfmaße angesetzt. M2 bleibt wegen seiner geringen Tiefe bei 900 mm. Die Höhen sind weder ermittelte Höchstmaße noch zur Fertigung freigegeben.

| Modul | Stellfläche | Außenmaß (Entwurf) | Nutzung und Platzbedarf |
|---|---|---|---|
| M1, Behälterregal | C3, links hinter der vorderen Fläche | 1020 × 460 × 1700 | Behälter quer in ein tief liegendes Fach. Auf C3 bleiben in der Tiefe insgesamt 40 mm außerhalb des Modulrahmens. Zugang von vorne über den freigehaltenen Teil von C1/C2. Offene Plattenwangen. Tragende Multiplex-Bodenplatte wie bei M2 und M3. Auslegungsfall 120 kg brutto im Stand. |
| M2, schmales Regal | C1/C2, seitlich neben dem Zugang zu M1 | 550 × 340 × 900 | Für schmale Vorräte. In Parkstellung bleiben insgesamt 10 mm zur Stellplatztiefe frei. Prüfvariante: [vier kompakte Rollen ohne Feststeller](M2-Fahrwerk.md). Die Aufstellung darf die Entnahme aus M1 nicht behindern. |
| M3, Vorratsregal | C4, rechts vom Speicher | 650 × 550 × 1700 | Tieferes Regal mit Bedienung vom Gang. Über C4 ragen weder Rohr noch Wärmepumpengerät in den Stellplatz. Prüfvariante: [vier kompakte Rollen für festen Boden](Rollenmarkt.md#m3-auf-festem-boden). Die Wartungsfläche bleibt bei der Aufstellung zu berücksichtigen. |

Für M1 ist eine lichte Öffnung von **980 × 425 × 455 mm** (Breite × Tiefe × Höhe) das Entwurfsziel. Gegenüber dem Behälter bleiben nominell insgesamt 30 mm in der Breite, 25 mm in der Tiefe und 25 mm in der Höhe. Das ist eine Passmaßprüfung. Die Lage der Griffe, der Auszug vor der Fachöffnung und der Platz für die Hände sind noch nicht überprüft. Versteifungen und Vorderkanten dürfen die lichte Öffnung nicht verkleinern. Die übrigen Fachhöhen bleiben offen.

M2 kann zuerst aus dem Weg gefahren werden, falls es die Ausfahrt von M1 einschränkt. M3 wird bei Wartung der rechten Seite vollständig entfernt. Diese Reihenfolge betrifft das **Verfahren**. Die Fächer bleiben im geparkten Zustand von vorne erreichbar. Die Parkpositionen müssen den Zugang zu Absperrungen und elektrischen Trennstellen freihalten.

## Rechnerische Vorprüfung des Transports

Das [Rastermodell](transportmodell.py) prüft nur die Grundrisse. Es nutzt die gemessene Geometrie **A1 bis A4** für die erste Kurve und die bekannten Eckmaße **B1 bis B4** für die zweite Kurve. Im Modell sind die Öffnungen 820 mm breit. Die Türen und Flure sind als gerade Wandkanten mit freien Ausläufen dargestellt. Der Abstand zwischen D2 und der Wand auf der Seite von D3 ist in B nicht festgelegt. Dafür wurden drei angenommene Abstände geprüft.

| Modellprüfung | M1 | M2 | M3 |
|---|---|---|---|
| Kurve A, Rechteck 930 × 1085 mm mit Türversatz | Weg gefunden | Weg gefunden | Weg gefunden |
| Kurve B, 1000 mm Tiefe, je 0, 150 und 400 mm angenommener Abstand von D2 zur Wand auf der Seite von D3 | Weg in allen drei Modellen gefunden | Weg in allen drei Modellen gefunden | Weg in allen drei Modellen gefunden |

Der Rechenlauf verwendet 20 mm Verschiebeschritte, 5° Drehschritte und einen Aufschlag von 15 mm je Modulseite. Bei jedem Schritt prüft er auch die Zwischenposition. Ein gefundener Weg ist geometrisch in beiden Richtungen nutzbar. Der zurückversetzte Heizkörper ragt nicht in den Fahrweg. Das Modell prüft weder die Lage der geöffneten Türblätter noch den zusammenhängenden Weg zwischen den Kurven. Die **tatsächliche Durchfahrt ist damit nicht bestätigt**. M1 muss beim Wenden die Türöffnung mitnutzen: Sein Grundriss hat eine Diagonale von rund 1119 mm. Es lässt sich im modellierten Treppenhausrechteck nicht vollständig innerhalb der Wände um 90° drehen.

### Kurze Rampe an der Waschküche

Bei 60 mm Höhenversatz entsprechen **200 bis 250 mm waagerechter Rampenlauf einer Steigung von 30 bis 24 %**. Der Entwurf setzt voraus, dass jedes Modul gerade in seiner Längsrichtung über die Rampe fährt und erst auf dem ebenen Boden dreht. Der Radstand ist dann größer als die Rampentiefe: Die beiden Radachsen können höchstens 60 mm Höhenunterschied haben. Das Regal übernimmt daher bei dieser Fahrweise nicht die volle Neigung der Rampe.

Für die erste Kurve bleibt **M1 der kritische Fall**. Mit den hinteren Radaufstandspunkten 60 mm von der hinteren Kante entfernt kann es bei der geraden Auffahrt nicht alle Räder auf den Flurboden bringen. Der 1020 mm lange Rahmen erreicht die 930 mm entfernte Wand zuerst. Eine Variante mit **hinteren Radaufstandspunkten 260 mm innerhalb der Kante** findet im [erweiterten Modell](hoehenpruefung.py) einen Drehweg zu D2, ohne dass ein Rad wieder auf die Rampe zurückfährt. Das ist eine Prüfvariante und kein Montagemaß. Die Einrückung bezieht sich auf den Bodenkontakt der Räder, nicht auf die Befestigungsplatte. Beim Rückweg ist derselbe Fahrweg umgekehrt zu nutzen.

| Modul | Radstand längs im Modell | Höhenbedarf bei gerader Rampenfahrt | Ergebnis für die anschließende Kurve A |
|---|---:|---:|---|
| M1 mit eingerückten hinteren Rädern | 700 mm | 1872 mm | Rasterweg gefunden |
| M2 | 430 mm | 1058 mm | Rasterweg gefunden |
| M3 | 530 mm | 1853 mm | Rasterweg gefunden |

Im Höhenbedarf stecken konservativ 60 mm Zuschlag für den Niveauwechsel und 30 mm Planungsreserve. Die erfassten 1965 mm gelten an **D3**, nicht als bestätigte Höhe an **D1**. Falls M1 entgegen der Modellannahme die volle Rampenneigung annimmt, steigt der rechnerische Bedarf auf 2005 mm bei 250 mm Rampenlauf bzw. 2040 mm bei 200 mm. Dieser Vergleich ist kein Ergebnis für eine Kurvenfahrt auf der Rampe.

### Statische Kipprechnung und offene Prüfungen

Die Rechnung für gerade Fahrt nimmt Schwerpunktlagen bis 900 mm Höhe bei M1 und M3 und bis 550 mm bei M2 an, jeweils bis zu 40 mm außermittig. Seitlich und vorn sind 60 mm Einrückung bis zum Radaufstandspunkt angesetzt. An der Hinterkante gilt bei M1 die oben gezeigte Prüfvariante, bei M2 und M3 ebenfalls 60 mm. Damit ergeben sich im Modell etwa 130 mm Abstand zur nächsten Kippkante bei M1, 70 mm bei M2 und 123 mm bei M3.

Diese Zahlen gelten nur für eine ruhende Last bei Kontakt aller Räder. Die kurze Rampe stellt höhere Anforderungen an die Beherrschbarkeit beim Schieben, Bremsen und Überfahren der Kanten. Bodenfreiheit, Rampenbefestigung, ausreichende Tragfähigkeit und die tatsächliche Radaufstandsfläche bei geschwenkten Rollen bleiben zu prüfen. Die Modellwerte sind keine Freigabe für einen beladenen Transport. Falls beide Längen passen, ist 250 mm gegenüber 200 mm die weniger steile Variante.

## Zwei Holzvarianten und Kostenrahmen

Die beiden Varianten betreffen den Regalaufbau oberhalb des gemeinsamen Fahrwerks. Die Außenmaße bleiben gleich, das Holz bleibt unbehandelt. Die folgenden Beträge sind **grobe Planungsansätze in Euro, keine Händlerangebote**. Sie umfassen M1 bis M3, ohne Rampe, Rollbrücken, Zuschnittservice und Versand. Für die gemeinsame Multiplex-Bodenplatte, die Rollen und die Verbindungsmittel ist die Kalkulation nach Auswahl der Produkte zu aktualisieren.

| Position | A: Holzrahmen mit Plattenböden | B: Sperrholzplatten mit offenen Fronten |
|---|---:|---:|
| Holz für Rahmen und Böden beziehungsweise Seiten und Böden | 120–210 € | 175–300 € |
| Verbindungen und Aussteifung | 30–55 € | 45–75 € |
| Zwölf Rollen einschließlich Feststellern | 90–150 € | 120–180 € |
| **Summe der Ansätze** | **240–415 €** | **340–555 €** |

Bei A bilden Holzrahmen und verstärkte Fachböden die Tragstruktur. M1 erhält an der Behälteröffnung schmale Plattenwangen, damit dort keine breiten Vorderpfosten den Einschub versperren. Bei B halten durchgehende Seitenwände die Fachböden. Die Aussteifung sitzt jeweils an der Rückseite, damit die Fachöffnung frei bleibt. Für die Materialauswahl zählen das tatsächliche Eigengewicht, der Lastnachweis und die Befestigung der Rollen. Der Kostenvergleich ersetzt keinen dieser Nachweise.

## Was vor dem Bau zu prüfen bleibt

- **Transport und Rampe:** Reale Hindernisse auf den modellierten Weg übertragen. Prüfen, wo die bisher angegebene Engstelle liegt und wie Türblatt, Griff, Schwellenkante und Rampe den Bewegungsraum begrenzen. Bei höheren Modulen auch die freie Höhe während der Schrägstellung auf der Rampe prüfen. Die Türmaße sind bekannt und werden nicht erneut angefordert.
- **Rollen und Gitter:** Für die betroffenen Module ist das [vorhandene Gitter direkt befahrbare Fahr- und Parkfläche](Gitterpruefung.md#rollenauswahl-für-direkten-gitterkontakt), sofern die Rollen geeignet sind. Die Tragfähigkeit gilt als Planungsannahme. Schwenkraum, Laufverhalten und Parkauflage prüfen und die Rohröffnungen umfahren. Eine zusätzliche Gitterbrücke ist nicht geplant.
- **Konstruktion und Last:** 30 kg je Fachboden von der Bruttolast des Regals trennen. Für M1 wird der [Leichtbau mit 120 kg als Auslegungsfall im Stand](Fahrwerk.md#gewicht-des-behältermoduls) geprüft. Für M2 und M3 bleibt der Ansatz bei 80 kg. Die zulässige Masse beim Verfahren über Rampe und Gitter ist gesondert zu bestimmen. Schwere Gegenstände unten einordnen.
- **Stellplatz und Wartung:** Den geraden Zugriff auf M1 prüfen und die Parkpositionen mit der Wartungsfläche H05 abgleichen. Falls die Zwischenposition neben dem alten Regal nicht reicht, zuerst das alte Regal entfernen und die fertigen Module bis dahin im Zielraum lassen.
