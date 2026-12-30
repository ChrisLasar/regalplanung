# Fahrwerk und Rampenübergang

Für den Unterboden beider Module gilt **65 mm Bodenfreiheit in der Ebene** als Prüfwert. Er schließt Querträger und hervorstehende Schrauben ein. Tiefer liegende Teile der Rolle brauchen eine eigene Kollisionsprüfung; für M1 begrenzt die Gabel den berechneten Rampenabstand. Der [Vorentwurf](Vorentwurf.md) behält seine Außenmaße einschließlich Rollen bei.

[Radaufstandspunkte des ersten Modells](Rollenpositionen.svg) · [Rollenauswahl mit Schwenkhülle](Rollenauswahl.md) · [Bodengitter und Parkauflagen](Gitterpruefung.md) · [Berechnung als Python-Skript](bodenfreiheit.py)

## Bodenfreiheit an der kurzen Rampe

**250 mm waagerechter Lauf lassen für beide Rollenkandidaten mehr Abstand als 200 mm.** Das Modell setzt den [60-mm-Niveauwechsel an D1](../Messpunkte/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1) und bündige Rampenanschlüsse ohne Lippen oder Fugen an. Es prüft die vorgesehenen 75-mm-Räder und die [modellabhängigen Lenkachsen und Ausladungen](Rollenauswahl.md#geometrie-der-prüfkandidaten). Die Rollen laufen bereits vor der Rampe in Fahrtrichtung ausgerichtet nach. Die Längsneigung des Körpers ergibt sich aus den beiden Radachsen. Beide Fahrtrichtungen werden mit 0,5 mm Schrittweite geprüft.

| Modul | Waagerechter Rampenlauf | Mindestabstand für Unterboden bei 65 mm Bodenfreiheit | Mindestabstand Bodenplattenunterseite | Abstand der Rollenbauteile bergauf / bergab |
|---|---:|---:|---:|---:|
| M1, Inter-Rollen 510.231 | 200 mm | 25,0 mm | 65,2 mm | 4,9 / 10,9 mm |
| M1, Inter-Rollen 510.231 | 250 mm | 29,7 mm | 69,9 mm | 8,0 / 13,8 mm |
| M3, MESO PC4-D75G | 200 mm | 31,3 mm | 103,9 mm | offen |
| M3, MESO PC4-D75G | 250 mm | 37,4 mm | 109,8 mm | offen |

Für Unterboden und Bodenplatte steht der jeweils kleinere vertikale Abstand aus beiden Fahrtrichtungen. Bei M1 umschließen achsparallele Quader die Bauteile des [Hersteller-STEP](Rollenmarkt.md#breite-rollen-für-das-offene-gitter). Die Quader ergeben im Modell eine Untergrenze für den Abstand: bergauf begrenzt die Gabel (Körper 36), bergab das Bremsgestänge (Körper 61). Das Rad selbst ist der vorgesehene Kontakt zum Boden. Die Freiraumwerte gelten nur für die gezeigte Pedalstellung und enthalten keine zusätzliche Anschluss-Hardware. Für M3 fehlt die Geometrie der tief liegenden Rollenbauteile; die Abstände der Bodenplatte sagen nichts über deren Freiraum aus.

Die Rechnung erfasst weder die Schwenkbewegung bei einem Richtungswechsel auf der Rampe noch Versatz durch Schrägfahrt. Kantenlippen, Verformung und Stoßlasten bleiben ebenfalls offen. Die **8,0 mm** an der M1-Gabel bei 250 mm Rampenlauf sind daher Modellabstand, keine zulässige Lippe oder Bautoleranz.

Nachrechnen: `python3 Planung/bodenfreiheit.py --m1-step 510.231.step`. Mit `--kandidaten` läuft die Unterboden- und Bodenplattenrechnung ohne STEP-Datei. Der Skriptlauf ohne Optionen vergleicht die vereinfachte Achslage mit 100 und 125 mm Raddurchmesser.

## Radaufstandspunkte und Unterkonstruktion

| Modul | Vorn eingerückt | Hinten eingerückt | Seitlich eingerückt, je Seite | Längsradstand × Spurweite |
|---|---:|---:|---:|---:|
| M1 | 60 mm | 260 mm | 60 mm | 700 × 340 mm |
| M3 | 60 mm | 60 mm | 60 mm | 530 × 430 mm |

Vorn und hinten beziehen sich auf die Fahrt aus der Waschküche bergauf. Die Maße bezeichnen **die Punkte am Boden**, nicht die Bohrungen der Montageplatten. Bei einer Lenkrolle wandert der Aufstandspunkt beim Schwenken. Vorgesehen ist eine [tragende Multiplex-Bodenplatte](Bodenplatte-und-Rollen.md) mit rollenspezifischem Anschluss. Der [Holzunterrahmen für M1](Unterrahmen-M1.md) bleibt eine Rückfalloption. Die 260 mm vom hinteren Ende erzeugen einen Überhang; dort gehört keine schwere Beladung hin. Die Einrückung wird erst nach Wahl des Rollenmodells mit dessen tatsächlicher Geometrie umgesetzt.

Bei M1 lassen zwei jeweils 44 mm breite Vorderpfosten nur 932 mm von 1020 mm übrig. Das reicht nicht für den großen Behälter. Daher bekommt M1 im Rahmenentwurf seitliche, schmale Plattenwangen am Fach statt dieser beiden Vorderpfosten. Mit 18 mm je Seite stehen rechnerisch 984 mm lichte Breite zur Verfügung. Querträger und Aussteifung bleiben außerhalb der geplanten Fachöffnung.

## Rollen und Rampe auswählen

| Position | Für die Auswahl maßgeblich | Menge |
|---|---|---:|
| Rollen | Lastangabe für den tatsächlichen dynamischen Einsatz, Plattenmaß, Einbauhöhe, Schwenkausladung und Radbreite beim Übergang über Fugen. Die Bremse muss innerhalb des Modulgrundrisses bleiben. Ihr Abstand zur Rampe wird separat geprüft. | 4 je Modul |
| Feststeller | Als Parkbremse für Rad und Schwenkbewegung, soweit vom Rollenhersteller dafür vorgesehen. Feststeller ersetzen keine Kontrolle während der Rampenfahrt. | Mindestens 2 je Modul im Entwurf |
| Rollenbefestigung | Montage auf lastabtragenden Rahmenteilen oder verstärkten Platten nach Herstellerangaben. Die Bohrlage folgt der Aufstandsskizze erst nach Abgleich der Schwenkgeometrie. | 4 Befestigungsstellen je Modul |
| Rampe | 250 mm waagerechter Lauf bevorzugt, sofern der Platz reicht. Bündig aufliegender, gegen Verrutschen gesicherter Übergang. Herstellerangaben zu Steigung, punktförmiger Rollenlast und zur Gesamtlast beachten. | 1 |

Der [Lastvergleich für den Stand](#radlast-und-rampenlast-bei-120-kg) und die [Rechnung für den kurzen Übergang](#achsauflage-und-haltekraft-am-kurzen-übergang) behandeln getrennte Lastfälle. Vor dem endgültigen Zuschnitt gilt: Höhe des Holzkorpus = geplante Gesamthöhe minus tatsächliche Einbauhöhe des kompletten Fahrwerks. Die Bodenfreiheit muss davon getrennt geprüft werden.

## Gewicht des Behältermoduls

Für M1 wird ein **offener, ausgesteifter Leichtbau** weiterverfolgt. Die früher angesetzten rund 46 kg gehören zur schweren Vergleichsvariante mit vollen 18-mm-Wangen und vier 18-mm-Platten bei 650 kg/m³. Sie sind kein Pflichtgewicht. Die Außenmaße und die lichte Behälteröffnung bleiben unverändert.

| Bauteilgruppe | Ansatz für die Massenrechnung, kein Zuschnittplan |
|---|---|
| Seiten | Zwei 18-mm-Platten mit offenen Feldern. Für die Rechnung wird je Seite das Volumen von drei Feldern à 360 × 300 mm abgezogen. Durchgehende Stege und Anschlüsse für Querträger und Aussteifung bleiben erhalten. |
| Horizontale Platten | Eine 18-mm-Platte im unteren Bereich und drei 15-mm-Platten. Fachböden werden separat über Querträger bzw. Unterzüge bemessen. Eine Dicke von 15 mm ergibt allein keine Freigabe für 30 kg Fachlast. |
| Rückseite und Fahrgestell | Aussteifung anstelle einer Vollrückwand, lastabtragender Unterrahmen und Rollen. Für Träger, Aussteifung, Rollen und Verbindungen sind zusammen 9–13 kg angesetzt. |

Die Gewichte und Ausschnitte für den Aufbau mit Holzunterrahmen dienen nur als Vergleich. Die [Zuschnittrechnung für den Aufbau mit tragender Multiplexplatte](Vorentwurf.md#m1-korpus-und-zuschnitte) ermittelt die Holzmasse beider Varianten. Rollen, Verbindungsmittel und ausstehende Verstärkungen sind darin nicht enthalten.

Das Fach für den Behälter bleibt unten. Die angestrebten 30 kg je Fachboden gelten unabhängig von der Bruttolast. Eine höhere Bruttolast erhöht weder diese Fachlast noch die zulässige Masse beim Verfahren.

## Radlast und Rampenlast bei 120 kg

Das statische Modell für M1 nimmt 700 mm Radstand, 340 mm Spurweite und bis zu 40 mm Schwerpunktversatz in Längs- und Querrichtung an. Bei ungleichmäßiger Verteilung kann ein Rad bis zum kleineren Wert aus der Summe auf seiner Achse und auf seiner Seite tragen. Daraus ergibt sich der ungünstige Modellwert in der Ebene. Die angenommene Last auf der Hinterachse ist die Summe beider hinteren Rollen.

| M1 brutto | Hinterachse statisch, bis zu | Einzelrad statisch, bis zu | Hangabtrieb als Vergleich bei 250 mm / 200 mm Rampenlauf |
|---|---:|---:|---:|
| 80 kg | 56 kg | rund 49 kg (485 N) | 183 / 226 N |
| 120 kg | 84 kg | rund 74 kg (727 N) | 275 / 338 N |

Die Einzelradwerte berücksichtigen weder Stöße noch auf der Rampe abhebende Räder. Sie sind keine Rollenfreigabe. Bei 120 kg müssen Rollen, Querträger, Befestigungen, Rampe und gegebenenfalls das Gitter für den tatsächlichen Lastfall geprüft werden. Der Hangabtrieb wäre die Kraft, wenn die gesamte Last auf der jeweiligen Neigung stünde. Er ist ein Vergleichswert, keine Vorhersage der Handkraft am kurzen Übergang.

**Planungsentscheidung:** M1 auf 120 kg Bruttolast im Stand prüfen. Für die Fahrt über die kurze Rampe bleibt die zulässige Masse offen. Bis zu einer Prüfung der Rampe, Lastverteilung und kontrollierten Handhabung ist eine beladene Fahrt mit 120 kg nicht eingeplant. Falls die erforderliche Transportlast darüber liegt, was sich sicher beherrschen lässt, ist vor dem Verfahren zu entladen.

## Achsauflage und Haltekraft am kurzen Übergang

Bei **250 mm Rampenlauf** findet das Modell für M1 bei beiden geprüften Kraftangriffshöhen eine Auflage auf beiden Achsen. Bei M3 fehlt dieses Gleichgewicht in mindestens einer Stellung, wenn die horizontale Kraft in **900 mm Höhe** am talseitigen Regalende angreift. Der höhere Kraftangriff verstärkt das Kippmoment dort, wo nur eine Achse auf der Schräge steht. Weniger Masse allein behebt den Kontaktverlust in diesem Modell nicht: Gewicht, erforderliche Horizontalkraft und Achsreaktionen ändern sich bei gleichem Schwerpunkt proportional.

| Modul und Rampenlauf | Angriffshöhe in der Ebene | Waagerechte Haltekraft, je 10 kg brutto | Größte Normalreaktion einer Achse, je 10 kg brutto |
|---|---:|---:|---:|
| M1, 200 mm | 900 mm | 22,4 N | 85,7 N |
| M1, 200 mm | 1400 mm | Kein Gleichgewicht mit beiden Achsen | keine Lastangabe |
| M1, 250 mm | 900 mm | 15,7 N | 85,7 N |
| M1, 250 mm | 1400 mm | 22,0 N | 94,2 N |
| M3, 200 mm | 500 mm | 26,3 N | 91,4 N |
| M3, 250 mm | 500 mm | 19,4 N | 84,6 N |
| M3, 250 mm | 700 mm | 22,3 N | 95,7 N |
| M3, 250 mm | 900 oder 1400 mm | Kein Gleichgewicht mit beiden Achsen | keine Lastangabe |

Das [Rechenmodell](rampenlast.py) verwendet die [Bodenfreiheitsgeometrie](#bodenfreiheit-an-der-kurzen-rampe) mit nachlaufenden Rollen in beiden Richtungen. Es nimmt einen 900 mm hohen Schwerpunkt mit bis zu 40 mm Längsversatz an. Die Zahlen erfassen die Gewichtskraft und die daraus entstehenden Achsreaktionen bei waagerechter Kraft am talseitigen Ende. Sie enthalten keinen Rollwiderstand, keine Stöße, keine Beschleunigung und keine Schrägfahrt. Die größte Achsreaktion ist eine Summe für eine Rollenreihe; für einen einzelnen Rollenbock darf sie nicht pauschal halbiert werden. Die Griffhöhen sind Rechenpunkte, keine Montage- oder Bedienvorgaben.

Nachrechnen: `python3 Planung/rampenlast.py --griffhoehe 500 700 900 1400`. Für die nächste Korpusprüfung braucht M3 einen tiefen, tragfähigen Kraftangriff, der beim Verfahren erreichbar bleibt. Die zulässige Transportmasse hängt zusätzlich vom tatsächlichen Schwerpunkt, der Rampentragfähigkeit, der Kraftaufnahme des Korpus und einer gesicherten Handhabung ab. Sie ist für beide Regale offen.

## Vor dem Zuschnitt

1. Die bekannte lichte Höhe dem Rahmen D1 zuordnen und den errechneten Höhenbedarf mit der vorgesehenen Rampe abgleichen. Dafür ist kein wiederholtes Aufmaß aller Türen nötig.
2. Ein Rollenmodell mit Datenblatt auswählen. Mit dessen Einbauhöhe und Schwenkausladung die effektiven Aufstandspunkte, die Bodenfreiheit und den Unterrahmen prüfen.
3. Die Rollenbahnen und Parkpunkte mit der Lage des Gitters und seiner Rohröffnungen abgleichen. Die Tragfähigkeit des Gitters gilt als Planungsannahme. Für die betroffenen Module [Rollen für direkten Gitterkontakt](Gitterpruefung.md#rollenauswahl-für-direkten-gitterkontakt) auswählen. Die bisher geprüften 75-mm-Doppelrollen sind dafür nicht freigegeben.
4. Das Gewicht des beladenen Behälters und die übrige Beladung prüfen. Mit den Daten von Holz, Rollen und Verbindungen lassen sich Rahmen, Böden und Zuschnitte festlegen.
