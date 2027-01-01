# C3: Rollenlage und Freigang an D1

**Der Grundrahmen berührt die idealisierte D1-Rampe in beiden verglichenen Rollenvarianten nicht.** Die [Zeichnung](KLT-C3-Fahrwerk.svg) zeigt die Rollenlage und den engsten Abstand des Rahmens am oberen Rampenknick. Das Ergebnis gilt für gerade Fahrt mit dem 440 mm schmalen Ende voraus. Es ist weder eine Rollenauswahl noch eine Freigabe für die Fahrt. Insbesondere Gabeln und Bremsen sind noch nicht geprüft.

## Vergleichsgeometrie

- **Rampe:** Das [Aufmaß A5/A6](../../Messpunkte/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1) ergibt 60 mm Höhenwechsel an einer einzelnen Kante. Für C3 stehen laut [Nutzerangabe](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) 250 mm waagerechter Lauf zur Verfügung (24 %). Das Modell setzt einen linearen, bündigen Übergang an. Ein Lauf von 200 mm (30 %) dient als ungünstigerer Profilvergleich. Lippen und seitliches Anfahren sind nicht modelliert.
- **Rollen:** Vier Rollenstellen, deren Drehachsen jeweils 100 mm von den beiden angrenzenden Rahmenkanten liegen. Die Achsabstände betragen 1078 mm längs und 240 mm quer. Als Vergleich werden je Rolle 25 mm Ausladung der Radachse und 90 mm Schwenkradius einschließlich aller vorstehenden Teile angesetzt. Die Schwenkhülle bleibt damit nominal 10 mm innerhalb des Grundrisses. Das ist keine zugesicherte Produkteigenschaft. Auf der Rampe stehen die Radachsen im Modell parallel zueinander; der Längsversatz wird in beiden Ausrichtungen geprüft.
- **Grundrahmen:** Unterseite auf Höhe der Rollen-Montagefläche, keine nach unten ragenden Verbinder oder Querstreben im Modell. Darüber sind 60 mm Rahmenhöhe und 18 mm Sperrholzablage angesetzt. Die Rahmenhöhe ist eine Bauraumannahme, kein bemessener Querschnitt. Die Abstände der weiteren Ablagen bleiben unverändert; aus der Rollenbauhöhe ergibt sich die Höhe der untersten Ablage.

## Ergebnisse der Rampenrechnung

| Rad-Ø / Rollenbauhöhe | Unterste Ablage / Regalhöhe auf Ebene | Kleinster vertikaler Abstand der Rahmenunterseite bei 250 / 200 mm Lauf | Maximale Höhe während der Fahrt über dem oberen Flurboden bei 250 mm Lauf |
|---|---:|---:|---:|
| 100 / 125 mm | 203 / 1663 mm | 79,4 / 76,7 mm | 1667,5 mm |
| 125 / 150 mm | 228 / 1688 mm | 104,5 / 101,8 mm | 1692,4 mm |

Das [C3-Rechenmodell](klt_c3_fahrwerk.py) bewegt zwei Radkreise mit festem Längsabstand über das Bodenprofil. Für jede Lage vergleicht es die Rahmenunterkante mit beiden Rampenknicken und den Rahmenenden. Ein Raster von 0,25 mm statt 1 mm änderte die tabellierten Abstände um weniger als 0,1 mm. Die Hüllhöhe beschreibt den höchsten Punkt während der geraden Fahrt. Sie ersetzt keinen Abgleich mit Türblatt, Griff und tatsächlicher lichter Höhe. Die berechnete Rahmenfreiheit gilt nicht für Gabeln, Bremshebel, Schrauben oder das Überfahren von Rohr und Kabelschacht.

Der höhere Vergleich gewinnt rund **25 mm Freiraum am Rampenknick** und erhöht dabei das gesamte Regal um **25 mm**. Nur aus der idealen Rahmenfreiheit an D1 ergibt sich deshalb noch kein Grund, die höhere Ausführung festzulegen.

## Stellplatzvergleich am bisherigen M1-Bezugspunkt

