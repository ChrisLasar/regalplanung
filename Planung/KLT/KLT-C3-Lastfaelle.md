# C3: Stand-, Park- und Fahrzustände

**C3 hat noch keine Stand-, Park- oder Fahrfreigabe.** Die Vorrechnung liefert vorläufige Vertikallasten für Rollen, Gitter und Anschlüsse. Der Verlust der vorderen rechten Parkauflage führt im Nennmodell schon beim leeren Regal zum Verlust des statischen Gleichgewichts. Für die Fahrt wird zunächst nur das leere Regal ohne lose Zwischenböden betrachtet.

## Eigenmasse und Beladung

Das [Rechenmodell](klt_c3_lastfaelle.py) kombiniert den [Rahmenplan oberhalb des Unterbaus](KLT-C3-Rahmen.md#vorläufige-zuschnitt--und-beschlagliste) mit dem [rollenden Grundrahmen](KLT-C3-Grundrahmen.md#aufbau-des-grundrahmens). Die untersten Seiten- und Querriegel sowie der feste Vergleichssockel entfallen in der Massenbilanz zugunsten des rollenden Unterbaus. Zwischenbodenriegel bleiben auch ohne lose Platten am Regal.

Die Vorrechnung schätzt 47,6 kg Eigenmasse ohne bzw. 86,8 kg mit drei losen Zwischenböden. Sie setzt 470 kg/m³ für Vollholz, 700 kg/m³ für Sperrholz, 2,5 kg je Rolle und pauschal 5 kg für Bänder, Verbinder, Sicherungen und nicht einzeln erfasste Teile an. Die Zwischenböden gehen mit dem vollen Zuschnittrechteck ein. Die Ansätze sind keine Wägung oder gesicherten Obergrenzen. Das fertige Regal in beiden Konfigurationen wiegen und die Schwerpunktannahmen mit den tatsächlichen Radaufständen und der Beladung abgleichen.

Die [Zuladung je Ebene](KLT-Regal.md#offener-rahmen-und-last) ergibt als Standansatz 90 kg ohne bzw. 150 kg mit Unterteilung aller drei Fächer. Die mittige Verteilung setzt den Schwerpunkt jeder Zuladung in die Grundrissmitte. Der einseitige Fall legt das volle Budget jeder belegten Ebene in die Mitte eines vorn stehenden rechten KLT. Das ist keine zulässige Einzelbehälterlast. Der Eckfall setzt dieselbe Zuladung an der vorderen rechten KLT-Ecke an, um die Empfindlichkeit gegenüber dem Inhaltsschwerpunkt zu zeigen. Die Schwerpunktshöhe der Zuladung liegt im Modell an der KLT-Oberkante.

## Statische Radreaktionen und vorläufige Übergabe

Die Tabelle verwendet `x` ab rechter Rahmenkante nach links, `y` ab Bedienfront nach hinten und `z` ab Boden nach oben. Die [nominalen Drehachsen der Prüfposition](KLT-C3-Fahrwerk.md#prüfposition-zwischen-p1-und-wand) liegen lokal bei `x = 340/1178 mm` und `y = 100/340 mm`. Für die ebene Vorrechnung liegen die Radaufstände in diesen Achsen.

Aus dem Momentengleichgewicht ergeben sich die beiden Seiten- und die beiden Reihenlasten. Die Einzelreaktion einer Ecke kann höchstens so groß sein wie die kleinere der beiden an dieser Ecke zusammentreffenden Summen. Das Modell nimmt daher weder vier gleiche Lasten noch eine bestimmte Steifigkeit des Rahmens an. Die Tabellenspalte zeigt das Maximum über alle vier Ecken. Liegt die Lastprojektion außerhalb des Aufstandsrechtecks, existiert keine Verteilung aus vier nichtnegativen Vertikalkräften.

| Lastfall | Gesamtmasse (kg) | Schwerpunkt x / y / z (mm) | Größte nominale Einzelradlast (N) | Abstand zur Diagonale ohne vorn rechts (mm) |
|---|---:|---:|---:|---:|
| Leer ohne Zwischenböden | 47,6 | 664 / 222 / 809 | 237 | −24 |
| Leer mit Zwischenböden | 86,8 | 653 / 218 / 838 | 432 | −31 |
| Stand, 90 kg mittig | 137,6 | 648 / 221 / 888 | 678 | −30 |
| Stand, 90 kg vorn rechts | 137,6 | 450 / 211 / 888 | 723 | −93 |
| Stand, 150 kg mittig | 236,8 | 644 / 219 / 873 | 1167 | −32 |
| Stand, 150 kg vorn rechts | 236,8 | 452 / 210 / 873 | 1253 | −94 |
| Stand, nur oberstes Hauptfach mit 50 kg vorn rechts | 136,8 | 537 / 214 / 1041 | 706 | −67 |
| Sensitivität, 150 kg an der vorderen rechten KLT-Ecke | 236,8 | 262 / 84 / 873 | Kein Gleichgewicht | −268 |

Für [Gitter und Fahrweg (#1)](https://github.com/ChrisLasar/regalplanung/issues/1), [Rollenwahl (#2)](https://github.com/ChrisLasar/regalplanung/issues/2) und [Grundrahmen (#4)](https://github.com/ChrisLasar/regalplanung/issues/4) gilt folgender vorläufiger statischer Prüfwert **an jeweils einer Radstelle**. Er setzt für die geschätzte Masse das gesamte Gewicht auf eine Rolle an, aufgerundet. Das ist eine Hülle für nichtnegative vertikale Reaktionen im statischen Gleichgewicht unter Eigengewicht und Zuladung, keine Lastkombination für vier Rollen und kein Nachweis gegen Kippen oder Stoß.

| Zustand | Vorläufige vertikale Einzelradlast | Verwendung |
|---|---:|---|
| Stand und Parken, 90 kg Zuladung ohne Zwischenböden | 1,4 kN | Rollenaufnahme und Gitter, falls diese Standkonfiguration dort vorgesehen ist |
| Stand und Parken, 150 kg Zuladung mit Zwischenböden | 2,4 kN | Höchster statischer Prüfwert für die beabsichtigte Standkonfiguration |
| Fahrt ohne KLT und ohne lose Zwischenböden | 0,5 kN | Nur vertikaler statischer Anteil der leeren Fahrt; Fahrzuladung im Prüfmodell 0 kg |

Für #4 greift die Vertikalkraft am tatsächlichen Radkontakt an. Die Rollenplatte muss zusätzlich das aus der Ausladung entstehende Moment und die horizontalen Fahr-, Brems- und Hinderniskräfte übertragen. Plattenlochbild, Hebelarme und Lastkombinationen bleiben offen. Die Summe der vorläufigen Radwerte ersetzt die Lasten aus Pfosten und Zugbändern nicht.

## Parken, Rangieren und D1

### Parken auf dem Gitter

Die negativen Abstände in der Tabelle bezeichnen die Fehlseite der Diagonale von hinten rechts nach vorn links. Ohne vorderen rechten Aufstand liegt der Schwerpunkt in allen gerechneten Fällen außerhalb des Dreiecks. Eine Radbremse stellt den fehlenden Aufstand nicht wieder her. Die Parkposition bleibt gesperrt, bis die lokale Radauflage dauerhaft tragfähig und die Stellung gesichert ist oder eine andere Parkabstützung nachgewiesen ist.

### Rangieren auf Ebene

Für die leere Fahrt ohne Zwischenböden schrumpft die nominelle seitliche Reserve zur ungünstigeren Kippkante von 118 auf 93 mm, wenn die Radaufstände mit der [Vergleichsausladung](KLT-C3-Fahrwerk.md#vergleichsgeometrie) um 25 mm nach innen rücken. Eine angenommene Querbeschleunigung von `0,10 g` verschiebt die Wirkungslinie am Boden zusätzlich um `0,10 × z`, hier um 81 mm. Damit bleiben im Modell 12 mm übrig. Das ist eine Sensitivität, kein zulässiges Fahrmanöver. Querprofil, Radanschlag, hoch angesetzte Handkraft, abruptes Bremsen und Radentlastung durch Unebenheiten sind nicht enthalten. Sie sind auch beim Übergang in die gerade Einschubspur zu prüfen.

### Längsfahrt an D1

Das [Aufmaß A5/A6](../../Messpunkte/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1) erfasst eine 60-mm-Stufe. Die Rechnung gilt nur für den [bündigen Rampenvergleich](KLT-C3-Fahrwerk.md#vergleichsgeometrie). Bei gerader Längsfahrt mit gleich großen Rädern beträgt die Höhendifferenz der Radmittelpunkte im idealen Profil höchstens 60 mm. Mit um zweimal 25 mm verkürztem nominellem Längsabstand ergibt das höchstens 4,37° Rahmenneigung. Im ebenen Ersatz-Aufstandsmodell verbleiben bei dieser Neigung etwa 237 mm Längsreserve für das leere Regal ohne Zwischenböden. Der Vergleich deckt weder Schrägfahrt noch unterschiedliche Radaufstandshöhen links und rechts, Rampenlippen, Bremskräfte oder die tatsächlichen Kontaktpunkte an den Knicken ab.

Für den ungünstigeren Vergleich mit 30 % Steigung beträgt die Hangabtriebskraft weniger als `0,30 × Gesamtgewicht`. Der aufgerundete Ansatz ergibt etwa 140 N reine Hangabtriebskraft für die leere Prüfkonfiguration. Bremsreserve und Rangierkräfte kommen hinzu. #2 muss Rad- und Schwenkfeststellung unterscheiden und die wirksamen Bremskräfte mit der kleinsten Radlast an gebremsten Rollen und der Haftung am realen Boden abgleichen. Eine Parkbremse gilt nicht als Betriebsbremse für D1. Für D1 muss eine kontrollierte Fahrt einschließlich Halt und Wiederanfahren nachgewiesen werden.

### KLT und Zwischenböden

Für jede spätere beladene Fahrt müssen KLTs gegen Vorwärts- und Seitwärtsrutschen sowie gegen Ausheben gesichert sein. Die vorgesehene Anschlagfunktion des [Rückkreuzes](KLT-Rahmen-Aussteifung.md#rückkreuz-als-klt-anschlag) ersetzt diese Sicherungen nicht. Lose Zwischenböden für die leere Prüfkonfiguration herausnehmen. Sollen sie mitfahren, brauchen sie einen gesonderten Nachweis gegen Verschieben und Abheben.

## Sperren für den Schlussnachweis

- **Stand und Bedienung:** Die mittigen und einseitig konzentrierten KLT-Fälle innerhalb des nominalen Rechtecks sind statisch rechenbar. Der Eckfall zeigt, dass die Gesamtmasse allein keine zulässige Beladung definiert. Zulässige Schwerpunktlagen, Lasten beim einseitigen Ausziehen, Sicherung gegen Wegrollen, Tragfähigkeit und der Nachweis der Rahmenanschlüsse fehlen.
- **Parken:** #1 liefert Bodenprofil und Lage der vorderen rechten Auflage. Die Tragfähigkeit des Gitters am Parkpunkt und entlang der Spur sowie die Sicherung des Regals in der Parkstellung sind gesondert nachzuweisen. Parken bei Verlust der Auflage ist im Nennmodell ausgeschlossen.
- **Fahren einschließlich Leerfahrt:** #1 liefert das Profil entlang der befahrenen Spuren und an D1. #2 liefert Radaufstände über den Schwenkbereich, Rollendaten, Bremsdaten und das Lochbild. Erst damit lassen sich Lastumlagerung, Stöße, Kippgrenzen und Anschlusskräfte bestimmen. Dann die maßgebenden Radlasten je Zustand einschließlich horizontaler Kräfte und Momente an #1, #2 und #4 weitergeben. Die Standzuladung bleibt vom Fahrnachweis getrennt.

Rechnen: `python3 -B Planung/KLT/klt_c3_lastfaelle.py`.
