# Prüfentwurf für die Aussteifung der offenen KLT-Rahmen

**Das breite Regal stellt an den seitlichen Zugverband die höchste Anforderung.** Seine Seitenpfosten stehen am engsten zusammen. Bei der angesetzten horizontalen Vergleichskraft von 160 N ergibt sich dort ein Bandzug von rund 580 N. Der Anschluss des Bands an den Holzrahmen und der Weiterweg der Kräfte in den Unterbau sind noch nachzuweisen.

## Geometrie der Zugkreuze

Jedes Regal erhält ein Zugkreuz auf der Rückseite und je eines an beiden Seiten. Die [Übersichtszeichnung](KLT-Regale-Uebersicht.svg) zeigt die unteren Anschlussachsen bei 170 mm und die oberen bei 1545 mm über dem Boden. Der senkrechte Abstand beträgt 1375 mm. Die Kreise in der Zeichnung markieren rechnerische Knoten auf den Pfostenachsen, keine Bohrpunkte.

| Regal und Ebene | Waagerechter Abstand der Pfostenachsen | Länge zwischen den Knoten | Bandzug bei 160 N | Vertikalkomponente am Knoten |
|---|---:|---:|---:|---:|
| Breit, Rückseite | 1248 mm | 1857 mm | 238 N | 176 N |
| Breit, je Seite | 395 mm | 1431 mm | 579 N | 557 N |
| Schmal, Rückseite | 848 mm | 1615 mm | 305 N | 259 N |
| Schmal, je Seite | 595 mm | 1498 mm | 403 N | 370 N |

Die Längen gelten zwischen den Modellknoten. Die tatsächlichen Bandlängen hängen von den Endanschlüssen ab. Die Front bleibt frei. Beim Wechsel der Belastungsrichtung übernimmt das jeweils andere Band im Kreuz den Zug.

## Lastweg und Anschlussprüfung

Das [Rechenmodell](klt_rahmen.py) übernimmt 160 N als Vergleichsgröße aus dem [Vorentwurf für M1 und M3](../M1-M3/Vorentwurf.md#fachbodenauflager-und-aussteifung). Es setzt die Kraft jeweils am oberen Knoten einer Rahmenebene an. Ein Band trägt den Zug, das andere wird nicht angesetzt. In Tiefenrichtung wird die ganze Vergleichskraft einer Seite zugewiesen. Die Ergebnisse sind getrennte Lastfälle, keine gleichzeitigen Kräfte. Das Modell berücksichtigt weder Verformung der Knoten noch Stöße, Kipplasten oder Lasten beim Verfahren.

Die Bandenden leiten den modellierten Zug in die oberen und unteren Pfostenknoten ein. Die Vertikalkomponente belastet an einer Seite den Rahmen nach unten und hebt ihn auf der Gegenseite an. Deshalb müssen auch die Pfostenanschlüsse an den Unterbau und die Verbindung der oberen Knoten geprüft werden. Die feste Fachbodenkante oder eine einzelne Befestigung in die Stirnseite eines Riegels ersetzt diesen Lastweg nicht. An den Eckpfosten dürfen sich Anschlüsse von Rück- und Seitenkreuz sowie die Auflagewinkel der Zwischenböden nicht in die Quere kommen.

## Platzbedarf und Muster

Als erste Prüfoption kommen flache Zugbänder mit dokumentierter Tragfähigkeit für **Band und Endanschluss** infrage. Eine Bandbreite von etwa 20 mm ist ein geometrischer Startpunkt für die 30-mm-Pfostenfläche auf der Rückseite, kein Beschlagvorschlag mit freigegebenen Randabständen. Seitlich müssen Band, Kreuzung und Befestigung in die bereits gezeichnete Beschlaghülle passen. Hinten bleiben die Zugkreuze und die KLT-Anschläge innerhalb der 12-mm-Zone, damit die nutzbare Fachtiefe erhalten bleibt. Falls eine Überlagerung zu dick wird, Anschlag und Bandkreuzung räumlich trennen oder die rückseitige Hülle neu bemaßen.

## Seitenrahmen des breiten Regals als Muster

**Das Band liegt außen, der Auflagewinkel innen.** Für das Muster laufen Vorder- und Hinterpfosten bis in den unteren Rahmen durch. Das untere Bandende sitzt am Pfosten oberhalb des Grundriegels. Eine zugfeste Verbindung vom Pfosten zum Grundriegel ist nötig, weil der Bandzug den unteren Knoten anheben kann. Der Grundriegel verbindet die beiden Pfosten mit dem Unterbau. Oben hält ein seitlicher Kopfriegel die Pfosten auf Abstand und verbindet die oberen Knoten. Er bleibt außerhalb des lichten Fachs. Erst die Anschlüsse zwischen Pfosten, Riegeln und Unterbau auslegen, dann die Endbeschläge festlegen. Das Band nicht an der 18-mm-Kopfplatte oder am Fachboden befestigen.

### Platz für die Befestigung der Auflagewinkel

Die orange markierten Bereiche in der [Übersichtszeichnung](KLT-Regale-Uebersicht.svg) zeigen, wo die seitlichen Zugbänder die Winkelzone kreuzen. Für die Rechnung liegen 20 mm breite Bänder auf den eingezeichneten Achsen. Die Winkelzone reicht von 206 bis 226 mm über der festen Ablage und umfasst damit den senkrechten Winkelschenkel. Die Werte sind auf ganze Millimeter nach außen gerundet.

| Feste Ablage über Boden | Vom Band belegte Zone, ab Hinterkante des Rahmens |
|---:|---|
| 150 mm | 65 bis 93 mm und 347 bis 375 mm |
| 650 mm | 204 bis 236 mm (beide Bänder überlappen) |
| 1150 mm | 60 bis 88 mm und 352 bis 380 mm |

Außenliegende Scheiben und Muttern vollständig neben diesen Zonen anordnen. Die Zonen enthalten noch keinen Zuschlag für Befestiger, Montagetoleranzen oder Werkzeug. Für das Bohrbild zusätzlich die tatsächliche Außenkontur und die Randabstände der Holzverbindung berücksichtigen. Wenn der Winkel dort nicht ausreichend befestigt werden kann, den Aufbau ändern und neu prüfen. Zugbänder nicht für die Winkelbefestigung durchbohren oder über Muttern führen.

### Was das Muster klären muss

1. Die Eckknoten mit den tatsächlichen Bandenden, Riegelanschlüssen und dem vorgesehenen Pfostenquerschnitt trocken zusammenstecken. Am hinteren Pfosten auch den Beschlag des Rückkreuzes mit anlegen. Randabstände, Montagezugang und den seitlichen Überstand an den Bandkreuzungen prüfen.
2. Einen Auflagewinkel samt außenliegender Verschraubung anhalten. Prüfen, dass Band und Beschläge aneinander vorbeilaufen und der Zwischenboden von vorne eingeschoben werden kann. Falls die Beschlaghülle nicht reicht, den Gesamtumriss in Zeichnung und Stellplatzprüfung nachführen.
3. Nach der Anschlussbemessung den Seitenrahmen für beide Lastrichtungen am vorgesehenen Unterbau prüfen. Spiel, bleibenden Verzug und gelockerte Anschlüsse kontrollieren. Die Modellkräfte sind keine freigegebenen Prüflasten, und ein einzelner Seitenrahmen ersetzt keine Prüfung des ganzen Regals.

Nachrechnen: `python3 Planung/KLT/klt_rahmen.py`.
