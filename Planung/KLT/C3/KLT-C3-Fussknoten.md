# C3: unterer hinterer Eckanschluss

**Der Pfosten und die Riegel der untersten Ablage stehen direkt auf einem festen Holzsockel.** Das [bemaßte Eckdetail](KLT-C3-Fussknoten.svg) trennt die Druckauflage vom Anschluss gegen Anheben. Die Holzmaße und Beschlaglagen sind Prüfmaße. Schraubenzahl, Bohrbild und Tragfähigkeit sind nicht freigegeben. Dieses Detail gilt nur für den stehenden Vergleich und ist keine Grundlage für die [mobile Ausführung von C3](KLT-C3-Rahmen.md#anforderungen-an-den-rollenden-unterbau).

## Holzauflage und Lastweg

In der Zeichnung der linken hinteren Ecke zeigt `x` von links nach rechts, `y` von hinten nach vorne und `z` vom Fußboden nach oben. `z` bezeichnet immer die Höhe über dem Fußboden, keine Bauteildicke. **Der Sockel besteht aus vier Holzschwellen mit offener Mitte, nicht aus einer Bodenplatte.** Die Schwellen sind 90 mm hoch. Darauf stehen die 42 mm hohen Riegel der untersten Ablage. Auf den Querriegeln liegt die einzige Platte an dieser Stelle: die 18-mm-Sperrholzablage. Ihre Oberkante liegt damit 150 mm über dem Fußboden (`90 + 42 + 18`). Die Seitenschwelle reicht von `y = 7` bis `440 mm`. Sie liegt bündig unter dem Pfosten und dem seitlichen Grundriegel. Die hintere Querschwelle sitzt zwischen den Seitenschwellen direkt unter dem hinteren Querriegel. Die vordere Querschwelle liegt entsprechend unter dem vorderen Querriegel. Die unterste feste Ablage bleibt auf `z = 150 mm`.

Druck aus Pfosten, Grundriegeln und unterster Ablage geht über direkten Holzkontakt in den Sockel. Die unteren Riegel müssen ihre Vertikallast deshalb nicht über gekreuzte Befestiger im Pfosten abgeben. Die unteren Ablageriegel sollen stattdessen auf ihren Schwellen gehalten werden. Dazu kommen senkrechte Befestiger im freien Riegelabschnitt infrage, unterhalb der Ablageplatte und außerhalb der Eckzone des Lochblechs. Die Befestigung der Platte am Riegel und die Verbindung von Seiten- und Querschwelle sind separat festzulegen. Die Unterseite braucht eine ebene, tragfähige Auflage; die Rechnung setzt keine frei spannenden Schwellen oder punktförmigen Rollenauflager voraus.

## Beschläge und Schraubenwege

| Teil | Lage und geometrische Kontrolle |
|---|---|
| Pfosten gegen Anheben | Musterblech **NP20/40/120**, senkrecht auf der äußeren Seitenfläche über dem waagerechten Stoß. Blech von `z = 20` bis `140 mm`: 70 mm auf der Schwelle, 50 mm am Pfosten. Das 40-mm-Blech liegt mittig auf der 45-mm-Fläche, mit 2,5 mm vom Blechrand zum Holzrand. Das ist **kein Schraubenrandabstand**. |
| Schrauben des Lochblechs | Prüfgeometrie mit senkrecht zur Seitenfläche angesetzten CSA5.0X25: 23 mm nomineller Weg im Holz bei 2 mm Blech, 7 mm bis zur gegenüberliegenden Fläche. Tatsächliche Lochabstände zu den Holzrändern und zum Pfostenende bei `z = 90 mm` aus dem realen Lochraster bestimmen. Nicht alle vorhandenen Löcher sind automatisch nutzbar. |
| Seitenband | Untere Achse `z = 170 mm`, 30 mm über der Oberkante des Lochblechs. Die Achsdifferenz ist kein Abstand zwischen Beschlägen oder Schrauben. Bandende, Schrauben und Bit müssen außerhalb der Blechkontur Platz finden. |
| Rückband | Untere Achse `z = 190 mm`. Ein mittig angenommener seitlicher und ein mittig angenommener rückseitiger Schraubenweg können sich in der Draufsicht bei `x = 15 mm`, `y = 29,5 mm` schneiden. Kollision nur mit den realen Lochhöhen und Schraubenhüllen prüfen. |
| Beschlaghülle | Seitlich sind insgesamt 7 mm vorgesehen, beim 2-mm-Blech also nominal noch 5 mm für Kopf und Toleranzen. Hinten bleiben 7 mm zwischen Pfostenfläche und äußerer Rahmenkante. Die Hülle am zusammengebauten Knoten prüfen. |

## Was der Knoten noch nicht nachweist

Die [Aussteifungsrechnung](../KLT-Rahmen-Aussteifung.md#lastweg-und-anschlussprüfung) liefert für die Seitenebene als getrennten Vergleich etwa **567 N vertikal** und **160 N in Tiefenrichtung** am unteren Knoten. Das Seitenblech ist für diese Kräfte in seiner Ebene vorgesehen. Für das Rückkreuz ergeben sich separat etwa **176 N vertikal** und **160 N quer zum Regal**. Die Querkraft beansprucht das Seitenblech aus seiner Ebene. Dafür wird ihm ohne Nachweis keine Tragwirkung zugerechnet. Für diesen Lastweg ist ein nachgewiesener Queranschluss zwischen Pfosten und Sockel vorzusehen, ebenso die Verbindung der Sockelschwellen untereinander und die Kippsicherung des ganzen Regals.

Vor dem Bohren müssen die wirklichen Band- und Blechlochbilder Platz für genügend geeignete Schrauben bieten. Zu prüfen sind Rand- und Endabstände in der jeweiligen Faserrichtung, Abstände zwischen den Schrauben, Holzqualität, Kraftübertragung und tatsächlicher Überstand. Erst nach dieser Prüfung lässt sich die Seitenlösung auf den vorderen Pfosten übertragen. Dort gibt es kein Rückband; die Front bleibt ohne vorstehende Beschläge. Zwischenböden, Fachhöhen und C4 bleiben unverändert.
