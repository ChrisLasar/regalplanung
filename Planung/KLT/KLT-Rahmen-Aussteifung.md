# Prüfentwurf für die Aussteifung der offenen KLT-Rahmen

**Das breite Regal stellt an den seitlichen Zugverband die höchste Anforderung.** Seine Seitenpfosten stehen am engsten zusammen. Bei der angesetzten horizontalen Vergleichskraft von 160 N ergibt sich dort ein Bandzug von rund 590 N. Der Anschluss des Bands an den Holzrahmen und der Weiterweg der Kräfte in den Unterbau sind noch nachzuweisen.

## Geometrie der Zugkreuze

Jedes Regal erhält ein Zugkreuz auf der Rückseite und je eines an beiden Seiten. Die [Übersichtszeichnung](KLT-Regale-Uebersicht.svg) zeigt die Anschlussachsen der Seitenkreuze bei 170 mm und 1545 mm über dem Boden. Für das Rückkreuz liegen sie bei 190 mm und 1565 mm. Der senkrechte Abstand bleibt in allen Ebenen 1375 mm. Der Höhenversatz ändert daher die modellierten Bandlängen und Bandzugkräfte nicht. Die Kreise in der Zeichnung markieren rechnerische Knoten auf den Pfostenachsen, keine Bohrpunkte.

| Regal und Ebene | Waagerechter Abstand der Pfostenachsen | Länge zwischen den Knoten | Bandzug bei 160 N | Vertikalkomponente am Knoten |
|---|---:|---:|---:|---:|
| Breit, Rückseite | 1248 mm | 1857 mm | 238 N | 176 N |
| Breit, je Seite | 388 mm | 1429 mm | 589 N | 567 N |
| Schmal, Rückseite | 848 mm | 1615 mm | 305 N | 259 N |
| Schmal, je Seite | 588 mm | 1495 mm | 407 N | 374 N |

Die Längen gelten zwischen den Modellknoten. Die tatsächlichen Bandlängen hängen von den Endanschlüssen ab. Die Front bleibt frei. Beim Wechsel der Belastungsrichtung übernimmt das jeweils andere Band im Kreuz den Zug.

## Lastweg und Anschlussprüfung

