# Gemeinsame Rollenauswahl und Plattenzuschnitt

Für alle drei Multiplex-Bodenplatten wird **dasselbe kompakte Lenkrollenmodell** gesucht. 100 mm Raddurchmesser sind ein Zielwert, solange Schwenkraum und Ausladung passen. Die Vorauswahl muss zwei verschiedene Bedingungen erfüllen: M1 bestimmt die Radlast, M2 die verfügbare Breite für schwenkende Rollen. Ein stärker belastbares, aber größeres Modell passt daher nicht automatisch besser. Die Maße unten sind Anforderungen an ein Datenblatt. Es ist noch kein konkretes Produkt ausgewählt.

[Aufbau mit Multiplex](Bodenplatte-und-Rollen.md) · [Bündiger Rollenanschluss](Rollenanschluss.md) · [Modell für Schwenkraum und Fahrweg](rollencheck.py) · [Geprüfte Herstellerartikel](Rollenmarkt.md)

## Datenblatt für die gemeinsame Rolle

| Merkmal | Suchwert oder Prüfpunkt |
|---|---|
| Raddurchmesser | 100 mm als erster Kandidat. |
| Dynamische Tragfähigkeit | Mindestens 100 kg je Rolle als Vorauswahl. Zulässige Einsatzbedingungen, Bodenübergänge und Stoßlasten sind gesondert zu prüfen. |
| Schwenkhülle und Kontaktausladung | Die **Summe aus Schwenkradius und Kontaktausladung** soll bei 340 mm M2-Tiefe höchstens **105 mm** betragen. Der Schwenkradius schließt Rad und Feststeller in Fahrstellung ein. Ein Beispiel sind 80 mm Radius und 25 mm Ausladung. |
| Kontaktausladung | Abstand von der senkrechten Lenkachse zur Radaufstandsmitte auf ebenem Boden. Die Kontaktausladung ist nicht der Schwenkradius. |
| Einbau und Bohrbild | Einbauhöhe, Größe der Montageplatte, Koordinaten der Lenkachse zur Platte, Lochbild und empfohlene Befestigung müssen aus der Maßzeichnung hervorgehen. |
| Feststeller | Derselbe Rollentyp und dasselbe Lochbild für alle Module. Der Feststeller dient zum Parken, nicht zum Bremsen auf der Rampe. |

Der Schwenkradius muss auch dann eingehalten werden, wenn ein Pedal über das Rad hinausragt. Fehlt diese Angabe, reicht der Raddurchmesser als Ersatz nicht aus. Die Rolle sollte sich auch mit aufgebautem Regal feststellen und lösen lassen.

## Warum M2 die Rollengröße begrenzt

Die Lenkachse liegt in der Prüfvariante mindestens um Schwenkradius plus 5 mm vom Plattenrand nach innen. Der Aufstandspunkt kann von dort in jede Schwenkrichtung um die Kontaktausladung wandern. Das Modell zieht diesen Betrag auf beiden Seiten von der verfügbaren Spurweite ab. Die Querreserve ist der Abstand der Schwerpunktlotlinie zur verbleibenden Stützkante in der Ebene, einschließlich eines angenommenen Schwerpunktversatzes von 40 mm.

| Angenommene Rolle | Schwenkradius / Kontaktausladung | Einrückung der Lenkachse | Querreserve M2 |
|---|---:|---:|---:|
| Kompakt | 75 / 20 mm | 80 mm | 30 mm |
| Obergrenze des Entwurfsfilters | 80 / 25 mm | 85 mm | 20 mm |
| Mittlere Bauform | 85 / 30 mm | 90 mm | 10 mm |
| Größere Bauform | 95 / 40 mm | 100 mm | −10 mm |

Die 20 mm sind ein interner Filter, kein normativer Grenzwert und kein Standsicherheitsnachweis. Für den kompakten Fall findet das Rastermodell nach gerader Rampenfahrt einen Weg durch Kurve A für alle drei Module, auch wenn die Radaufstandspunkte beim Schwenken wandern. Für M1 beträgt der Höhenbedarf in dieser Variante **1883 mm einschließlich Zuschlägen**. Der bisherige Wert von 1872 mm gehört zur Rechnung mit fest angenommenen Radaufstandspunkten. Die genauere Prüfung an D1 erfolgt nach Produktauswahl.

Mit der geänderten Rollenlage steigt die statische Einzelradlast bei M1 im 120-kg-Fall in der Vorauswahl auf **bis zu rund 84 kg**. Das Modell begrenzt die Reaktion eines Rads über die Lastanteile seiner Achse und seiner Seite. Es setzt für beide Anteile die ungünstigsten Kontaktkoordinaten an, ohne Stöße oder die Rampenfahrt mitzurechnen. Der 100-kg-Suchwert ersetzt die Prüfung des konkreten Lastfalls nicht. Falls kein passendes kompaktes Modell verfügbar ist, muss M2 eine breitere Stützbasis bekommen oder die Forderung nach identischen Rollen überprüft werden. Größere Rollen auf derselben Platte weiter nach innen zu setzen würde die Stützbreite weiter verringern.

## Vorläufige Lage der Lenkachsen