Der erste Vergleich nutzt die [Nutzermaße für Rohr und Kabelschacht](../../Messpunkte/Messpunkte.md#bodenhindernisse-an-c3-rohr-und-kabelschacht) und setzt die vordere rechte Ecke von C3 bei P4, dem bisherigen M1-Bezugspunkt `(780, 750)`, an. Die [Draufsicht](KLT-C3-Stellplatzvergleich.svg) zeigt P4 und die weiter unten beschriebene versetzte Prüfposition. C3 reicht damit in der Draufsicht von `x = 780` bis `2058 mm` und von `y = 750` bis `1190 mm`. Das ist keine festgelegte Parkposition. Die bekannten Gitteröffnungen und sonstigen Bestandskonturen bleiben erhalten.

- **Rohr:** Der Streifen reicht von `x = 702,5` bis `797,5 mm` und ragt in dieser Lage **17,5 mm unter den Rahmen**. Die hintere rechte Schwenkhülle mit Drehachse bei `(880, 1090)` reicht bis `x = 790 mm`: eine Überlappung von **7,5 mm**. Das ist eine Überschneidung der Hüllen in der Draufsicht, kein Nachweis eines Radkontakts in jeder Schwenkstellung. Bei 150 mm Rohrhöhe reichen 125 mm Bodenfreiheit nicht. 150 mm ergeben auf ebenem Boden rechnerisch null Abstand, noch ohne Toleranzen und vorstehende Beschläge.
- **Kabelschacht:** Er reicht von `x = 1047,5` bis `1132,5 mm`. Am Vergleichsstellplatz liegt er unter dem Rahmen, aber zwischen den seitlichen Rollenhüllen. Beide Rahmenvarianten liegen auf ebenem Boden nominell über den gemessenen 40 mm. Das deckt weder eine geschwenkte Anfahrt noch vorstehende Teile ab.

**Der Versatz nach links scheidet auf Höhe von P4 aus.** Die gemessene Wand liegt dort bei `x = 1900 mm`. Ab P4 stehen 1120 mm für den 1278-mm-Holzrahmen zur Verfügung: Es fehlen **158 mm**, noch ohne Beschlag. Mit 7 mm zusätzlicher Hülle an der Wandseite fehlen **165 mm**. Ein Versatz vom Rohr weg nach links vergrößert die Überdeckung. Der Messwert bei P4 ist von der allgemeinen Angabe zur Zusatzfläche C3 zu unterscheiden.

## Prüfposition zwischen P1 und Wand

Laut [Nutzerangabe](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) verläuft das Rohr an der Engstelle parallel zur Wand. Laut [Bestandsangabe](../../Messpunkte/Messpunkte.md#bodenhindernisse-an-c3-rohr-und-kabelschacht) ragt das senkrechte Rohr nicht über die Öffnung P1 hinaus. Von deren dem Regal zugewandter Kante bei `x = 540 mm` bis zur bei P4 gemessenen Wandposition `x = 1900 mm` liegen rechnerisch **1360 mm**. Bei einer Rahmenhülle von 1292 mm bleiben **68 mm Nennspiel zusammen**, ohne Toleranzabzug.

Für die [gezeichnete Prüfposition](KLT-C3-Stellplatzvergleich.svg) liegt die vordere rechte Holzecke bei **`(580, 750)`**, also **200 mm rechts von P4**. Der Holzrahmen reicht bis `x = 1858 mm`. Einschließlich 7 mm Beschlagüberstand je Seite bleiben nominal 33 mm zu P1 und 35 mm zur Wand. Der Rahmen steht über dem bodennahen Rohr und dem Kabelschacht.

- **Rechte Rollen:** Drehachsen bei `x = 920 mm`, also 340 mm vom rechten Rahmenende nach innen. Bei 90 mm Schwenkradius reicht die Hülle von `x = 830` bis `1010 mm`. Sie bleibt damit 32,5 mm vom bodennahen Rohr und 37,5 mm vom Kabelschacht entfernt. Das gilt am Prüfstellplatz und bei gerader Fahrt entlang `y` ohne seitlichen Versatz.
- **Linke Rollen:** Drehachsen bei `x = 1758 mm`, weiterhin 100 mm vom linken Rahmenende. Beide Reihen liegen bei `y = 850` und `1090 mm`. Die Drehachsen liegen in Längsrichtung jetzt 838 statt 1078 mm auseinander. Der größere Rahmenüberhang rechts und die geringere Abstützlänge sind für Rampenfahrt, Kippsicherheit und Rahmenanschluss zu berücksichtigen.
- **Bodenfreiheit:** Für die Vorplanung sind **175 mm freie Rahmenunterkante auf ebenem Boden** angesetzt, also 25 mm nomineller Abstand über dem 150-mm-Rohr. Maßgebend ist das tiefste Teil, das über das Rohr fährt. Die 25 mm sind noch nicht auf Bodentoleranzen oder Verformung bemessen. Mit einem geometrischen Vergleichsrad Ø 125 mm, 175 mm Rollenbauhöhe und der neuen Achslage ergibt das [Rampenmodell](klt_c3_fahrwerk.py) an D1 rund 115 mm Rahmenabstand bei 250 und 200 mm Lauf; die maximale Hüllhöhe über dem oberen Boden liegt bei rund 1735 mm. Die Rechnung vergleicht beide möglichen Orientierungen des asymmetrischen Fahrwerks. Sie enthält weder reale Rollengehäuse noch die Fahrt über das Rohr und wählt kein Produkt aus.

Die [Grundrahmen- und Gitterprüfung](KLT-C3-Grundrahmen.md) zeigt die Querriegel unter den Rollen und die gerade Gitterspur. Die vordere rechte Rolle bleibt beim Parken auf dem Gitter.

## Rangierweg ohne Drehung des Regals

**C3 behält auf dem Weg bis durch D1 dieselbe Ausrichtung.** Laut [Nutzervorgabe](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) erst zum Gang herausziehen (kleineres `y`), dann nach rechts zur Tür verschieben (kleineres `x`). Bei der zweiten Bewegung zeigt das schmale Ende bereits in Fahrtrichtung. Beim Richtungswechsel schwenken nur die Lenkrollen.

Für den Weg bis zum Rampenfuß gelten laut [Nutzervorgabe](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) ebener Boden und ausreichende Breite als Planungsannahmen. Der Fahrwerksabgleich setzt an D1 mit gerader Anfahrt an. Die [Aufmaßskizze](../../Messpunkte/C3-Stellplatz-Fahrweg-Aufmass.svg) zeigt den Weg dorthin nur schematisch. Die Annahmen ersetzen keinen Nachweis der Gittertragfähigkeit oder der Parkauflage.

## Prüfabmessungen für die gerade Fahrt durch D1

**Die Rampe reicht laut [Nutzerangabe](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) über die gesamte Breite von D1.** In gerader Fahrt mit dem schmalen Ende voraus ist die vorläufige [Hülle der Inter-Rollen-Variante](KLT-C3-Rollenvergleich.md#prüfaufnahme-für-die-inter-rollen-510231) quer 442 mm breit. Bei der [bestätigten Türbreite](../../Messpunkte/Messpunkte.md#grundlage-für-den-abgleich-an-d1) bleiben bei mittiger Fahrt rund 190 mm je Seite. Das ist ein Nennvergleich ohne Zuschläge für Seitenversatz, Toleranzen oder die noch nicht vollständig erfasste Rollenhülle. Für die lichte Höhe liefert das Rampenmodell rund 1735 mm über dem oberen Flurboden.

Die beiden Radbahnen liegen bei gerade ausgerichteten Rädern nach der [Achsgeometrie](#prüfposition-zwischen-p1-und-wand) 240 mm auseinander. Mit je 50 mm [Laufbelagbreite](KLT-C3-Rollenvergleich.md#vergleich-der-kandidaten) liegen die äußeren Laufbelagkanten rechnerisch rund 290 mm auseinander. Das ist nur der belegte Streifen im Nennmodell. Für die nutzbare Fahrfläche kommen Abstände zu beiden Rampenrändern und eine Reserve für Seitenversatz hinzu. Beim Schrägfahren oder Einschwenken auf der Rampe gilt der Streifen nicht.

Die [Nutzerangabe zu D1](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) spricht für die grundsätzliche Passung. Wenn sich die gemeldete lichte Türhöhe auf den unteren Waschküchenboden bezieht, ist die modellierte Hüllhöhe mit rund 1795 mm ab diesem Boden anzusetzen. Damit bleiben nominal rund 170 mm Höhenreserve im ungünstigeren der beiden Bezugsfälle. Dieser Vergleich gilt für die gemeldete Öffnung, ohne zusätzliche Einengung durch das Türblatt.

Für die verfügbare CAD-Stellung weist der [Detailvergleich der 510.231](KLT-C3-Rollenvergleich.md#abgleich-mit-dem-vorhandenen-aufmaß) an der bündig modellierten 250-mm-Rampe rund 7 mm nominellen Gabelabstand aus. Das ist keine zulässige Höhe für eine Lippe. Die [Nutzerangabe zu den Rampenanschlüssen](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) stützt den bündigen Nennansatz; ein möglicher kleiner Restversatz ist nicht bemaßt. Offen bleibt der Freigang mit der vollständigen Rollenhülle einschließlich zweiter Pedalstellung und endgültiger Befestiger.

## Entscheidung vor der Rollenauswahl

Der [Rollenvergleich](KLT-C3-Rollenvergleich.md) dokumentiert den bevorzugten Prüfkandidaten mit eigener Rollenaufnahme. Er enthält den [Abgleich mit dem vorhandenen Aufmaß](KLT-C3-Rollenvergleich.md#abgleich-mit-dem-vorhandenen-aufmaß), einschließlich der Rampenrechnung mit Gabel und Bremse in einer CAD-Pedalstellung. Die Zeichnungen auf diesem Blatt zeigen den geometrischen Vergleich ohne Produktkonturen.

1. Die fehlende Pedalstellung, den Bedienweg und die Einbaukontur der Aufnahme erfassen. Damit den Durchgang an D1 und beide Rampenübergänge prüfen. Weder der Grundrissvergleich noch die Seitenrechnung decken seitliches Anfahren ab.
2. Die Parkauflage und die Gittertragfähigkeit getrennt vom Tür- und Rampenabgleich bewerten.
3. Die [C3-Lastfälle für Rangieren und D1](KLT-C3-Lastfaelle.md#parken-rangieren-und-d1) mit dem tatsächlichen Profil, den Radaufständen und der Bremswirkung abgleichen. Der dortige Kipp- und Haltevergleich gilt für Leerfahrt ohne lose Zwischenböden.

Rechnen: `python3 Planung/KLT/klt_c3_fahrwerk.py`. Zeichnung neu erzeugen: denselben Befehl mit `--svg` ausführen.
