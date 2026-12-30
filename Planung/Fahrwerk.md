# Fahrwerk und Rampenübergang

Für den Unterboden beider Module gilt **65 mm Bodenfreiheit in der Ebene** als Prüfwert. Er schließt Querträger und hervorstehende Schrauben ein. Tiefer liegende Teile der Rolle brauchen eine eigene Kollisionsprüfung; für M1 begrenzt die Gabel den berechneten Rampenabstand. Der [Vorentwurf](Vorentwurf.md) behält seine Außenmaße einschließlich Rollen bei.

[Radaufstandspunkte des ersten Modells](Rollenpositionen.svg) · [Rollenauswahl mit Schwenkhülle](Rollenauswahl.md) · [Bodengitter und Parkauflagen](Gitterpruefung.md) · [Berechnung als Python-Skript](bodenfreiheit.py)

## Bodenfreiheit an der kurzen Rampe

**250 mm waagerechter Lauf lassen für beide Rollenkandidaten mehr Abstand als 200 mm.** Das Modell setzt den [60-mm-Niveauwechsel an D1](../Messpunkte/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1) und bündige Rampenanschlüsse ohne Lippen oder Fugen an. Es prüft die vorgesehenen 75-mm-Räder und die [modellabhängigen Lenkachsen und Ausladungen](Rollenauswahl.md#geometrie-der-prüfkandidaten). Die Rollen laufen bereits vor der Rampe in Fahrtrichtung ausgerichtet nach. Die Längsneigung des Körpers ergibt sich aus den beiden Radachsen. Beide Fahrtrichtungen werden mit 0,5 mm Schrittweite geprüft.

| Modul | Waagerechter Rampenlauf | Mindestabstand für Unterboden bei 65 mm Bodenfreiheit | Mindestabstand Bodenplattenunterseite | Abstand der Rollenbauteile bergauf / bergab |
|---|---:|---:|---:|---:|
| M1, Inter-Rollen 510.231 | 200 mm | 25,0 mm | 65,2 mm | 4,9 / 10,9 mm |
| M1, Inter-Rollen 510.231 | 250 mm | 29,7 mm | 69,9 mm | 8,0 / 13,8 mm |
| M3, MESO PC4-D75G | 200 mm | 31,3 mm | 103,9 mm | offen |
| M3, MESO PC4-D75G | 250 mm | 37,4 mm | 109,8 mm | offen |

Für Unterboden und Bodenplatte steht der jeweils kleinere vertikale Abstand aus beiden Fahrtrichtungen. Bei M1 umschließen achsparallele Quader die Bauteile des [Hersteller-STEP](Rollenmarkt.md#breite-rollen-für-das-offene-gitter). Die Quader ergeben im Modell eine Untergrenze für den Abstand: bergauf begrenzt die Gabel (Körper 36), bergab das Bremsgestänge (Körper 61). Das Rad selbst ist der vorgesehene Kontakt zum Boden. Die Freiraumwerte gelten nur für die gezeigte Pedalstellung und enthalten keine zusätzliche Anschluss-Hardware. Für M3 fehlt die Geometrie der tief liegenden Rollenbauteile; die Abstände der Bodenplatte sagen nichts über deren Freiraum aus.

Die Rechnung erfasst weder die Schwenkbewegung bei einem Richtungswechsel auf der Rampe noch Versatz durch Schrägfahrt. Kantenlippen, Verformung und Stoßlasten bleiben ebenfalls offen. Die **8,0 mm** an der M1-Gabel bei 250 mm Rampenlauf sind daher Modellabstand, keine zulässige Lippe oder Bautoleranz.

Nachrechnen: `python3 Planung/bodenfreiheit.py --m1-step 510.231.step`. Mit `--kandidaten` läuft die Unterboden- und Bodenplattenrechnung ohne STEP-Datei. Der Skriptlauf ohne Optionen vergleicht die vereinfachte Achslage mit 100 und 125 mm Raddurchmesser.

## Radaufstandspunkte und Unterkonstruktion

| Modul | Vorn eingerückt | Hinten eingerückt | Seitlich eingerückt, je Seite | Längsradstand × Spurweite |
|---|---:|---:|---:|---:|
| M1 | 60 mm | 260 mm | 60 mm | 700 × 340 mm |
| M3 | 60 mm | 60 mm | 60 mm | 530 × 430 mm |

Vorn und hinten beziehen sich auf die Fahrt aus der Waschküche bergauf. Die Maße bezeichnen **die Punkte am Boden**, nicht die Bohrungen der Montageplatten. Bei einer Lenkrolle wandert der Aufstandspunkt beim Schwenken. Vorgesehen ist eine [tragende Multiplex-Bodenplatte](Bodenplatte-und-Rollen.md) mit rollenspezifischem Anschluss. Der [Holzunterrahmen für M1](Unterrahmen-M1.md) bleibt eine Rückfalloption. Die 260 mm vom hinteren Ende erzeugen einen Überhang; dort gehört keine schwere Beladung hin. Die Einrückung wird erst nach Wahl des Rollenmodells mit dessen tatsächlicher Geometrie umgesetzt.

Bei M1 lassen zwei jeweils 44 mm breite Vorderpfosten nur 932 mm von 1020 mm übrig. Das reicht nicht für den großen Behälter. Daher bekommt M1 im Rahmenentwurf seitliche, schmale Plattenwangen am Fach statt dieser beiden Vorderpfosten. Mit 18 mm je Seite stehen rechnerisch 984 mm lichte Breite zur Verfügung. Querträger und Aussteifung bleiben außerhalb der geplanten Fachöffnung.

## Rollen und Rampe auswählen

| Position | Für die Auswahl maßgeblich | Menge |
|---|---|---:|
| Rollen | Lastangabe für den tatsächlichen dynamischen Einsatz, Plattenmaß, Einbauhöhe, Schwenkausladung und Radbreite beim Übergang über Fugen. Die Bremse muss innerhalb des Modulgrundrisses bleiben. Ihr Abstand zur Rampe wird separat geprüft. | 4 je Modul |
| Feststeller | Als Parkbremse für Rad und Schwenkbewegung, soweit vom Rollenhersteller dafür vorgesehen. Feststeller ersetzen keine Kontrolle während der Rampenfahrt. | Mindestens 2 je Modul im Entwurf |
| Rollenbefestigung | Montage auf lastabtragenden Rahmenteilen oder verstärkten Platten nach Herstellerangaben. Die Bohrlage folgt der Aufstandsskizze erst nach Abgleich der Schwenkgeometrie. | 4 Befestigungsstellen je Modul |
| Rampe | 250 mm waagerechter Lauf bevorzugt, sofern der Platz reicht. Bündig aufliegender, gegen Verrutschen gesicherter Übergang. Herstellerangaben zu Steigung, punktförmiger Rollenlast und zur Gesamtlast beachten. | 1 |

Der [Lastvergleich für den Stand](#radlast-und-rampenlast-bei-120-kg) und die [Rechnung für den kurzen Übergang](#achsauflage-und-haltekraft-am-kurzen-übergang) behandeln getrennte Lastfälle. Vor dem endgültigen Zuschnitt gilt: Höhe des Holzkorpus = geplante Gesamthöhe minus tatsächliche Einbauhöhe des kompletten Fahrwerks. Die Bodenfreiheit muss davon getrennt geprüft werden.

## Gewicht des Behältermoduls

Für M1 wird ein **offener, ausgesteifter Leichtbau** weiterverfolgt. Die früher angesetzten rund 46 kg gehören zur schweren Vergleichsvariante mit vollen 18-mm-Wangen und vier 18-mm-Platten bei 650 kg/m³. Sie sind kein Pflichtgewicht. Die Außenmaße und die lichte Behälteröffnung bleiben unverändert.

| Bauteilgruppe | Ansatz für die Massenrechnung, kein Zuschnittplan |
|---|---|
| Seiten | Zwei 18-mm-Platten mit offenen Feldern. Für die Rechnung wird je Seite das Volumen von drei Feldern à 360 × 300 mm abgezogen. Durchgehende Stege und Anschlüsse für Querträger und Aussteifung bleiben erhalten. |
| Horizontale Platten | Eine 18-mm-Platte im unteren Bereich und drei 15-mm-Platten. Fachböden werden separat über Querträger bzw. Unterzüge bemessen. Eine Dicke von 15 mm ergibt allein keine Freigabe für 30 kg Fachlast. |
| Rückseite und Fahrgestell | Aussteifung anstelle einer Vollrückwand, lastabtragender Unterrahmen und Rollen. Für Träger, Aussteifung, Rollen und Verbindungen sind zusammen 9–13 kg angesetzt. |

Die Gewichte und Ausschnitte für den Aufbau mit Holzunterrahmen dienen nur als Vergleich. Die [Zuschnittrechnung für den Aufbau mit tragender Multiplexplatte](Vorentwurf.md#m1-korpus-und-zuschnitte) ermittelt die Holzmasse beider Varianten. Rollen, Verbindungsmittel und ausstehende Verstärkungen sind darin nicht enthalten.

Das Fach für den Behälter bleibt unten. Die angestrebten 30 kg je Fachboden gelten unabhängig von der Bruttolast. Eine höhere Bruttolast erhöht weder diese Fachlast noch die zulässige Masse beim Verfahren.

## Radlast und Rampenlast bei 120 kg

Das statische Modell für M1 nimmt 700 mm Radstand, 340 mm Spurweite und bis zu 40 mm Schwerpunktversatz in Längs- und Querrichtung an. Bei ungleichmäßiger Verteilung kann ein Rad bis zum kleineren Wert aus der Summe auf seiner Achse und auf seiner Seite tragen. Daraus ergibt sich der ungünstige Modellwert in der Ebene. Die angenommene Last auf der Hinterachse ist die Summe beider hinteren Rollen.

| M1 brutto | Hinterachse statisch, bis zu | Einzelrad statisch, bis zu | Hangabtrieb als Vergleich bei 250 mm / 200 mm Rampenlauf |
|---|---:|---:|---:|
| 80 kg | 56 kg | rund 49 kg (485 N) | 183 / 226 N |
| 120 kg | 84 kg | rund 74 kg (727 N) | 275 / 338 N |

Die Einzelradwerte berücksichtigen weder Stöße noch auf der Rampe abhebende Räder. Sie sind keine Rollenfreigabe. Bei 120 kg müssen Rollen, Querträger, Befestigungen, Rampe und gegebenenfalls das Gitter für den tatsächlichen Lastfall geprüft werden. Der Hangabtrieb wäre die Kraft, wenn die gesamte Last auf der jeweiligen Neigung stünde. Er ist ein Vergleichswert, keine Vorhersage der Handkraft am kurzen Übergang.

**Planungsentscheidung:** M1 auf 120 kg Bruttolast im Stand prüfen. Für die Fahrt über die kurze Rampe bleibt die zulässige Masse offen. Bis zu einer Prüfung der Rampe, Lastverteilung und kontrollierten Handhabung ist eine beladene Fahrt mit 120 kg nicht eingeplant. Falls die erforderliche Transportlast darüber liegt, was sich sicher beherrschen lässt, ist vor dem Verfahren zu entladen.

## Achsauflage und Haltekraft am kurzen Übergang

Bei **250 mm Rampenlauf** findet das Modell für M1 bei beiden geprüften Kraftangriffshöhen eine Auflage auf beiden Achsen. Bei M3 fehlt dieses Gleichgewicht in mindestens einer Stellung, wenn die horizontale Kraft in **900 mm Höhe** am talseitigen Regalende angreift. Der höhere Kraftangriff verstärkt das Kippmoment dort, wo nur eine Achse auf der Schräge steht. Weniger Masse allein behebt den Kontaktverlust in diesem Modell nicht: Gewicht, erforderliche Horizontalkraft und Achsreaktionen ändern sich bei gleichem Schwerpunkt proportional.

| Modul und Rampenlauf | Angriffshöhe in der Ebene | Waagerechte Haltekraft, je 10 kg brutto | Größte Normalreaktion einer Achse, je 10 kg brutto |
|---|---:|---:|---:|
| M1, 200 mm | 900 mm | 22,4 N | 85,7 N |
| M1, 200 mm | 1400 mm | Kein Gleichgewicht mit beiden Achsen | keine Lastangabe |
| M1, 250 mm | 900 mm | 15,7 N | 85,7 N |
| M1, 250 mm | 1400 mm | 22,0 N | 94,2 N |
| M3, 200 mm | 500 mm | 26,3 N | 91,4 N |
| M3, 250 mm | 500 mm | 19,4 N | 84,6 N |
| M3, 250 mm | 700 mm | 22,3 N | 95,7 N |
| M3, 250 mm | 900 oder 1400 mm | Kein Gleichgewicht mit beiden Achsen | keine Lastangabe |

Das [Rechenmodell](rampenlast.py) verwendet die [Bodenfreiheitsgeometrie](#bodenfreiheit-an-der-kurzen-rampe) mit nachlaufenden Rollen in beiden Richtungen. Es nimmt einen 900 mm hohen Schwerpunkt mit bis zu 40 mm Längsversatz an. Die Zahlen erfassen die Gewichtskraft und die daraus entstehenden Achsreaktionen bei waagerechter Kraft am talseitigen Ende. Sie enthalten keinen Rollwiderstand, keine Stöße, keine Beschleunigung und keine Schrägfahrt. Die größte Achsreaktion ist eine Summe für eine Rollenreihe; für einen einzelnen Rollenbock darf sie nicht pauschal halbiert werden. Die Griffhöhen sind Rechenpunkte, keine Montage- oder Bedienvorgaben.

Nachrechnen: `python3 Planung/rampenlast.py --griffhoehe 500 700 900 1400`. Für die nächste Korpusprüfung braucht M3 einen tiefen, tragfähigen Kraftangriff, der beim Verfahren erreichbar bleibt. Die zulässige Transportmasse hängt zusätzlich vom tatsächlichen Schwerpunkt, der Rampentragfähigkeit, der Kraftaufnahme des Korpus und einer gesicherten Handhabung ab. Sie ist für beide Regale offen.

## Lasten auf der Rampe und Sicherung an D1

**Die Rampe wird bergauf gedrückt und kann am oberen Übergang mit dem unteren Ende abheben.** Das gilt im Modell auch bei kontrollierter Fahrt bergab. Eine Angabe zur Gesamttraglast allein genügt deshalb nicht. Zu prüfen sind die örtliche Rollenlast, die Abstützung an der Oberkante und die Sicherung gegen Verschieben und Kippen.

Die [Rampenauflagerrechnung](rampenauflager.py) ordnet die Radaufstandspunkte dem geneigten Rampenstück oder dem angrenzenden Boden zu. Die obere Kante kann zur Rampe gehören und wird für diese Vorprüfung vollständig ihr zugerechnet. Auf der Rampe steht im Modell höchstens eine Achse gleichzeitig. Die Tabelle zeigt getrennte Spitzenwerte aus beiden Fahrtrichtungen, mit 900 mm Schwerpunkthöhe und ±40 mm Längsversatz wie in der Achslastrechnung. Die Spitzen müssen nicht gleichzeitig auftreten.

| Modul, Kraftangriff und waagerechter Rampenlauf | Normalkraft der Achse auf der Rampe je 10 kg brutto | Vertikallast auf der Rampe je 10 kg | Schub bergauf je 10 kg | Kippmoment um die bergseitige Fußkante je 10 kg |
|---|---:|---:|---:|---:|
| M1, 900 mm, 200 mm | 77,8 N | 74,5 N | 22,4 N | ca. 0,93 Nm |
| M1, 900 mm, 250 mm | 72,6 N | 72,6 N | 15,7 N | ca. 0,79 Nm |
| M3, 500 mm, 200 mm | 91,4 N | 87,6 N | 26,3 N | ca. 0,96 Nm |
| M3, 500 mm, 250 mm | 83,2 N | 80,9 N | 19,4 N | ca. 0,73 Nm |

Zur Einordnung: Wenn man die **Bruttomassen für den Stand** von 120 kg (M1) und 80 kg (M3) nur als Rechenbeispiele einsetzt, ergeben sich bei 250 mm Lauf etwa **0,87 beziehungsweise 0,67 kN Achs-Normalkraft auf der Rampe** und **188 beziehungsweise 155 N Schub bergauf**. Das ist keine Freigabe für diese Massen beim Verfahren. Die Aufteilung der Achslast auf die zwei Rollen ist nicht berechnet. Für eine erste Prüfung der örtlichen Rampenfestigkeit kann die gesamte Achsreaktion als konservative Prüflast an einem Rollenaufstandspunkt angesetzt werden, statt sie ungeprüft zu halbieren. Fahrstöße und Sicherheitsbeiwerte sind darin noch nicht enthalten.

Eine lose Keilrampe, die nur auf dem unteren Boden steht, braucht mehr als Reibung gegen Rutschen. Auf dem geraden Rampenstück entspricht der horizontale Schub 24 % der Vertikalkraft bei 250 mm Lauf und 30 % bei 200 mm Lauf. Nahe dem oberen Ende greift dieser Schub rund 60 mm über dem unteren Boden an. Ohne Rampeneigengewicht oder obere Abstützung kann die rechnerische Auflagerkraft dadurch hinter die bergseitige Fußkante fallen. Der Momentenwert beschreibt die Kippbeanspruchung des losen Keils; er ist keine Ankerlast und sagt nicht, dass jede reale Rampe kippt.

Für einen Rampenkandidaten sind deshalb belastbare Angaben zur **Einzelradlast auch nahe Kanten**, zur **Kraftabtragung in die Stufe oder den Boden** und zur **Sicherung gegen Verschieben und Abheben** nötig. Die Sicherung darf keine Lippe im Fahrweg bilden. Reibung auf dem vorhandenen Boden, Untergrund und Befestigung sind noch nicht nachgewiesen. Kein Nachweis entsteht allein aus Eigengewicht, Antirutschbelag oder einer in Kilogramm angegebenen Flächenlast. Die sichere Bedienposition an D1 und die zulässige Transportmasse bleiben offen.

Nachrechnen: `python3 Planung/rampenauflager.py --schritt .025`.

## Kraftangriff und Bedienraum an D1

**Das bergseitige Stirnende löst das Kipp- oder Platzproblem nicht.** Die [Vergleichsrechnung](rampenlast.py) setzt dieselbe horizontale Kraft nach bergauf abwechselnd am berg- und am talseitigen Ende an. Bei 250 mm Rampenlauf bleiben für die bisherigen Vergleichshöhen die Spitzenwerte bis auf 0,1 N je 10 kg gleich: **15,7 N für M1 bei 900 mm** und **19,4 N für M3 bei 500 mm**. Bei M3 in 900 mm Höhe verliert in beiden Fällen mindestens eine Achse zeitweise die Auflage. Auch M1 in 1400 mm Höhe bei 200 mm Lauf verliert in beiden Fällen die Auflage. Die Seite zu wechseln ersetzt folglich keinen tieferen Kraftangriff. Die Rechnung betrachtet gerade Fahrt, keine Körperhaltung und keine schräg eingeleitete Kraft.

Für den Raumvergleich steht das Regal gerade und waagerecht, mit der talseitigen Radachse genau an der oberen Rampenkante. Die [A1-Messung](../Messpunkte/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1) gibt 930 mm bis zur gegenüberliegenden Wand vor. Die nachlaufenden Rollen führen je nach Bewegungsrichtung zu unterschiedlichen Stirnpositionen. Alle Werte sind reine Modellabstände ohne Person, Türblatt oder Griffbewegung.

| Abstand in dieser Stellung | M1 bergauf / bergab | M3 bergauf / bergab |
|---|---:|---:|
| Bergseitiges Stirnende zur Flurwand | 182,5 / 217,5 mm | 344 / 390 mm |
| Talseitiges Stirnende von der oberen Rampenkante in Richtung Waschküche | 272,5 / 307,5 mm | 64 / 110 mm |
| Seitlicher Abstand je Seite in der 820-mm-Modellöffnung bei mittiger Fahrt | 180 mm | 135 mm |

Jeder weitere Millimeter Fahrweg in Richtung Flurwand verkleinert den geradeaus gemessenen Wandabstand um einen Millimeter. Seitlich ist der Streifen in der Öffnung nur Bewegungsspielraum für das Regal; er belegt keinen Durchgang oder Platz zum Wechseln der Bedienseite. Am talseitigen Ende von M3 befindet sich die Stirn in dieser Stellung noch über der 250-mm-Rampe. Auch dort lässt sich aus der Lage des Griffs keine ebene Standfläche ableiten.

Ein Bedienkonzept, das eine Person zwischen Regal und Flurwand oder einen Seitenwechsel in D1 voraussetzt, ist damit nicht belegt. Vor einer Freigabe muss sich das Modul über den ganzen Übergang kontrollieren lassen, einschließlich Anhalten und Wiederanfahren, ohne dass eine Person einen möglichen Quetschbereich oder die Rollrichtung betreten muss. Die Rechnung allein liefert weder diese Bedienposition noch eine zulässige Transportmasse.

Nachrechnen: `python3 Planung/rampenlast.py --kraftseite beide --griffhoehe 500 700 900 1400 --bedienraum-d1`.

## Schwerpunkt und Auflagerreserve an D1

**Der tiefe Griff von M3 lässt bei 250 mm Rampenlauf mehr Spielraum für die Beladung.** Die [Schwerpunktrechnung](rampen_schwerpunkt.py) verlangt zum Vergleich, dass auf jeder Achse zu jedem Zeitpunkt mindestens **10 % des Regalgewichts als vertikale Reaktion** bleiben. Das ist eine gewählte Modellreserve, keine Normvorgabe, kein Radlastnachweis und keine Transportfreigabe. Das Modell berücksichtigt beide Fahrtrichtungen und beide Stirnseiten für den horizontalen Kraftangriff. Es enthält keine Stöße, Beschleunigungen oder Seitenkräfte.

| Modul und Griffhöhe bei 250 mm Lauf | Schwerpunkt-Höhenfenster bei ±40 mm Längsversatz | Längsversatz bei 900 mm Schwerpunkthöhe |
|---|---:|---:|
| M1, 900 mm | bis rund 1070 mm | rund −57 bis +138 mm |
| M1, 1400 mm | kein Fenster | rund −57 bis +30 mm |
| M3, 500 mm | bis rund 1040 mm | rund −58 bis +68 mm |
| M3, 700 mm | kein Fenster | rund −58 bis +24 mm |
| M3, 900 mm | kein Fenster | rund −58 bis −19 mm |

Die Höhe bezieht sich auf den ebenen Boden. Der Versatz wird von der Mitte des Korpus gemessen; positive Werte zeigen zum bergseitigen Regalende. Die Spalten sind **getrennte Schnitte** durch das Modell: Aus der Höhenobergrenze und dem größten Längsversatz lässt sich kein zugleich zulässiger Eckpunkt ableiten. Ein leeres Fenster bedeutet hier, dass kein Höhenwert die gewählte Reserve für das ganze Intervall von −40 bis +40 mm hält. Es bedeutet nicht in jedem Einzelfall, dass eine Achse tatsächlich abhebt. Bei M3 mit 700-mm-Griff bleibt zum Beispiel mit 250 mm Rampenlauf im früheren 900-mm-Schwerpunktfall noch Kontakt, aber weniger als die gewählte Reserve.

Der Vergleich mit **200 mm Rampenlauf** zeigt den Nutzen der längeren Rampe: Bei M3 mit 500-mm-Griff und 900 mm Schwerpunkthöhe endet das Versatzfenster bergseitig bereits bei rund **+43 mm** statt bei +68 mm. Gegenüber dem angesetzten +40-mm-Fall bleiben so nur rund 3 mm Modellspielraum in diese Richtung. Die talseitige Grenze liegt bei beiden Läufen bei rund −58 mm.

Für die spätere Beladungsprüfung sind **Eigenmasse und Ladung gemeinsam** zu bilanzieren. Beispiel: Werden in einem 60 kg schweren Modul 10 kg Ladung um 300 mm in Längsrichtung umgesetzt, verschiebt sich der Gesamtschwerpunkt um 50 mm. Schwere Dinge tief zu lagern hilft nicht gegen jeden Längsversatz. Die Teileliste allein liefert noch keinen Schwerpunkt des fertigen und beladenen Regals. Auch mit einem Schwerpunkt innerhalb des Modellfensters bleiben Rampenbefestigung, Griffanschlüsse und Bedienposition getrennt zu prüfen.

Nachrechnen: `python3 Planung/rampen_schwerpunkt.py --schritt .1`. Mit `--hoehe` und `--versatz` lassen sich die beiden Schnitte ändern; `--reserve 0` prüft die rechnerische Grenze ohne zusätzliche Auflagerreserve.

## Holzschwerpunkt und Beladungsbeispiele

**Der leere Holzkorpus liegt in allen vier Entwürfen nahe am bisherigen Schwerpunktansatz von 900 mm.** Das [Massenmodell](beladungsschwerpunkt.py) setzt die rechteckigen Teile der Zuschnittlisten auf die Höhen des jeweiligen Grundentwurfs. Bei M1 A liegen die Seitenriegel im Modell auf Höhe der Trägermitte. Rollen, Befestigungsmittel und die geprüften Alternativen für Auflager und Rückwand bleiben in dieser Rechnung unberücksichtigt. Die Höhen beziehen sich auf den ebenen Boden, obwohl nur die Holzmasse eingeht.

| Grundentwurf | Höhe des Holzschwerpunkts | Kleinster vertikaler Achsanteil: nur Holz | Mit 30 kg tief, mittig | Mit 30 kg hoch, mittig | Mit 30 kg hoch, 200 mm aus der Mitte |
|---|---:|---:|---:|---:|---:|
| M1 A | 874 mm | 19,5 % | 22,7 % | 16,3 % | 3,7 % |
| M1 B | 879 mm | 19,4 % | 22,3 % | 16,6 % | 5,5 % |
| M3 A | 865 mm | 23,1 % | 28,5 % | 16,6 % | kein Gleichgewicht auf beiden Achsen |
| M3 B | 898 mm | 22,2 % | 27,9 % | 17,0 % | 0,7 % |

Die Beispiele setzen den Schwerpunkt der Zusatzlast auf **350 mm** beziehungsweise **1400 mm** über dem Boden. Verglichen wird die 250-mm-Rampe mit 900 mm Kraftangriff bei M1 und 500 mm bei M3. Bei außermittiger Last zählt die ungünstigere Orientierung. Die Tabelle bewertet nur die vertikale Achsauflage aus dem [Schwerpunktmodell](#schwerpunkt-und-auflagerreserve-an-d1). Die Zusatzlasten sind keine Zuladungsempfehlung. Insbesondere kommen bei M3 B zu den rechnerischen **77,31 kg Holz und Beispielbeladung** noch Rollen und Beschläge hinzu; der 80-kg-Ansatz für den Stand ist damit nicht nachgewiesen.

Bei M3 A verschiebt die hohe, außermittige Last den Gesamtschwerpunkt auf rund **1110 mm Höhe** und **91 mm aus der Längsmitte**. Die gleiche Last mittig bringt zwar dieselbe Schwerpunkthöhe, lässt aber rechnerisch noch 16,6 % auf der schwächer belasteten Achse. Das zeigt, warum Fachlast und Bruttomasse allein wenig über die Achsauflage beim Verfahren aussagen. Auch das Ergebnis für Holz allein gibt keine Leerfahrt frei: Rampe, Griffanschlüsse und Bedienraum sind davon unabhängig zu prüfen.

Nachrechnen: `python3 Planung/beladungsschwerpunkt.py`. Mit `--modul M3 --masse KG X Z` lassen sich belegte Zusatzmassen einsetzen (`X`: Längsversatz zur Mitte, `Z`: Höhe über dem Boden, je in mm). Die Option ist für mehrere Massen wiederholbar und ersetzt dann die Beispielbeladungen.

## Vor dem Zuschnitt

1. Die bekannte lichte Höhe dem Rahmen D1 zuordnen und den errechneten Höhenbedarf mit der vorgesehenen Rampe abgleichen. Dafür ist kein wiederholtes Aufmaß aller Türen nötig.
2. Ein Rollenmodell mit Datenblatt auswählen. Mit dessen Einbauhöhe und Schwenkausladung die effektiven Aufstandspunkte, die Bodenfreiheit und den Unterrahmen prüfen.
3. Die Rollenbahnen und Parkpunkte mit der Lage des Gitters und seiner Rohröffnungen abgleichen. Die Tragfähigkeit des Gitters gilt als Planungsannahme. Für die betroffenen Module [Rollen für direkten Gitterkontakt](Gitterpruefung.md#rollenauswahl-für-direkten-gitterkontakt) auswählen. Die bisher geprüften 75-mm-Doppelrollen sind dafür nicht freigegeben.
4. Das Gewicht des beladenen Behälters und die übrige Beladung prüfen. Mit den Daten von Holz, Rollen und Verbindungen lassen sich Rahmen, Böden und Zuschnitte festlegen.
