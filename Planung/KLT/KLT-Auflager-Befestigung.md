# Prüfentwurf für die C4-Auflagewinkel

Der [C4-Zwischenboden](KLT-Zwischenboden.md#c4-winkelauflage) liegt auf zwei innen an den Längsriegeln befestigten Stahlwinkeln. Die Winkel tragen die Platte. Eine Befestigung der Platte am Regal ist hier nicht vorgesehen.

## Einbauraum und Zugänglichkeit

| Stelle | Anforderung |
|---|---|
| Innen am Längsriegel | Der Senkkopf schließt bündig mit dem senkrechten Winkelschenkel ab. Den verbleibenden Querschnitt am Senksitz des 3-mm-Winkels prüfen. |
| Außen am Längsriegel | Die Durchgangsschraube erhält eine flache Scheibe und eine gesicherte Mutter. Der angenommene seitliche Beschlagüberstand umfasst Scheibe, Mutter, Schraubenende und gegebenenfalls Abdeckung. |
| Am Zugband | Das Zugband und die außenliegenden Befestiger dürfen sich nicht berühren. Das Werkzeug muss zugänglich bleiben. |

Der Gesamtumriss einschließlich Beschlägen und gegebenenfalls Rollen ist vor der Nutzung am Stellplatz und entlang der Ausfahrt zu prüfen. Für Nennmaße siehe den [KLT-Vorentwurf](KLT-Regal.md#außenmaße-und-mögliche-stellplätze).

## Lastansatz und offene Nachweise

Das [Rechenmodell](klt_auflager.py) weist 30 kg Zuladung und die halbe Plattenmasse einer Regalseite zu. Daraus folgen rund 341 N vertikale Reaktion. Bei 20 mm Lasthebel und 6 mm Abstand zwischen Schraubenzug und Gegenpressung ergeben sich rechnerisch 1135 N Schraubenzug. Das Modell weist die Gesamtreaktion einer einzelnen Befestigungsstelle zu. Es setzt keine Verteilung auf mehrere Schrauben voraus.

Vor dem Festlegen des Bohrbilds sind Riegelquerschnitt, Holzqualität und die Anschlüsse zu den Pfosten zu bemessen. Mit den tatsächlichen Teilen müssen auch Senksitz, Lochleibung, Zug- und Querlast, Holzpressung, Randabstände, Werkzeugzugang und der Überstand geprüft werden. Andere Anschlussfälle für M1 und M3 ersetzen diese Prüfung nicht.
