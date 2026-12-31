# Prüfentwurf für einen herausnehmbaren Sperrholz-Zwischenboden

**Vorgesehen ist eine zugeschnittene Sperrholzplatte auf seitlichen Auflagen.** Der Zwischenboden braucht keine zugeschnittenen oder verschweißten Stahlrohre. Für das breite Regal sind 36 mm Plattendicke angesetzt, für das schmale 27 mm. Beim breiten Regal muss ein Lastversuch zeigen, ob die Durchbiegung klein genug bleibt. Die [KLT-Regale](KLT-Regal.md) behalten ihre Außenmaße und seitlichen Fugen.

## Aufbau und Einbaulage

| Regal | Plattendicke | Aufbau mit Auflagen | Lichte Höhe unten / oben unbelastet im kleinsten Hauptfach |
|---|---:|---:|---:|
| Breit und flach | 36 mm | bis 40 mm | 202 / 198 mm |
| Schmal und tief | 27 mm | bis 31 mm | 202 / 207 mm |

Die 202 mm unten reichen von der festen Ablage bis zum tiefsten Teil von Platte, Auflagen oder Sicherung. Für Teile unter der Platte sind im Aufbau maximal 4 mm angesetzt. Als Auflagen kommen flache, vorgebohrte Kaufbeschläge infrage. Ihre Befestigung an den seitlichen Längsriegeln, ihre Tragfähigkeit und die Auflagelänge sind noch auszulegen. Kein Beschlag darf an den KLTs hängen bleiben oder die lichte Einschubbreite verkleinern. Die maßgebliche Steifigkeitsrichtung der gewählten Platte muss quer zur Einschubrichtung liegen, also von Auflager zu Auflager.

Der Zwischenboden soll leer von vorne einschiebbar und gegen Ausziehen und Abheben gesichert sein. Auf der Oberseite darf keine Befestigung vorstehen. Für Zuschnitt und Montage sind gerade Plattenkanten und lösbare Beschläge vorgesehen. Die 4 mm sind ein Platzbudget, keine festgelegte Blechdicke.

## Auflagerdetail für das Musterfach

Die [Maßskizze für das Auflager](KLT-Zwischenboden-Auflager.svg) setzt pro Seite einen durchgehenden, auf Länge bestellten Auflagewinkel mit **20 × 20 × 3 mm Nennquerschnitt** an. Der senkrechte Schenkel zeigt nach oben und liegt neben der Plattenkante. Schraubenköpfe müssen dort bündig bleiben. Die Platte liegt direkt auf dem waagerechten Schenkel; kein Rohrzuschnitt und keine Schweißarbeit sind vorgesehen. Für die rechnerische Vorprüfung bleibt die größere lichte Regalbreite als Spannweite angesetzt.

| Prüfmaß | Breit und flach | Schmal und tief |
|---|---:|---:|
| Platte, Breite × Tiefe × Dicke | 1210 × 416 × 36 mm | 810 × 616 × 27 mm |
| Auflagefläche des Winkels, ab Oberseite des festen Fachbodens | 206 mm | 206 mm |
| Oberseite der eingelegten Platte, ab Oberseite des festen Fachbodens | 242 mm | 233 mm |

Die Plattenmaße lassen je Seite 4 mm bis zur inneren Rahmenflucht und vorne und hinten je 6 mm bis zum Ende der lichten Tiefe. Bei einem 3-mm-Schenkel bleibt nominell 1 mm zum Einschieben pro Seite. Die rechnerische Auflage beträgt je Seite 16 mm vor Abzug von Biegeradius und Toleranzen. Flach sitzende Plattenkanten, tatsächliche Auflage und die Länge der Winkel erst am Muster bestätigen. Die seitlichen 4 mm betreffen die **Platte**, nicht die KLTs: Oberhalb der Platte bleiben die bisherigen lichten Fachbreiten und KLT-Fugen maßgebend.

Der Winkel steht rechnerisch 3 mm nach unten vor; bis zur unteren Grenze des Aufbaus bleibt 1 mm. Für das Auflager ist eine statische Reaktion von rund **0,36 kN je Seite** beim breiten Regal zu prüfen. Der Vergleich setzt die 30 kg Zuladung nahe einer Seite und die Hälfte der Plattenmasse auf derselben Seite an. Das ist ein Lastansatz für die Auslegung, keine zulässige Last. Für eine durchgehende Auflage müssen Beschlag, Befestigung, seitlicher Holzriegel und dessen Anschlüsse an beide Pfosten zusammen beurteilt werden. Der [Befestigungsentwurf](KLT-Auflager-Befestigung.md) vergleicht den Zug aus dem Winkelhebel und legt das Platzbudget für bündige Köpfe und außenliegende Beschläge fest. Ohne Prüfung der ausgewählten Teile bleiben Bohrbild und Sicherung offen.

