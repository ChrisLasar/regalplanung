# C3: Rollenvergleich und Montagehülle

**Für die aktuelle [Zuschnittvariante](KLT-C3-Zuschnitt.md) wird die Inter-Rollen 510.231 mit einzelnem geradem Distanzholz weiter geprüft.** Die nachfolgenden Maße zur früheren abgesenkten Aufnahme sind Vergleichswerte; die Produktdaten bleiben relevant. Die Endauswahl braucht beide Pedalstellungen, den örtlichen Gitter- und Fahrwegabgleich sowie die bemessene Aufnahme. Die Radbremse sperrt den Lenkkranz nicht. Kauf, Bohrung, Parken und Fahrt sind nicht freigegeben.

**Fortsetzung für #4 und #7:** Auf Nutzervorgabe ohne Herstelleranfragen umplanen. Inter-Rollen 510.231 ist nicht mehr die Anschlussgrundlage. Kappa und Delta werden mit [durchlaufenden Querträgern und tieferen Seitenholmen](KLT-C3-Quertraeger-unter-Holmen.md#neuer-bevorzugter-prüfentwurf-längsholme-außen-unten) neu verglichen. Der zugehörige [Anschlussprüfstand zur Direktverschraubung](KLT-C3-Rollenbefestigung.md) ist der aktuelle Eintrag für #22. Die nachstehenden Abschnitte dokumentieren den früheren Vergleich und die Maßquellen, keine Teileauswahl.

## Vergleich der Kandidaten

Die Tabelle verwendet Herstellerangaben je Rollenbock (Abruf 2026-12-31). Die Laufbelagbreite gehört jeweils zu **einem** Einzelrad. Die wirksame Breite der zusammenhängenden Auflage auf den Gitterstegen ist für keine Rolle belegt. Der Höhenvergleich setzt eine Montagefläche bündig zur Rahmenunterkante und einen ebenen, unverformten Boden an.

