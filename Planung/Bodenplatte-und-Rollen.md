# Multiplex-Bodenplatte und gemeinsame Rollen

Eine **durchgehende Multiplex-Bodenplatte mit durchgeschraubten Rollen und planer Oberseite** ist der vorgesehene Standardaufbau für alle drei Module. Die Platte ersetzt den separaten Unterrahmen und bildet zugleich den Boden des Regals. **30 mm** sind das Prüfmaß, keine freigegebene Materialdicke. Beim schwersten Modul M1 bleibt der Auslegungsfall 120 kg brutto im Stand. Ein separater Unterrahmen bleibt eine Rückfalloption, falls die Platte oder der Rollenanschluss nicht ausreichen.

[Rollenauswahl mit Schwenkprüfung und Stückliste](Rollenauswahl.md) · [Radaufstandspunkte des ersten Modells](Rollenpositionen.svg) · [Bisheriger Unterrahmen](Unterrahmen-M1.md) · [Plattenvergleich als Python-Skript](bodenplattenmodell.py)

## Warum bisher ein Unterrahmen vorgesehen war

Der erste Entwurf leitete die Rollenlast über durchgehende Längsträger und lokal verbreiterte Holzauflagen ein. Das gab einen klaren Lastweg für die nach innen versetzte Rollenreihe an M1. Die ohnehin vorhandene Bodenplatte war dabei als Ablage und aussteifende Fläche angesetzt, noch nicht als tragendes Fahrwerk. Ein direkter Vergleich wäre schon zu diesem Zeitpunkt sinnvoll gewesen, weil eine stärkere Platte beide Aufgaben übernehmen und den Holzrahmen einsparen kann.

## Biegung und Gewicht am größten Modul

Der [Vergleich](bodenplattenmodell.py) legt 120 kg als Einzellast auf einen gedachten 230 mm breiten Streifen mit 700 mm Stützweite. Die Tabelle zeigt die größte Biegespannung aus der Feldrechnung und einem separaten Lastfall am hinteren Überhang. Die Durchbiegung gehört zur Feldlast. Der Rechenansatz für die Steifigkeit in Längsrichtung ist 7000 N/mm². Er stammt nicht aus einem Produktdatenblatt. Die angesetzte wirksame Breite ist ein Vergleichswert, kein Nachweis für die Lastverteilung in der realen Platte.

| Plattendicke | Masse bei 1020 × 460 mm und 650 kg/m³ | Biegespannung im Vergleich | Durchbiegung im Feld |
|---|---:|---:|---:|
| 24 mm | 7,3 kg | 13,86 N/mm² | 4,54 mm |
| 27 mm | 8,2 kg | 10,95 N/mm² | 3,19 mm |
| **30 mm** | **9,1 kg** | **8,87 N/mm²** | **2,32 mm** |
| 36 mm | 11,0 kg | 6,16 N/mm² | 1,34 mm |

Bei 30 mm und voller rechnerischer Plattenbreite halbiert sich die Durchbiegung im Modell auf 1,16 mm. Diese Spanne zeigt, warum die tatsächliche Lasteinleitung und nicht nur die Nenndicke geprüft werden muss. Wenn die vorhandene Bodenplatte entfällt, ersetzt die Multiplexplatte bei M1 rund 10,7–13,0 kg Holz für Unterrahmen und Boden. Dann ist die 30-mm-Platte vor Gegenplatten rund 1,5–3,9 kg leichter. Bleibt der bisherige Boden als eigenes Fach bestehen, gibt es gegenüber dem nackten Unterrahmen keine Gewichtsersparnis. Für M2 und M3 wiegen 30-mm-Platten in ihren Außenmaßen rund 3,6 bzw. 7,0 kg.

## Anschluss der Rollen und gemeinsame Ausführung

Die Rollenplatten liegen unten flächig an. Sie verteilen die senkrechte Drucklast bereits über ihre Auflagefläche. Eine Gegenplatte oben ist deshalb **nicht grundsätzlich nötig**. Ob sie entfallen kann, hängt davon ab, wie die Befestigung Zug, Schub und das Kippmoment der Rolle in die Multiplexplatte überträgt. Beim statischen M1-Vergleich entsprechen 84 kg Radlast und 20 mm Ausladung etwa 16,5 Nm aus der senkrechten Kraft allein. Bremsen und Stöße sind darin nicht erfasst.