Das [Rechenmodell](klt_rahmen.py) übernimmt 160 N als Vergleichsgröße aus dem [Vorentwurf für M1 und M3](../M1-M3/Vorentwurf.md#fachbodenauflager-und-aussteifung). Es setzt die Kraft jeweils am oberen Knoten einer Rahmenebene an. Ein Band trägt den Zug, das andere wird nicht angesetzt. In Tiefenrichtung wird die ganze Vergleichskraft einer Seite zugewiesen. Die Ergebnisse sind getrennte Lastfälle, keine gleichzeitigen Kräfte. Das Modell berücksichtigt weder Verformung der Knoten noch Stöße, Kipplasten oder Lasten beim Verfahren.

Die Bandenden leiten den modellierten Zug in die oberen und unteren Pfostenknoten ein. Die Vertikalkomponente belastet an einer Seite den Rahmen nach unten und hebt ihn auf der Gegenseite an. Deshalb müssen auch die Pfostenanschlüsse an den Unterbau und die Verbindung der oberen Knoten geprüft werden. Die feste Fachbodenkante oder eine einzelne Befestigung in die Stirnseite eines Riegels ersetzt diesen Lastweg nicht. An den Eckpfosten dürfen sich Anschlüsse von Rück- und Seitenkreuz sowie die Auflagewinkel der Zwischenböden nicht in die Quere kommen.

## Platzbedarf und Muster

Als erste Prüfoption kommen flache Zugbänder mit dokumentierter Tragfähigkeit für **Band und Endanschluss** infrage. Eine Bandbreite von etwa 20 mm ist ein geometrischer Startpunkt für die 30-mm-Pfostenfläche auf der Rückseite, kein Beschlagvorschlag mit freigegebenen Randabständen. Seitlich müssen Band, Kreuzung und Befestigung in die bereits gezeichnete Beschlaghülle passen.

### Hintere Eckverbindung

**Die hinteren Pfosten rücken im Entwurf um 7 mm nach vorn.** So bleibt hinter der Pfostenfläche Platz für das Zugkreuz samt Endbeschlägen, ohne den äußeren Grundriss zu vergrößern. Die [Eckskizze](KLT-Rahmen-Eckdetail.svg) zeigt den Pfosten von außen: Das Seitenband sitzt auf der linken Fläche, das Rückband auf der hinteren. Am Muster prüfen, dass auch Bandkreuzung und Befestigungsköpfe innerhalb der vorgesehenen Hülle bleiben.

Für die hintere Ecke des breiten Regals sind zwei Kaufteile für die **Trockenprobe** ausgewählt. Die Herstellerdaten wurden am 31.12.2026 geprüft. Riegelquerschnitte, Schraubenanzahl und Bohrbild bleiben offen.

| Anschluss | Musterkandidat | Anordnung und offene Prüfung |
|---|---|---|
| Band am Pfosten | [Simpson BAN202510](https://www.strongtie.de/de-DE/produkte/windrispenband-ban/pdf-sheet/pdf), 25 × 2 mm, Löcher Ø 5 mm; [CSA5.0X25](https://www.strongtie.de/de-DE/produkte/verbinderschraube-csa/pdf-sheet/pdf) für die Platzprobe | Vorgelochtes Band flach an die Pfostenaußenseite legen. Die Montageart mit CSA 5 ist im Banddatenblatt genannt. Schraubenlänge, Anzahl und nutzbare Löcher für den schrägen Zug am 30 × 45 mm Pfosten sind für diesen Anschluss noch nicht nachgewiesen. |
| Pfosten zum seitlichen Grundriegel | [Simpson NP20/40/120](https://pim.strongtie.eu/api/v1/public/download/de/de/product/127/NP.pdf), Lochblech 40 × 120 × 2 mm, Löcher Ø 5 mm | Die 120-mm-Richtung läuft quer über den Stoß. Das Blech innen an bündigen Holzflächen unterhalb der festen Ablage anhalten. Randabstände, Kraftübertragung beim Anheben und Werkzeugzugang hängen vom Grundriegel und dessen Anschluss an den Unterbau ab. |

Die **20 mm Höhenversatz** bleiben die Ausgangslage. Für je eine mittig angenommene CSA5.0X25 ergibt sich bei 2 mm Blech eine nominelle Einschraubtiefe von 23 mm. In der Draufsicht reichen die Wege damit bis zur möglichen Kreuzungsstelle: seitlich 15 mm und von hinten 22,5 mm. Bei gleicher Schraubenhöhe können sie kollidieren. Die [Eckskizze](KLT-Rahmen-Eckdetail.svg) zeigt diese Projektion. Für mehrere Schrauben zählen die wirklichen Lochhöhen. Oben ist zusätzlich der Kopfriegel zu berücksichtigen. Die 45 mm zwischen oberer Rückbandachse und Regaloberkante sind kein Holzrandabstand.

Für die Trockenprobe Band und Lochblech am Eckmuster anlegen und die vorgesehenen Löcher auf beiden Pfostenflächen markieren. Schraubenwege einschließlich Durchmesser, Holzrandabstände und Platz für den Bit prüfen. Das gilt auch für die Schrauben des Grund- und Kopfriegels. Außen den höchsten Punkt von Blech, Kopf und Bandkreuzung messen. Das 25-mm-Band ist ein Musterkandidat; die orange Winkelzone in der Übersicht beruht weiter auf 20 mm. Bei Übernahme des breiteren Bands die Zonen neu berechnen. Wenn das Lochbild nicht passt, die Anschlussgeometrie ändern und die Hülle nachprüfen.

## Rückkreuz als KLT-Anschlag

**Das Rückkreuz soll zugleich den Einschub begrenzen.** Separate Anschlagleisten sind nicht vorgesehen. In der rechnerischen Rückansicht schneidet bei beiden Regalen mindestens eine Bandachse jeden nominalen KLT-Umriss: links und rechts, auf den festen Böden und auf den Zwischenböden. Das [Modell](klt_rahmen.py) setzt rechteckige KLT-Rückseiten und Nennfugen an. Es überprüft weder die reale Kontaktstelle noch das Aufliegen der Füße.

Beim Anstoßen drückt die Kiste das Band **quer zu seiner Ebene**. Der Zugvergleich für die Rahmenaussteifung deckt diese Belastung nicht ab. Für die Doppelfunktion prüfen, ob Band und Endanschlüsse den Einschubstoß aufnehmen und das Band nicht zu weit nach hinten nachgibt. Falls ein flaches Zugband dafür nicht steif genug ist, ein steiferes Rückkreuz prüfen. Die Rückseite bleibt offen.

Die [Seitenskizze](KLT-Anschlag-Detail.svg) zeigt die [Auflageprüfung für den Zwischenboden](KLT-Zwischenboden.md#hinterer-klt-anschlag). Ein Einschubanschlag ersetzt keine Ladungssicherung beim Verfahren.

## Seitenrahmen des breiten Regals als Muster

**Das Band liegt außen, der Auflagewinkel innen.** Für das Muster laufen Vorder- und Hinterpfosten bis in den unteren Rahmen durch. Das untere Bandende sitzt am Pfosten oberhalb des Grundriegels. Eine zugfeste Verbindung vom Pfosten zum Grundriegel ist nötig, weil der Bandzug den unteren Knoten anheben kann. Der Grundriegel verbindet die beiden Pfosten mit dem Unterbau. Oben hält ein seitlicher Kopfriegel die Pfosten auf Abstand und verbindet die oberen Knoten. Er bleibt außerhalb des lichten Fachs. Erst die Anschlüsse zwischen Pfosten, Riegeln und Unterbau auslegen, dann die Endbeschläge festlegen. Das Band nicht an der 18-mm-Kopfplatte oder am Fachboden befestigen.

### Platz für die Befestigung der Auflagewinkel

Die orange markierten Bereiche in der [Übersichtszeichnung](KLT-Regale-Uebersicht.svg) zeigen, wo die seitlichen Zugbänder die Winkelzone kreuzen. Für die Rechnung liegen 20 mm breite Bänder auf den eingezeichneten Achsen. Die Winkelzone reicht von 206 bis 226 mm über der festen Ablage und umfasst damit den senkrechten Winkelschenkel. Die Werte sind auf ganze Millimeter nach außen gerundet.

| Feste Ablage über Boden | Vom Band belegte Zone, ab Hinterkante des Rahmens |
|---:|---|
| 150 mm | 71 bis 99 mm und 348 bis 376 mm |
| 650 mm | 207 bis 240 mm (beide Bänder überlappen) |
| 1150 mm | 66 bis 94 mm und 353 bis 381 mm |

Außenliegende Scheiben und Muttern vollständig neben diesen Zonen anordnen. Die Zonen enthalten noch keinen Zuschlag für Befestiger, Montagetoleranzen oder Werkzeug. Für das Bohrbild zusätzlich die tatsächliche Außenkontur und die Randabstände der Holzverbindung berücksichtigen. Wenn der Winkel dort nicht ausreichend befestigt werden kann, den Aufbau ändern und neu prüfen. Zugbänder nicht für die Winkelbefestigung durchbohren oder über Muttern führen.

### Was das Muster klären muss

1. Die Eckknoten mit den tatsächlichen Bandenden, Riegelanschlüssen und dem vorgesehenen Pfostenquerschnitt trocken zusammenstecken. Am hinteren Pfosten auch den Beschlag des Rückkreuzes mit anlegen. Randabstände, Montagezugang und den seitlichen Überstand an den Bandkreuzungen prüfen.
2. Einen Auflagewinkel samt außenliegender Verschraubung anhalten. Prüfen, dass Band und Beschläge aneinander vorbeilaufen und der Zwischenboden von vorne eingeschoben werden kann. Falls die Beschlaghülle nicht reicht, den Gesamtumriss in Zeichnung und Stellplatzprüfung nachführen.
3. Nach der Anschlussbemessung den Seitenrahmen für beide Lastrichtungen am vorgesehenen Unterbau prüfen. Spiel, bleibenden Verzug und gelockerte Anschlüsse kontrollieren. Die Modellkräfte sind keine freigegebenen Prüflasten, und ein einzelner Seitenrahmen ersetzt keine Prüfung des ganzen Regals.

Nachrechnen: `python3 Planung/KLT/klt_rahmen.py`.
