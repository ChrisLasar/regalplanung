# Unterrahmen für M1 bei 120 kg Bruttolast

Der Unterrahmen erhält **zwei durchgehende Längsträger mit 45 × 90 mm Querschnitt**. Sie liegen direkt über den beiden Rollenspuren. An den vier Rollenstationen verbreitern seitliche Verstärkungen das Holz lokal für die Montagefläche. Zwei Querbinder an den Rollenstationen und zwei dazwischen verbinden die Längsträger. Die Außenmaße von M1, das tiefe Behälterfach und die 65 mm geplante Bodenfreiheit bleiben unverändert. Der Holzunterrahmen ist die Vergleichsvariante zur [Multiplex-Bodenplatte](Bodenplatte-und-Rollen.md).

[Unterrahmen als Draufsicht](Unterrahmen-M1.svg) · [Rechenmodell](unterrahmenmodell.py) · [Aufstandspunkte und Rampenprüfung](Fahrwerk.md)

## Aufbau und Lastweg

Das Gewicht von Rahmen und Böden geht über die Seiten und die Unterrahmenplatte in die Längsträger. Die Längsträger geben die Last an die vier verstärkten Rollenstationen weiter. Die Querbinder halten den Rahmen in Form. Die Aufdopplungen müssen zusammen mit dem Hauptträger die Kräfte aus der Rollenplatte übertragen. Weder die Aufdopplung noch der Querbinder darf lediglich an der dünnen Bodenplatte hängen.

Der hintere Radaufstandspunkt liegt auf dem Fahrweg bergauf 260 mm von der hinteren Modulkante entfernt, der vordere 60 mm von der Vorderkante. Diese Maße bleiben die Grundlage für den Weg durch Kurve A. Der 260-mm-Überhang hinter der Rollenreihe bleibt frei von konzentrierten Zusatzlasten. Die Lage der tatsächlichen Rollenplatten ergibt sich aus Bauhöhe, Plattenlochbild und Schwenkausladung des gewählten Modells.

## Vorläufige Holzliste für den Unterrahmen

Die Liste dient der Material- und Gewichtsplanung. Sie ist **keine Zuschnitt- oder Bohrfreigabe**. Die Längsträger stehen mit 90 mm Höhe aufrecht. Die Längen der Binder setzen stumpfe Anschlüsse ohne Einlass oder Ausklinkung voraus.

| Teil | Anzahl | Länge × Breite × Höhe | Lage |
|---|---:|---|---|
| Längsträger | 2 | 1020 × 45 × 90 mm | Durchgehend unter den Rollenspuren. |
| Seitliche Verstärkung | 8 | 180 × 24 × 90 mm | Beidseitig je Rollenstation. Die Holzbreite dort beträgt nominell 93 mm. |
| Querbinder an den Rollenstationen | 2 | 247 × 45 × 90 mm | Zwischen den verbreiterten Längsträgern. |
| Innere Querbinder | 2 | 295 × 45 × 90 mm | Zwischen den unverbreiterten Längsträgern. |
| Unterzüge am Behälterboden | 2 | 984 × 30 × 45 mm | Unter der Fachplatte, außerhalb der lichten Öffnung. |

Die 93 mm sind die **Holzbreite**, kein zulässiges maximales Lochbild. Für die Verbindung ist zu prüfen, ob alle Schrauben oder Durchgangsbolzen mit den erforderlichen Randabständen in lastabtragendem Holz liegen. Das Rollen-Datenblatt muss zur Einbausituation passen. Nach der Montage bleiben Schwenkraum und Bremshebel separat zu prüfen. Für Unterrahmen und Befestigung gilt der [Prüfwert für die Bodenfreiheit](Fahrwerk.md#bodenfreiheit-an-der-kurzen-rampe). Beim unteren Fach darf kein Unterzug die Höhe der lichten Öffnung von 455 mm verringern.

## Was die Balkenrechnung zeigt

Für einen einzelnen Hauptträger wird bewusst die gesamte Gewichtskraft aus 120 kg angesetzt. Das Modell prüft die Biegung am 700-mm-Feld und zusätzlich das lokale Biegemoment aus einer Einzellast am 260-mm-Überhang. Der Überhangfall ist ein Rechenvergleich, kein zulässiger Beladungsfall. Die Durchbiegung in der Tabelle gilt für die mittige Feldlast. Die angenommene Holzsteifigkeit beträgt 10 000 N/mm².

| Prüffall für einen 45 × 90 mm starken Hauptträger | Größte Biegespannung im Vergleich | Durchbiegung bei mittiger Feldlast |
|---|---:|---:|
| 120 kg Gewichtskraft, statisch | 5,04 N/mm² | 0,31 mm |
| 1,5-fache Prüfkraft als Empfindlichkeitsvergleich | 7,56 N/mm² | 0,46 mm |

Für einen 30 × 45 mm starken Unterzug im Behälterfach ergibt die gesamte 30-kg-Fachlast als mittige Punktlast über 984 mm rechnerisch 7,15 N/mm² Biegespannung und 2,56 mm Durchbiegung. Im Entwurf sind zwei Unterzüge vorgesehen. Die Rechnung setzt weder deren gemeinsame Lastaufnahme noch die Mitwirkung der Fachplatte voraus. Auflager, Befestigungen und die Fachplatte selbst sind damit nicht nachgewiesen.

Diese Zahlen sind **Beanspruchungen, keine Tragfähigkeitsfreigabe**. Es fehlen die Belastbarkeit der gewählten Hölzer, der Rollenplatten und Verbindungen, die Aussteifung des hohen Rahmens und die Lasten beim Überfahren von Kanten. Der Faktor 1,5 ist ein Vergleichswert, kein Nachweis nach einer Norm. Eine beladene Fahrt mit 120 kg bleibt offen.

## Gewicht mit konkreterem Unterrahmen

Die Holzliste für den Unterrahmen ohne Fachunterzüge ergibt rund 15,8 Liter Holz, entsprechend rund 7–9 kg bei 450–550 kg/m³. Zusammen mit offenen Plattenwangen, Böden, Fachunterzügen, als 5–7 kg angesetzten Rollen und 2–3,5 kg für Beschläge und Aussteifung ergibt sich der aktuell konkretere Ansatz:

| M1 | Rechnerischer Bereich |
|---|---:|
| Eigengewicht | rund 34–44 kg |
| Inhalt bei 80 kg brutto | rund 36–46 kg |
| Inhalt bei 120 kg brutto | rund 76–86 kg |

Die Rollenmasse ist angesetzt und nicht aus einem Produktdatenblatt übernommen. Ein leichteres Fahrwerk kann den unteren Wert verbessern, darf dafür aber nicht an Tragfähigkeit, Radbreite oder kontrollierter Handhabung verlieren. Mit Auswahl von Rolle und Verbindungen wird die Holzliste verbindlich bemaßt und die Masse mit den tatsächlichen Materialdaten neu gerechnet.
