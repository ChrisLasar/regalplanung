# Fahrwerk und Rampenübergang

Für alle drei Module sind **65 mm Bodenfreiheit in der Ebene** ein erster Entwurfswert. Gemeint ist der Abstand zum tiefsten starren Teil, einschließlich hervorstehender Schrauben, Querträger und Bedienhebel in Fahrstellung. Der Wert ist keine Angabe zur Einbauhöhe der Rolle. Der [Vorentwurf](Vorentwurf.md) behält seine Außenmaße einschließlich Rollen bei.

[Radaufstandspunkte des ersten Modells](Rollenpositionen.svg) · [Rollenauswahl mit Schwenkhülle](Rollenauswahl.md) · [Bodengitter und Parkauflagen](Gitterpruefung.md) · [Berechnung als Python-Skript](bodenfreiheit.py)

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
| M2 | 60 mm | 60 mm | 60 mm | 430 × 220 mm |
| M3 | 60 mm | 60 mm | 60 mm | 530 × 430 mm |

Vorn und hinten beziehen sich auf die Fahrt aus der Waschküche bergauf. Die Maße bezeichnen **die Punkte am Boden**, nicht die Bohrungen der Montageplatten. Bei einer Lenkrolle wandert der Aufstandspunkt beim Schwenken. Vorgesehen ist eine [tragende Multiplex-Bodenplatte mit einheitlichen Rollen](Bodenplatte-und-Rollen.md). Der [Holzunterrahmen für M1](Unterrahmen-M1.md) bleibt eine Rückfalloption. Die 260 mm vom hinteren Ende erzeugen einen Überhang; dort gehört keine schwere Beladung hin. Die Einrückung wird erst nach Wahl des Rollenmodells mit dessen tatsächlicher Geometrie umgesetzt.

Bei M1 lassen zwei jeweils 44 mm breite Vorderpfosten nur 932 mm von 1020 mm übrig. Das reicht nicht für den großen Behälter. Daher bekommt M1 im Rahmenentwurf seitliche, schmale Plattenwangen am Fach statt dieser beiden Vorderpfosten. Mit 18 mm je Seite stehen rechnerisch 984 mm lichte Breite zur Verfügung. Querträger und Aussteifung bleiben außerhalb der geplanten Fachöffnung.

## Rollen und Rampe auswählen

| Position | Für die Auswahl maßgeblich | Menge |
|---|---|---:|
| Rollen | Lastangabe für den tatsächlichen dynamischen Einsatz, Plattenmaß, Einbauhöhe, Schwenkausladung und Radbreite beim Übergang über Fugen. Die Bremse darf den Modulgrundriss und die angesetzte Bodenfreiheit nicht verletzen. | 4 je Modul |
| Feststeller | Als Parkbremse für Rad und Schwenkbewegung, soweit vom Rollenhersteller dafür vorgesehen. Feststeller ersetzen keine Kontrolle während der Rampenfahrt. | Mindestens 2 je Modul im Entwurf |
| Rollenbefestigung | Montage auf lastabtragenden Rahmenteilen oder verstärkten Platten nach Herstellerangaben. Die Bohrlage folgt der Aufstandsskizze erst nach Abgleich der Schwenkgeometrie. | 4 Befestigungsstellen je Modul |
| Rampe | 250 mm waagerechter Lauf bevorzugt, sofern der Platz reicht. Bündig aufliegender, gegen Verrutschen gesicherter Übergang. Herstellerangaben zu Steigung, punktförmiger Rollenlast und zur Gesamtlast beachten. | 1 |

