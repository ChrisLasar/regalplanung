# Fahrwerk und Rampenübergang

Für alle drei Module sind **65 mm Bodenfreiheit in der Ebene** ein erster Entwurfswert. Gemeint ist der Abstand zum tiefsten starren Teil, einschließlich hervorstehender Schrauben, Querträger und Bedienhebel in Fahrstellung. Der Wert ist keine Angabe zur Einbauhöhe der Rolle. Der [Vorentwurf](Vorentwurf.md) behält seine Außenmaße einschließlich Rollen bei.

[Rollenpositionen als Skizze](Rollenpositionen.svg) · [Berechnung als Python-Skript](bodenfreiheit.py)

## Bodenfreiheit an der kurzen Rampe

Das Modell fährt gerade über einen idealen Übergang mit 60 mm Steigungshöhe. Es prüft starre kreisförmige Räder mit 100 und 125 mm Durchmesser, den jeweiligen Längsradstand und einen ebenen, starren Unterboden. Die Rampenoberfläche stößt ohne Spalt oder zusätzliche Kante bündig an beide Böden. Das Skript prüft die Achsstellungen im Längsraster von 2 mm.

| Modul | Kleinste modellierte Bodenfreiheit in der Ebene bei 200 mm Rampenlauf | Bei 250 mm Rampenlauf | Kleinster Abstand zur Rampe bei 65 mm Bodenfreiheit und 250 mm Rampenlauf |
|---|---:|---:|---:|
| M1 | 43 mm | 39 mm | rund 27 mm |
| M2 | 31 mm | 26 mm | rund 40 mm |
| M3 | 37 mm | 31 mm | rund 34 mm |

Für Minimum und verbleibenden Abstand steht jeweils der ungünstigere Wert der beiden geprüften Raddurchmesser. Das Ergebnis berücksichtigt weder Kantenlippen noch Verformungen, Rollenlager, Gitterfugen oder Schrägfahrt. Es zeigt vor allem: **Der Übergang auf den höheren Flurboden ist für die Unterseite von M1 der kritische Punkt.** Bei der Rampenauswahl zählt deshalb der tatsächlich bündige Übergang, nicht nur die Nenntiefe.

## Radaufstandspunkte und Unterkonstruktion

| Modul | Vorn eingerückt | Hinten eingerückt | Seitlich eingerückt, je Seite | Längsradstand × Spurweite |
|---|---:|---:|---:|---:|
| M1 | 60 mm | 260 mm | 60 mm | 700 × 340 mm |
| M2 | 60 mm | 60 mm | 60 mm | 430 × 200 mm |
| M3 | 60 mm | 60 mm | 60 mm | 530 × 430 mm |

Vorn und hinten beziehen sich auf die Fahrt aus der Waschküche bergauf. Die Maße bezeichnen **die Punkte am Boden**, nicht die Bohrungen der Montageplatten. Bei einer Lenkrolle wandert der Aufstandspunkt beim Schwenken. Für M1 muss die hintere Rollenreihe auf einem durchgehenden Querträger sitzen, der die Rollenlast in die seitlichen Rahmenteile einleitet. Die 260 mm vom hinteren Ende erzeugen einen Überhang; dort gehört keine schwere Beladung hin. Die Einrückung wird erst nach Wahl des Rollenmodells mit dessen tatsächlicher Geometrie umgesetzt.

Bei M1 lassen zwei jeweils 44 mm breite Vorderpfosten nur 932 mm von 1020 mm übrig. Das reicht nicht für den großen Behälter. Daher bekommt M1 im Rahmenentwurf seitliche, schmale Plattenwangen am Fach statt dieser beiden Vorderpfosten. Mit 18 mm je Seite stehen rechnerisch 984 mm lichte Breite zur Verfügung. Querträger und Aussteifung bleiben außerhalb der geplanten Fachöffnung.

## Rollen und Rampe auswählen

