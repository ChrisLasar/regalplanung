# Prüfblatt für D1 und den Gitterkontakt von M1

**D1 wird mit einer linearen, bündig anschließenden Rampe angesetzt: 250 mm waagerechter Lauf, 60 mm Höhenversatz, 24 % Steigung.** Die Rampe ist laut Nutzerangabe mit dem Untergrund verschraubt. Zur Befestigung werden keine weiteren Angaben angefordert. Eine rechnerische Tragfähigkeit der Verschraubung wird daraus nicht abgeleitet. Für M1 bleibt der direkte Gitterkontakt ohne Brücke vorgesehen. Die M1-Prüfpunkte dieses Blatts gelten für die weitere Planung auf Nutzervorgabe als erfüllt, ohne zusätzlichen Nachweis. Das ist keine Bestätigung der Tragfähigkeit oder eine Freigabe für Kauf, Bohrung oder Fahrt. M3 bleibt auf festem Boden.

## D1: Anforderungen an Rampe und Einbau

| Prüfpunkt | Vorgabe oder Rechenergebnis | Was den Prüfpunkt schließt |
|---|---|---|
| Profil und Einbaulage | [A5/A6](../../Messpunkte/Messpunkte.md) ergeben 60 mm Niveauwechsel an einer einzelnen Stufenkante. 250 mm waagerechter Lauf auf der Waschküchenseite ergeben 24 % Steigung. Beide Anschlüsse müssen zum geprüften Profil passen, ohne aufgesetzte Lippe. 200 mm Lauf sind ein ungünstigerer Vergleich, kein gleichwertiger Ersatz. | Zeichnung des konkreten Rampenprofils samt Auflageflächen, oberem und unterem Übergang, Montagehülle und Türblattstellung gegen das vorhandene Aufmaß abgleichen. Der waagerechte Lauf ist nicht die schräge Produktlänge. |
| Seitliche Auflage | Bei mittiger gerader Fahrt umfasst ein Streifen von **450 mm bei M1** bzw. **540 mm bei M3** die modellierten Schwenkhüllen beider Rollenreihen: Spurweite 248 bzw. 376 mm plus zweimal 101 bzw. 82 mm. Das ist ein konservativer Vergleich der Hülle, keine abgeleitete Mindestbreite der Fahrfläche. Die Hüllen gelten nur wie in der [Rollenauswahl](Rollenauswahl.md#geometrie-der-prüfkandidaten) beschrieben. | Nutzbare Fahrfläche ohne Fasen, Randprofile und Befestiger mit tatsächlichen Radbahnen, zulässigem Seitenversatz und Kantenabständen abgleichen. Die gesamte Rampe muss unabhängig davon in die Einbaulage passen. Keine Engstelle allein aus der 820-mm-Modellöffnung freigeben. |
| Boden- und Kopffreiheit | Bei 250 mm Lauf bleiben an der bergseitigen M1-Gabel **8,0 mm Modellabstand**. Für tief liegende M3-Rollenbauteile fehlt diese Prüfung. Der [Freigang im Rampenmodell](#freigang-an-d1) berücksichtigt die tatsächliche Höhenlage des Korpus während der geraden Fahrt. D1 hat laut Nutzerangabe wie D3 **1965 mm lichte Höhe**; der Bodenbezug ist nicht eindeutig angegeben. Dies ist eine Nutzerangabe, kein eindeutig zugeordnetes Aufmaß. | Den Bodenbezug des für D1 gemeldeten Höhenmaßes mit dem modellierten Bezugsniveau abgleichen und Türblatt, Griff sowie Rahmen im tatsächlichen Fahrzustand berücksichtigen. Beide Pedalstellungen, reale Anschlusskanten und Einbautoleranzen in die Bodenfreiheitsprüfung aufnehmen. 8,0 mm sind keine zulässige Lippe. |
| Örtliche Rollenlast | Die [Rampenauflagerrechnung](Fahrwerk.md#lasten-auf-der-rampe-und-sicherung-an-d1) liefert die Last einer Achse auf der Rampe, nicht zwei gleich belastete Räder. Für die Vorauswahl die volle Achsreaktion an einer Rollenstelle ansetzen, solange keine belastbare Aufteilung vorliegt. | Auf Nutzervorgabe trägt die vorhandene Rampe die Rollen auch an ihren Kanten. Dafür werden keine zusätzlichen Tragfähigkeitsdaten angefordert. Die Lastwerte bleiben als Rechenwerte dokumentiert. Sie unterstellen weder eine gleichmäßige Verteilung auf die zwei TPR-Räder eines M3-Rollenbocks noch decken sie Fahrstöße ab. |
| Lastabtragung und Sicherung | Die Rampe wird bergauf geschoben, auch bei kontrollierter Abfahrt. Ein ungesicherter Keil kann unten abheben. Die Rampe ist mit dem Untergrund verschraubt. Im Radweg muss die Oberfläche bündig bleiben. | Die Verschraubung gilt als vorhandener Zustand. Weitere Befestigungsdaten werden nicht angefordert; die Modelllasten sind keine Bemessung der Schrauben. |

Die [vorhandenen D1-Fotos](../../raw-Bilder/) zeigen das in die Waschküche öffnende Türblatt und die belegte Oberkante der Stufe. Die Rampe liegt damit auf der Türblattseite. Offenhalteposition und Rampenkontur sind gemeinsam zu prüfen; aus einem Foto folgen weder ein Freigang über der Rampe noch Angaben zum tragenden Untergrund. Befestiger, Türblatt und Türgriff dürfen den Fahrweg in der gesicherten Offenhalteposition nicht einengen.

### Freigang an D1

Das [Geometriemodell](d1_freigang.py) bewegt den starren Holzkorpus mit den jeweiligen Rollenachsen über das lineare Rampenprofil. Die Holzoberkante wird sowohl in der Ebene der oberen Rampenkante als auch über die gesamte gerade Fahrt ausgewertet. Höhen beziehen sich auf den **oberen Flurboden**. Die getrennten Werte für beide Fahrtrichtungen berücksichtigen die jeweils nachlaufenden Rollen.

| Größe | M1 | M3 |
|---|---:|---:|
| Größte Korpushöhe in der Kantenebene, bergauf / bergab | 1704,2 / 1700,8 mm | 1700,6 / 1700,0 mm |
| Erforderliche lichte Höhe mit 30 mm Planungszuschlag über die gesamte gerade Fahrt, auf volle mm aufgerundet | **1735 mm** | **1734 mm** |
| Seitlicher Spielraum je Seite, mittig in 820 mm Modellöffnung | **180 mm** | **135 mm** |
| Kleinster Abstand der Bodenplattenunterseite zur Rampe | **69,9 mm** | **109,8 mm** |
| Kleinster Abstand tiefer Rollenbauteile | **8,0 mm** in der geprüften STEP-Stellung | nicht berechenbar ohne Bauteilkontur |

Der Bedarf über die gesamte Fahrt schließt auch eine gegenüber der Kantenebene versetzte Rahmenposition ein, solange gerade und mit dem modellierten Profil gefahren wird. Die älteren Werte 1886 / 1865 mm sind pauschale Hüllvergleiche mit Niveauzuschlag ab dem unteren Boden; sie sind keine gemessenen lichten D1-Höhen. Der **tatsächliche obere Freigang** ist die bestehende lichte D1-Höhe ab Flurboden minus der berechneten Korpushöhe. Für den Vergleich mit Planungszuschlag stattdessen den Bedarf aus der Tabelle abziehen. D1 hat laut Nutzerangabe wie D3 **1965 mm lichte Höhe**. Bezieht sich das Maß auf den oberen Flurboden, bleiben nach dem Planungszuschlag **230 mm bei M1 und 231 mm bei M3**. Bezieht es sich auf den 60 mm tieferen Waschküchenboden, bleiben **170 mm beziehungsweise 171 mm**. Beide Bezugsfälle erfüllen damit die modellierte Höhenanforderung. Die Modellweite ersetzt keinen Abgleich mit der tatsächlichen geöffneten Tür und ihrem Griff. Aus der Annahme tragender Rampenkanten folgt keine zulässige Lippe.

Nachrechnen: `python3 Planung/M1-M3/d1_freigang.py --schritt .025`. Optional berechnet `--lichte-hoehe-oben MM` die Resthöhe für einen vorhandenen, eindeutig zugeordneten D1-Wert.

### Lasten für die Vorauswahl

Die Zahlen gelten für 250 mm Lauf, 900 mm Schwerpunkthöhe, ±40 mm Längsversatz und talseitigen horizontalen Kraftangriff (M1 900 mm, M3 500 mm). Die Zeilen skalieren nur den [quasistatischen Rechenfall](rampenauflager.py) auf die **Stand-Bruttomassen**. Die Spitzen treten nicht zwangsläufig gleichzeitig auf. Es sind keine Bemessungswerte und keine zulässigen Transportmassen.

| Rechenfall | Achs-Normalkraft auf der Rampe | Vertikallast auf der Rampe | Schub bergauf | Kippmoment um die bergseitige Fußkante |
|---|---:|---:|---:|---:|
| M1, 120 kg | ca. 0,87 kN | ca. 0,87 kN | ca. 188 N | ca. 9,4 Nm |
| M3, 80 kg | ca. 0,67 kN | ca. 0,65 kN | ca. 155 N | ca. 5,8 Nm |

Das Kippmoment ist **keine Ankerkraft**. Erst die tatsächlichen Hebelarme und Auflager der konkreten Rampe bestimmen die Kraft an ihrer Sicherung. Zur Grundprüfung der Rampenlasten und Bodenfreiheit siehe [Fahrwerk](Fahrwerk.md). Für die spätere Lastfestlegung sind fertig ausgerüstete Masse, Schwerpunktlage und vorgesehene Ladung gemeinsam anzusetzen; dazu dient das [Beladungsmodell](Fahrwerk.md#holzschwerpunkt-und-beladungsbeispiele).

## D1: Bedienung als Planungsannahme

**Ein separates Bedienkonzept wird nicht ausgearbeitet.** Für die Planung gilt auf Nutzervorgabe: Die Bedienperson kann das Regal von ihrer Position am Türrahmen aus ziehen, drücken und drehen. Für die Berechnung bleibt die Bewegung auf der Rampe gerade; gedreht wird erst auf ebenem Boden. Der [berechnete Bedienraum](Fahrwerk.md#kraftangriff-und-bedienraum-an-d1) ist weiterhin kein Nachweis für einen sicheren Standplatz oder für die Beherrschbarkeit einer bestimmten Last.

## M1: Gitterfahrt und Parken als Planungsannahme

Die folgende Tabelle dokumentiert die Grenzen der Rechnung. Auf Nutzervorgabe sind für diese M1-Punkte keine weiteren Nachweise oder Aufnahmen Teil der Planung.

| Prüfpunkt | Was die vorhandenen Daten zeigen | Was rechnerisch nicht belegt ist |
|---|---|---|
| Gerade Radbahn | Die [Radbahn mit Inter-Rollen 510.231](Gitterpruefung.md#m1-breite-alternativrolle-mit-step-daten) umgeht beide Rohröffnungen. Die Reihe bei x = 1070 mm kreuzt beim vollständigen geraden Auszug die hintere Kante bei y = 1000 mm und die gangseitige Kante bei y = 0 mm. Die Reihe bei x = 1694 mm bleibt seitlich außerhalb. | An beiden Querungen gerade bleiben; nicht auf dem Gitter drehen oder seitlich korrigieren. Die andere Pedalstellung und Freiraum zu oberhalb der Radbahn liegenden Rohren sind nicht durch die Draufsicht belegt. |
| Auflage an beiden Querungen | [G03](../../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) beschreibt einen niveaugleichen 2-3-mm-Spalt. Nur bei durchgehender Rahmenauflage beträgt die geometrische Absenkung höchstens **0,03 mm**. Bis **6,05 mm** Absenkung ist ein Vergleich für maximal 37 mm freie Spannweite und eine starre Auflage, keine gemessene Randgeometrie. | Für beide Kreuzungen die tragende Oberkante von Rahmen oder erstem durchgehendem Parallelsteg identifizieren. Das [vorhandene Übersichtsbild](../../Messpunkte/G01-G05_B07_Gitterboden.jpg) zeigt Rahmen und Maschen, aber nicht die tragende Kante an beiden modellierten Kreuzungen im Querschnitt. Dafür reichen als nächste Geometriegrundlage gezielte Seiten- oder Nahaufnahmen der beiden Radbahnen mit Bezug zur Oberkante. Lokale Höhenkante, loser Rand und mehr als 37 mm freie Spannweite sind mit dem bestehenden Modell nicht abgedeckt. |
| Lauf auf den Stegen | Das [starre Radmodell](Gitterpruefung.md#übergang-zwischen-gitter-und-festem-boden) begrenzt im inneren 33-mm-Maschenfeld die Geometrie, nicht den Stoß. Die allgemeine Gittertragfähigkeit wird wie vorgegeben angenommen. | Belegen, dass Rad und Stege örtliche Last und Lastwechsel an den Kanten vertragen. Die Zahl gleichzeitig tragender Stege, deren einzelne Lastanteile und die Stoßlast fehlen. Aus der nominellen Radbreite und der Gittertragfähigkeitsannahme allein folgen weder gute Laufeigenschaften noch ein schadfreier Betrieb. |
| Parkauflage und Fixierung | Im Parkstand liegt nur der Schwenkkreis bei (1070, 856) auf dem Gitter. [Bei Ausfall dieses Kontakts](Gitterpruefung.md#parken-mit-einer-rolle-über-dem-gitter) liegt die mittige Lastprojektion auch mit berücksichtigter Schwenkausladung außerhalb der verbleibenden Aufstandsfläche. Die 510.231 sperrt das Rad, nicht den Lenkkranz. | Dauerhafte Auflage und ausreichende Lastverteilung in der tatsächlichen Parkstellung belegen, einschließlich Rad und einzelner Stege. Haltewirkung gegen Rollen und Schwenken nachweisen, ohne den freien Auszug vor M1 einzuengen. Aus der Radbremse allein folgt keine sichere Fixierung. |

Die [Detailrechnung zum Gitter](Gitterpruefung.md) bleibt Grundlage für die Bewertung. M1s Standfall von 120 kg brutto gehört allein zur Parkprüfung; die für den Rollenkandidaten berechneten **87,8 kg auf einem Rollenbock** sind weder ein Stoßwert noch eine Last, die gleichmäßig auf mehrere Stege verteilt werden darf. Der günstigere RRM420-125 ist kein geometrisch gleichwertiger Ersatz, solange Schwenkhülle, Ausladung und Laufflächenprofil nicht belegt sind.

## Verbleibende Nachweise in der Reihenfolge der Entscheidungen

1. **Vorhandene Rampe und D1 einordnen:** Nutzbare Fahrbreite und Freigang mit den vorhandenen Informationen abgleichen. Die Kantenauflage gilt auf Nutzervorgabe als tragfähig. Die lichte Höhe reicht im Modell bei beiden Bodenbezügen aus. Türblatt und Griff in Offenstellung bleiben getrennt vom Höhenmaß zu betrachten. Keine weiteren Angaben zur Verschraubung anfordern.
2. **Bewegte Last einordnen:** Fertig ausgerüstete Masse, Schwerpunkt sowie Griff- und Rollenanschlüsse getrennt von der Bedienannahme betrachten. Die zulässige bewegte Masse bleibt offen. Die M1-Punkte dieses Blatts werden nicht erneut abgefragt; daraus folgt keine Freigabe der Rollen- oder Korpusanschlüsse aus anderen Prüfblättern.
