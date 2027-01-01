# Bündiger Rollenanschluss in der Multiplexplatte

Die Oberseite bleibt plan. Die Rollenplatte liegt unten direkt am Multiplex an. Von oben werden Senkkopf-Durchgangsschrauben eingesetzt, unten werden sie gesichert. Zu prüfen ist, ob die kleinen Schraubenköpfe dafür in der Platte allein genug Auflage haben. Als Alternative sind einzelne bündig eingelassene Senkscheiben vorgesehen. Eine durchgehende Gegenplatte ist kein Standardbauteil.

[Schnittskizze beider Varianten](Rollenanschluss.svg) · [Rechenmodell](rollenanschlussmodell.py) · [Rollenauswahl für beide Module](Rollenauswahl.md)

## Vergleich der beiden bündigen Anschlüsse

Die folgende Rechnung verwendet die statische Einzelradlast von M1 aus der kompakten Rollenvariante, rund 824 N. Für die Geometrie werden ein zentriertes Vierlochbild von 60 × 50 mm, 130 mm Einbauhöhe und 20 mm Kontaktausladung angenommen. Diese Maße sind **Beispiele, keine Produktvorgabe**. Die Querkräfte von 30 % und 50 % der Radlast dienen der Empfindlichkeitsrechnung. Sie sind weder ermittelte Rampenkräfte noch festgelegte Bemessungslasten.

| Angenommene Querkraft | Kippmoment am Lochbild | Zug am höchstbelasteten Bolzen | Geschätzter Schub am Bolzen |
|---|---:|---:|---:|
| 0 % der Radlast | 16,5 Nm | 215 N | 0 N |
| 30 % der Radlast | 48,6 Nm | 633 N | 93 N |
| 50 % der Radlast | 70,0 Nm | 912 N | 156 N |

Das Modell verteilt das Moment auf eine gleich steife Vierlochgruppe. Es berücksichtigt keine zusätzliche Hebelwirkung einer nachgiebigen Rollenplatte und keine Stoßlasten. Ein kleineres oder gegenüber der Lenkachse versetztes Lochbild erhöht die Beanspruchung: Bei 45 × 45 mm und 10 mm Versatz steigt der Bolzenzug im 30-%-Vergleich auf rund 893 N. Der Durchmesser und die Traglast der Rolle reichen deshalb für die Auswahl allein nicht aus.

Bei einer Beispielbohrung von 9 mm hat ein 16-mm-Senkkopf eine projizierte Ringfläche von rund **137 mm²**. Eine passende Senkscheibe mit 24 mm Außendurchmesser kommt im Vergleich auf rund **389 mm²**. Sie verteilt den Zug rechnerisch auf etwa die **2,8-fache Fläche**. Das ist ein Flächenvergleich und kein Nachweis gegen Durchziehen: tatsächliche Auflage, Schichtaufbau und verbleibende Plattendicke sind maßgeblich.

## Auswahl ohne überstehende Teile

| Variante | Wann sie weiterverfolgt wird | Aufwand |
|---|---|---|
| **A: Bündiger Senkkopf direkt im Multiplex** | Wenn die gewählte Platte und das Lochbild die Kopfauflage, Zug-/Schubbeanspruchung und Randabstände zulassen. | Eine normale Bohrung und eine passende Senkung pro Schraube. |
| **B: Bündig versenkte Senkscheibe pro Schraube** | Wenn A keine ausreichende Kopfauflage bietet und die Platte unter der flachen Ausnehmung ausreichend tragfähig bleibt. Die Senkung der Scheibe muss zum Schraubenkopf passen. | Zusätzlich eine flache Ausnehmung je Schraube. Keine durchgehende Gegenplatte. |

