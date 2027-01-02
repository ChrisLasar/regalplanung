# Vorentwurf für zwei KLT-Regale

Beide Regale erhalten **offene Holzrahmen ohne flächige Rück- und Seitenwände**. Das breite, flache Regal ist für Stellplatz C3 vorgesehen, das schmale, tiefe Regal für C4. Jedes hat drei Hauptfächer mit je zwei KLTs nebeneinander. Ein herausnehmbarer Zwischenboden pro Fach verdoppelt bei Bedarf die Zahl der Plätze für niedrige KLTs.

[Aufmaß und Stellplätze](../../Aufmass/Messpunkte.md#c-endgültiger-stellplatz-nach-dem-austausch-r06) · [Zwischenboden und Musterprüfung](KLT-Zwischenboden.md) · [C4-Auflagewinkel](C4/KLT-Auflager-Befestigung.md) · [Rahmenaussteifung](KLT-Rahmen-Aussteifung.md)

![Vorderansichten, Draufsichten und Seitenansichten der beiden KLT-Regale](KLT-Regale-Uebersicht.svg)

Die [Übersichtszeichnung](KLT-Regale-Uebersicht.svg) gehört zum Vorentwurf. Bei Änderungen an Korpusmaßen, Fachaufteilung oder Zwischenböden das Zeichenmodell und die SVG gemeinsam aktualisieren. Neu erzeugen: `python3 Planung/KLT/klt_uebersicht.py`.

## Gemeinsamer Entwurf und örtliche Abweichungen

Die gemeinsame Bauweise wird hier gepflegt: offene Holzrahmen, gleiche Fachteilung und Bedienung, herausnehmbare Zwischenböden, gleiche Oberkante und möglichst derselbe Aufbau auf Rollen. Die [projektweite Fertigungsvorgabe](../../README.md#fertigungsvorgabe) gilt für jedes Regal. Beim nächsten Regal zuerst diese Bauweise übernehmen und nur die abweichenden Maße, örtlichen Hindernisse und daraus begründeten Änderungen ergänzen.

| Regal | Wo die örtlichen Prüfungen stehen |
|---|---|
| Breit und flach (C3) | [Rahmen](C3/KLT-C3-Rahmen.md) · [Rollender Unterbau](C3/KLT-C3-Grundrahmen.md) · [Rollen-Direktverschraubung](C3/KLT-C3-Rollenbefestigung.md) · [Stellplatz und Waschküchentür](C3/KLT-C3-Fahrwerk.md) |
| Schmal und tief (C4) | [C4-Auflagewinkel](C4/KLT-Auflager-Befestigung.md) · [Stellplatz und noch offene Maße](#außenmaße-und-mögliche-stellplätze) |

Die Prüfschritte wiederverwenden, aber die Ergebnisse nicht ungeprüft übertragen: Kistenpassung und Zugriff, Rahmen und Lastweg, Aufstände und Kippsicherheit sowie Park- und Fahrumriss sind für das jeweilige Regal zu bestätigen. Unterschiedliche Auflagen für den Zwischenboden sind derzeit Prüfentwürfe, keine fertigungstechnische Festlegung.

## Fachhöhe und Zwischenboden

**Jedes Hauptfach erhält mindestens 440 mm lichte Höhe.** Die geforderten 80 mm über dem 280-mm-KLT sind ein Mindestmaß. Ein Fach mit genau 360 mm lichter Höhe lässt sich nicht wie gewünscht unterteilen: Zwei Ebenen brauchen zusammen bereits `2 × (147 + 50) = 394 mm`, noch ohne Zwischenboden.

| Nutzung eines Hauptfachs | Anordnung | Lichte Höhe je Ebene | Freiraum über dem KLT |
|---|---|---:|---:|
| Ohne Zwischenboden | Zwei 280-mm-KLTs nebeneinander | mindestens 440 mm | mindestens 160 mm |
| Mit Zwischenboden | Je zwei 147-mm-KLTs unten und oben | Ziel: 197 mm unter Gebrauchslast | Ziel: 50 mm |

Die zusätzlichen 10 mm Fachhöhe gegenüber einem 430-mm-Fach schaffen Platz für einen dickeren [Sperrholz-Zwischenboden ohne Stahlrohre](KLT-Zwischenboden.md). Seine leicht erhöhte Lage berücksichtigt die Durchbiegung nach unten. Ein leichtes Unterschreiten des Zielmaßes ist laut Nutzerangabe akzeptabel. Ein niedrigeres Grenzmaß ist nicht festgelegt. Entscheidend bleibt, dass sich jeder KLT auch an der engsten Stelle unter Last gut greifen und einzeln herausziehen lässt.

Die Zwischenböden sind von vorne herausnehmbar. Bei C3 blockieren die Vorderpfosten gerades Herausziehen der flach aufgelegten Platte. Eine Sicherung gegen Abheben ist nicht vorgesehen. Ein Mittelpfosten oder eine feste Trennwand an der Front ist nicht vorgesehen. Jeder KLT soll einzeln nach vorne ausziehbar sein. Die Rechnung nimmt für beide KLT-Höhen je 600 × 400 mm Grundmaß an. Vor der Detailplanung den Griffzugang an zwei nebeneinanderstehenden KLTs einschließlich Deckeln und eventueller Überstände prüfen.

## Außenmaße und mögliche Stellplätze

| Stellplatz | Regal | Vergleich B × T × H auf Rollen | KLT je Platz B × T | Lichtes Nennmaß B × T | Lichte Breite für das Sollspiel |
|---|---|---:|---:|---:|---:|
| C3 | Breit und flach | 1278 × 440 × 1713 mm | 600 × 400 mm | 1218 × 428 mm | 1215 bis 1221 mm |
| C4 | Schmal und tief | 878 × 640 × 1713 mm | 400 × 600 mm | 818 × 628 mm | 815 bis 821 mm |

**Je 5 bis 7 mm Spiel links, zwischen den KLTs und rechts.** Beide KLTs teilen sich die mittlere Fuge. Die Nennmaße rechnen mit drei Fugen zu je 6 mm und 30 mm breiten Rahmenpfosten je Seite. Hinten bleiben 12 mm der Rahmentiefe für das Rückkreuz reserviert. Der [Rücksprung der hinteren Pfosten](KLT-Rahmen-Aussteifung.md#hintere-eckverbindung) schafft Platz für das Rückkreuz innerhalb dieser Zone. Ohne Trennsteg verteilen sich die Fugen je nach Position der KLTs. Die lichte Breite gilt auch an Pfosten, Riegeln und Beschlägen entlang des Einschubs. Vor der Fertigung beide KLT-Höhen an ihrer jeweils breitesten Stelle einschließlich aller Überstände messen.

Laut [Aufmaß](../../Aufmass/Messpunkte.md#c-endgültiger-stellplatz-nach-dem-austausch-r06) bleiben auf C3 in der Breite 22 mm und in der Tiefe 60 mm außerhalb des Holzrahmens. Auf C4 ist laut Nutzerangabe auch eine Gesamtbreite über 868 mm möglich. Eine lichte Grenzbreite für C4 ist noch nicht festgelegt. Für die Stellplatzprüfung zählen auch die Beschläge und die Schwenkhüllen der Rollen. Für seitliche Beschläge sind je Seite vorläufig 7 mm vorgesehen. Daraus ergeben sich Umrisse von 1292 × 440 mm für C3 und 892 × 640 mm für C4.

Das [Rastermodell](../transportmodell.py) findet für beide Grundrisse mit dem gezeichneten Beschlagüberstand Wege durch Kurve A und die drei angesetzten Varianten von Kurve B. Das Modell nutzt die Messpunkte A1 bis A4 und B1 bis B4. Es setzt 820 mm breite Türöffnungen mit geraden Ausläufen an und rechnet mit 20 mm Verschiebeschritten, 5° Drehschritten und 15 mm Aufschlag je Seite. Für den nicht festgelegten Abstand von D2 zur Wand auf der Seite von D3 setzt es 0, 150 und 400 mm an. Es prüft nur die Grundrisse in den einzelnen Kurven, nicht den zusammenhängenden Fahrweg oder die Stellung geöffneter Türblätter. Montage und Zugriff in C3 sowie Ausfahrt über Gitter und D1-Rampe sind separat zu prüfen. Für C4 bleiben der Auszug der 600 mm tief eingeschobenen KLTs und der Wartungszugang am Speicher zu prüfen.

## Facheinteilung über dem Boden

**Beide Regale sollen auf Rollen stehen und auf ebenem Boden oben bündig abschließen.** Für beide ist derselbe Grundaufbau vorgesehen: zwei Längsholme unter den Pfosten, zwei Querriegel für die Rollen und die unterste Ablage direkt auf dem Grundrahmen. In der Übersicht ergeben 175 mm Rollenbauhöhe, 60 mm Grundrahmen und 18 mm Ablageplatte zusammen 253 mm bis zur ersten Ablage. Darüber bleiben die lichten Fachhöhen unverändert. So ergeben sich im gemeinsamen Höhenvergleich 1713 mm bis zur Kopfplatte. Diese Höhen sind noch keine Fertigungsmaße.

Die Rollenlage und die Anschlüsse werden [zuerst für C3](C3/KLT-C3-Grundrahmen.md) ausgearbeitet. Breite und Tiefe des Grundrahmens passen zum jeweiligen Regal. Die C3-Rolleneinrückung sowie die Gitter- und Rohrprüfung gelten nicht für C4. Rollenmodell, Rollenposition und Freigang von C4 bleiben offen. Bei abweichender Rollenbauhöhe ist der Unterbau so abzustimmen, dass die Oberkanten auf gleicher Höhe bleiben. Für C3 gilt die [Fertigungsvorgabe aus Issue #4](C3/KLT-C3-Grundrahmen.md#fertigungsvorgabe): nur Holzarbeiten und fertig kaufbare Teile, keine Schweißarbeiten oder Metallsonderanfertigungen.

| Ebene von unten | Ablageoberkante über Boden | Lichte Fachhöhe |
|---:|---:|---:|
| 1 | 253 mm | 440 mm |
| 2 | 753 mm | 440 mm |
| 3 | 1253 mm | 442 mm |

Jedes Regal fasst sechs hohe oder bei vollständiger Unterteilung zwölf niedrige KLTs. Die Zwischenböden lassen sich auch nur in einzelnen Fächern einsetzen.

## Offener Rahmen und Last

Der Prüfentwurf setzt je Regal vier Holzpfosten von **30 × 45 mm** voraus, mit der 30-mm-Seite quer zum Einschub. Feste Fachböden tragen auf Riegeln ab. Seitliche Längsriegel verbinden die vorderen und hinteren Pfosten. Bei C3 tragen sie den [ausgeklinkten Zwischenboden direkt](KLT-Zwischenboden.md#c3-direkte-holzauflage). Bei C4 bleibt die Winkelauflage der Prüfentwurf. Beide Riegel bleiben außerhalb der erforderlichen lichten Breite. Der [C3-Rahmenplan mit vorläufiger Stückliste](C3/KLT-C3-Rahmen.md) zeigt die Riegel und Anschlüsse über die ganze Pfostenhöhe. Die Anschlussnachweise bleiben offen.

Schmale [Diagonalkreuze aus flachen Zugbändern](KLT-Rahmen-Aussteifung.md) versteifen die Rückseite und beide Seitenebenen. Die Front bleibt frei. Die kurze Seitenebene des breiten Regals bestimmt den Anschlussvergleich. Das [Rückkreuz dient im Entwurf zugleich als hinterer KLT-Anschlag](KLT-Rahmen-Aussteifung.md#rückkreuz-als-klt-anschlag). Separate Leisten entfallen. Für eine mobile Ausführung sind außerdem Sicherungen gegen seitliches und vorderes Herausrutschen zu prüfen.

Beim breiten Regal muss der [herausnehmbare Zwischenboden](KLT-Zwischenboden.md) die lichte Breite ohne Pfosten in der Bedienfront überspannen. Ein zusätzliches Auflager darf den Einschub nicht versperren.

Für die festen Ablagen bleiben **30 kg Zuladung** aus dem [Aufmaß R02](../../Aufmass/Messpunkte.md#b06-bestandregal-rohre-speicher-und-gitter) angesetzt. Für die herausnehmbaren Zwischenböden gelten laut Nutzerangabe **20 kg Zuladung**. Je Ebene zählt die Summe beider beladenen KLTs. Ein unterteiltes Hauptfach hat damit **50 kg angesetzte Zuladung** zuzüglich Eigengewicht der Böden. Rahmen, Auflager und Unterbau müssen beide Ebenen gleichzeitig sowie einseitige Beladung abdecken. Die Werte sind keine freigegebene Fach- oder Gesamtlast. Bei einer mobilen Ausführung sind Kippsicherheit, Rollen und Ladungssicherung gesondert zu prüfen.

## Was vor dem Bau zu prüfen bleibt

| Offener Punkt | Wo die Entscheidung vorbereitet ist |
|---|---|
| Lichte Breite auf C4, tatsächlicher Gesamtumriss und Ausfahrt | [Stellplätze und Transportweg](#außenmaße-und-mögliche-stellplätze) |
| Passung, Griffraum und Durchbiegung unter Last mit tatsächlichen KLTs | [C3-Zwischenboden](KLT-Zwischenboden.md#c3-direkte-holzauflage) · [C4-Zwischenboden](KLT-Zwischenboden.md#c4-winkelauflage) |
| Anschluss der Längsriegel und Befestigung der C4-Winkel | [Direkte Holzauflage für C3](KLT-Zwischenboden.md#c3-direkte-holzauflage) · [Winkelauflage als Prüfoption für C4](C4/KLT-Auflager-Befestigung.md) |
| Steifigkeit der festen Ablagen und Anschlusshöhen in C3 | [C3-Rahmenplan](C3/KLT-C3-Rahmen.md#entscheidung-vor-der-fertigung) |
| Rahmenknoten, Zugbänder und Lastweg in den Unterbau | [Unterer C3-Eckanschluss](C3/KLT-C3-Fussknoten.md) · [Anschlussprüfung der Aussteifung](KLT-Rahmen-Aussteifung.md#lastweg-und-anschlussprüfung) |
| Fahrwerk, Kippsicherheit und Ladungssicherung | [C3-Grundrahmen und Gitterquerung](C3/KLT-C3-Grundrahmen.md) · [C3-Rollen-Direktverschraubung](C3/KLT-C3-Rollenbefestigung.md) · [C3-Fahrwerksvergleich an D1](C3/KLT-C3-Fahrwerk.md) · [Rohr und Kabelschacht](C3/KLT-C3-Rahmen.md#anforderungen-an-den-rollenden-unterbau) · [C3-Lastfälle und Sperren](C3/KLT-C3-Lastfaelle.md) |
