# Vorentwurf für zwei mobile Regale

Das breite, flache Modul **M1** nimmt den großen Behälter auf der hinteren Stellfläche **C3** auf. Die Fläche davor bleibt frei für Zugang und Ausfahrt. **M3** nutzt den Platz rechts vom Wasserspeicher. Der Vorentwurf legt Außenmaße für die weitere Prüfung fest. Er ist keine Baufreigabe.

[Entwurfsblatt als PDF](Vorentwurf.pdf) · [DXF R12 für CAD](Vorentwurf.dxf) · [SVG-Vorschau](Vorentwurf.svg) · [Fahrwerk und Bodenfreiheit](Fahrwerk.md) · [Multiplex-Bodenplatte](Bodenplatte-und-Rollen.md) · [Rollenauswahl und Stückliste](Rollenauswahl.md) · [Geprüfte Herstellerartikel](Rollenmarkt.md) · [Holzunterrahmen als Vergleich](Unterrahmen-M1.md) · [Aufmaß](../../Messpunkte/Messpunkte.md)

[Korpus und Anschlussprüfung](Korpus-Pruefentscheidung.md) · [Material- und Kostenvergleich](Kostenvergleich.md) · [Prüfblatt für D1 und Gitterkontakt von M1](D1-und-Gitter-Pruefblatt.md)

Der [separate Vorentwurf für zwei KLT-Regale](../KLT/KLT-Regal.md) prüft C3 und C4 als mögliche Stellplätze anstelle von M1 und M3.

## Aufteilung und Außenmaße

Alle Außenmaße in mm, Breite × Tiefe × Höhe. Die Höhe schließt Rollen und deren Befestigung ein. Rollen, Bremshebel und Griffe dürfen beim Verfahren nicht über den geprüften Umriss hinausragen. Die Lage der Flächen zueinander ist im Entwurfsblatt schematisch. Beide Regale sind mit 1700 mm Gesamthöhe als Prüfmaß angesetzt. Die Höhen sind weder ermittelte Höchstmaße noch zur Fertigung freigegeben.

