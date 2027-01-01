# Rollen auf dem Bodengitter

**Das vorhandene Gitter trägt die betroffenen Rollen direkt. Eine zusätzliche Gitterbrücke ist nicht vorgesehen.** Die Tragfähigkeit des Gitters wird auf Nutzervorgabe für den vorgesehenen Betrieb angenommen. Das beantwortet weder die Frage nach geeignetem Laufverhalten noch die Frage nach schadfreiem Parken. Die bisher geprüften 75-mm-Doppelrollen bleiben für direkten Gitterkontakt ungeprüft.

## Maschen und Rohröffnungen

Das [Aufmaß G01 bis G04](../../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) nennt 33 mm lichte Maschenöffnung. Die Rohröffnungen sind deutlich größer. Die Stellplatzskizze zeigt das Gitter links vom Speicher. Die bemaßte Draufsicht und der erste Vergleich mit den Radbahnen stehen unter [Regalpositionen und Radbahnen](#regalpositionen-und-radbahnen).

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

Die [bemaßte Draufsicht](../../Messpunkte/Gitter-Aufmass.svg) trägt das [Aufmaß G04](../../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) mit x nach links und y vom Gang weg auf. P2 wird als hintere rechte Ecke der vollständig im Gitter liegenden Öffnung gelesen. Die daraus folgenden Ausschnittrechtecke sind P1: x = 390 bis 540 mm, y = 800 bis 1000 mm; P2: x = 270 bis 370 mm, y = 670 bis 800 mm.

M1 beginnt bei x = 780 mm. Sein Umriss liegt in x mindestens **240 mm** von beiden Öffnungen entfernt. Dieser Abstand bleibt bei gerader Verschiebung zum Gang ohne Drehung erhalten. Der Regalumriss reicht **300 mm links und 210 mm hinten über die Gitterfläche hinaus**. Laut [Kontrolle vor Ort](../../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) ist dort genug Platz, und der Boden ist an den vorgesehenen Radstellen eben. Der Übergang vom Gitter auf den angrenzenden Boden bleibt separat zu prüfen.

### M1: Breite Alternativrolle mit STEP-Daten

Die [Inter-Rollen 510.231](Rollenmarkt.md#breite-rollen-für-das-offene-gitter) ist eine rechnerisch geprüfte Alternative zum günstigeren RRM420-125, für den Schwenkhülle und Laufflächenprofil offen sind. Die 510.231 sperrt nur das Rad, nicht den Lenkkranz. Im gelieferten STEP-Zustand liegt der Schwenkradius zwischen 97,35 und 100,01 mm. Das Modell für M1 verwendet **101 mm Radius und 17,5 mm Ausladung**. Es findet einen Rasterweg durch Kurve A, mit rund **66 mm seitlicher und 70 mm längsseitiger statischer Reserve** in den modellierten Lastfällen. Die rechnerische Einzelradlast im Stand beträgt bis zu **87,8 kg** bei 120 kg brutto. Die 101 mm gelten als Prüfwert für die gezeigte Pedalstellung; die Hülle in der anderen Pedalstellung und die Wirkung der Radbremse im Stand sind separat zu prüfen.

Für den Stellplatz ergibt das Modell die Achsen **x = 1070/1694 mm, y = 856/1104 mm**. Die um 290 mm eingerückte Achsreihe liegt auf der Seite mit kleinerem x. Beim geraden Herausziehen überquert die Reihe bei x = 1070 mm die Gitterränder. Ihr 101-mm-Schwenkkreis bleibt in x mindestens **429 mm** von den Rohröffnungen entfernt. Die Reihe bei x = 1694 mm bleibt mit ihrem Schwenkkreis mindestens **93 mm** außerhalb der seitlichen Gitterkante. Die Abstände gelten ohne Drehung oder seitlichen Versatz und für die geprüfte Pedalstellung.

## Übergang zwischen Gitter und festem Boden

Die **2 bis 3 mm breite, niveaugleiche Fuge** aus [G03](../../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) verursacht bei durchgehender Rahmenauflage und gerader Querung im starren Radmodell höchstens **0,03 mm** Absenkung. Fehlt die Auflage direkt an der Fuge, bestimmt der Abstand zum nächsten tragenden Steg die Absenkung. Für beide Übergänge am geraden Auszug ist deshalb derselbe Randfall angesetzt: Nach der Fuge folgt innerhalb eines 34-mm-Rasterabstands ein durchgehender, zur Gitterkante paralleler Steg. Die Lage dieses ersten Stegs ist am Übergang nicht belegt.

| Auflage im Modell | Höchste Absenkung der Radmitte |
|---|---:|
| Innerhalb des Gitters, quadratische lichte Masche von 33 mm | rund **2,0 mm** |
| Niveaugleiche Fuge von 2 bis 3 mm mit Rahmenauflage, gerade Querung | 0,013 bis **0,030 mm** |
| Niveaugleicher Randfall ohne Rahmenauflage, bis zu 37 mm Abstand zum nächsten durchgehenden Steg, gerade Querung | **4,88 mm** |
| Derselbe Randfall, konservative Profilhülle auch bei schräg stehender Rolle | rund **6,05 mm** |

Die [STEP-Auswertung](rollen_cad_huelle.py) ergibt 37,50 mm Radius in der Mitte, rund 36,50 mm bei ±20 mm und rund 35,50 mm bei ±24 mm. Im Gitterinneren bleibt bei rund 2 mm Absenkung ein 48 mm langer Querabschnitt auf Auflagehöhe. Er kann nicht vollständig in einer einzigen quadratischen Masche mit 46,67 mm Diagonale liegen. Für den Randfall nutzt das Modell einen 40 mm breiten Profilkern mit mindestens 36,49 mm Radius. Bei 6,05 mm Absenkung erreicht dessen waagerechter Schnitt mindestens 37 mm Länge in Rollrichtung. Die Projektion dieses Rechtecks quer zur Fuge überbrückt den 37-mm-Spalt auch bei gedrehter Rolle. Das gilt für starre, ebene Auflagen. Lokale Höhenkanten, nachgiebige Stege, Stoßkräfte und die Lastverteilung auf einzelne Stege sind nicht abgedeckt.

Nachrechnen: `python3 Planung/M1-M3/gitteruebergang.py`. Die Profilwerte lassen sich mit `python3 Planung/M1-M3/rollen_cad_huelle.py 510.231.step --platte 13 --rad 1 --halbbreite 20` und mit `--halbbreite 24` nachvollziehen.

## Parken mit einer Rolle über dem Gitter

Im Parkstand liegt bei der angenommenen Achslage nur der Schwenkkreis bei **(1070, 856)** über dem Gitter. Die anderen drei liegen jenseits der seitlichen oder hinteren Gitterkante. Der Gitterkontakt lässt sich nicht vernachlässigen: Im Modell mit Aufstandspunkten direkt unter den Lenkachsen läge die Mitte der Bodenplatte bei Kontaktverlust dieser einen Rolle rund **34 mm außerhalb** des Stützdreiecks der übrigen drei. Der Abstand ergibt sich zur Linie von (1070, 1104) nach (1694, 856). Das Beispiel setzt einen mittigen Schwerpunkt voraus. Auch mit der angenommenen Ausladung von 17,5 mm wandert kein verbleibender Radaufstandspunkt in Richtung des Schwerpunkts um mehr als 17,5 mm über die ursprüngliche Diagonale. Bei waagerechtem Korpus und mittiger Lastprojektion bleibt diese daher nach vollständigem Kontaktverlust mindestens rund **16 mm außerhalb** der verbliebenen Aufstandsfläche. Das gilt für diesen statischen Vergleich, nicht für eine vorübergehende Absenkung innerhalb einer Masche oder für andere Schwerpunktlagen.

Die Parkprüfung bleibt offen: Die Auflage der Gitterrolle muss auch bei dauerhaftem Stillstand erhalten bleiben. Die Radbremse allein sperrt den Lenkkranz nicht. Aus der begrenzten geometrischen Absenkung folgen weder sichere Fixierung noch schadfreier Betrieb. Das Ergebnis gibt keine bewegte Last auf dem Gitter frei.

## Offene Maße der günstigeren M1-Rolle

Für die [125-mm-Prüfrolle RRM420-125](Rollenmarkt.md#breite-rollen-für-das-offene-gitter) fehlen der dokumentierte volle Schwenkradius und die Ausladung. Ein angenommener Radius von 120 mm plus 45 mm Ausladung ergibt im Modell für M1 einen Rasterweg in Kurve A. Das sind Beispielwerte, keine Produktmaße.
