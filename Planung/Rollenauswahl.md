# Gemeinsame Rollenauswahl und Plattenzuschnitt

Für alle drei Multiplex-Bodenplatten wird **dieselbe kompakte 100-mm-Lenkrolle** gesucht. Die Vorauswahl muss zwei verschiedene Bedingungen erfüllen: M1 bestimmt die Radlast, M2 die verfügbare Breite für schwenkende Rollen. Ein stärker belastbares, aber größeres Modell passt daher nicht automatisch besser. Die Maße unten sind Anforderungen an ein Datenblatt. Es ist noch kein konkretes Produkt ausgewählt.

[Aufbau mit Multiplex](Bodenplatte-und-Rollen.md) · [Bündiger Rollenanschluss](Rollenanschluss.md) · [Modell für Schwenkraum und Fahrweg](rollencheck.py)

## Datenblatt für die gemeinsame Rolle

| Merkmal | Suchwert oder Prüfpunkt |
|---|---|
| Raddurchmesser | 100 mm als erster Kandidat. |
| Dynamische Tragfähigkeit | Mindestens 100 kg je Rolle als Vorauswahl. Zulässige Einsatzbedingungen, Bodenübergänge und Stoßlasten sind gesondert zu prüfen. |
| Schwenkhülle | Radius **höchstens 75 mm** um die Lenkachse, einschließlich Rad und Feststeller in Fahrstellung. Ein angegebener Schwenkdurchmesser darf daher höchstens 150 mm betragen. |
| Kontaktausladung | **Höchstens 20 mm** von der senkrechten Lenkachse zur Radaufstandsmitte auf ebenem Boden. Die Kontaktausladung ist nicht der Schwenkradius. |
| Einbau und Bohrbild | Einbauhöhe, Größe der Montageplatte, Koordinaten der Lenkachse zur Platte, Lochbild und empfohlene Befestigung müssen aus der Maßzeichnung hervorgehen. |
| Feststeller | Derselbe Rollentyp und dasselbe Lochbild für alle Module. Der Feststeller dient zum Parken, nicht zum Bremsen auf der Rampe. |

Der Schwenkradius muss auch dann eingehalten werden, wenn ein Pedal über das Rad hinausragt. Fehlt diese Angabe, reicht der Raddurchmesser als Ersatz nicht aus. Die Rolle sollte sich auch mit aufgebautem Regal feststellen und lösen lassen.

## Warum M2 die Rollengröße begrenzt

Die Lenkachse liegt in der Prüfvariante mindestens um Schwenkradius plus 5 mm vom Plattenrand nach innen. Der Aufstandspunkt kann von dort in jede Schwenkrichtung um die Kontaktausladung wandern. Das Modell zieht diesen Betrag auf beiden Seiten von der verfügbaren Spurweite ab. Die Querreserve ist der Abstand der Schwerpunktlotlinie zur verbleibenden Stützkante in der Ebene, einschließlich eines angenommenen Schwerpunktversatzes von 40 mm.

| Angenommene Rolle | Schwenkradius / Kontaktausladung | Einrückung der Lenkachse | Querreserve M2 |
|---|---:|---:|---:|
| Kompakt | 75 / 20 mm | 80 mm | 20 mm |
| Mittlere Bauform | 85 / 30 mm | 90 mm | 0 mm |
| Größere Bauform | 95 / 40 mm | 100 mm | −20 mm |

Die 20 mm sind ein interner Filter, kein normativer Grenzwert und kein Standsicherheitsnachweis. Für den kompakten Fall findet das Rastermodell nach gerader Rampenfahrt einen Weg durch Kurve A für alle drei Module, auch wenn die Radaufstandspunkte beim Schwenken wandern. Für M1 beträgt der Höhenbedarf in dieser Variante **1883 mm einschließlich Zuschlägen**. Der bisherige Wert von 1872 mm gehört zur Rechnung mit fest angenommenen Radaufstandspunkten. Die genauere Prüfung an D1 erfolgt nach Produktauswahl.

Mit der geänderten Rollenlage steigt die statische Einzelradlast bei M1 im 120-kg-Fall in der Vorauswahl auf **bis zu rund 84 kg**. Das Modell begrenzt die Reaktion eines Rads über die Lastanteile seiner Achse und seiner Seite. Es setzt für beide Anteile die ungünstigsten Kontaktkoordinaten an, ohne Stöße oder die Rampenfahrt mitzurechnen. Der 100-kg-Suchwert ersetzt die Prüfung des konkreten Lastfalls nicht. Falls kein passendes kompaktes Modell verfügbar ist, muss M2 eine breitere Stützbasis bekommen oder die Forderung nach identischen Rollen überprüft werden. Größere Rollen auf derselben Platte weiter nach innen zu setzen würde die Stützbreite weiter verringern.

## Vorläufige Lage der Lenkachsen

Die Koordinaten sind **keine Bohrmaße**. `x` läuft von der hinteren, waschküchenseitigen Modulkante in Richtung bergauf, `y` von einer Seitenkante quer dazu. Je Modul ergeben sich vier Positionen aus den beiden `x`- und beiden `y`-Werten.

| Modul | Plattenzuschnitt B × T | Lenkachsen x | Lenkachsen y |
|---|---:|---:|---:|
| M1 | 1020 × 460 mm | 290 und 940 mm | 80 und 380 mm |
| M2 | 550 × 320 mm | 80 und 470 mm | 80 und 240 mm |
| M3 | 650 × 550 mm | 80 und 570 mm | 80 und 470 mm |

Die bisherige [Skizze der Radaufstandspunkte](Rollenpositionen.svg) zeigt Kontaktpunkte des früheren Modells, keine Lenkachsen. Für die kompakte Variante wird stattdessen mit den obigen Achsen und der Kontaktwanderung gerechnet. Erst die Maßzeichnung der gewählten Rolle verbindet diese Achsen mit dem Lochbild der Bohrschablone.

## Stückliste für das gemeinsame Fahrwerk

| Teil | Menge | Bestellstatus |
|---|---:|---|
| Rechteckige Multiplex-Zuschnitte | 3 Stück, zusammen rund 1,00 m² | Außenmaße oben, 30 mm Prüfmaß. Plattenqualität, Tragachsen und wirksame Dicke bestätigen. |
| Gleiches Lenkrollenmodell | 12 Stück | Erst nach Abgleich der Maßzeichnung und der dynamischen Einsatzbedingungen bestellen. |
| Senkscheiben oder lokale Gegenplatten | Bei Bedarf, keine feste Menge | Nur wenn der [bündige Rollenanschluss](Bodenplatte-und-Rollen.md#anschluss-der-rollen-und-gemeinsame-ausführung) zusätzliche Auflage benötigt. Bündig einlassen. |
| Senkkopf-Durchgangsschrauben und Sicherung | 12 gleiche Sätze | Köpfe bündig oben. Anzahl, Abmessungen und Sicherung folgen der Anschlussprüfung und dem Rollenlochbild. |
| Bohrschablone | 1 Stück | Ein gemeinsames Lochbild. Die Position auf der Multiplexplatte wird für jedes Modul separat angezeichnet. |

Vor der Bestellung sind die Datenblätter der Platte und der Rolle abzugleichen. Danach werden Lochabstände, freie Schwenkflächen unter der Platte, Bodenfreiheit und die Festigkeit der bündigen Befestigung geprüft. Die Stückliste erfordert derzeit kein neues Aufmaß der Türen oder Kurven.