Die unterseitige Sicherung darf nicht in den Raum ragen, den Rad, Gabel oder Feststeller beim Schwenken überstreichen. Zu prüfen ist die komplette Einheit aus Schraubenende, Mutter, Rollenplatte und Bremspedal. Tief liegende Teile des Anschlusses sind auch für die [Bodenfreiheit auf der Rampe](Fahrwerk.md#bodenfreiheit-an-der-kurzen-rampe) zu prüfen. Kurze Schrauben oder Gewindeeinsätze nur von unten sind für den Prüfaufbau nicht vorgesehen.

## M1: Langlöcher begrenzen den Platz für Mutter und Werkzeug

Für die [Inter-Rollen 510.231](Rollenmarkt.md#breite-rollen-für-das-offene-gitter) passt eine kompakte unterseitige Anschlusshülle im STEP-Zustand rechnerisch. Die Montageplatte ist dort 105 × 85 × 4 mm groß. Für das Langlochbild liegen die Mittelpunkte der 9 mm breiten Schlitzenden bei x = ±38,5 bzw. ±40 mm und y = ±30 mm zur Lenkachse. Die freie Hülle hängt davon ab, wo der Bolzen im Schlitz sitzt.

| Abstand des Bolzens zur Lenkachse | Zylindrische Hülle unter der Rollenplatte | Ergebnis über 360° im gelieferten STEP-Zustand |
|---|---|---|
| 50 mm, äußeres Schlitzende | Ø 18 × 13 mm oder Ø 17 × 13,4 mm | Kein Volumenschnitt |
| 50 mm, äußeres Schlitzende | Ø 17 × 13,5 mm | Schnitt mit der Gabel |
| 48,81 mm, inneres Schlitzende | Ø 16 × 12 mm | Kein Volumenschnitt |
| 48,81 mm, inneres Schlitzende | Ø 17 × 13,4 mm | Schnitt mit Gabel und Drehkranzbauteil |
| 50 mm, äußeres Schlitzende | Ø 20 × 1,6 mm | Schnitt mit einem Drehkranzbauteil |

Der Freiraumtest dreht die Hülle vollständig um die Lenkachse. Er gilt für das Liefer-CAD, ohne Teile- und Montagetoleranzen oder Werkzeugzugang. Die Prüfhöhe beginnt in der Unterseitenebene der Langlochplatte. Beispiel: `python3 Planung/M1-M3/rollen_cad_huelle.py 510.231.step --platte 13 --anschluss 47.648241 50 8.5 13.4`.

Mit der [Multiplexdicke von 28,1 bis 29,9 mm](Bodenplatte-und-Rollen.md#plattenkandidat-und-zuschnitte) und der 4-mm-Rollenplatte steht eine bündige [ISO-10642-Schraube M8 × 45](https://eshop.boellhoff.de/out/media/pdf/ISO_10642_Stahl_8.8___en.pdf) rechnerisch **10,6 bis 13,4 mm** unter der Rollenplatte vor. Dabei sind ±0,5 mm Schraubenlängentoleranz angesetzt. Bei einer [flachen DIN-985-Mutter](https://eshop.boellhoff.de/out/media/pdf/DIN_985_Stahl_08_gv___de.pdf) mit höchstens 8 mm Höhe verbleiben ohne untere Scheibe rechnerisch mindestens 2,6 mm Überstand. Die durchgehende Ø-17-mm-Hülle aus der Tabelle schöpft am äußeren Schlitzende die geprüfte Höhe aus und kollidiert am inneren Ende. Die [gestufte Prüfung](#m1-muttersitz-und-werkzeugzugang) bildet Mutter und Schraubenende getrennt ab. Die Ø-20-mm-Hülle ist auch als dünne untere Scheibe keine frei schwenkende Standardlösung.

Für die obere Auflage ist die [Senkscheibe N0082, Art.-Nr. 7089294](https://eshop.schrauben-jaeger.de/N0082-Senkscheibe-90-Edelstahl-fuer-M8-7089294.html) ein Maßkandidat für Variante B. Eine bündige 4,5-mm-Tasche lässt mindestens **23,6 mm** Plattendicke darunter. Die projizierte Auflagefläche beträgt für Ø 22/9 mm rund **317 mm²**. Das verlinkte Böllhoff-Datenblatt nennt beim M8-Senkkopf **15,24 bis 17,92 mm Kopfdurchmesser**, 4,37 bis 4,96 mm Kopfhöhe und 90° bis 92° Kegelwinkel. Die oben verwendeten Ø 16 mm sind nur ein Vergleichswert. Der Außenring der Scheibe belegt keinen passenden Sitz: Benötigt werden der tatsächliche Senkungsdurchmesser und das Profil bis zur Durchgangsbohrung. Ohne diese Maße ist weder für die Scheibe noch für die direkte Holzsenkung eine Senktiefe festgelegt.

## M1: Muttersitz und Werkzeugzugang

**Die gestufte M8-Hülle schwenkt im Liefer-STEP frei. Die geringe Mutternauflage bleibt der offene Punkt für den Anschluss ohne untere Scheibe.** Das Modell setzt für die SW13-Mutter eine zylindrische Hülle von Ø 15,1 × 8 mm an. Darunter folgt das Ø-8-mm-Schraubenende bis 13,4 mm Gesamttiefe. Über die gesamte Schlitzlänge plus 0,5 mm nominellem radialen Positionsspiel findet das Modell keinen Volumenschnitt. Werden beide Hüllen am Radius und an ihrer unteren Grenze um weitere 0,5 mm erweitert, schneiden sie Drehkranz und Gabel. Die Zugabe ist eine Empfindlichkeitsprobe und keine ermittelte Fertigungstoleranz. Die andere Pedalstellung ist nicht geprüft.

| Muttersitz im 9-mm-Langloch | Geometrische Auflagefläche |
|---|---:|
| Bolzen mittig an einem Schlitzende | 29,3 mm² |
| Bolzen mittig im Schlitz | 28,6 mm² |
| Bolzen längs mittig, quer um 0,5 mm versetzt | 27,5 mm² |

Die Stichproben verwenden den Mindestsitzdurchmesser 11,6 mm und den maximalen Freistichdurchmesser 8,75 mm aus dem verlinkten DIN-985-Datenblatt. Das Modell zieht den Schlitz von dieser Ringfläche ab. Der Ring liegt beidseits des offenen Schlitzes nur auf schmalen Flächen auf. Die Rechnung liefert weder die tatsächliche Druckverteilung bei Vorspannung noch einen Nachweis gegen Eindrücken oder Verformen der Rollenplatte. Die Auflage ohne Scheibe ist deshalb nicht freigegeben.

**Für die Nuss zählt der Abstand ihrer Stirn zur Rollenplatte.** Der gerade Ansetzweg schließt auch den tiefer reichenden Zentralbereich der festen Platte ein (STEP-Körper 13). An den äußeren Schlitzenden schneidet eine zylindrische Nuss bis zur Auflageebene die Platte. Bei **Ø 18 mm und 1 mm Stirnabstand** oder **Ø 19 mm und 2 mm Stirnabstand** sind in der STEP-Stellung zwei Positionen frei, nach 180° Schwenken die anderen beiden. An den inneren Schlitzenden schneidet die Nuss bei diesen Ansätzen Gabel und Drehkranz, in den geprüften Stellungen 0° und 180°. Für die Werkzeugvorauswahl sind deshalb die äußeren Schlitzenden günstiger. Das legt keine Bohrposition fest. Reale Nusskontur, Eingriffstiefe am Sechskant, Platz für das Schraubenende in der Nuss sowie Ratsche und Hand sind getrennt zu prüfen.

Nachrechnen: `python3 Planung/M1-M3/rollenanschluss_m1.py 510.231.step`. Das Skript ermittelt die Bezugshöhe aus den beiden ebenen Unterseiten an den Langlöchern (STEP-Flächen 189 und 190 in Gmsh 4.13.1). Der tiefste Punkt des gesamten Plattenkörpers liegt im zentralen Bereich und ist dafür keine Bezugsebene.

## M1: Untere Scheibe und Schraubenlänge

**Eine untere Scheibe mit Ø 15 mm schwenkt im Liefer-STEP frei und vergrößert die Auflage. Mit keiner der beiden geprüften Schraubenlängen passt sie jedoch über die gesamte Dickenstreuung.** Im Rechenmodell steigt die Auflage mittig am Langloch von rund 29 mm² bei der Mutter allein auf rund **100 mm²** bei einer Scheibe Ø 15/8,4 mm. Das Modell berechnet nur die Fläche im Kontakt zur Rollenplatte. Die Scheibendicke, mögliche Verformung über dem Langloch und die Vorspannung sind damit nicht nachgewiesen.

| Variante mit unterer Prüfscheibe | Befund bei 28,1 bis 29,9 mm Multiplex |
|---|---|
| Ø 15 mm und M8 × 45 | Im Liefer-STEP frei. Im ungünstigsten Fall ragen nur 0,8 mm der Schraube hinter der Mutter heraus. |
| Ø 15 mm und M8 × 50 | Hinter der Mutter bleiben mindestens 5,8 mm. Das Schraubenende kollidiert beim Schwenken. |
| Ø 16 mm | Die Prüfhülle der Scheibe schneidet den Drehkranz. Ein größerer Auflagering ist damit kein direkter Ersatz. |

Die [CAD-Prüfung mit Scheiben](rollenanschluss_m1.py) setzt 1,4 bis 1,8 mm Scheibendicke, 0,2 mm möglichen Scheibenversatz zusätzlich zum nominellen Schlitzspiel und 4 mm Rollenplattendicke an. Das sind Prüfmaße und keine Zusage über ein bestimmtes Produkt oder dessen Toleranzen. Der Vergleich verlangt 2,5 mm geometrischen Überstand hinter der Mutter, entsprechend zwei M8-Gewindesteigungen. Er trifft keine Aussage zur Zahl vollständig ausgebildeter Gewindegänge am Schraubenende oder zur Funktion des Klemmeinsatzes.

Mit der Ø-15-mm-Prüfscheibe beginnt das aus dem Gewindeziel abgeleitete Fenster bei **12,3 mm Überstand unter der Rollenplatte**. Der geprüfte Zustand bei 13,4 mm ist im Modell noch frei, der bei 14,0 mm kollidiert bereits. Für M8 × 45 und seine angesetzte Längentoleranz liegt das daraus abgeleitete Holzmaß nur bei **28,1 bis 28,2 mm** innerhalb des Nenndickenbereichs. Dieses enge Fenster gilt ohne weitere Einbau- und Fertigungstoleranzen. Die Scheibenlösung bleibt ein Prüfpfad nach Ist-Maßen. Sie ist keine Bestellungsempfehlung. Kopfauflage, Scheibentragfähigkeit und zweite Pedalstellung bleiben offen.

Nachrechnen: `python3 Planung/M1-M3/rollenanschluss_m1.py 510.231.step --scheiben`.

## Gemeinsame Toleranzkette für den bündigen Anschluss

**M1 hat mit der unteren Ø-15-mm-Prüfscheibe kein Nennlängenfenster über den gesamten Holz-Dickenbereich innerhalb der kollisionsfrei geprüften Hülle.** Das gilt auch für frei gewählte Nennlängen mit denselben angesetzten ±0,5 mm Längentoleranz, nicht nur für die geprüften Standardlängen. Ohne untere Scheibe bleibt für M8 × 45 im ideal bündigen Zustand nur 0,1 mm Reserve zum Mindestvorstand und keine Reserve zur geprüften Obergrenze. Die obere Auflage ist dabei noch nicht nachgewiesen.

Die [Grenzmaßrechnung](rollenanschluss_toleranz.py) zieht Holz- und Rollenplattendicke von der Schraubenlänge ab. Liegt die Schraubenkopffläche tiefer als die Holzoberfläche, wächst der Vorstand unten um dieselbe Abweichung; liegt sie höher, sinkt er und der Kopf steht oben über. Bei einer oberen Senkscheibe zählt ebenfalls die tatsächliche Kopffläche. Die Taschentiefe ist nicht zusätzlich von der Schraubenlänge abzuziehen, wenn der Kopf bündig sitzt. Tieferes Senken ist daher kein Ersatz für eine passende Schraubenlänge; es verändert zudem die verbleibende Holzdicke.

| M1 bei exakt bündigem Kopf, konstanter 4-mm-Rollenplatte und 28,1 bis 29,9 mm Holz | Geometrisches Vorstandsziel ab Rollenplatte | Nennlänge bei ±0,5 mm Schraubenlängentoleranz |
|---|---:|---:|
| Ohne untere Scheibe | 10,5 bis 13,4 mm | 44,9 bis 45,0 mm |
| Mit Ø-15-mm-Prüfscheibe, bis 1,8 mm dick | 12,3 bis 13,4 mm | kein Fenster: mindestens 46,7 mm für den Überstand hinter der Mutter, höchstens 45,0 mm für den geprüften Freiraum |

Die **13,4 mm** sind ein im Liefer-STEP geprüfter Vorstand, keine ermittelte Kollisionsgrenze und kein freigegebenes Toleranzmaß. Ein tiefer sitzender Kopf oder eine dünnere Rollenplatte erhöht den Vorstand. Ein um 0,1 mm tieferer Kopfsitz ergibt im ungünstigen Grenzfall mit M8 × 45 bereits 13,5 mm. Das liegt außerhalb des geprüften Fensters, ist aber kein Kollisionsnachweis für 13,5 mm. Die Prüfscheibe braucht für den vollen Holzbereich rechnerisch eine kollisionsfrei nutzbare Obergrenze von mindestens 15,1 mm, ohne weitere Toleranzen. Der untersuchte Ø-15-mm-Aufbau schneidet die Gabel bereits bei 14,0 mm. Er ist damit kein Standardanschluss für die gesamte Dickenstreuung.

## M3: Kleineres Lochbild und eigener Befestigungssatz

Für die [MESO PC4-D75G](Rollenmarkt.md#m3-auf-festem-boden) nennt der Händler 6,3 mm Befestigungslochmaß und 43 × 43 mm Lochabstand. **Das [Produktfoto](https://cdn.webshopapp.com/shops/268684/files/485616663/image.jpg) zeigt Langlöcher.** Es belegt weder Schlitzlänge und Endpositionen noch, auf welchen Punkt im Schlitz sich der Lochabstand bezieht. Ein M6-Senkkopfbolzen ist ein Prüfkandidat; das Rollenlochmaß legt den Durchmesser im Holz nicht fest. Produktseite und Foto belegen weder die Plattendicke noch den Freiraum unter den Löchern in beiden Pedalstellungen. Der angegebene Schwenkradius des Bremshebels hilft bei der äußeren Fahrhülle, aber nicht bei der freien Hülle unter den einzelnen Löchern. Die [Längenrechnung](#m3-längenfenster-und-freiraum) grenzt deshalb nur die Bedingungen für die Schraubenwahl ein.

Der Vergleich setzt für M3 im Holz eine Bohrung von Ø 6,6 mm an. Damit ergibt sich für einen Ø-12-mm-Kopf eine projizierte Auflage von **79 mm²**. Eine beispielhafte Ø-18-mm-Senkscheibe erreicht **220 mm²**. Das sind Rechenmaße ohne Produktfestlegung. Aus den [Achslagen](Rollenauswahl.md#geometrie-der-prüfkandidaten) und den zentrierten Lochbildern liegen die nächstgelegenen oberen Schraubenmitten bei M1 mindestens 66 und 76 mm von den Plattenrändern entfernt, bei M3 rund 65,5 mm in beiden Richtungen. Damit überdecken bündig in die Ecken gestellte 44 × 44 mm Pfosten die Köpfe im Entwurf nicht. Nach innen gerückte Pfosten und Querleisten müssen den späteren Schraubenzugang ebenfalls freilassen.

## M3: Längenfenster und Freiraum

**M6 × 35 scheidet beim angesetzten Multiplex-Dickenbereich als durchgehende Standardlänge aus.** Selbst ohne untere Scheibe und mit 0 mm Rollenplattendicke bleibt am oberen Ende des Multiplex-Dickenbereichs zu wenig Gewindeüberstand. M6 × 40 und M6 × 45 stellen unterschiedliche Anforderungen an die Plattendicke und den Freiraum unter der Rolle.

| ISO-10642-Schraube | Vorstehende Länge unter der Rollenplatte, Beispiel bei 3 mm Plattendicke | Mindestens hinter der SW10-Mutter ohne / mit Prüfscheibe | Höchste Rollenplattendicke für das Überstandsziel ohne / mit Prüfscheibe |
|---|---:|---:|---:|
| M6 × 35 | 1,6 bis 4,4 mm | Mutter reicht über das Schraubenende | keine positive Dicke |
| M6 × 40 | 6,6 bis 9,4 mm | 0,6 mm / Mutter reicht über das Schraubenende | 1,6 mm / keine positive Dicke |
| M6 × 45 | 11,6 bis 14,4 mm | 5,6 / 3,8 mm | 6,6 / 4,8 mm |

Die [Rechnung](rollenanschluss_m3.py) verwendet das Dickenintervall der Multiplexplatte, ±0,5 mm Schraubenlängentoleranz und die maximale Höhe von 6 mm der flachen M6-Mutter aus dem verlinkten DIN-985-Datenblatt. Die untere Prüfscheibe ist 1,4 bis 1,8 mm dick. Das Überstandsziel von 2 mm entspricht zwei M6-Gewindesteigungen und dient nur als Vergleich. Es belegt nicht, dass das Klemmteil greift. **3 mm Rollenplattendicke sind ein Rechenbeispiel**, kein Messwert. Dort braucht M6 × 45 axial bereits bis zu 14,4 mm Raum unter der Platte, zuzüglich einer noch festzulegenden Reserve.

Am angenommenen Punkt eines mittigen 43 × 43-mm-Rasters bleiben **8,5 mm zur nächsten äußeren Plattenkante**. In der Draufsicht bleiben dort für eine Ø-12-mm-Prüfscheibe 2,5 mm und für eine Ø-14-mm-Werkzeughülle 1,5 mm bis zur Kante. Die Werte gelten nicht für beliebige Bolzenlagen im Langloch und sagen nichts über den Raum zum Drehkranz, zur Gabel oder zum Pedal aus. Die rechnerischen 26,4 mm² aus den Grenzmaßen der Mutter sind der **ungestörte Vergleichsring**, nicht die Mutternauflage am Produkt. Für die reale Auflage ist der offene Anteil des Langlochs bei tatsächlicher Bolzenlage abzuziehen. Auch ebene Gegenfläche, Vorspannung und Plattensteifigkeit bleiben zu prüfen.

Für die Schraubenwahl fehlen die **Ist-Dicke an den vier Löchern, die freie Hülle für Mutter und Bolzenspitze über 360° in beiden Pedalstellungen und der Ansetzweg für die Nuss**. Das sind Anschlussmaße am Rollenmodell, keine neuen Aufmaße am Fahrweg. Oben bleiben der vollständige bündige Sitz und der Durchziehwiderstand der Holzplatte nachzuweisen. Die Rechnung legt keine Bestell- oder Bohrmaße fest.

Nachrechnen: `python3 Planung/M1-M3/rollenanschluss_m3.py`. Mit `--platte MIN MAX`, `--holz MIN MAX` und `--bolzen-freiraum MM` lassen sich belegte Bauteilmaße einsetzen. Beim Freiraum ist die vorgesehene Reserve vorher abzuziehen. Das Ergebnis prüft nur die axiale Länge, keine räumliche Kollision.

## Anschlussentscheidung und fehlende Bauteildaten

| Anschluss | Was die Rechnung trägt | Was die Entscheidung noch blockiert |
|---|---|---|
| M1, M8 × 45 ohne untere Scheibe | Axialer Prüfkandidat bei ideal bündigem Sitz. | Mutternauflage und Verformung am Langloch unter Vorspannung; Ist-Maße der Rollenplatte; Gegenprobe in der zweiten Pedalstellung; tatsächlicher Nusszugang. |
| M1, M8 mit unterer Ø-15-mm-Scheibe | Größere Auflage. Kein Anschluss mit einer einheitlichen Nennlänge für den gesamten angesetzten Dickenbereich. | Nur als Kombination aus gemessener Platte und gemessenen Befestigungsteilen weiterprüfen. Scheibenauflage, Vorspannung, zweite Pedalstellung und Montage bleiben nachzuweisen. M8 × 50 und die geprüfte Scheibenhülle Ø 16 mm scheiden in der geprüften Geometrie aus. |
| M3, M6 × 35 / × 40 / × 45 | × 35 scheidet über den vollen Holzbereich aus. × 40 bleibt nur ohne untere Scheibe und bis 1,6 mm Plattendicke rechnerisch offen. × 45 bleibt ein bedingter Kandidat. | Ist-Dicke und ebene Auflagefläche an allen vier Löchern; Schlitzlänge, Ausrichtung und Endlagen zur Lenkachse; getrennte Hüllen für Mutter, gegebenenfalls Scheibe und Schraubenspitze bei 360° in beiden Pedalstellungen; freier gerader Ansetzweg für die Nuss. |

Für **beide** Rollen fehlen außerdem die Ist-Kontur von Kopf und Senkung, der Nachweis des bündigen Sitzes sowie der Nachweis der Holzverbindung gegen Durchziehen und Verformung. Bei einer oberen Senkscheibe sind deren Sitzprofil und die Restdicke unter der Tasche zusätzlich zu prüfen. Diese offenen Punkte sind Bauteildaten und Verbindungsnachweise, keine neuen Maße am Fahrweg. Es folgt weder eine Schraubenbestellung noch eine Bohrfreigabe.

## Lastvergleich für die beiden Rollenkandidaten

| Modul und Modell-Radlast im Stand | Bolzenzug / Bolzenschub bei 30 % Querlast | Bolzenzug / Bolzenschub bei 50 % Querlast |
|---|---:|---:|
| M1, 862 N | 440 / 87 N | 628 / 145 N |
| M3, 496 N | 523 / 65 N | 747 / 109 N |

Der Bolzenzug fällt im Modell bei M3 trotz geringerer Radlast höher aus. Die Rolle baut höher und die Bolzen stehen enger zusammen. Die Querlastanteile dienen dem Vergleich. Stoßlasten, Nachgiebigkeit der Montageplatte und der Durchziehwiderstand im Multiplex sind nicht enthalten.

```sh
python3 Planung/M1-M3/rollenanschlussmodell.py --modul M1 --lochbild 80 60 --rollenhoehe 105 --schwenkradius 101 --ausladung 17.5 --senkscheibe 22
python3 Planung/M1-M3/rollenanschlussmodell.py --modul M3 --lochbild 43 43 --rollenhoehe 137 --schwenkradius 82 --ausladung 23 --kopf 12 --loch 6.6 --senkscheibe 18
```

## Voraussetzungen für die Bohrfreigabe

**Die rechnerische Vorauswahl ist abgeschlossen. Für M1 und M3 bleibt die Bohrfreigabe offen.** Die Werte auf dieser Seite sind Prüfmaße; die Zeichnungen und Listen enthalten keine freigegebenen Anschlussmaße. Die Prüfung wird mit folgenden Bauteildaten fortgesetzt:

1. **Rollenplatte:** An allen vier Befestigungen die Dicke zwischen den tatsächlichen Auflageflächen und die nutzbare ebene Muttern- oder Scheibenauflage erfassen. Bei M3 zusätzlich Schlitzbreite und die Lage beider Schlitzendmittelpunkte zur Lenkachse belegen. Das Foto genügt dafür nicht.
2. **Freiraum und Werkzeug:** Ab der lokalen Plattenunterseite den freien Raum für den geplanten Aufbau aus Scheibe, Mutter und Schraubenspitze getrennt belegen, bei beiden Pedalstellungen über den gesamten Schwenkbereich. Für den Ansetzweg die tatsächliche Nuss einschließlich Innenraum für die Schraubenspitze, ausreichendem Sechskanteingriff und Platz für die Ratsche berücksichtigen.
3. **Bündiger Sitz und Belastbarkeit:** Ist-Dicke der Holzplatte an den Befestigungen, Sitzprofil von Kopf und gegebenenfalls oberer Senkscheibe sowie Schraubenlänge und Sicherung zusammen abgleichen. Für das konkrete Multiplex und die Rollenplatte Durchziehen, Lochleibung, Restdicke, Randabstände und Verformung unter Montagevorspannung nachweisen.
4. **Anschlussdetail:** Erst nach diesem Abgleich den bündigen Schnitt, die Lochpositionen und die Befestigungsteile je Modul festlegen. Eine Übernahme vom anderen Modul setzt voraus, dass Last, Lochbild und Freiraum abgedeckt sind.