| Kandidat | Bauhöhe | Rad-Ø × Laufbelagbreite | Nenntraglast bei 4 km/h / statisch | Bremse und Schwenkradius laut Hersteller | Nennabstand der Rahmenunterkante zum Rohr |
|---|---:|---:|---:|---|---:|
| [TENTE Alpha 3477UER125P62](https://www.tente.com/en-de/swivel-castor-with-total-lock-125-mm/3477uer125p62) | 155 mm | 125 × 40 mm, Elastikreifen | 250 / 500 kg | Totalfeststeller, 123 mm | 5 mm |
| [TENTE Kappa load 9652ITP125P63 CL67](https://www.tente.com/en-de/swivel-castor-with-total-lock-head-end-of-castor-125-mm/9652itp125p63-cl67) | 170 mm | 125 × 50 mm, PUR | 500 / 1000 kg | Vorgelagerter Totalfeststeller, 112,5 mm | 20 mm |
| [TENTE Delta 3642ITP125P63 f.d-lock](https://www.tente.com/en-de/swivel-castor-with-total-lock-head-end-of-castor-125-mm/3642itp125p63-f.d-lock) | 178 mm | 125 × 50 mm, PUR | 500 / 1000 kg | Vorgelagerter Totalfeststeller, 117,5 mm | 28 mm |
| [CASCOO DAU5, EAN 4260654035292](https://www.der-rollende-shop.de/mediafiles/Datenblatt/Datenblatt_THPKKWC125DAU5D0N.pdf) | 165 mm | 125 × 40 mm, PUR | 350 kg dynamisch nach Datenblatt; statisch nicht angegeben | Totalfeststeller; Pedal reicht laut Zeichnung 128 ± 2 mm von der Lenkachse | 15 mm |
| [Inter-Rollen 510.231](https://www.inter-rollen.de/schwerlast-lenkrolle-mit-bremse-75-mm-600-kg.html) | 105 mm | 75 × 50 mm, Polyamid | 600 kg laut Anbieter; Prüfgeschwindigkeit und statische Nennlast nicht angegeben | Radbremse; 101 mm Rechenradius für die verfügbare CAD-Stellung | −45 mm direkt; 25 mm mit der Prüfaufnahme unten |

Die Kappa gewinnt gegenüber der Delta 5 mm Schwenkraum je Richtung, verliert aber 8 mm nominellen Rohrfreigang. Ihre 135 × 110 mm große Platte passt ebenfalls nicht vollständig auf den Querriegel. Bei der CASCOO stehen 107,5 mm in der Maßtabelle, doch das Pedal ragt laut Zeichnung weiter hinaus. Die Nennprojektion des Pedals allein schneidet beim Schwenken den nur 250 mm breiten Korridor zwischen Rohr und Kabelschacht. Die Alpha lässt bei direkter Montage nur 5 mm vertikalen Abstand und mit ihrem Schwenkradius keine seitliche Nennreserve zur Rohrkante.

## Prüfaufnahme für die Inter-Rollen 510.231

Das [Rollendetail der Inter-Rollen 510.231](KLT-C3-Rollendetail-Inter-Rollen-510-231.svg) setzt die Montagefläche lokal **70 mm unter die Rahmenunterkante**. Aus 105 mm Rollenbauhöhe werden am Rahmen die [angesetzten 175 mm](KLT-C3-Fahrwerk.md#prüfposition-zwischen-p1-und-wand). Die Aufnahme bleibt an der Rollenachse. Ein durchgehender Unterzug oder lose gestapelte Distanzstücke sind nicht angesetzt.

### Rad, Gabel, Bremse und Montageplatte

Die [Anbieter-STEP-Datei](https://drive.google.com/uc?export=download&id=1cxHzculW9LUpfvPu946n2OF9_9Lmv8fR) zeigt eine unbelastete Pedalstellung (Dateikopf `510.231.stp`, 2026-01-13; Abruf 2027-01-01). Die Maße beziehen sich auf die Mitte der Lenkachse und den ebenen Radaufstand. Die Körpernummern beziehen sich auf den Gmsh-Import dieser Datei.

| Bauteil | Befund im CAD und Grenze der Aussage |
|---|---|
| Rad (1) | Ø 75 × 50 mm; Mitte 37,5 mm über Aufstand und 17,5 mm aus der Lenkachse. Bei 2 mm Absenkung verbleibt ein 48 mm breiter Querabschnitt im unbelasteten Profil. Das ist keine gemessene Gitterkontaktbreite. |
| Gabel (36), Achsbefestigung (2-12) | Gabelunterkante rund 21,5 mm über Aufstand; Achsbefestigung ragt seitlich über den Laufbelag hinaus. Für die Rampenrechnung gelten die nach außen gerundeten Quader im [Rechenmodell](klt_c3_fahrwerk.py). |
| Radbremse (61-65) | Das Pedal (62) reicht in Längsprojektion knapp 97 mm ab der Lenkachse, auf derselben Seite wie die Radachse. Die Bremse sperrt laut Anbieter nur das Rad. Zweite Endstellung, Zwischenstellungen und Platz für den Fuß sind nicht bemaßt. |
| Schwenkhülle | Die Auswertung aller Körper außer der festen Platte ergibt 97,35 mm als Untergrenze und 100,01 mm als Obergrenze für den Radius in der gelieferten Stellung. Für den Grundrissvergleich gilt aufgerundet **R 101 mm**, ohne Bedienraum. |
| Montageplatte (13) | Die Befestigungsebene im STEP misst **105 × 85 mm**; die Blechstärke an den Öffnungen beträgt 4 mm. Die [Produktseite](https://www.inter-rollen.de/schwerlast-lenkrolle-mit-bremse-75-mm-600-kg.html) nennt 105 × 80 mm im Text und 105 × 85 mm in der Maßtabelle. Für die Aufnahme gilt der größere Umriss bis zur Musterprüfung. |
| Lochbild (13) | Die Außenzentren der vier Langlöcher liegen bei `x = ±40 mm`, `y = ±30 mm` (Nennlochbild 80 × 60 mm). Die Innenzentren liegen bei `x = ±37 mm`. Damit sind die Öffnungen im CAD **12 × 9 mm** lang, mit dem Langloch parallel zur 105-mm-Kante. Der Anbieter nennt Ø 9 mm. Das Muster entscheidet über die tatsächlich gelieferte Ausführung. |

Bei Ausrichtung der 105-mm-Kante parallel zum Querriegel ragt die angesetzte Platte beidseitig 2,5 mm über den 80-mm-Riegel. Die Lochmitten liegen nominal 10 mm von der Holzkante entfernt. Das belegt keinen ausreichenden Holzrandabstand. Der frühere Entwurf mit Stahlsohle ist wegen der Fertigungsvorgabe verworfen. Der [neue Holzabsatz aus #4](../Archiv/C3/KLT-C3-Holzaufnahme.md) prüft eine gedrehte Rollenplatte auf verbreitertem Holz. Die Befestigerhülle am Drehkranz bleibt am Muster zu prüfen.

Mit [CAD-Auswertung](rollen_cad_huelle.py) und Gmsh nachrechnen: `python3 Planung/KLT/C3/rollen_cad_huelle.py 510.231.step --platte 13 --rad 1 --halbbreite 24`.

### Abgleich mit dem vorhandenen Aufmaß

Die folgenden Abstände kombinieren das [Aufmaß zu Rohr und Kabelschacht](../../../Aufmass/Messpunkte.md#bodenhindernisse-an-c3-rohr-und-kabelschacht), die [C3-Angaben zu Gitter und Fahrweg](../../../Aufmass/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) und die [Planachsen](KLT-C3-Fahrwerk.md#prüfposition-zwischen-p1-und-wand). Die Ergebnisse gelten ohne Einbau- und Fahrabweichungen, ohne Verformung und nur für die dokumentierte CAD-Pedalstellung.

| Prüfstelle | Geometrisches Ergebnis | Fehlender Nachweis |
|---|---|---|
| Rohr und Kabelschacht, gerade Spur | Auf Achse `x = 920 mm` reicht die Hülle von `x = 819 bis 1021 mm`. Seitlich bleiben **21,5 mm zum Rohr** und **26,5 mm zum Kabelschacht**. Vertikal bleiben **25 mm** vom 150 mm hohen Rohr bis zur Rahmenunterkante. Über beide Hindernisse darf kein tieferer Teil ragen. | Reale Breite und Höhe einschließlich Schellen und Deckelkanten, Höhenprofil der Radspur, tiefster Befestiger und Bewegung bis zur geraden Spur. Der tatsächliche kleinste Abstand ist offen. |
| Gitteröffnungen und Parkpunkt | In der geraden Spur bleibt die rechte Hülle mindestens 279 mm in `x` von P1/P2 entfernt. Vorne rechts läuft die Mitte des Aufstands um `(920, 850)` auf R 17,5 mm. Einschließlich halber Nennradbreite bleibt die starre Aufstandslinie auf ebener Fläche innerhalb R 30,6 mm. Ihr `y`-Bereich liegt damit zwischen 819,4 und 880,6 mm, nominell auf dem Gitter. | Tragfähige Auflage und Fixierung in der Parkzone nachweisen, ohne eine günstige Lage zu einzelnen Stegen vorauszusetzen. |
| Maschen und Übergänge | Die 33 mm lichte quadratische Masche hat 46,7 mm Diagonale. Der CAD-Querabschnitt bei 2 mm Absenkung übertrifft diesen Wert um rund 1,3 mm. Über der gemeldeten 5-mm-Fuge ergibt das Starradmodell rund 0,084 mm Absenkung, sofern beide Ränder gleich hoch sind und tragen. Die Fugen sind laut Nutzerangabe höhengleich. | Tragende Kante an beiden Querungen. Die Zahlen belegen weder wirksame Kontaktbreite noch Tragfähigkeit bei der [maßgebenden Einzelradlast](KLT-C3-Lastfaelle.md). |
| D1, Boden | Bei 60 mm Höhenwechsel und 250 mm waagerechtem Lauf ist im [Rampenmodell](klt_c3_fahrwerk.py) der kleinste Quaderabstand **7,3 mm an der Gabel**, bei 200 mm Lauf **4,2 mm**. Bei beiden Läufen bleiben 115,0 mm unter dem Rahmen und 45,0 mm bis zur Ebene der Aufnahme. | Die Nutzerangaben zu den Rampenanschlüssen stützen den bündigen Ansatz. Zweite Pedalstellung, endgültige Befestiger und Toleranzen bleiben offen. Das Modell setzt gerade Fahrt mit längs ausgerichteten Rollen voraus. |
| D1, Durchgang und Kurven | Die Hüllhöhe über dem oberen Boden beträgt im Modell 1734,3 mm. Zur [für D1 berichteten lichten Höhe von 1965 mm](../../../Aufmass/Messpunkte.md#grundlage-für-den-abgleich-an-d1) bleiben rund 231 mm bei oberem oder 171 mm bei unterem Bodenbezug. Die Querhülle bei gerader Fahrt ist 442 mm breit. Mit 1292 × 442 mm findet das [Rastermodell](../../transportmodell.py) Wege in allen vier Modellkurven. | Für den [D1-Abgleich](KLT-C3-Fahrwerk.md#prüfabmessungen-für-die-gerade-fahrt-durch-d1) gilt die bestätigte Türbreite; der Weg bis zur Rampe gilt auf Nutzervorgabe als frei. Der Schlussabgleich berücksichtigt Tür und Griff in Fahrstellung. Das Rastermodell enthält weder Stellplatz noch Rampe oder geöffnetes Türblatt. |

Der [Rampenvergleich](klt_c3_fahrwerk.py) prüft die Unterkanten umschließender Quader in beiden Längsausrichtungen der Rolle. Nachrechnen: `python3 -m Planung.KLT.C3.klt_c3_fahrwerk --inter-rollen`. Ein kleinerer Rasterabstand von 0,125 statt 0,25 mm ändert die Quaderabstände um weniger als 0,01 mm.

Für den [neuen Holzabsatz](../Archiv/C3/KLT-C3-Holzaufnahme.md) sind die Nennreserven kleiner als für die Rolle allein: 12,5 mm zum Rohr und 17,5 mm zum Schacht. Die Tabellenwerte für D1 enthalten den Holzabsatz noch nicht; dessen separater [Rampen- und Freigangvergleich](../Archiv/C3/KLT-C3-Holzaufnahme.md#rohrfreigang-und-d1) verwendet die neue linke Rollenlage.

Für die Endauswahl in [#7](https://github.com/ChrisLasar/regalplanung/issues/7) die Abzüge je Prüfstelle getrennt erfassen: seitlich Spurabweichung und gemeinsamer Bauteilüberstand; vertikal Niveauversatz, Einbauabweichung und Verformung. Die genannten Nennabstände sind keine zulässigen Toleranzen. Ohne bestätigte Gitterauflage bleibt ein separates tragfähiges Parkauflager oder eine andere Parkposition als Alternative zu prüfen.

## Ausgeschiedener Direktanschrauber: TENTE Delta

Die Delta dient als Vergleich für die Montage ohne Höhenversatz. Der folgende Abgleich gilt für diese Rolle, nicht für die bevorzugte Aufnahme.

### Rad, Gabel, Feststeller und Platte der Delta

Das [TENTE-Datenblatt mit Seitenansicht, Draufsicht und Gabelschnitt](https://www.tente.com/media/a5/75/a0/1795608905/TI_990833694_3642ITP125P63fd_lock_en_gb.pdf#page=2) ist die Maßquelle zur EAN `4031582337419`. Die [Rollendetail der TENTE Delta](KLT-C3-Rollendetail-TENTE-Delta.svg) setzt Platte und Schwenkhülle in die Prüfgeometrie des Regals ein.

| Bauteil | Dokumentierte Maße und Grenzen |
|---|---|
| Rad | Ø 125 mm, durchgehender PUR-Laufbelag laut Datenblatt 50 mm breit; Radachsenmitte nominal 62,5 mm über dem Boden und 55 mm von der Lenkachse versetzt. Das Profil der belasteten Auflage ist offen. |
| Gabel und Drehkranz | Verstärkte Stahlblechgabel, Dom-Ø 94 mm, veröffentlichte Gesamtbreite 94 mm. Seite 2 zeigt Gabel, Achsschraube und Drehkranz im Schnitt; die niedrigste Gabel- bzw. Schraubenkante ist nicht einzeln bemaßt. |
| Feststeller | Sperrt Rad und Drehkranz gemeinsam. Die Zeichnung zeigt 112 mm von der Drehachse bis zum dargestellten Pedalende auf der vom Radversatz abgewandten Seite. Pedalhub, Bedienraum und niedrigste Pedalkante in beiden Stellungen sind nicht bemaßt. |
| Schwenkhülle | Hersteller-Störkreis Ø 235 mm. Für den Grundrissvergleich wird R 117,5 mm um die Lenkachse angesetzt. Bestätigung der Hülle mit allen Vorsprüngen und Pedalstellungen sowie des Bedienraums am Muster oder im bemaßten Modell steht aus. |
| Montageplatte | 137 × 105 mm; vier Befestigungsöffnungen, Quermaß 11 mm; Lochabstände 105 × 75/80 mm laut Zeichnung. Bei Längsseite parallel zum Querriegel liegen die Lochmitten nominal bei ±52,5 mm in Riegellängsrichtung und ±37,5 bzw. ±40 mm quer dazu. |

Auf dem [80 mm tiefen Querriegel der früheren Prüfgeometrie](../Archiv/C3/KLT-C3-Grundrahmen-Anschluesse.md#aufbau-des-grundrahmens-im-stahlvergleich) ragt die Platte bei zentrischer Lage beidseitig 12,5 mm über. Die Lochmitten liegen je nach Lochabstand nur 2,5 mm von der Holzkante entfernt oder direkt darauf. Eine Drehung um 90° vergrößert die benötigte Auflagertiefe auf 137 mm. Auf der linken Seite reicht die längs ausgerichtete Platte bei der aktuellen Achslage zudem 28,5 mm über den Riegelstoß zum Längsholm. Die Delta braucht eine anders ausgelegte Rollenaufnahme. Welche Befestigung und welche Randabstände erforderlich sind, bestimmt die Anschlussbemessung.

### Rohr, Gitter und Fahrweg der Delta

**Der kleinste ausgewiesene Nennabstand ist seitlich am Rohr.** Die folgenden Werte verbinden das [Nutzeraufmaß zu Rohr und Kabelschacht](../../../Aufmass/Messpunkte.md#bodenhindernisse-an-c3-rohr-und-kabelschacht) mit den [Planachsen der Prüfposition](KLT-C3-Fahrwerk.md#prüfposition-zwischen-p1-und-wand). Sie gelten für die Parkposition und, soweit angegeben, für die gerade Einschubspur ohne Seitenversatz. Sie sind keine vor Ort gemessenen Abstände.

| Prüfstelle | Nennvergleich mit der Delta | Was für die Endauswahl fehlt |
|---|---|---|
| Rohr neben der rechten Rollenspur | Hülle bei Achse `x = 920`: `x = 802,5 bis 1037,5 mm`. Zur Rohrkante bei `x = 797,5 mm` bleiben 5 mm, zum Kabelschacht bei `x = 1047,5 mm` 10 mm. | Reale Konturen auf Höhen von Rad, Gabel und Pedal; Seitenspiel, Spurabweichung und Schwenken beim Einfädeln. |
| Rohr unter dem Rahmen | Die 28 mm aus dem Höhenvergleich gelten nur ohne tiefer liegende Teile über dem Rohr. Maßgebend ist der kleinste vertikale Abstand des jeweils tiefsten Teils zur Rohroberkante an derselben Stelle des Fahrwegs. | Höhe jedes Beschlags im Rohrbereich, Bodenprofil, Radabsenkung und Verformung unter Last. Die nominale Bauhöhe darf diese Abzüge nicht ersetzen. |
| Gitterkante im Parkzustand | Vorne rechts liegt die Lenkachse bei `(920, 850)`. Die Mitte des Radaufstands läuft beim Schwenken nominal auf R 55 mm, also bis `y = 905 mm`. Hinten rechts kann die Schwenkhülle bis `y = 972,5 mm` reichen und damit die Gitterkante bei `y = 1000 mm` überdecken. Die Mitte des hinteren Radaufstands bleibt bei ebenem Boden ab `y = 1035 mm` außerhalb. In der geraden Spur bleibt die rechte Hülle mindestens 262,5 mm von den bekannten Öffnungen P1 und P2 entfernt. Die linke Hülle bleibt außerhalb des Gitters. | Tatsächliche Übergangskante und Auflager; tragfähige Auflage der Vorderrolle für die gesamte belegte Aufstandszone und die maßgebende Einzelradlast. |
| Masche und Fuge | [G01 und G03](../../../Aufmass/Messpunkte.md#b07-maschen-rahmen-und-übergänge) nennen 33 mm lichte Maschenweite und etwa 2 bis 3 mm Fuge ohne gemeldeten Niveauversatz. Die Diagonale der idealisierten quadratischen Masche beträgt 46,7 mm. Die 50 mm Nennbreite der Delta liegt nur 3,3 mm darüber. | Wirksame Auflagebreite und lokales Gitterprofil bei verschiedenen Radstellungen prüfen. Die Nennbreitendifferenz belegt weder das Überrollen noch die Tragfähigkeit oder die Parkauflage. |
| D1 und Kurvenweg | Die Hülle ragt an beiden Längsseiten 17,5 mm über den 440 mm tiefen Rahmen hinaus. Gerade mit dem schmalen Ende voraus sind damit 475 mm in Querrichtung anzusetzen. Am wandseitigen Rahmenende reicht die Hülle bis `x = 1875,5 mm`, nominal 24,5 mm vor der nur an P4 erfassten Wandlinie. | Den tatsächlichen Rangierbereich, die Kurven und den Rampenanschluss mit der größeren Hülle abgleichen. |

An D1 sind 60 mm Höhenwechsel an einer einzelnen Kante [erfasst](../../../Aufmass/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1). Für die idealisierte bündige Rampe liefert das [C3-Rampenmodell](klt_c3_fahrwerk.py) mit Delta-Rad, 55 mm Ausladung und unveränderten Planachsen bei 250 und 200 mm waagerechtem Lauf jeweils **118,0 mm minimale Rahmenfreiheit** und **1740,0 mm maximale Hüllhöhe über dem oberen Flurboden**. Die für D1 [berichteten 1965 mm lichte Höhe](../../../Aufmass/Messpunkte.md#grundlage-für-den-abgleich-an-d1) ergeben je nach Bodenbezug rechnerisch rund 225 oder 165 mm Höhenreserve. Gabel, Bremse, Rampenlippen, Türblatt, Griff und nutzbare Rampenbreite fehlen im Modell. Nachrechnen: `python3 -m Planung.KLT.C3.klt_c3_fahrwerk --delta`.

Für die Kurven A und B findet das [Transport-Rastermodell](../../transportmodell.py) mit der umschließenden Rechteckhülle **1302,5 × 475 mm** einen Weg in allen vier Modellfällen. Die Hülle umfasst den seitlichen Beschlagüberstand am Holzrahmen und den weiter auskragenden Schwenkkreis auf der Wandseite. Das Modell enthält keinen Stellplatz, keine Rampe und kein Türblatt in Offenstellung.

```sh
PYTHONPATH=Planung python3 -B - <<'PY'
from transportmodell import tests, weg
for name, wand, start, ziel in tests():
    print(name, weg(wand, start, ziel, (1302.5, 475)))
PY
```

## Übergabe für die Endauswahl

| Abhängigkeit | Eingangsgrößen aus dem Vergleich | Noch zu klären |
|---|---|---|
| [#1: Stellplatz und Fahrweg](https://github.com/ChrisLasar/regalplanung/issues/1) | [Nennabstände und Radaufstandszone](#abgleich-mit-dem-vorhandenen-aufmaß) | [Aufmaß und Nutzerangaben](../../../Aufmass/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) für Stellplatz und D1 verwenden. Parkauflage und Gittertragfähigkeit bleiben für die Endauswahl offen. |
| [#3: Stand-, Park- und Fahrzustände](https://github.com/ChrisLasar/regalplanung/issues/3) | [Ausladung und Radbremse](#rad-gabel-bremse-und-montageplatte), [Nenntraglast](#vergleich-der-kandidaten) | Einzelradlast und Gitterauflage prüfen, einschließlich Verlust des vorderen rechten Aufstands. Fixierung bei freiem Lenkkranz nachweisen. |
| [#4: Grundrahmen und Anschlüsse](https://github.com/ChrisLasar/regalplanung/issues/4) | [Abgesenkte Aufnahme](#prüfaufnahme-für-die-inter-rollen-510231), [Platte und Lochbild](#rad-gabel-bremse-und-montageplatte) | Aufnahme und Befestiger bemessen und deren endgültige Kontur gegen Rohr und Schwenkhülle prüfen. |
