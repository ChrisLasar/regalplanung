# Prüfentwurf für die Befestigung der KLT-Auflagewinkel

Für das breite Musterfach ist eine **durchgehende Verschraubung mit außenliegender Lastverteilung** die erste Prüfoption. Der Schraubenkopf sitzt bündig im Winkel, damit sich der [Zwischenboden](KLT-Zwischenboden.md#auflagerdetail-für-das-musterfach) einschieben lässt. Außen verteilt eine flache Scheibe die Zugkraft auf den seitlichen hölzernen Längsriegel. Diese Lösung erfordert weder ein in das Holz geschnittenes Gewinde noch eine tiefe Senkung auf der Außenseite. Der Riegel leitet die Kräfte in Vorder- und Hinterpfosten ein. Ein Beschlag, ein Bohrbild und die Belastung des Musters sind damit noch nicht freigegeben.

## Einbauraum und Zugänglichkeit

| Stelle | Anforderung für das Muster |
|---|---|
| Innenseite des Längsriegels | Kopf bündig mit dem senkrechten Winkelschenkel. Die vorhandene Einschubfuge des Zwischenbodens bleibt frei. Prüfen, ob Kopf und Senkung im 3-mm-Winkel ausreichend tragen. |
| Außenseite des Längsriegels | Für Scheibe, gesicherte Mutter, Schraubenende und gegebenenfalls Abdeckung sind im gezeichneten Muster **7 mm** Überstand angesetzt. Keine zugänglichen scharfen Gewindeenden. |
| Unterseite des Winkels | Befestigung und Sicherung halten den vorgesehenen Bauraum ein. Das untere Teilfach bleibt auch unter Last mindestens 197 mm hoch. |

Mit dem angesetzten Überstand misst der gezeichnete Umriss **1292 mm am breiten und 892 mm am schmalen Regal**. Beim breiten Musterfach bleiben die außenliegenden Befestiger neben den [Bandzonen](KLT-Rahmen-Aussteifung.md#platz-für-die-befestigung-der-auflagewinkel). Die seitliche Hülle muss auch Bandkreuzung und Bandenden aufnehmen. Die verfügbare lichte Breite am Stellplatz von M3 ist für diesen Prüfstand noch zu bestätigen. Der Gesamtumriss muss am Stellplatz und entlang der Ein- und Ausfahrt passen. Die gewählte Verbindung nach der Montage am breitesten Punkt messen und in der [Übersichtszeichnung](KLT-Regale-Uebersicht.svg) nachführen. Die seitlichen KLT-Fugen bleiben von außenliegenden Beschlägen unberührt.

## Lastansatz für die Befestigung

Das [Vergleichsmodell](klt_auflager.py) setzt die gesamte Fachlast nahe einem seitlichen Riegel an. Für die betreffende Seite kommen die halbe Plattenmasse und der Hebel des Winkels hinzu. Die Rechnung weist die Reaktion absichtlich einer einzigen Befestigungsstelle zu. Auf eine gleichmäßige Lastverteilung über mehrere Schrauben wird ohne Nachweis nicht vertraut.

| Regal | Vertikale Reaktion am Winkel | Zug bei 8 mm wirksamem Hebel, Last mittig / außen | Zug bei 6 mm Hebel, Last außen |
|---|---:|---:|---:|
| Breit und flach | 359 N | 538 / 897 N | 1196 N |
| Schmal und tief | 342 N | 513 / 855 N | 1140 N |

Der Lastangriff liegt im Modell 12 oder 20 mm vor der Anlagefläche am Riegel. Der wirksame Hebel zwischen Schraubenzug und Gegenpressung hängt von der tatsächlichen Auflage des Winkels ab. Er ist mit der ausgewählten Geometrie zu bestimmen. Eine flache Vergleichsscheibe mit 16 mm Außendurchmesser und 4,5 mm Loch ergibt beim breiten Regal im ungünstigsten gezeigten Lastfall rund 6,5 N/mm² mittlere Pressung. Die Rechnung erfasst weder lokale Pressungsspitzen noch die Tragfähigkeit des Riegelholzes oder der Riegelanschlüsse, etwa Lochleibung, Durchziehen oder Spalten. Sie legt auch keine Schraubengröße fest.

## Freigabekriterien für das Muster

1. Riegelquerschnitt, Holzqualität und Verbindung zu den Pfosten festlegen. Für den gewählten Winkel und die Befestigung kombinierte Zug- und Querlast, Kopfsitz im dünnen Winkel, Lochleibung und Lastverteilung im Riegel prüfen. Erst danach Anzahl, Abstände und Bohrdurchmesser festlegen. [Andere geprüfte Anschlussfälle für M1 und M3](../M1-M3/Korpus-Pruefentscheidung.md#auflager-und-sicherung-getrennt-prüfen) ersetzen diese Prüfung nicht.
2. Eine einzelne Verbindung am vorgesehenen Längsriegel mit dem tatsächlichen Winkel montieren. Bündigen Schraubenkopf, außen gemessenen Überstand und Sicherung der Mutter prüfen. Erst mit bemessener und montierter Verbindung den [Versuch am breiten Musterfach](KLT-Zwischenboden.md#prüfung-am-musterfach) durchführen.
3. Vor und nach dem Lastversuch die Lage des Winkels zum Längsriegel kontrollieren. Bei bleibender Verformung, gelockerter Verbindung oder sichtbaren Eindrückungen am Schraubenkopf oder an der Scheibe die Verbindung nicht übernehmen. Ein statisches Muster ersetzt keine Prüfung für beladenes Verfahren.

Nachrechnen: `python3 Planung/KLT/klt_auflager.py`.