| Aufbau, jeweils mit planer Oberseite | Einsatz |
|---|---|
| Bündige Senkkopf-Durchgangsschrauben von oben, Sicherung unten. | Bevorzugter, einfacher Aufbau. Ohne Gegenplatte nur, wenn Senkkopfauflage, verbleibende Plattendicke, Randabstände und Anschlusslasten dafür ausreichen. Die Muttern dürfen Rollen und Feststeller nicht behindern. |
| Senkkopf-Durchgangsschrauben mit bündig eingelassenen Senkscheiben oder einer lokalen Gegenplatte. | Rückfalloption, falls die Schraubenköpfe allein zu wenig Auflage haben. Der Sitz muss plan sein. Die Vertiefung darf die Platte nicht unzulässig schwächen. |

Der [Anschlussvergleich mit Schnittskizze](Rollenanschluss.md) zeigt, wie sich Lochbild, Kopfdurchmesser und Senkscheiben auswirken. Bei der Anschlussprüfung zählen besonders das Durchziehen der Köpfe, die Lochleibung und mögliches Spalten an den Plattenrändern. Die genaue Schraubengröße und Senkung folgen erst aus dem Lochbild der Rolle und der Plattenqualität. Kurze Holzschrauben oder Gewindeeinsätze nur von unten sind für diesen Lastfall nicht der vorgesehene Ersatz. Die Befestigung liegt außerhalb der lichten Behälteröffnung. Seitenwangen und eine separate Aussteifung stabilisieren den hohen Aufbau.

**Beschaffungsziel sind zwölf Rollen desselben Modells** mit gleichem Durchmesser, gleicher Einbauhöhe und gleichem Lochbild, auch wenn die Rollen an jedem Modul an anderen Positionen sitzen. M1 bestimmt die Lastanforderung: Die [erweiterte Rollenauswahl](Rollenauswahl.md#warum-m2-die-rollengröße-begrenzt) berücksichtigt die wandernden Radaufstandspunkte und ergibt statisch bis zu rund 84 kg an einem Rad. Stöße und zeitweise abhebende Räder sind darin nicht enthalten. Der erste Filter für ein Datenblatt ist deshalb eine dynamische Tragfähigkeit von mindestens **100 kg je Rolle** unter den vorgesehenen Einsatzbedingungen. Das ist ein Suchwert, keine Einsatzfreigabe für die Rampe. Parkfeststeller ersetzen keine Kontrolle beim Verfahren.

M2 bestimmt voraussichtlich den verfügbaren Schwenkraum. Bei einer Lenkachse 60 mm von der Seitenkante sind höchstens 60 mm Schwenkradius innerhalb dieser Kante verfügbar. Bei einem Rad mit 125 mm Durchmesser ist schon der Radradius mit 62,5 mm größer. Ein 100-mm-Rad ist deshalb der erste Kandidat für alle Module. Auch dafür ist die tatsächliche Schwenkhülle einschließlich Ausladung, Radbreite und Bremspedal aus dem Datenblatt einzutragen. Passt sie nicht, sind die Montageposition oder der zulässige Gesamtumriss zu ändern. Die Radaufstandspunkte, die Kipprechnung und der Fahrweg müssen danach zur neuen Anordnung passen.

## Gemeinsamer Aufbau

Für jedes Modul ist ein rechteckiger Plattenzuschnitt vorgesehen. Eine gemeinsame Bohrschablone gibt das Lochbild der Rollenplatten vor. Nur ihre Position auf der Grundplatte unterscheidet sich zwischen den Modulen. Rollen und Befestigungssätze sollen in allen drei Modulen gleich sein. Senkscheiben oder eingelassene Gegenplatten kommen nur hinzu, wenn die Anschlussprüfung sie erfordert.

Montiere das Fahrwerk bei noch freier Oberseite der Grundplatte. Setze danach Seiten, Fachböden und Aussteifung darauf. Beim Aufbau sind gerade Zuschnitte und wiederholbare Verbindungen zu bevorzugen. Ausfräsungen und zusätzliche Holzbauteile gehören nur dann in den Plan, wenn sie für Passform, Gewicht oder Tragfähigkeit nötig sind.

## Prüfung vor dem Zuschnitt

Für die nächste Prüfung ist **30 mm Multiplex plus gemeinsame Rollen** der bevorzugte Aufbau. Vor dem Zuschnitt braucht es ein Datenblatt für die konkrete Platte mit Kennwerten in beiden Tragrichtungen sowie ein Rollen-Datenblatt mit Schwenkhülle und Plattenlochbild. Erst damit lassen sich lokale Plattenbiegung, Bolzenverbindungen, Rollenpunkte und Bodenfreiheit prüfen. Bei M1 bleibt zusätzlich zu klären, ob Gitter und Rampe die tatsächlichen Radlasten aufnehmen. Die neue Bodenplatte ändert die zulässige Last beim Verfahren nicht automatisch.
