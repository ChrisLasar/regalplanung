# Prüfentwurf für einen herausnehmbaren Sperrholz-Zwischenboden

**Vorgesehen ist eine zugeschnittene Sperrholzplatte auf seitlichen Auflagen.** Der Zwischenboden braucht keine zugeschnittenen oder verschweißten Stahlrohre. Für das breite Regal sind 36 mm Plattendicke angesetzt, für das schmale 27 mm. Beim breiten Regal muss ein Lastversuch zeigen, ob die Durchbiegung klein genug bleibt. Die [KLT-Regale](KLT-Regal.md) behalten ihre Außenmaße und seitlichen Fugen.

## Aufbau und Einbaulage

| Regal | Plattendicke | Aufbau mit Auflagen | Lichte Höhe unten / oben unbelastet im kleinsten Hauptfach |
|---|---:|---:|---:|
| Breit und flach | 36 mm | bis 40 mm | 202 / 198 mm |
| Schmal und tief | 27 mm | bis 31 mm | 202 / 207 mm |

Die 202 mm unten reichen von der festen Ablage bis zum tiefsten Teil von Platte, Auflagen oder Sicherung. Für Teile unter der Platte sind im Aufbau maximal 4 mm angesetzt. Als Auflagen kommen flache, vorgebohrte Kaufbeschläge infrage. Ihre Befestigung an den Wangen, ihre Tragfähigkeit und die Auflagelänge sind noch auszulegen. Kein Beschlag darf an den KLTs hängen bleiben oder die lichte Einschubbreite verkleinern. Die maßgebliche Steifigkeitsrichtung der gewählten Platte muss quer zur Einschubrichtung liegen, also von Seitenwange zu Seitenwange.

Der Zwischenboden soll leer von vorne einschiebbar und gegen Ausziehen und Abheben gesichert sein. Auf der Oberseite darf keine Befestigung vorstehen. Für Zuschnitt und Montage sind gerade Plattenkanten und lösbare Beschläge vorgesehen. Die 4 mm sind ein Platzbudget, keine festgelegte Blechdicke.

## Rechnerische Vorprüfung

Das [Rechenmodell](klt_zwischenboden.py) setzt die gesamten 30 kg Zuladung als mittige Einzellast an. Dazu kommt die gesamte Plattenmasse als gleichmäßig verteilte Eigenlast. Ein frei gelagerter Ersatzstreifen repräsentiert die mittragende Breite der Platte in Einschubrichtung. Das Modell nimmt 6000 N/mm² Elastizitätsmodul und 700 kg/m³ Dichte an. Welcher Streifen tatsächlich mitträgt, hängt von Plattenaufbau, Auflager und KLT-Füßen ab.

| Regal | Plattenmasse ohne Beschläge | Durchbiegung bei 200 mm wirksamer Streifenbreite | Unten lichte Höhe bei 200 mm | Unten lichte Höhe bei 100 mm |
|---|---:|---:|---:|---:|
| Breit und flach | 13,14 kg | 3,02 mm | 198,98 mm | 195,95 mm |
| Schmal und tief | 9,71 kg | 2,05 mm | 199,95 mm | 197,90 mm |

Für einen 147 mm hohen KLT mit 50 mm Griffraum sind unter Last mindestens 197 mm nötig. Beim breiten Regal unterschreitet der Vergleich mit schmalerem Streifen dieses Maß. Die Holzlösung ist dort daher erst nach Prüfung mit der tatsächlichen Platte, den vorgesehenen Auflagen und den tatsächlichen KLT-Füßen geeignet. Falls der Versuch das Maß verfehlt, eine steifere Platte prüfen oder die lichte Fachhöhe vergrößern. Nicht den Griffraum verkleinern.

Das Rechenmodell enthält auch den Vergleich mit Stahlquerträgern. Der breite Zwischenboden wird mit der Sperrholzplatte gegenüber dem Rohrentwurf nur wenig leichter. Der Hauptvorteil ist der einfachere Zuschnitt. Beim schmalen Regal spart der Plattenentwurf zusätzlich rund 3 kg je Zwischenboden, jeweils ohne Beschläge.

## Prüfung am Musterfach

1. Plattenkennwerte für die Spannrichtung prüfen. Auflagen und ihre Befestigung für Plattenmasse und Zuladung auslegen, auch für eine einseitig beladene Ablage.
2. Im Musterfach je zwei niedrige KLTs einsetzen. Bei vorgesehener Beladung oben und unten die lichte Höhe an der engsten Stelle messen. Auch nach der Durchbiegung müssen mindestens 197 mm frei bleiben.
3. Jeden KLT einzeln herausziehen und die seitlichen Fugen und den Griffraum prüfen. Den leeren Zwischenboden ein- und ausbauen und die Sicherung gegen Abheben und Ausziehen prüfen.

Nachrechnen: `python3 Planung/klt_zwischenboden.py`. Der Prüfentwurf gibt weder einen Zuschnitt noch eine Nutzlast frei.