| Modul | Stellfläche | Außenmaß (Entwurf) | Nutzung und Platzbedarf |
|---|---|---|---|
| M1, Behälterregal | C3, links hinter der vorderen Fläche | 1020 × 460 × 1700 | Behälter quer in ein tief liegendes Fach. Auf C3 bleiben in der Tiefe insgesamt 40 mm außerhalb des Modulrahmens. Zugang von vorne über die freie Fläche C1/C2. Offene Plattenwangen. Tragende Multiplex-Bodenplatte wie bei M3. Auslegungsfall 120 kg brutto im Stand. |
| M3, Vorratsregal | C4, rechts vom Speicher | 650 × 550 × 1700 | Tieferes Regal mit Bedienung vom Gang. Über C4 ragen weder Rohr noch Wärmepumpengerät in den Stellplatz. Prüfvariante: [vier kompakte Rollen für festen Boden](Rollenmarkt.md#m3-auf-festem-boden). Die Wartungsfläche bleibt bei der Aufstellung zu berücksichtigen. |

Für M1 ist eine lichte Öffnung von **980 × 425 × 455 mm** (Breite × Tiefe × Höhe) das Entwurfsziel. Gegenüber dem Behälter bleiben nominell insgesamt 30 mm in der Breite, 25 mm in der Tiefe und 25 mm in der Höhe. Das ist eine Passmaßprüfung. Die Lage der Griffe, der Auszug vor der Fachöffnung und der Platz für die Hände sind noch nicht überprüft. Versteifungen und Vorderkanten dürfen die lichte Öffnung nicht verkleinern. Die Fachaufteilungen für [M1](#m1-korpus-und-zuschnitte) und [M3](#m3-korpus-und-zuschnitte) sind als Prüfentwurf bemaßt.

M3 wird bei Wartung der rechten Seite vollständig entfernt. Beide Regale bleiben im geparkten Zustand von vorne erreichbar. Die Parkpositionen müssen den Zugang zu Absperrungen und elektrischen Trennstellen freihalten.

## Rechnerische Vorprüfung des Transports

Das [Rastermodell](../transportmodell.py) prüft nur die Grundrisse. Es nutzt die gemessene Geometrie **A1 bis A4** für die erste Kurve und die bekannten Eckmaße **B1 bis B4** für die zweite Kurve. Im Modell sind die Öffnungen 820 mm breit. Die Türen und Flure sind als gerade Wandkanten mit freien Ausläufen dargestellt. Der Abstand zwischen D2 und der Wand auf der Seite von D3 ist in B nicht festgelegt. Dafür wurden drei angenommene Abstände geprüft.

| Modellprüfung | M1 | M3 |
|---|---|---|
| Kurve A, Rechteck 930 × 1085 mm mit Türversatz | Weg gefunden | Weg gefunden |
| Kurve B, 1000 mm Tiefe, je 0, 150 und 400 mm angenommener Abstand von D2 zur Wand auf der Seite von D3 | Weg in allen drei Modellen gefunden | Weg in allen drei Modellen gefunden |

Der Rechenlauf verwendet 20 mm Verschiebeschritte, 5° Drehschritte und einen Aufschlag von 15 mm je Modulseite. Bei jedem Schritt prüft er auch die Zwischenposition. Ein gefundener Weg ist geometrisch in beiden Richtungen nutzbar. Der zurückversetzte Heizkörper ragt nicht in den Fahrweg. Das Modell prüft weder die Lage der geöffneten Türblätter noch den zusammenhängenden Weg zwischen den Kurven. Die **tatsächliche Durchfahrt ist damit nicht bestätigt**. M1 muss beim Wenden die Türöffnung mitnutzen: Sein Grundriss hat eine Diagonale von rund 1119 mm. Es lässt sich im modellierten Treppenhausrechteck nicht vollständig innerhalb der Wände um 90° drehen.

### Kurze Rampe an der Waschküche

Bei 60 mm Höhenversatz entsprechen **200 bis 250 mm waagerechter Rampenlauf einer Steigung von 30 bis 24 %**. Der Entwurf setzt voraus, dass jedes Modul gerade in seiner Längsrichtung über die Rampe fährt und erst auf dem ebenen Boden dreht. Der Radstand ist dann größer als die Rampentiefe: Die beiden Radachsen können höchstens 60 mm Höhenunterschied haben. Das Regal übernimmt daher bei dieser Fahrweise nicht die volle Neigung der Rampe.

Für die erste Kurve bleibt **M1 der kritische Fall**. Mit den hinteren Radaufstandspunkten 60 mm von der hinteren Kante entfernt kann es bei der geraden Auffahrt nicht alle Räder auf den Flurboden bringen. Der 1020 mm lange Rahmen erreicht die 930 mm entfernte Wand zuerst. Eine Variante mit **hinteren Radaufstandspunkten 260 mm innerhalb der Kante** findet im [erweiterten Modell](hoehenpruefung.py) einen Drehweg zu D2, ohne dass ein Rad wieder auf die Rampe zurückfährt. Das ist eine Prüfvariante und kein Montagemaß. Die Einrückung bezieht sich auf den Bodenkontakt der Räder, nicht auf die Befestigungsplatte. Beim Rückweg ist derselbe Fahrweg umgekehrt zu nutzen.

| Modul | Radstand längs im Modell | Höhenbedarf bei gerader Rampenfahrt | Ergebnis für die anschließende Kurve A |
|---|---:|---:|---|
| M1 mit eingerückten hinteren Rädern | 700 mm | 1872 mm | Rasterweg gefunden |
| M3 | 530 mm | 1853 mm | Rasterweg gefunden |

Im Höhenbedarf stecken konservativ 60 mm Zuschlag für den Niveauwechsel und 30 mm Planungsreserve. Die erfassten 1965 mm gelten an **D3**. Für **D1** wird laut Nutzerangabe dieselbe lichte Höhe gemeldet; der Bodenbezug ist nicht eindeutig angegeben. Das ist eine Nutzerangabe, kein eindeutig zugeordnetes Aufmaß; beide Bezugsfälle stehen im [D1-Prüfblatt](D1-und-Gitter-Pruefblatt.md#freigang-an-d1). Falls M1 entgegen der Modellannahme die volle Rampenneigung annimmt, steigt der rechnerische Bedarf auf 2005 mm bei 250 mm Rampenlauf bzw. 2040 mm bei 200 mm. Dieser Vergleich ist kein Ergebnis für eine Kurvenfahrt auf der Rampe. Die [Lasten auf der Rampe und ihrer Sicherung](Fahrwerk.md#lasten-auf-der-rampe-und-sicherung-an-d1) sind getrennt von der Haltekraft am Regal zu prüfen.

### Statische Kipprechnung und offene Prüfungen

Die Rechnung für gerade Fahrt nimmt bei beiden Regalen Schwerpunktlagen bis 900 mm Höhe und bis zu 40 mm außermittig an. Seitlich und vorn sind 60 mm Einrückung bis zum Radaufstandspunkt angesetzt. An der Hinterkante gilt bei M1 die oben gezeigte Prüfvariante, bei M3 ebenfalls 60 mm. Damit ergeben sich im vereinfachten Modell rund 130 mm Abstand zur nächsten Kippkante bei M1 und 123 mm bei M3. Für die einzelnen Rollenkandidaten gelten die Ergebnisse des [Modells mit wandernden Radaufstandspunkten](Rollenauswahl.md#geometrie-der-prüfkandidaten).

Diese Zahlen gelten nur für eine ruhende Last bei Kontakt aller Räder. Die kurze Rampe stellt höhere Anforderungen an die Beherrschbarkeit beim Schieben, Bremsen und Überfahren der Kanten. Die [Bodenfreiheitsrechnung mit den Rollenkandidaten](Fahrwerk.md#bodenfreiheit-an-der-kurzen-rampe) spricht für 250 mm waagerechten Lauf, sofern die Rampe bündig angeschlossen werden kann. Die Freiräume bei Schrägfahrt, die Rampenbefestigung, die Tragfähigkeit und die tatsächliche Radauflage bleiben zu prüfen. Die Modellwerte sind keine Freigabe für einen beladenen Transport.

## Zwei Holzvarianten und Kostenrahmen

Die beiden Varianten betreffen den Regalaufbau oberhalb der Multiplex-Bodenplatten. Die Außenmaße bleiben gleich, das Holz bleibt unbehandelt. Der [Material- und Kostenvergleich](Kostenvergleich.md) rechnet beide Regale je Holzvariante zusammen. Er vergleicht nach Nettofläche abgerechnete Zuschnitte mit dem Einkauf ganzer Platten und kennzeichnet nicht bestätigte Preise als Budgetannahmen.

Bei A bilden Holzrahmen und verstärkte Fachböden die Tragstruktur. M1 erhält an der Behälteröffnung schmale Plattenwangen, damit dort keine breiten Vorderpfosten den Einschub versperren. Bei B tragen Plattenwangen die Fachböden. M3 erhält im unteren Bereich eine Unterbrechung für den tiefen Griff. Die [Anschlussprüfung](#fachbodenauflager-und-aussteifung) trennt die Aussteifung über die Rückseite von der Aussteifung in den beiden Seitenebenen. Für die Materialauswahl zählen das tatsächliche Eigengewicht, der Lastnachweis und die Befestigung der Rollen. Der Kostenvergleich ersetzt keinen dieser Nachweise.

## M1: Korpus und Zuschnitte

Das [Prüfblatt als PDF](M1-Korpus.pdf) und der [DXF R12](M1-Korpus.dxf) zeigen für beide Varianten ein unteres Behälterfach mit **984 × 448 × 460 mm lichten Nennmaßen**. Zum Entwurfsziel bleiben damit **4 mm in der Breite**, 23 mm in der Tiefe und 5 mm in der Höhe. Die Breitenreserve von 4 mm gilt insgesamt für beide Seiten. Beschläge, Verzug oder vorstehende Leisten dürfen sie nicht aufbrauchen. Der Behälter steht direkt auf der tragenden Bodenplatte. Der niedrigste Träger des ersten erhöhten Fachbodens beginnt 460 mm über deren Oberseite.

| Gemeinsame Korpusmaße | Nennmaß |
|---|---:|
| Oberkanten der drei erhöhten Fachböden über der Bodenplatte | 538 / 870 / 1202 mm |
| Freie Höhe über den ersten beiden erhöhten Böden bis zum nächsten Träger | je 254 mm |
| Höhe über dem dritten erhöhten Boden bis unter die Kopfplatte | 345 mm nominal, ohne örtliches Rückwandband |
| Holzbauhöhe über der Bodenplatte | 1565 mm bei nominal 30 mm Bodenplatte und 105 mm Rollenbauhöhe |

Bei A liegen die 18-mm-Seitenstiele flach in der Seitenebene. Die Seitenriegel verbinden sie auf Höhe der Fachbodenträger. Bei B übernehmen 18-mm-Plattenwangen diese Aufgabe. Die 12-mm-Rückwandbänder liegen bündig an der Hinterkante. Der untere Streifen beginnt auf der Bodenplatte, der obere endet an der Unterseite der Kopfplatte. Die [Zuschnittliste je Variante](M1-Zuschnitte.csv) enthält rechteckige Holz-Prüfzuschnitte ohne Sägefugen oder Randbeschnitt. Die Seitenhöhe folgt beim Ablängen der tatsächlichen Dicke von Boden- und Kopfplatte. Die Befestigungen der Träger, die Anschlüsse der Seitenriegel und die Aussteifung durch die Rückwandbänder sind noch nicht bemessen. Sie dürfen seitlich oder nach unten nicht in die Behälteröffnung hineinragen.

Die [Vorprüfung der drei erhöhten Fachböden](korpus_m1.py) setzt vorne und hinten je einen **30 × 60 mm** großen Längsträger mit 60 mm senkrechter Höhe an. Mit 30 kg mittiger Einzellast auf nur einem Träger und seinem Anteil am Eigengewicht ergeben sich **4,25 N/mm²** Biegespannung und **1,16 mm** Durchbiegung bei angenommenen 10 000 N/mm² Elastizitätsmodul. Ein eigener Quercheck mit 30 kg auf einem 100 mm breiten Streifen der 18-mm-Platte ergibt **5,74 N/mm²** und **1,55 mm** bei angenommenen 6000 N/mm². Die wirksame Streifenbreite, die tatsächlichen Materialkennwerte und die Auflageranschlüsse sind nicht bestätigt. Kleinere Kontaktflächen, Verformung der Anschlüsse und die Last beim Verfahren sind nicht abgedeckt. Daraus folgt keine Freigabe für 30 kg je Fachboden.

Die Holzmasse einschließlich Bodenplatte beträgt im Modell **46,27 kg für A** und **56,28 kg für B**, jeweils ohne Rollen und Verbindungsmittel. Damit spart A rund **10 kg** Holzmasse. Die Dichten und Einzelbeiträge stehen im [Rechenmodell](korpus_m1.py) und in der [Zuschnittliste](M1-Zuschnitte.csv). Die 120 kg im Stand schließen Eigengewicht, Fahrwerk und gesamte Beladung ein. Die 30 kg je Fachboden lassen sich daher nicht gleichzeitig für alle Ebenen ausschöpfen.

## M3: Korpus und Zuschnitte

Das [Prüfblatt als PDF](M3-Korpus.pdf) und der [DXF R12](M3-Korpus.dxf) zeigen drei erhöhte Fachböden über der tragenden Bodenplatte. Ihre Oberkanten liegen **690, 1005 und 1320 mm** über dem Boden. Der erste Träger beginnt bei 612 mm und bleibt damit **17 mm über dem Grifffeld**. Ladung auf der Bodenplatte darf den seitlichen Handraum weiterhin nicht verstellen.

| Holzvariante | Erhöhte Fachböden, Breite × Tiefe | Modellierte Holzmasse mit Bodenplatte | Obergrenze für Zuladung bei 80 kg brutto, noch ohne Abzug für Rollen und Beschläge |
|---|---:|---:|---:|
| A, Rahmen mit 44-mm-Eckpfosten | 562 × 538 mm | 36,27 kg | 43,73 kg |
| B, 18-mm-Plattenwangen mit geteilten Füllfeldern | 614 × 538 mm | 47,31 kg | 32,69 kg |

Die [Zuschnittliste](M3-Zuschnitte.csv) enthält rechteckige Holz-Prüfzuschnitte für beide Varianten. A hat seitliche Riegel zwischen den Eckpfosten. Bei B verbinden rechteckige Füllfelder die durchlaufenden Wangenstreifen ober- und unterhalb der Grifföffnung. Beide Varianten sehen Rückwandbänder zur Aussteifung vor. Verbindungen, Zusatzverstärkungen und die Seitenhöhe nach Ist-Dicke der Grundplatte sind noch festzulegen. Die Obergrenzen in der Tabelle sind daher keine zulässigen Zuladungen.

Das [Rechenmodell](korpus_m3.py) legt 30 kg als mittige Einzellast an. Beim stärker beanspruchten Längsträger in B ergeben sich **2,61 N/mm²** Biegespannung und **0,28 mm** Durchbiegung. Der separate Quercheck der 18-mm-Platte ergibt bei 100 mm angenommener Streifenbreite **6,99 N/mm²** und **2,79 mm**. Die Rechnung verwendet dieselben angenommenen Elastizitätsmodule wie für M1. Der Quercheck hängt von der Lastverteilung in der Platte ab. Werkstoffwerte, Auflager und Anschlüsse sind noch zu bestätigen. Die 30 kg je Fach sind keine Freigabe und dürfen nicht mit dem Gesamtbudget im Stand oder der zulässigen Transportmasse gleichgesetzt werden.

## Fachbodenauflager und Aussteifung

**Ein Trägeranschluss muss im Vorvergleich bis zu rund 0,31 kN vertikal weiterleiten.** Steht ein schwerer Gegenstand nahe am Ende eines einzelnen Trägers, kommt fast die gesamte Fachlast auf dieses Auflager. Die Werte aus der [Anschlussrechnung](korpusanschluss.py) gelten je Auflager für 30 kg Einzellast auf einem Träger zuzüglich dessen Eigenlast und der halben Fachbodeneigenlast. Sie enthalten weder Lastbeiwerte noch Fahrstöße.

| Modul und Variante | Last mittig | Last bei 10 % der Spannweite vom Auflager | Grenzfall direkt am Auflager |
|---|---:|---:|---:|
| M1 A und B | 164 N | 282 N | 311 N |
| M3 A | 158 N | 276 N | 305 N |
| M3 B | 159 N | 277 N | 306 N |

Der Lastweg führt vom Fachboden über die zwei Längsträger in die Seitenstiele (M1 A), die Eckpfosten (M3 A) beziehungsweise die Wangen (B) und von dort in die tragende Bodenplatte. Die Trägerenden liegen in der Draufsicht im Bereich der durchlaufenden Randbauteile. Die Seitenriegel allein ersetzen das Trägerauflager nicht. Bei M1 muss der Anschluss des ersten Trägers die lichte Behälteröffnung freihalten. Eine untergehängte Auflagerleiste oder hervorstehende Befestigung im Einschubbereich passt nicht zum Entwurf. Schrauben ins Trägerhirnholz sind ohne produktspezifischen Nachweis kein festgelegtes Auflagerdetail.

**Die beiden Rückwandbänder ergeben noch keinen nachgewiesenen Lastweg über die ganze Korpusrückseite.** Dazwischen bleibt ein offenes Feld; ohne ausreichend steife Anschlüsse kann sich der Korpus seitlich verformen. Eine durchgehende, am Rand angeschlossene 12-mm-Rückwand ist ein Vergleichskandidat. Sie ersetzt die beiden Bänder in derselben hinteren Ebene und hält die vordere Öffnung frei, sofern die Anschlüsse bündig bleiben.

| Modul und Variante | Holzmehrmasse durch durchgehende Rückwand | Idealisierte Zug- und Druckkraft an den Seitenrändern |
|---|---:|---:|
| M1 A und B | 7,88 kg | je 252 N |
| M3 A | 4,71 kg | je 431 N |
| M3 B | 5,15 kg | je 395 N |

Die Randkraft ergibt sich aus dem Moment einer angenommenen **160-N-Querkraft am oberen Korpusrand**, geteilt durch die volle Rückwandbreite als rechnerischen Hebelarm. Ein kleinerer wirksamer Abstand erhöht die Kraft. Der Fall zeigt, warum M3 bei gleicher Querkraft höhere Randkräfte als M1 hat; er liefert weder eine zulässige Querkraft noch Schraubenabstände. Die Mehrmasse verringert bei gleicher Bruttomasse das Zuladungsbudget. Zeichnungen, Zuschnittlisten und Kosten bleiben beim Bandentwurf.

Eine Rückwand wirkt in ihrer eigenen Ebene. Sie ersetzt nicht die Aussteifung in Tiefenrichtung oder den Anschluss des M3-Griffs. Bei M3 B brauchen besonders die Fugen zwischen Wangenstreifen und Füllfeldern einen durchgehenden Lastweg; zusätzliche Teile dürfen den Handraum nicht verstellen. Für die Anschlusswahl fehlen die Materialkennwerte, Verbindungsmittel mit passenden Randabständen und Nachweise für die Trägerenden sowie für Kopf- und Bodenanschlüsse.

### Prüfvariante mit Auflagerklötzen

**Zwölf kleine Holzklötze je Modul schaffen eine direkte Auflage für die Träger, kosten aber seitlich Fachhöhe.** Der [Geometrie- und Kräftevergleich](korpusanschluss.py) setzt je Trägerende einen rechteckigen Klotz von **60 mm Höhe × 36 mm Tiefe × 24 mm Vorsprung** an. Der Klotz liegt am durchlaufenden Stiel, Pfosten oder Wangenstreifen. Der 30 mm tiefe Träger liegt mit seinem Ende darauf; seine Oberseite bleibt ohne Beschlag. Am hinteren Eckpfosten von M3 A sitzt der Klotz in der Draufsicht 4 mm weiter hinten: Seine Hinterkante liegt 4 mm hinter der Trägerhinterkante. So bleibt er vollständig am Pfosten und deckt trotzdem die gesamte Trägertiefe ab. Die Klötze bringen im Holzmodell insgesamt rund 0,30 kg Mehrmasse je Modul.

Damit die tiefsten Klötze nicht unter die bisherige Trägerkante ragen, steigen die drei Fachböden um **60, 40 und 20 mm**. Die Staffelung verteilt den Verlust an Höhe auf die oberen Fächer. Nur im Eckbereich mit Klotz gelten die kleineren Durchgangshöhen; ein durchgehend breiter Gegenstand muss auch dort passen.

| Nennmaß der Prüfvariante | M1 | M3 |
|---|---:|---:|
| Fachoberkanten | 598 / 910 / 1222 mm über Bodenplatte | 750 / 1045 / 1340 mm über ebenem Boden |
| Unterkante des tiefsten Klotzes | 460 mm über Bodenplatte | 612 mm über ebenem Boden |
| Freie Höhe über Fachboden 1 und 2 bis zum nächsten Träger | je 234 mm | je 217 mm |
| Freie Höhe über Fachboden 1 und 2 örtlich bis zum nächsten Klotz | je 174 mm | je 157 mm |

Bei M1 bleibt die nominale Behälteröffnung unverändert, bei M3 liegen die tiefsten Klötze weiterhin 17 mm über dem Grifffeld. Voraussetzung ist, dass auch die Befestigung nicht nach unten oder über den äußeren Korpusumriss hervorsteht. Für M1 A müssen bei diesem Entwurf auch die Seitenriegel an die neuen Trägerlagen angepasst werden. Die Zeichnungen zeigen weiterhin die ursprünglichen Fachhöhen.

Bei 311 N Auflagerreaktion und voller rechnerischer Auflage von 30 × 24 mm beträgt die mittlere Pressung **0,43 N/mm²**. In einem einfachen Anschlussmodell mit zwei übereinanderliegenden Schrauben im Abstand von 32 mm entfallen bei gleichmäßigem Schubanteil je rund **156 N** auf beide Schrauben. Die obere Befestigung wird durch den Vorsprung zusätzlich auf Zug beansprucht: rechnerisch **117 N** bei mittiger Klotzauflage oder **233 N**, wenn die Kraft an der Außenkante angreift. Das Modell setzt für den Zug und die Gegenpressung einen Hebelarm von 32 mm an. Ein kleinerer tatsächlicher Hebelarm oder ungleiche Schraubensteifigkeiten können die Beanspruchung erhöhen. Der Vergleich ist kein Bohrbild, kein Nachweis für das Holz und keine Angabe einer zulässigen Schraubenlast.

Für die weitere Auswahl sind zwei Anschlussfälle getrennt zu prüfen: Schrauben in den **44-mm-Massivholzpfosten von M3 A** und Verbindungen durch die **18-mm-Sperrholzteile** der übrigen Varianten. Aus dem Massivholzfall darf keine Tragfähigkeit für die dünnen Plattenteile abgeleitet werden. In beiden Fällen müssen die Träger zusätzlich gegen Abheben und Verschieben gesichert sein. Wenn die örtlich geringere Fachhöhe nicht ausreicht, bietet der [flache Stahlwinkel](#prüfvariante-mit-flachem-stahlwinkel) mehr Platz. Für keinen Anschluss sind Bohrung oder Bestellung freigegeben.

### Prüfvariante mit flachem Stahlwinkel

**Ein flacher Winkel gewinnt gegenüber den Holzklötzen örtlich 69 mm Höhe in den Fächern 1 und 2 zurück.** Dafür zieht seine Befestigung stärker an der Seitenwand. Der [Rechenvergleich](korpusanschluss.py) setzt einen Winkel ohne Versteifungsrippe mit **45 mm aufstehendem Schenkel, 30 mm Auflagerschenkel, 30 mm Breite und 4 mm Dicke** an. Das ist eine Prüfgeometrie, kein ausgewähltes Kaufteil. Der aufstehende Schenkel liegt zwischen Trägerende und Seitenwand, nicht im Raum unter dem Träger.

Eine 10-mm-Fuge je Trägerende lässt neben dem 4-mm-Winkelschenkel nominal 6 mm Raum für die innere Befestigung und den Biegeradius. Beide müssen in der Fuge bleiben, damit der Träger vollständig aufsitzt. Von den 30 mm Auflagertiefe greifen nominal 20 mm unter den Träger. Der Winkel wird vor dem Aufsetzen des Trägers an der Seitenwand befestigt. Eine eigene Sicherung hält den Träger gegen Abheben und Verschieben. Einschließlich dieser Sicherung dürfen Winkel und Befestigung unten zusammen höchstens **8 mm** auftragen. Bei 4 mm Stahl bleiben dafür 4 mm unter dem Auflagerschenkel. Die Oberseite des Fachbodens bleibt frei.

| Nennmaß der Winkelvariante | M1 A/B | M3 A | M3 B |
|---|---:|---:|---:|
| Trägerlänge mit Endfugen | 964 mm | 542 mm | 594 mm |
| Fachoberkanten ab Bodenplatte (M1) bzw. ebenem Boden (M3) | 546 / 875 / 1204 mm | 698 / 1010 / 1322 mm | 698 / 1010 / 1322 mm |
| Freie Höhe über Fachboden 1 und 2 bis zum nächsten Träger | je 251 mm | je 234 mm | je 234 mm |
| Freie Höhe über Fachboden 1 und 2 örtlich bis zum nächsten Beschlag | je 243 mm | je 226 mm | je 226 mm |

Die Fachböden selbst bleiben gleich breit. Weil der erste Träger um 8 mm angehoben wird, bleibt die tiefste Kante des Beschlags auf Höhe der bisherigen Trägerunterkante. Das hält die **460 mm lichte Behälterhöhe bei M1** und den **17-mm-Abstand zum Grifffeld bei M3** im Modell unverändert. Voraussetzung ist auch hier, dass außen kein Befestigungsteil über den Korpusumriss ragt.

Bei 311 N Auflagerreaktion ergibt sich für den 4-mm-Vollquerschnitt eine rechnerische Biegespannung von **78 bis 117 N/mm²** (Last mittig auf der Auflage bis an der Außenkante). Bei 3 mm Stahl steigt derselbe Wert auf **138 bis 207 N/mm²**. Der obere Befestigungspunkt erhält im Vergleich mit 32 mm Hebelarm **194 bis 292 N Zuganteil**, gegenüber 117 bis 233 N beim Holzklotz. Diese Werte enthalten weder Löcher noch Kerbwirkung am Winkelbogen, Vorspannung oder Fahrstöße. Sie eignen sich zum Vergleich, nicht zum Nachweis eines Stahlwinkels oder seiner Befestigung.

Für die Auswahl zählen daher nicht nur Dicke und Außenmaß: Benötigt werden die reale ebene Auflage nach Abzug des Biegeradius, die Lage der Befestigungslöcher und ein Nachweis für die Last in dieser Einbaurichtung. Besonders bei den 18-mm-Sperrholzteilen bleibt der bündige, ausreichend tragfähige Wandanschluss offen. Zeichnungen und Zuschnittlisten bleiben beim Grundentwurf.

Die [Prüfentscheidung für Auflager, Aussteifung und Griff](Korpus-Pruefentscheidung.md) bündelt die Fächermaße, die Anschlussfälle für Massivholz und Platten sowie die Ausschlusskriterien für die weitere Auswahl.

## Tiefer Kraftangriff am Korpus von M3

Das [Griffdetail als PDF](M3-Kraftangriff.pdf) zeigt einen innen liegenden Griff an den Stirnseiten quer zur 650-mm-Fahrrichtung von M3. Der Kraftangriff liegt im Entwurf mittig über die Regaltiefe und rund **500 mm über dem ebenen Boden**. Das hält die breite Bedienfront frei und vermeidet einen seitlichen Hebel durch einseitiges Ziehen. Die [Rampenlastrechnung](Fahrwerk.md#achsauflage-und-haltekraft-am-kurzen-übergang) begründet die tiefe Lage. Sie legt weder die endgültige Griffhöhe noch die Bedienposition fest.

| Holzvariante | Rechteckiger Griffholz-Prüfzuschnitt (Länge × Tiefe × Höhe) | Anschluss und freier Raum |
|---|---|---|
| A, Holzrahmen | 462 × 44 × 70 mm je Stirnseite | Zwischen die beiden 44-mm-Eckpfosten. Im Griffbereich keine Fachkante oder Querleiste unmittelbar hinter das Holz setzen. |
| B, Plattenwangen | 370 × 44 × 70 mm je Stirnseite | Zwischen 90 mm breite, durchlaufende Wangenstreifen. Obere und untere Füllfelder enden an der Grifföffnung; alle Wangenstücke bleiben rechteckige Zuschnitte. Die Anschlüsse brauchen eine lokale Aussteifung. |

In beiden Entwürfen liegt die äußere Griffholzfläche **8 mm innerhalb des Korpusumrisses**. Hinter dem Holz sind **50 mm** freier Raum vorgesehen. In der Höhe bleibt das Grifffeld von **405 bis 595 mm** offen; ober- und unterhalb des Griffholzes bleiben je 60 mm Platz. Das sind Einbauräume für die weitere Prüfung, keine bestätigten Handmaße. In diesem Bereich dürfen weder Fachböden noch Ladung den Zugang verstellen. Die Befestigung muss die Griffkraft in Pfosten oder Wangenstreifen und von dort in den ausgesteiften Korpus leiten.

Als Größenvergleich ergeben sich bei 160 N horizontaler Mittellast rechnerisch rund **0,82 N/mm²** Biegespannung am Griffholz in Variante A und **0,66 N/mm²** in Variante B. Die Rechnung behandelt das Holz als einfach gelagerten Balken (`M = F × Spannweite / 4`, `W = 70 × 44² / 6`). Die Vergleichskraft rundet die quasistatische Modellkraft für M3 bei 80 kg auf der 250-mm-Rampe auf. Anschlüsse, Zug in Gegenrichtung, einseitige Handkräfte und Stöße brauchen einen eigenen Nachweis. Der Vergleich gibt weder den Griff noch 80 kg Transportmasse frei.

Die Griffzeichnung belegt keinen sicheren Platz für eine Person an D1. Die [Bedienraumprüfung](Fahrwerk.md#kraftangriff-und-bedienraum-an-d1) zeigt die Abstände zur Flurwand und zur Türöffnung. Diese Abstände sind keine Stand- oder Durchgangsfläche. Der Personenzugang und die kontrollierte Handhabung sind getrennt vom kollisionsfreien Regalweg zu prüfen.

## Was vor dem Bau zu prüfen bleibt

- **Transport und Rampe:** Das [Prüfblatt für D1 und den Gitterkontakt von M1](D1-und-Gitter-Pruefblatt.md) legt das lineare Rampenprofil und die Bedienung vom Türrahmen als Planungsannahmen fest. Für D1 ist die Nutzerangabe von 1965 mm lichte Höhe wie an D3 dokumentiert; Bodenbezug und Türblattstellung bleiben zuzuordnen. Kein erneutes Türaufmaß. Die zulässige bewegte Masse bleibt offen.
- **Rollen und Gitter:** Nur M1 nutzt das [vorhandene Gitter direkt](Gitterpruefung.md#rollenauswahl-für-direkten-gitterkontakt). Die Tragfähigkeit gilt als Planungsannahme. Die [berechneten Gitterübergänge](Gitterpruefung.md#übergang-zwischen-gitter-und-festem-boden) setzen ebene, starre Auflagen voraus. Für die weitere Planung gelten Laufverhalten und Parkauflage von M1 [auf Nutzervorgabe als erfüllt](D1-und-Gitter-Pruefblatt.md#m1-gitterfahrt-und-parken-als-planungsannahme), ohne zusätzlichen Nachweis. Die gerade Ausfahrt umgeht beide Rohröffnungen. Eine Gitterbrücke ist nicht geplant. Die [Vorauswahl für die bündigen Rollenanschlüsse](Rollenanschluss.md#anschlussentscheidung-und-fehlende-bauteildaten) ist abgeschlossen. Die [Bauteildaten und Nachweise für die Bohrfreigabe](Rollenanschluss.md#voraussetzungen-für-die-bohrfreigabe) fehlen noch.
- **Konstruktion und Last:** 30 kg je Fachboden von der Bruttolast des Regals trennen. Für M1 wird der [Leichtbau mit 120 kg als Auslegungsfall im Stand](Fahrwerk.md#gewicht-des-behältermoduls) geprüft. Für M3 bleibt der Ansatz bei 80 kg. Die [Achsauflage beim Verfahren](Fahrwerk.md#achsauflage-und-haltekraft-am-kurzen-übergang) hängt von der Höhe des Kraftangriffs ab. Die zulässige Masse beim Verfahren über Rampe und Gitter ist gesondert zu bestimmen. Schwere Gegenstände unten einordnen.
- **Stellplatz und Wartung:** Den geraden Zugriff auf M1 prüfen und die Parkpositionen mit der Wartungsfläche H05 abgleichen. Falls die Zwischenposition neben dem alten Regal nicht reicht, zuerst das alte Regal entfernen und die fertigen Module bis dahin im Zielraum lassen.