Das [Lastmodell für M1](#radlast-und-rampenlast-bei-120-kg) bestimmt, mit welchen Einzelradlasten Rollen und Befestigungen mindestens zu vergleichen sind. Vor dem endgültigen Zuschnitt gilt: Höhe des Holzkorpus = geplante Gesamthöhe minus tatsächliche Einbauhöhe des kompletten Fahrwerks. Die Bodenfreiheit muss davon getrennt geprüft werden.

## Gewicht des Behältermoduls

Für M1 wird ein **offener, ausgesteifter Leichtbau** weiterverfolgt. Die früher angesetzten rund 46 kg gehören zur schweren Vergleichsvariante mit vollen 18-mm-Wangen und vier 18-mm-Platten bei 650 kg/m³. Sie sind kein Pflichtgewicht. Die Außenmaße und die lichte Behälteröffnung bleiben unverändert.

| Bauteilgruppe | Ansatz für die Massenrechnung, kein Zuschnittplan |
|---|---|
| Seiten | Zwei 18-mm-Platten mit offenen Feldern. Für die Rechnung wird je Seite das Volumen von drei Feldern à 360 × 300 mm abgezogen. Durchgehende Stege und Anschlüsse für Querträger und Aussteifung bleiben erhalten. |
| Horizontale Platten | Eine 18-mm-Platte im unteren Bereich und drei 15-mm-Platten. Fachböden werden separat über Querträger bzw. Unterzüge bemessen. Eine Dicke von 15 mm ergibt allein keine Freigabe für 30 kg Fachlast. |
| Rückseite und Fahrgestell | Aussteifung anstelle einer Vollrückwand, lastabtragender Unterrahmen und Rollen. Für Träger, Aussteifung, Rollen und Verbindungen sind zusammen 9–13 kg angesetzt. |

Die Gewichte für einen Aufbau mit Holzunterrahmen dienen nur als Vergleich. Für den vorgesehenen Aufbau wird das Eigengewicht neu ermittelt, sobald Platte, Aussteifung und einheitliche Rollen ausgewählt sind. Die Ausschnitte aus der Volumenrechnung sind keine Fertigungsmaße.

Das Fach für den Behälter bleibt unten. Die angestrebten 30 kg je Fachboden gelten unabhängig von der Bruttolast. Eine höhere Bruttolast erhöht weder diese Fachlast noch die zulässige Masse beim Verfahren.

## Radlast und Rampenlast bei 120 kg

Das statische Modell für M1 nimmt 700 mm Radstand, 340 mm Spurweite und bis zu 40 mm Schwerpunktversatz in Längs- und Querrichtung an. Bei ungleichmäßiger Verteilung kann ein Rad bis zum kleineren Wert aus der Summe auf seiner Achse und auf seiner Seite tragen. Daraus ergibt sich der ungünstige Modellwert in der Ebene. Die angenommene Last auf der Hinterachse ist die Summe beider hinteren Rollen.

| M1 brutto | Hinterachse statisch, bis zu | Einzelrad statisch, bis zu | Hangabtrieb als Vergleich bei 250 mm / 200 mm Rampenlauf |
|---|---:|---:|---:|
| 80 kg | 56 kg | rund 49 kg (485 N) | 183 / 226 N |
| 120 kg | 84 kg | rund 74 kg (727 N) | 275 / 338 N |

Die Einzelradwerte berücksichtigen weder Stöße noch auf der Rampe abhebende Räder. Sie sind keine Rollenfreigabe. Bei 120 kg müssen Rollen, Querträger, Befestigungen, Rampe und gegebenenfalls das Gitter für den tatsächlichen Lastfall geprüft werden. Der Hangabtrieb wäre die Kraft, wenn die gesamte Last auf der jeweiligen Neigung stünde. Er ist ein Vergleichswert, keine Vorhersage der Handkraft am kurzen Übergang.

**Planungsentscheidung:** M1 auf 120 kg Bruttolast im Stand prüfen. Für die Fahrt über die kurze Rampe bleibt die zulässige Masse offen. Bis zu einer Prüfung der Rampe, Lastverteilung und kontrollierten Handhabung ist eine beladene Fahrt mit 120 kg nicht eingeplant. Falls die erforderliche Transportlast darüber liegt, was sich sicher beherrschen lässt, ist vor dem Verfahren zu entladen.

## Vor dem Zuschnitt

1. Die bekannte lichte Höhe dem Rahmen D1 zuordnen und den errechneten Höhenbedarf mit der vorgesehenen Rampe abgleichen. Dafür ist kein wiederholtes Aufmaß aller Türen nötig.
2. Ein Rollenmodell mit Datenblatt auswählen. Mit dessen Einbauhöhe und Schwenkausladung die effektiven Aufstandspunkte, die Bodenfreiheit und den Unterrahmen prüfen.
3. Die Rollenbahnen und Parkpunkte mit der Lage des Gitters und seiner Rohröffnungen abgleichen. Die Tragfähigkeit des Gitters gilt als Planungsannahme. Für die betroffenen Module [Rollen für direkten Gitterkontakt](Gitterpruefung.md#rollenauswahl-für-direkten-gitterkontakt) auswählen. Die bisher geprüften 75-mm-Doppelrollen sind dafür nicht freigegeben.
4. Das Gewicht des beladenen Behälters und die übrige Beladung prüfen. Mit den Daten von Holz, Rollen und Verbindungen lassen sich Rahmen, Böden und Zuschnitte festlegen.
