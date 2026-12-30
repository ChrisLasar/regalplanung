# Rollen auf dem Bodengitter

**Das vorhandene Gitter trägt die betroffenen Rollen direkt. Eine zusätzliche Gitterbrücke ist nicht vorgesehen.** Die Tragfähigkeit des Gitters wird auf Nutzervorgabe für den vorgesehenen Betrieb angenommen. Das beantwortet weder die Frage nach geeignetem Laufverhalten noch die Frage nach schadfreiem Parken. Die bisher geprüften 75-mm-Doppelrollen bleiben für direkten Gitterkontakt ungeprüft.

## Maschen und Rohröffnungen

Das [Aufmaß G01 bis G04](../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) nennt 33 mm lichte Maschenöffnung. Die Rohröffnungen sind deutlich größer. Die Stellplatzskizze zeigt das Gitter links vom Speicher. Die bemaßte Draufsicht und der erste Vergleich mit den Radbahnen stehen unter [Regalpositionen und Radbahnen](#regalpositionen-und-radbahnen).

Der Raddurchmesser ist für die Überfahrt maßgeblich, nicht der Schwenkradius der Lenkrolle. Im Querschnitt fällt der Mittelpunkt eines starren Rads über einem Spalt um `R − √(R² − (Spalt/2)²)` ab. Dabei ist `R` der halbe Raddurchmesser. Für den Vergleich wird eine quadratische Masche angenommen. Deren Diagonale ist knapp 47 mm. Das Ergebnis beschreibt ein einzelnes Rad zwischen zwei starren Kanten, keinen getesteten Gitterübergang.

| Raddurchmesser | Absenkung über 33 mm gerader Öffnung | Absenkung über die Diagonale der Masche |
|---|---:|---:|
| 75 mm | 3,8 mm | 8,1 mm |
| 100 mm | 2,8 mm | 5,8 mm |
| 125 mm | 2,2 mm | 4,5 mm |

Die [schwarze Doppelrolle im Vergleich](Rollenmarkt.md#breite-rollen-für-das-offene-gitter) hat laut Zeichnung zwei etwa 25 mm breite Laufflächen. Eine einzelne Lauffläche ist damit schmaler als die Öffnung. Die zweite Lauffläche trägt nur mit, wenn sie in der jeweiligen Schwenkstellung einen Steg trifft. Auch für die graue Doppelrolle zeigt die angegebene Gesamtbreite nicht, dass beide Räder auf Stegen bleiben. Die TPR-Lauffläche dämpft auf geschlossenem Boden. Auf schmalen Stahlkanten kann sie sich eindrücken oder beschädigt werden. Das Modell erfasst diese Verformung, Wechsel der Radlast und seitliches Verkanten nicht.

Größere Räder verringern die Absenkung, lösen aber die Rohröffnungen nicht. Wo die Räder eine Rohröffnung treffen könnten, muss der Fahrweg an der Öffnung vorbeiführen.

## Parken und Tragfähigkeit

Im Modell für M1 kann bei 120 kg Bruttolast statisch ein einzelner Rollenbock rund **91 kg bzw. 0,90 kN** aufnehmen. Eine Doppelrolle verteilt das nicht garantiert gleichmäßig auf ihre beiden Räder. Wenn ein Rad in einer Öffnung hängt, kann die übrige Lauffläche mehr Last aufnehmen. Die ausreichende Tragfähigkeit von Gitter, Rahmen und Auflagern ist eine Planungsannahme und wird nicht aus der Rollen-Nennlast oder den Maschenmaßen abgeleitet. Eine schadfreie Dauerbelastung der weichen Laufflächen auf schmalen Stegen ist nicht belegt.

## Rollenauswahl für direkten Gitterkontakt

1. **Fahrweg und Parkpunkte festlegen.** Die geplanten Radbahnen und alle relevanten Schwenkstellungen müssen die Rohröffnungen vollständig umgehen. Die beiden größeren Öffnungen sind keine befahrbaren Abschnitte. Nur M1 hat nach Nutzerangabe Gitterkontakt. M3 bleibt auf festem Boden.
2. **Eine breite, plane Lauffläche suchen.** Für Räder auf dem Gitter sind rund **50 mm wirksame Laufflächenbreite an einem zusammenhängenden Rad** ein erster Suchwert. Die Diagonale der 33-mm-Masche liegt bei knapp 47 mm. Eine plane Lauffläche über dieser Breite kann geometrisch nicht vollständig über einer einzelnen Masche stehen. Das ist kein Nachweis für gleichmäßige Abstützung, Verschleiß oder Kantenstöße. Zwei 25-mm-Laufflächen mit einem Spalt sind nicht dasselbe wie eine durchgehende 50-mm-Lauffläche.
3. **75 mm gegen 100 und 125 mm vergleichen.** Größere Räder fallen weniger tief zwischen Stege. Größerer Durchmesser und breitere Räder vergrößern aber meist die Schwenkhülle. Bei M1 darf die Summe aus Schwenkradius und Ausladung einschließlich der aufgerundeten Einrückung rund 165 mm nicht überschreiten, wenn 20 mm statische Querreserve bleiben sollen.
4. **Parkstellung gesondert beurteilen.** Beim Abstellen müssen die Laufflächen auch beim Schwenken auf mehreren Stegen oder auf festem Boden ausreichend aufliegen. Eine geeignete Lauffläche und zulässige Radlast für längeren Stillstand sind anhand der Produktdaten zu prüfen. Die derzeitige Annahme zur Tragkraft des Gitters ersetzt diese Prüfung nicht.

Das Aufmaß möglicher Brückenauflager entfällt. Solange kein Modell mit geeigneter Lauffläche, Schwenkhülle und passenden Betriebsbedingungen vorliegt, bleibt die Rollenbestellung für die Gitterpositionen offen.

## Regalpositionen und Radbahnen

Die [bemaßte Draufsicht](../Messpunkte/Gitter-Aufmass.svg) trägt das [Aufmaß G04](../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) mit x nach links und y vom Gang weg auf. P2 wird als hintere rechte Ecke der vollständig im Gitter liegenden Öffnung gelesen. Die daraus folgenden Ausschnittrechtecke sind P1: x = 390 bis 540 mm, y = 800 bis 1000 mm; P2: x = 270 bis 370 mm, y = 670 bis 800 mm.

M1 beginnt bei x = 780 mm. Sein Umriss liegt in x mindestens **240 mm** von beiden Öffnungen entfernt. Dieser Abstand bleibt bei gerader Verschiebung zum Gang ohne Drehung erhalten. Der Regalumriss reicht **300 mm links und 210 mm hinten über die Gitterfläche hinaus**. Laut [Kontrolle vor Ort](../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) ist dort genug Platz, und der Boden ist an den vorgesehenen Radstellen eben. Der Übergang vom Gitter auf den angrenzenden Boden bleibt separat zu prüfen.

### M1: Breite Alternativrolle mit STEP-Daten

Die [Inter-Rollen 510.231](Rollenmarkt.md#breite-rollen-für-das-offene-gitter) ist eine rechnerisch geprüfte Alternative zum günstigeren RRM420-125, für den Schwenkhülle und Laufflächenprofil offen sind. Die 510.231 sperrt nur das Rad, nicht den Lenkkranz. Im gelieferten STEP-Zustand liegt der Schwenkradius zwischen 97,35 und 100,01 mm. Das Modell für M1 verwendet **101 mm Radius und 17,5 mm Ausladung**. Es findet einen Rasterweg durch Kurve A, mit rund **66 mm seitlicher und 70 mm längsseitiger statischer Reserve** in den modellierten Lastfällen. Die rechnerische Einzelradlast im Stand beträgt bis zu **87,8 kg** bei 120 kg brutto. Die 101 mm gelten als Prüfwert für die gezeigte Pedalstellung; die Hülle in der anderen Pedalstellung und die Wirkung der Radbremse im Stand sind separat zu prüfen.

Für den Stellplatz ergibt das Modell als mögliche Achsanordnung **x = 1070/1694 mm, y = 856/1104 mm**. Die um 290 mm eingerückte Achsreihe liegt dabei auf der Seite mit kleinerem x. In dieser Anordnung liegt bei geparktem M1 nur der Schwenkkreis bei (1070, 856) innerhalb des Gitters. Die drei anderen Kreise liegen jenseits der linken oder hinteren Gitterkante. Beim geraden Herausziehen zum Gang überquert die Rollenreihe bei x = 1070 mm die Gitterränder; die Reihe bei x = 1694 mm bleibt seitlich außerhalb des Gitters. Beide Rohröffnungen bleiben dabei außerhalb der Schwenkkreise. Diese Anordnung ist keine Bohrschablone.

Das Radprofil der 510.231 ergibt in der [STEP-Auswertung](rollen_cad_huelle.py) 37,50 mm Radius in der Mitte und 35,50 mm bei ±24 mm. Der ideale Maschenvergleich ergibt somit rund 2 mm Absenkung. Der Rechenwert ersetzt weder den Nachweis für die realen Stege und Übergänge noch einen Nachweis für schadfreies Parken. Nachrechnen mit `python3 Planung/rollen_cad_huelle.py 510.231.step --platte 13 --rad 1` und `python3 Planung/rollencheck.py --rolle 101 17.5`.

## Offene Maße der günstigeren M1-Rolle

Für die [125-mm-Prüfrolle RRM420-125](Rollenmarkt.md#breite-rollen-für-das-offene-gitter) fehlen der dokumentierte volle Schwenkradius und die Ausladung. Ein angenommener Radius von 120 mm plus 45 mm Ausladung ergibt im Modell für M1 einen Rasterweg in Kurve A. Das sind Beispielwerte, keine Produktmaße.
