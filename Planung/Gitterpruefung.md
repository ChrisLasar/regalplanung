# Rollen auf dem Bodengitter

**Das vorhandene Gitter trägt die betroffenen Rollen direkt. Eine zusätzliche Gitterbrücke ist nicht vorgesehen.** Die Tragfähigkeit des Gitters wird auf Nutzervorgabe für den vorgesehenen Betrieb angenommen. Das beantwortet weder die Frage nach geeignetem Laufverhalten noch die Frage nach schadfreiem Parken. Die bisher geprüften 75-mm-Doppelrollen bleiben für direkten Gitterkontakt ungeprüft.

## Maschen und Rohröffnungen

Das [Aufmaß G01 bis G04](../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) nennt 33 mm lichte Maschenöffnung. Die Rohröffnungen sind deutlich größer. Die Stellplatzskizze zeigt das Gitter links vom Speicher. Die genauen Radbahnen und Aufstandspunkte relativ zu den Öffnungen sind noch nicht festgelegt.

Der Raddurchmesser ist für die Überfahrt maßgeblich, nicht der Schwenkradius der Lenkrolle. Im Querschnitt fällt der Mittelpunkt eines starren Rads über einem Spalt um `R − √(R² − (Spalt/2)²)` ab. Dabei ist `R` der halbe Raddurchmesser. Für den Vergleich wird eine quadratische Masche angenommen. Deren Diagonale ist knapp 47 mm. Das Ergebnis beschreibt ein einzelnes Rad zwischen zwei starren Kanten, keinen getesteten Gitterübergang.

| Raddurchmesser | Absenkung über 33 mm gerader Öffnung | Absenkung über die Diagonale der Masche |
|---|---:|---:|
| 75 mm | 3,8 mm | 8,1 mm |
| 100 mm | 2,8 mm | 5,8 mm |
| 125 mm | 2,2 mm | 4,5 mm |