| Position | Für die Auswahl maßgeblich | Menge |
|---|---|---:|
| Rollen | Lastangabe für den tatsächlichen dynamischen Einsatz, Plattenmaß, Einbauhöhe, Schwenkausladung und Radbreite beim Übergang über Fugen. Die Bremse darf den Modulgrundriss und die angesetzte Bodenfreiheit nicht verletzen. | 4 je Modul |
| Feststeller | Als Parkbremse für Rad und Schwenkbewegung, soweit vom Rollenhersteller dafür vorgesehen. Feststeller ersetzen keine Kontrolle während der Rampenfahrt. | Mindestens 2 je Modul im Entwurf |
| Rollenbefestigung | Montage auf lastabtragenden Rahmenteilen oder verstärkten Platten nach Herstellerangaben. Die Bohrlage folgt der Aufstandsskizze erst nach Abgleich der Schwenkgeometrie. | 4 Befestigungsstellen je Modul |
| Rampe | 250 mm waagerechter Lauf bevorzugt, sofern der Platz reicht. Bündig aufliegender, gegen Verrutschen gesicherter Übergang. Herstellerangaben zu Steigung, punktförmiger Rollenlast und zur Gesamtlast beachten. | 1 |

Wenn bei einem Modul vorübergehend nur zwei Rollen die gesamten 80 kg aufnehmen, sind das rechnerisch bereits 40 kg je Rolle bei gleichmäßiger Verteilung. Einseitige Last und Stöße können darüber liegen. **40 kg sind deshalb kein Einkaufswert.** Die Traglast muss zum Rollenmodell und zur gewählten Befestigung passen. Vor dem endgültigen Zuschnitt gilt: Höhe des Holzkorpus = geplante Gesamthöhe minus tatsächliche Einbauhöhe des kompletten Fahrwerks. Die Bodenfreiheit muss davon getrennt geprüft werden.

## Gewicht des Behältermoduls

Ein Fachboden für 30 kg bedeutet nicht, dass jedes Fach gleichzeitig mit 30 kg beladen werden darf. Für M1 ergibt ein Beispiel mit zwei 18-mm-Wangen (1570 × 460 mm), vier 18-mm-Platten (984 × 448 mm) und einer angesetzten Plattendichte von 650 kg/m³ rund **38 kg Plattengewicht**. Mit angesetzten 8 kg für Fahrwerk, Träger, Verbindungen und Aussteifung sind es etwa **46 kg Eigengewicht**. Unter der vorläufigen Bruttogrenze bleiben damit etwa **34 kg für den gesamten Inhalt**. Eine zusätzliche 12-mm-Vollrückwand (1570 × 1020 mm) läge im gleichen Ansatz bei weiteren rund 12 kg.

Für M1 ist daher die Variante mit Plattenwangen und ausgesteiftem Rahmen ohne Vollrückwand die bessere Ausgangsbasis, wenn der Behälter schwer ist. Der Ansatz ersetzt weder das tatsächliche Gewicht des Behälters samt Inhalt noch einen Tragfähigkeitsnachweis. Das Fach für den Behälter liegt unten.

## Vor dem Zuschnitt

1. Die bekannte lichte Höhe dem Rahmen D1 zuordnen und den errechneten Höhenbedarf mit der vorgesehenen Rampe abgleichen. Dafür ist kein wiederholtes Aufmaß aller Türen nötig.
2. Ein Rollenmodell mit Datenblatt auswählen. Mit dessen Einbauhöhe und Schwenkausladung die effektiven Aufstandspunkte, die Bodenfreiheit und den Unterrahmen prüfen.
3. Die Rollenbahnen mit der Lage des Gitters und seiner Rohröffnungen abgleichen. Erst wenn Räder das Gitter befahren oder darauf stehen, sind Gittertragfähigkeit und die Eignung der Rollfläche für die tatsächlichen Radlasten nachzuweisen.
4. Das Gewicht des beladenen Behälters und die übrige Beladung prüfen. Mit den Daten von Holz, Rollen und Verbindungen lassen sich Rahmen, Böden und Zuschnitte festlegen.