## Hinterer KLT-Anschlag

**Der Zwischenboden bleibt ohne Leiste.** Das [Rückkreuz soll den Einschub begrenzen](KLT-Rahmen-Aussteifung.md#rückkreuz-als-klt-anschlag). Der Zwischenboden endet nominal 18 mm vor der hinteren Rahmenkante. Beim Einschieben bis zum Band kann die KLT-Rückwand hinter der Plattenkante stehen. Die [Seitenskizze](KLT-Anschlag-Detail.svg) zeigt diesen Überstand.

Am Muster prüfen, dass in Endlage alle KLT-Füße auf dem Boden stehen und jeder KLT einzeln gegriffen und herausgezogen werden kann. Falls die Füße die Plattenkante erreichen, die Plattentiefe oder die Lage des Rückkreuzes prüfen. Die gezeichnete KLT-Stellung ist keine bestätigte Endlage.

## Rechnerische Vorprüfung

Das [Rechenmodell](klt_zwischenboden.py) setzt die gesamten 30 kg Zuladung als mittige Einzellast an. Dazu kommt die gesamte Plattenmasse als gleichmäßig verteilte Eigenlast. Ein frei gelagerter Ersatzstreifen repräsentiert die mittragende Breite der Platte in Einschubrichtung. Das Modell nimmt 6000 N/mm² Elastizitätsmodul und 700 kg/m³ Dichte an. Welcher Streifen tatsächlich mitträgt, hängt von Plattenaufbau, Auflager und KLT-Füßen ab.

| Regal | Plattenmasse ohne Beschläge | Durchbiegung bei 200 mm wirksamer Streifenbreite | Unten lichte Höhe bei 200 mm | Unten lichte Höhe bei 100 mm |
|---|---:|---:|---:|---:|
| Breit und flach | 13,14 kg | 3,02 mm | 198,98 mm | 195,95 mm |
| Schmal und tief | 9,71 kg | 2,05 mm | 199,95 mm | 197,90 mm |

Für einen 147 mm hohen KLT mit 50 mm Griffraum sind unter Last mindestens 197 mm nötig. Beim breiten Regal unterschreitet der Vergleich mit schmalerem Streifen dieses Maß. Die Holzlösung ist dort daher erst nach Prüfung mit der tatsächlichen Platte, den vorgesehenen Auflagen und den tatsächlichen KLT-Füßen geeignet. Falls der Versuch das Maß verfehlt, eine steifere Platte prüfen oder die lichte Fachhöhe vergrößern. Nicht den Griffraum verkleinern.

Das Rechenmodell enthält auch den Vergleich mit Stahlquerträgern. Der breite Zwischenboden wird mit der Sperrholzplatte gegenüber dem Rohrentwurf nur wenig leichter. Der Hauptvorteil ist der einfachere Zuschnitt. Beim schmalen Regal spart der Plattenentwurf zusätzlich rund 3 kg je Zwischenboden, jeweils ohne Beschläge.

## Prüfung am Musterfach

1. Mit einem breiten Musterfach beginnen. Plattenkennwerte für die Spannrichtung prüfen. Auflagen und Befestigung auslegen, bevor das Muster belastet wird.
2. Den Zwischenboden leer einsetzen. Die lichte Höhe unten an der ungünstigsten Stelle messen und festhalten. Oben und unten je zwei 147-mm-KLTs einsetzen. Mit der vorgesehenen Beladung zuerst beide KLTs und danach die einseitige Beladung prüfen. Dabei an der engsten Stelle erneut messen: Über den 147-mm-KLTs müssen mindestens 50 mm frei bleiben, also mindestens 197 mm Gesamthöhe je Teilfach.
3. Jeden KLT einzeln herausziehen und die seitlichen Fugen und den Griffraum prüfen. Den leeren Zwischenboden ein- und ausbauen und die Sicherung gegen Abheben und Ausziehen prüfen. Das breite Muster gibt den Zwischenboden des schmalen Regals nicht frei; dessen tieferer Einschub und die dünnere Platte sind separat zu prüfen.

Nachrechnen: `python3 Planung/KLT/klt_zwischenboden.py`. Der Prüfentwurf gibt weder einen Zuschnitt noch eine Nutzlast frei.
