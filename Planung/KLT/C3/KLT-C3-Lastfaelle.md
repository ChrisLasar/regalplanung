# C3: Stand-, Park- und Fahrzustände

**C3 hat noch keine Stand-, Park- oder Fahrfreigabe.** Die Vorrechnung liefert statische Prüfwerte für Gitter, Rollen und Anschlüsse. Für die Inter-Rollen 510.231 berücksichtigt sie die Lage des Radkontakts zur Lenkachse. Der Ausfall der vorderen rechten Parkauflage bleibt ein Sperrfall. Für die Fahrt betrachtet das Modell nur das leere Regal ohne lose Zwischenböden.

## Eigenmasse und Beladung

Das [Rechenmodell](klt_c3_lastfaelle.py) kombiniert den [Rahmenplan oberhalb des Unterbaus](KLT-C3-Rahmen.md#vorläufige-zuschnitt--und-beschlagliste) mit dem [aktuellen Zuschnitt-Prüfaufbau](KLT-C3-Zuschnitt.md#gerader-rahmen-und-mögliche-rollenaufnahmen): 510.231, 200 × 160 × 80 mm Distanzholz je Rolle und getrennte Befestigung. Der 60-mm-Grundrahmen beginnt 185 mm über Boden. Die festen Ablagen liegen im Modell bei 263 / 763 / 1263 mm, die Kopfplatte bei 1723 mm; das sind **C3-Prüfmaße**, keine Änderung der gemeinsamen Zielhöhe mit C4. Der feste Vergleichssockel und die untersten Seiten- und Querriegel des stehenden Aufbaus fallen weg. Zwischenbodenriegel bleiben auch ohne lose Platten am Regal.

Die Rechnung schätzt **rund 69 kg Eigenmasse ohne bzw. 108 kg mit drei losen Zwischenböden**: 470 kg/m³ für Vollholz, 700 kg/m³ für Sperrholz, angenommene 2,5 kg je Rolle und pauschal 5 kg für Bänder, Verbinder, Sicherungen und nicht einzeln erfasste Teile. Die Holzmasse des Unterbaus beträgt darin rund 17 kg, einschließlich rund 5 kg für die Distanzhölzer. Die Zwischenböden gehen als volle Zuschnittrechtecke ein. Die Ansätze sind weder gewogen noch gesicherte Obergrenzen. Vor dem Schlussnachweis die Massen konkreter Teile, das Gewicht in beiden Konfigurationen und die tatsächlichen Aufstände und Schwerpunktlagen bestätigen.

**Korrektur der früheren Übergabe:** Die 47,6 / 86,8 kg aus #3 werden nicht weiter als Grundlage verwendet. Im [früheren Skriptstand](https://github.com/ChrisLasar/regalplanung/blob/4ed2bbd/Planung/KLT/C3/klt_c3_lastfaelle.py) wurde die Höhe der feststehenden Ablage (150 mm) mit den 175 mm des Fahrwerks in einer Differenz verrechnet. Das ergab fälschlich −43 mm Grundrahmenhöhe und negative Holzmasse. Das aktuelle Modell übernimmt die Grundrahmenhöhe direkt aus dem Zuschnittmodell und berechnet alle Oberbauhöhen im selben Bodenbezug.

Die [Zuladung je Ebene](../KLT-Regal.md#offener-rahmen-und-last) ergibt als Standansatz 90 kg ohne bzw. 150 kg mit Unterteilung aller drei Fächer. Die mittige Verteilung setzt den Schwerpunkt jeder Zuladung in die Grundrissmitte. Der einseitige Fall legt das volle Budget jeder belegten Ebene in die Mitte eines vorn stehenden rechten KLT. Das ist keine zulässige Einzelbehälterlast. Der Eckfall setzt dieselbe Zuladung an der vorderen rechten KLT-Ecke an, um die Empfindlichkeit gegenüber dem Inhaltsschwerpunkt zu zeigen. Die Schwerpunktshöhe der Zuladung liegt im Modell an der KLT-Oberkante.

## Statische Radreaktionen und vorläufige Übergabe

Die Tabelle verwendet `x` ab rechter Rahmenkante nach links, `y` ab Bedienfront nach hinten und `z` ab Boden nach oben. Die [nominalen Drehachsen des Zuschnittentwurfs](KLT-C3-Zuschnitt.md#gerader-rahmen-und-mögliche-rollenaufnahmen) liegen lokal bei `x = 342,5/1058 mm` und `y = 100/340 mm`. Im Nennvergleich liegen die Radaufstände in diesen Achsen.

Aus dem Momentengleichgewicht ergeben sich die beiden Seiten- und die beiden Reihenlasten. Die Einzelreaktion einer Ecke kann höchstens so groß sein wie die kleinere der beiden an dieser Ecke zusammentreffenden Summen. Das Modell nimmt daher weder vier gleiche Lasten noch eine bestimmte Steifigkeit des Rahmens an. Die Tabellenspalte zeigt das Maximum über alle vier Ecken. Liegt die Lastprojektion außerhalb des Aufstandsrechtecks, existiert keine Verteilung aus vier nichtnegativen Vertikalkräften.

Für die [510.231](KLT-C3-Rollenvergleich.md#rad-gabel-bremse-und-montageplatte) liegt die Radmitte 17,5 mm außerhalb der Lenkachse. Mit halber Nennradbreite ergibt sich für die starre Kontaktlinie auf Ebene ein Radius von rund 30,5 mm um die Lenkachse. Für die obere Lastschranke verschiebt das Modell die Schwerpunktprojektion rechnerisch um bis zu diesen Radius. Denn der nach Radlasten gewichtete Mittelwert aller Kontaktversätze kann nicht größer als der Radius sein. Die Schranke gilt für vertikale Reaktionen auf Ebene bei gegebener Masse und Schwerpunktlage, ohne Stoß- oder Bremslast. Sie sagt weder die Lastverteilung auf einem konkreten Gitter voraus noch bestätigt sie, dass die dortigen Kontakte tragen.

| Lastfall | Gesamtmasse (kg) | Schwerpunkt x / y / z (mm) | Nominales Einzelradmaximum (N, gerundet) | Obere Schranke 510.231 (N, aufgerundet) | Abstand zur Diagonale ohne vorn rechts (mm) |
|---|---:|---:|---:|---:|---:|
| Leer ohne Zwischenböden | 69,0 | 652 / 220 / 672 | 339 | 413 | −15 |
| Leer mit Zwischenböden | 108,2 | 647 / 218 / 785 | 540 | 655 | −19 |
| Stand, 90 kg mittig | 159,0 | 645 / 220 / 882 | 780 | 968 | −18 |
| Stand, 90 kg vorn rechts | 159,0 | 473 / 212 / 882 | 831 | 1030 | −80 |
| Stand, 150 kg mittig | 258,2 | 643 / 219 / 914 | 1276 | 1579 | −19 |
| Stand, 150 kg vorn rechts | 258,2 | 466 / 211 / 914 | 1362 | 1684 | −83 |
| Stand, nur oberstes Hauptfach mit 50 kg vorn rechts | 158,2 | 549 / 214 / 1013 | 814 | 1012 | −54 |
| Sensitivität, 150 kg an der vorderen rechten KLT-Ecke | 258,2 | 292 / 95 / 914 | Kein Gleichgewicht | Kein Gleichgewicht | −249 |

Für [Gitter und Fahrweg (#1)](https://github.com/ChrisLasar/regalplanung/issues/1), [Rollenwahl (#2)](https://github.com/ChrisLasar/regalplanung/issues/2) und [Grundrahmen (#4)](https://github.com/ChrisLasar/regalplanung/issues/4) gilt folgender vorläufiger statischer Prüfwert **an jeweils einer Radstelle**. Er setzt für die geschätzte Masse das gesamte Gewicht auf eine Rolle an, aufgerundet. Das ist eine Hülle für nichtnegative vertikale Reaktionen im statischen Gleichgewicht unter Eigengewicht und Zuladung, keine Lastkombination für vier Rollen und kein Nachweis gegen Kippen oder Stoß.

| Zustand | Vorläufige vertikale Einzelradlast | Verwendung |
|---|---:|---|
| Stand und Parken, 90 kg Zuladung ohne Zwischenböden | 1,6 kN | Rollenaufnahme und Gitter, falls diese Standkonfiguration dort vorgesehen ist |
| Stand und Parken, 150 kg Zuladung mit Zwischenböden | 2,6 kN | Höchster statischer Prüfwert für die beabsichtigte Standkonfiguration |
| Fahrt ohne KLT und ohne lose Zwischenböden | 0,7 kN | Nur vertikaler statischer Anteil der leeren Fahrt; Fahrzuladung im Prüfmodell 0 kg |

Für die Vorbemessung bleiben die Prüfwerte aus der Übergabetabelle maßgebend. Die engeren Modellschranken ersetzen sie nicht: Die örtlichen Aufstände und die zulässige Schwerpunktlage sind offen. Für das Gitter zählt die Kraft am tatsächlichen Radkontakt in der Parkzone und an beiden Querungen der rechten Spur. Die Leerfahrt enthält über den statischen Anteil hinaus noch keine Übergangs- oder Stoßlast.

Für #4 greift dieselbe Kraft versetzt zur Lenkachse an. Bei 2,6 kN und dem angesetzten Kontaktradius entstehen allein aus der Vertikallast bis zu rund **80 Nm** als Biegemoment um eine horizontale Achse der Aufnahme. Horizontalkräfte am Boden haben im [aktuellen Zuschnittvergleich für #4](KLT-C3-Zuschnitt.md#vorbemessung-und-prüfung-beider-fugen) nominal 105 mm vertikalen Hebel zur Rollenplatte und 185 mm zur Unterkante des Grundrahmens. Wirksame Hebelarme, Lastkombinationen und das Lochbild am Muster sind für die Anschlussbemessung zu bestätigen. Die Rollenlasten ersetzen die Lasten aus Pfosten und Zugbändern nicht.

## Parken, Rangieren und D1

### Parken auf dem Gitter

Ohne vordere rechte Auflage liegt die Schwerpunktprojektion in allen gerechneten Fällen außerhalb des Nenn-Aufstandsdreiecks. Die negativen Abstände beziehen sich auf die Diagonale von hinten rechts nach vorn links. Im leeren Fall liegt die Projektion im Achsmodell rund 15 mm außerhalb. Das ist weniger als der mögliche Versatz von 17,5 mm schon für mittige Radkontakte bzw. rund 30,5 mm mit der vollen Kontaktzone. Das Modell entscheidet daher ohne reale Schwenkstellungen und Aufstände nicht, ob das leere Regal im Einzelfall auf den drei übrigen Rollen im Gleichgewicht wäre. Das ist **kein** Nachweis der Standsicherheit auf drei Rollen.

Bei 150 kg Zuladung vorn rechts reicht auch die volle Kontaktzone nicht. Aus dem Momentengleichgewicht um die Diagonale folgt eine untere Schranke von rund 0,58 kN für die vordere rechte Reaktion, sofern Gleichgewicht auf Ebene besteht. Diese Mindestreaktion ist keine Bemessungslast für das Gitter.

Die Radbremse stellt eine fehlende Auflage nicht wieder her. Sie sperrt auch den Lenkkranz nicht. Der Schwenkversatz kann deshalb die Lage der Kontakte ändern, obwohl ein Rad gebremst ist. Die Parkprüfung muss die tatsächliche tragfähige Auflage und die Fixierung gegen Verschieben und Schwenken bestätigen. Alternativen sind eine andere Parkposition oder eine nachgewiesene Abstützung auf tragfähigem Boden.

### Rangieren auf Ebene

Für die Leerfahrt bleiben auf Ebene bei vier tragenden Rollen rund 89 mm Querreserve, wenn die Kontakte in der ungünstigsten Richtung innerhalb der angesetzten Kontaktzone liegen. Bei mittigem Radkontakt sind es rund 102 mm. Eine angenommene Querbeschleunigung von `0,10 g` verschiebt die Wirkungslinie um `0,10 × z`, hier rund 67 mm. Mit der vollen Kontaktzone bleiben rechnerisch rund 22 mm.

Der Vergleich setzt eine ebene Fläche voraus und gibt kein Rangiermanöver frei. Querprofil, Verlust eines Aufstands, Radanschlag, Handkraft oberhalb des Bodens und abruptes Bremsen können die Reserve verringern. Diese Fälle sind besonders beim Einfädeln in die gerade Spur zu prüfen.

### Längsfahrt an D1

Die vorhandene [Stufe A5/A6](../../../Aufmass/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1) ist kein freigegebener Fahrweg. Für den [bündigen Rampenvergleich](../../../Aufmass/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) setzt das Modell 60 mm Anstieg auf 250 mm Lauf an. Bei gerader Längsfahrt mit gleich großen Rädern beträgt die Höhendifferenz ihrer Achsen höchstens 60 mm. Mit dem um zweimal die Ausladung verkürzten Längsabstand ergibt das rund 5,1° maximale Rahmenneigung. Der Vergleich zieht zusätzlich je einen Radradius für den möglichen Versatz des Bodenkontakts zur Radachse ab. In der Seitenansicht bleiben unter Schwerkraft rund 198 mm horizontale Reserve zur ungünstigeren Kippkante. Schrägfahrt, ungleiche Aufstandshöhen links und rechts, Rampenlippen und Bremskräfte fehlen.

Auf einer durchgehend um 24 % geneigten Vergleichsfläche beträgt der reine Hangabtrieb des leeren Regals rund **158 N** (`Gewicht × sin(arctan(60/250))`). Das ist eine Referenz für die Halteanforderung, keine am realen Rampenübergang nachgewiesene Bremskraft. Für kontrolliertes Stoppen und Wiederanfahren sind zusätzliche Kräfte zu berücksichtigen.

Die 510.231 hat nur eine Radbremse. Für die Halteprüfung zählt je gebremstem Rad die kleinere Kraft aus nachgewiesener Bremswirkung und der bei kleinster Radlast verfügbaren Haftung, jeweils in Halterichtung. Aus der oberen Einzelradlast folgt keine positive Mindestradlast für ein ausgewähltes Bremsrad. Ohne Haltekraft, Haftung, bestätigte Aufstände und eine Sicherung gegen Schwenken ist weder ein Halt an D1 noch eine Parkfixierung nachgewiesen. Eine Parkbremse gilt nicht als Betriebsbremse.

### KLT und Zwischenböden

Die Fahrzuladung bleibt im Prüfmodell 0 kg. Lose Zwischenböden gehören ebenfalls nicht zur Fahrkonfiguration. Für eine spätere beladene Fahrt braucht jeder KLT eine Sicherung gegen Verschieben in beiden horizontalen Richtungen und gegen Ausheben. Der [hintere Anschlag am Rückkreuz](../KLT-Rahmen-Aussteifung.md#rückkreuz-als-klt-anschlag) deckt davon nur die Bewegungsrichtung nach hinten ab.

Für die Bemessung der Sicherung sind Masse je KLT und wirksame Beschleunigung anzusetzen, einschließlich Richtungswechsel, Bremsen und Stößen an den Übergängen. Die Sicherung und ihr Anschluss an den Rahmen sind gemeinsam nachzuweisen. Für mitfahrende Zwischenböden gilt ein eigener Nachweis gegen Verschieben und Abheben.

## Sperren für den Schlussnachweis

- **Stand und Bedienung:** Die mittigen und einseitig konzentrierten KLT-Fälle innerhalb des nominalen Rechtecks sind statisch rechenbar. Der Eckfall zeigt, dass die Gesamtmasse allein keine zulässige Beladung definiert. Zulässige Schwerpunktlagen, Lasten beim einseitigen Ausziehen, Sicherung gegen Wegrollen, Tragfähigkeit und der Nachweis der Rahmenanschlüsse fehlen.
- **Parken:** #1 liefert Bodenprofil und Lage der vorderen rechten Auflage. Die Tragfähigkeit des Gitters am Parkpunkt und entlang der Spur sowie die Sicherung des Regals in der Parkstellung sind gesondert nachzuweisen. Parken bei Verlust der Auflage ist im Nennmodell ausgeschlossen.
- **Fahren einschließlich Leerfahrt:** Das örtliche Spur- und Rampenprofil fehlt in #1. Die aus #2 bekannte CAD-Geometrie liefert einen Kontaktbereich auf Ebene. Für die Endauswahl in [#7](https://github.com/ChrisLasar/regalplanung/issues/7) fehlen die bestätigten Radaufstände über das reale Profil, die Haltekraft und ein Abgleich des Lochbilds am Muster. Sobald diese Eingaben und die tatsächliche Masse vorliegen, die maßgebenden Radlasten je Zustand einschließlich Querung, Bremsen und Stoß an #1 und #4 übergeben. Für #7 zusätzlich die Halteanforderung und die Fixierung der Parkstellung bewerten.

Rechnen: `python3 -B -m Planung.KLT.C3.klt_c3_lastfaelle`.