Die [schwarze Doppelrolle für M1](Rollenmarkt.md#zwei-rollentypen-unter-15-) hat laut Zeichnung zwei etwa 25 mm breite Laufflächen. Eine einzelne Lauffläche ist damit schmaler als die Öffnung. Die zweite Lauffläche trägt nur mit, wenn sie in der jeweiligen Schwenkstellung einen Steg trifft. Auch für die graue Doppelrolle zeigt die angegebene Gesamtbreite nicht, dass beide Räder auf Stegen bleiben. Die TPR-Lauffläche dämpft auf geschlossenem Boden. Auf schmalen Stahlkanten kann sie sich eindrücken oder beschädigt werden. Das Modell erfasst diese Verformung, Wechsel der Radlast und seitliches Verkanten nicht.

Größere Räder verringern die Absenkung, lösen aber die Rohröffnungen nicht. Wo die Räder eine Rohröffnung treffen könnten, muss der Fahrweg an der Öffnung vorbeiführen.

## Parken und Tragfähigkeit

Im Modell für M1 kann bei 120 kg Bruttolast statisch ein einzelner Rollenbock rund **91 kg bzw. 0,90 kN** aufnehmen. Eine Doppelrolle verteilt das nicht garantiert gleichmäßig auf ihre beiden Räder. Wenn ein Rad in einer Öffnung hängt, kann die übrige Lauffläche mehr Last aufnehmen. Die ausreichende Tragfähigkeit von Gitter, Rahmen und Auflagern ist eine Planungsannahme und wird nicht aus der Rollen-Nennlast oder den Maschenmaßen abgeleitet. Eine schadfreie Dauerbelastung der weichen Laufflächen auf schmalen Stegen ist nicht belegt.

## Rollenauswahl für direkten Gitterkontakt

1. **Fahrweg und Parkpunkte festlegen.** Die geplanten Radbahnen und alle relevanten Schwenkstellungen müssen die Rohröffnungen vollständig umgehen. Die beiden größeren Öffnungen sind keine befahrbaren Abschnitte. M1 und M2 haben nach Nutzerangabe Gitterkontakt. M3 bleibt auf festem Boden.
2. **Eine breite, plane Lauffläche suchen.** Für Räder auf dem Gitter sind rund **50 mm wirksame Laufflächenbreite an einem zusammenhängenden Rad** ein erster Suchwert. Die Diagonale der 33-mm-Masche liegt bei knapp 47 mm. Eine plane Lauffläche über dieser Breite kann geometrisch nicht vollständig über einer einzelnen Masche stehen. Das ist kein Nachweis für gleichmäßige Abstützung, Verschleiß oder Kantenstöße. Zwei 25-mm-Laufflächen mit einem Spalt sind nicht dasselbe wie eine durchgehende 50-mm-Lauffläche.
3. **75 mm gegen 100 und 125 mm vergleichen.** Größere Räder fallen weniger tief zwischen Stege. Größerer Durchmesser und breitere Räder vergrößern aber meist die Schwenkhülle. Für Rollen an M2 muss das konkrete Datenblatt zusätzlich den Platzfilter aus der [Rollenauswahl](Rollenauswahl.md) erfüllen. Falls nötig, bekommen nur die betroffenen Module andere Rollen.
4. **Parkstellung gesondert beurteilen.** Beim Abstellen müssen die Laufflächen auch beim Schwenken auf mehreren Stegen oder auf festem Boden ausreichend aufliegen. Eine geeignete Lauffläche und zulässige Radlast für längeren Stillstand sind anhand der Produktdaten zu prüfen. Die derzeitige Annahme zur Tragkraft des Gitters ersetzt diese Prüfung nicht.

Das Aufmaß möglicher Brückenauflager entfällt. Solange kein Modell mit geeigneter Lauffläche, Schwenkhülle und passenden Betriebsbedingungen vorliegt, bleibt die Rollenbestellung für die Gitterpositionen offen.

## Schwenkraum und tatsächliche Radbahnen

Für die breite [125-mm-Prüfrolle RRM420-125](Rollenmarkt.md#breite-rollen-für-das-offene-gitter) fehlt der dokumentierte volle Schwenkradius. Im bestehenden Modell darf bei M1 die Summe aus Schwenkradius und Ausladung bis zu 165 mm betragen, wenn die seitliche Entwurfsreserve 20 mm bleiben soll. Ein angenommener Radius von 120 mm plus 45 mm Ausladung ergibt für M1 einen Rasterweg in Kurve A. Das sind Beispielwerte, keine Produktmaße.

Bei M2 sind nur 105 mm für dieselbe Summe verfügbar. Bei einem einzelnen 125-mm-Rad beträgt der Radius der Lauffläche schon 62,5 mm. Das Rad beansprucht hinter der Lenkachse mindestens den Radradius plus Ausladung. Selbst ohne Bremspedal darf die Ausladung deshalb höchstens rund **21 mm** betragen. Bei 100 mm Raddurchmesser liegt diese rechnerische Obergrenze bei **27,5 mm**. Radbreite, Gabel und Feststeller können beide Grenzen weiter verschärfen.

**M2 muss trotz seiner geringen Tiefe direkt auf dem Gitter fahren.** Der Suchbereich ist daher ein kleineres, breites Einzelrad von etwa 75 bis 80 mm Durchmesser mit kurzer Ausladung. Bei 75 mm Durchmesser bleiben rechnerisch bis zu 33,75 mm Ausladung, wenn man nur das Rad ohne Gabel und Bremspedal betrachtet. Maßgeblich bleibt die vollständige Schwenkhülle. Beim [geprüften 75 × 50-mm-Modell mit Bremse](Rollenmarkt.md#cad-gegenprobe-für-m2) ergibt die STEP-Datei mindestens 97,35 mm Schwenkradius und damit zusammen mit der Ausladung rund 115 mm. Bei unverändertem Entwurfsfilter wären dafür mindestens rund 360 mm M2-Tiefe nötig, mehr als die 350 mm am Stellplatz. Der Aufpreis löst den Platzkonflikt nicht. Die ungebremste Variante passt geometrisch. Der [Entwurf für M2](M2-Fahrwerk.md) sieht auf Nutzervorgabe keine separate Parksicherung vor. Das CAD-Profil begrenzt die rechnerische Absenkung über einer ideal ebenen Masche auf rund 2 mm; ein Betrieb auf dem realen Gitter ist damit nicht nachgewiesen. M3 benötigt keine breite Lauffläche für das Gitter.
