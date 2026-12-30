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

## Plattenkandidat und Zuschnitte

**Metsä Wood Birch, nominal 30 mm**, ist der Plattenkandidat für alle drei Module. Das [Produktdatenblatt](https://www.metsagroup.com/contentassets/42b1c1d79c43410c8762dcd1c6cc31e1/metsa-wood-birch-product-datasheet-de.pdf) nennt 21 Furnierlagen, **28,1 bis 29,9 mm** Dicke und 20,4 kg/m² als Richtwert. Die [Leistungserklärung](https://www.metsagroup.com/globalassets/metsa-wood/dop-documents/dop_metsa_wood_birch_plywood_pf_2019-12-2_de.pdf) führt die rohe Platte für tragende Anwendungen als EN 636-2 S. Der dort angegebene mittlere Biege-E-Modul für 30 mm beträgt parallel zur Deckfaserrichtung 9519 N/mm², quer dazu 7981 N/mm². Für die drei Zuschnitte soll die Deckfaser parallel zur jeweiligen Modulbreite verlaufen.

| Modul | Entwurfszuschnitt, Breite × Tiefe | Masse nach Flächengewicht |
|---|---:|---:|
| M1 | 1020 × 460 mm | 9,57 kg |
| M2 | 550 × 340 mm | 3,81 kg |
| M3 | 650 × 550 mm | 7,29 kg |
| **Summe** | **1,014 m² netto** | **20,68 kg** |

Die Gesamtmasse ist vor dem Runden addiert. M1 passt oben und M2 neben M3 in einen zweiten Streifen. So belegen die Zuschnitte bei 3 mm Schnittfuge **1203 × 1013 mm** vor Randbeschnitt. Eine 2500 × 1250 mm große Rohplatte aus dem Datenblatt nimmt diese Anordnung auf; beim Kauf einzelner Zuschnitte fällt keine ganze Rohplatte an. Die Stücke sind reine Rechtecke ohne Bohrungen oder Ausnehmungen. Preis und Verfügbarkeit für genau dieses Produkt sind noch nicht bestätigt.

Mit 28,1 mm Mindestdicke und der Deckfaser längs ergibt das obige M1-Streifenmodell rund **10,1 N/mm² Biegespannung und 2,08 mm Durchbiegung**. Quer zur Deckfaser ergäbe dasselbe Modell rund 2,48 mm Durchbiegung. Die Leistungserklärung liefert Kennwerte für die Platte; der Streifenvergleich ersetzt weder die lokale Anschlussprüfung noch die Prüfung des tatsächlichen Radlastpfads.

## Anschluss der Rollen und gemeinsame Ausführung

Die Rollenplatten liegen unten flächig an. Sie verteilen die senkrechte Drucklast bereits über ihre Auflagefläche. Eine Gegenplatte oben ist deshalb **nicht grundsätzlich nötig**. Ob sie entfallen kann, hängt davon ab, wie die Befestigung Zug, Schub und das Kippmoment der Rolle in die Multiplexplatte überträgt. Beim statischen M1-Vergleich entsprechen 84 kg Radlast und 20 mm Ausladung etwa 16,5 Nm aus der senkrechten Kraft allein. Bremsen und Stöße sind darin nicht erfasst.

| Aufbau, jeweils mit planer Oberseite | Einsatz |
|---|---|
| Bündige Senkkopf-Durchgangsschrauben von oben, Sicherung unten. | Bevorzugter, einfacher Aufbau. Ohne Gegenplatte nur, wenn Senkkopfauflage, verbleibende Plattendicke, Randabstände und Anschlusslasten dafür ausreichen. Die Muttern dürfen Rollen und Feststeller nicht behindern. |
| Senkkopf-Durchgangsschrauben mit bündig eingelassenen Senkscheiben oder einer lokalen Gegenplatte. | Rückfalloption, falls die Schraubenköpfe allein zu wenig Auflage haben. Der Sitz muss plan sein. Die Vertiefung darf die Platte nicht unzulässig schwächen. |

Der [Anschlussvergleich mit Schnittskizze](Rollenanschluss.md) zeigt, wie sich Lochbild, Kopfdurchmesser und Senkscheiben auswirken. Bei der Anschlussprüfung zählen besonders das Durchziehen der Köpfe, die Lochleibung und mögliches Spalten an den Plattenrändern. Die genaue Schraubengröße und Senkung folgen erst aus dem Lochbild der Rolle und der Plattenqualität. Kurze Holzschrauben oder Gewindeeinsätze nur von unten sind für diesen Lastfall nicht der vorgesehene Ersatz. Die Befestigung liegt außerhalb der lichten Behälteröffnung. Seitenwangen und eine separate Aussteifung stabilisieren den hohen Aufbau.

Gemeinsam bleibt der Plattenaufbau, nicht das Rollenmodell. [M1 und M2 haben Gitterkontakt, M3 bleibt auf festem Boden](Gitterpruefung.md#rollenauswahl-für-direkten-gitterkontakt). M2 begrenzt den Schwenkraum und hat einen [eigenen Rollenkandidaten](M2-Fahrwerk.md). Die Radlast von M1 hängt von der tatsächlichen Rollengeometrie ab; Stöße und zeitweise abhebende Räder sind im statischen Vergleich nicht enthalten. Parkfeststeller ersetzen keine Kontrolle beim Verfahren.

## Gemeinsamer Aufbau

Jedes Modul erhält einen rechteckigen Plattenzuschnitt. Die Bohrschablone folgt dem Lochbild des jeweiligen Rollenmodells. Befestigungsteile können gemeinsam verwendet werden, soweit Lochbild, Freiraum und Anschlusslast das zulassen. Senkscheiben oder eingelassene Gegenplatten kommen nur hinzu, wenn die Anschlussprüfung sie erfordert.

Montiere das Fahrwerk bei noch freier Oberseite der Grundplatte. Setze danach Seiten, Fachböden und Aussteifung darauf. Beim Aufbau sind gerade Zuschnitte und wiederholbare Verbindungen zu bevorzugen. Ausfräsungen und zusätzliche Holzbauteile gehören nur dann in den Plan, wenn sie für Passform, Gewicht oder Tragfähigkeit nötig sind.

## Prüfung vor dem Zuschnitt

Beim Kauf muss die angebotene Platte zur Leistungserklärung des Plattenkandidaten passen. Vor der Fertigung sind die Bolzenverbindungen und ihre Lage zum Korpus sowie die Bodenfreiheit zu prüfen. Für M1 fehlen weiterhin die vollständige Schwenkhülle und die Geometrie des Rollenanschlusses. Die neue Bodenplatte erhöht die zulässige Last beim Verfahren nicht automatisch.