Die Koordinaten sind **keine Bohrmaße**. `x` läuft von der hinteren, waschküchenseitigen Modulkante in Richtung bergauf, `y` von einer Seitenkante quer dazu. Je Modul ergeben sich vier Positionen aus den beiden `x`- und beiden `y`-Werten.

| Modul | Plattenzuschnitt B × T | Lenkachsen x | Lenkachsen y |
|---|---:|---:|---:|
| M1 | 1020 × 460 mm | 290 und 940 mm | 80 und 380 mm |
| M2 | 550 × 340 mm | 80 und 470 mm | 80 und 260 mm |
| M3 | 650 × 550 mm | 80 und 570 mm | 80 und 470 mm |

Die bisherige [Skizze der Radaufstandspunkte](Rollenpositionen.svg) zeigt Kontaktpunkte des früheren Modells, keine Lenkachsen. Für die kompakte Variante wird stattdessen mit den obigen Achsen und der Kontaktwanderung gerechnet. Erst die Maßzeichnung der gewählten Rolle verbindet diese Achsen mit dem Lochbild der Bohrschablone.

## Stückliste für das gemeinsame Fahrwerk

| Teil | Menge | Bestellstatus |
|---|---:|---|
| Rechteckige Multiplex-Zuschnitte | 3 Stück, zusammen rund 1,01 m² | Außenmaße oben, 30 mm Prüfmaß. Plattenqualität, Tragachsen und wirksame Dicke bestätigen. |
| Gleiches Lenkrollenmodell | 12 Stück | Erst nach Abgleich der Maßzeichnung und der dynamischen Einsatzbedingungen bestellen. |
| Senkscheiben oder lokale Gegenplatten | Bei Bedarf, keine feste Menge | Nur wenn der [bündige Rollenanschluss](Bodenplatte-und-Rollen.md#anschluss-der-rollen-und-gemeinsame-ausführung) zusätzliche Auflage benötigt. Bündig einlassen. |
| Senkkopf-Durchgangsschrauben und Sicherung | 12 gleiche Sätze | Köpfe bündig oben. Anzahl, Abmessungen und Sicherung folgen der Anschlussprüfung und dem Rollenlochbild. |
| Bohrschablone | 1 Stück | Ein gemeinsames Lochbild. Die Position auf der Multiplexplatte wird für jedes Modul separat angezeichnet. |

Vor der Bestellung sind die Datenblätter der Platte und der Rolle abzugleichen. Danach werden Lochabstände, freie Schwenkflächen unter der Platte, Bodenfreiheit und die Festigkeit der bündigen Befestigung geprüft. Die Stückliste erfordert derzeit kein neues Aufmaß der Türen oder Kurven.

## Alternative bei einer etwas größeren Schwenkhülle

Für M2 gelten **340 mm Außentiefe**. Damit erreicht die Kombination **80 mm Schwenkradius und 25 mm Kontaktausladung** den Entwurfsfilter von 20 mm Querreserve. Der Fahrweg wurde mit dieser Tiefe in beiden Kurvenmodellen gefunden. Von den gemessenen 350 mm Stellplatztiefe bleiben insgesamt 10 mm außerhalb des Regals.

| Rollenmaße: Schwenkradius / Ausladung | M2-Tiefe | Querreserve im Modell | Entscheidung für die Vorauswahl |
|---|---:|---:|---|
| 75 / 20 mm | 320 mm | 20 mm | Früherer Vergleichswert. |
| 80 / 25 mm | 340 mm | 20 mm | Aktueller Grenzfall der Vorauswahl. |
| 85 / 30 mm | 350 mm | 15 mm | Erreicht selbst ohne zusätzlichen Platz am Stellplatz den Filter nicht. |

Ein konkretes Datenblatt lässt sich mit `python3 Planung/rollencheck.py --rolle 80 25 --m2-tiefe 340` nachrechnen. Die beiden Werte nach `--rolle` sind durch die tatsächlichen Angaben zu ersetzen. Der Skriptlauf prüft die Rollenlage und Kurve A. Die Befestigung und die reale Durchfahrt bleiben getrennte Prüfungen.

## Angaben aus veröffentlichten Produktunterlagen

Für die gemeinsame Ausführung werden **zwölf Lenkrollen mit Totalfeststeller** und möglichst 100 mm Raddurchmesser gesucht. Sie sollen mindestens 100 kg dynamische Tragfähigkeit je Rolle unter den angegebenen Einsatzbedingungen haben. Berücksichtigt werden nur Artikel mit einer öffentlich verfügbaren Maßzeichnung oder einem Datenblatt mit vollständiger Schwenkhülle samt Feststeller, Ausladung, Einbauhöhe, Montageplatte und Lochbild. Die Maße müssen für die M2-Tiefe von 340 mm in den Entwurfsfilter passen. Ein Durchmesser unter 100 mm ist zulässig, wenn Rollenlast, Bodenfreiheit und Übergänge geprüft werden können.

Für die Bodenplatte wird ein Datenblatt der **30-mm-Multiplexplatte** benötigt. Wichtig sind Plattentyp, tatsächliche Dicke, Dichte, Tragachsen, mechanische Kennwerte in beiden Richtungen und verfügbare Angaben zur lokalen Druck- und Verbindungsfestigkeit. Die Befestigung soll oben bündig sein. Die Bestellung und das Bohren folgen erst nach Abgleich beider Datenblätter.
