# C3: Rollenvergleich und Montagehülle

**Für C3 ist die Inter-Rollen 510.231 mit einer abgesenkten Rollenaufnahme die bevorzugte Variante.** Das 50 mm breite Einzelrad passt in der dokumentierten CAD-Stellung in die gerade Rollenspur. Eine lokale Aufnahme stellt die Rahmenhöhe her, ohne über das Rohr zu ragen. Die Rolle hat nur eine Radbremse; für das Parken braucht C3 zusätzlich eine nachgewiesene Fixierung. Einen passenden Direktanschrauber mit nachgewiesener Pedalhülle zeigt der Vergleich nicht. Kauf, Bohrung, Parken und Fahrt sind nicht freigegeben.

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

Die [Rollendetail der Inter-Rollen 510.231](KLT-C3-Rollendetail-Inter-Rollen-510-231.svg) setzt die Montagefläche lokal **70 mm unter die Rahmenunterkante**. Aus 105 mm Rollenbauhöhe werden am Rahmen die [angesetzten 175 mm](KLT-C3-Fahrwerk.md#prüfposition-zwischen-p1-und-wand). Über dem Rohr bleiben 25 mm nominal. Die Aufnahme bleibt an der Rollenachse und darf sich mit keinem tieferen Teil in den Rohrbereich erstrecken. Ein durchgehender Unterzug oder lose gestapelte Distanzstücke sind dafür nicht angesetzt.

- **Platte und Lochbild:** Die Anbieterseite nennt 105 × 80 mm im Text, aber 105 × 85 mm in der Maßtabelle. Für die Aufnahme ist die größere Fläche anzusetzen, bis das Muster vermessen ist. Das Lochbild 80 × 60 mm mit Öffnungen Ø 9 mm ist in beiden Angaben gleich. Bei 60 mm quer zum 80-mm-Riegel liegen die Lochmitten geometrisch 10 mm von den Riegelkanten entfernt. Das ist kein Nachweis der Holzrandabstände. Die Aufnahme braucht einen eigenen Anschluss; insbesondere ist der linke Riegelstoß kein Befestigungspunkt. Bemessung und Kollisionsprüfung der Befestiger am Drehkranz gehören zu [#4](https://github.com/ChrisLasar/regalplanung/issues/4).
- **Schwenkhülle und Aufstand:** Die [STEP-Auswertung derselben Produktnummer](../M1-M3/Gitterpruefung.md#m1-breite-alternativrolle-mit-step-daten) liefert in einer Pedalstellung einen oberen Radius von 100,01 mm für die beweglichen Teile. Mit aufgerundeten 101 mm liegt die rechte Hülle bei `x = 819 bis 1021 mm`. Nominal bleiben seitlich **21,5 mm zum Rohr und 26,5 mm zum Kabelschacht**. Mit 17,5 mm Ausladung liegt die Mitte des vorderen rechten Aufstands in `y = 832,5 bis 867,5 mm`. Die Hülle reicht an Front und Rückseite nominal je 1 mm über den Holzrahmen. Die andere Pedalstellung, Bedienraum und Rangierbewegung bleiben zu prüfen.
- **Gitter und Parken:** Der [CAD-Querschnitt des Einzelrads](../M1-M3/Gitterpruefung.md#übergang-zwischen-gitter-und-festem-boden) weist bei 2 mm Absenkung einen 48 mm breiten Querabschnitt aus. Dieses Produktmaß gilt für die Geometrie des Rads; die M1-Lasten und Übergangsnachweise gelten nicht für C3. Der kleinere Durchmesser reagiert stärker auf Stöße und offene Fugen als Ø 125 mm. Für C3 bleiben lokale Gitterauflage, Tragfähigkeit und eine Fixierung gegen Bewegung bei freiem Lenkkranz zu prüfen. Falls der Gitteraufstand nicht nachweisbar ist, ist ein tragfähiges separates Parkauflager oder eine andere Parkposition erforderlich.
- **D1 und Kurven:** Das [Rampenmodell](klt_c3_fahrwerk.py) ergibt bei beiden angesetzten Rampenlängen 115,0 mm Rahmenfreiheit und 1734,3 mm Hüllhöhe über dem oberen Boden. Die untere Ebene der Aufnahme hat im Modell mindestens 45,0 mm Abstand, wenn sie in Längsrichtung innerhalb des Rahmens bleibt. Das Modell enthält weder Gabel noch Pedal oder vorstehende Befestiger. Der [Transportvergleich](../transportmodell.py) findet mit 1292 × 442 mm in allen vier Modellkurven einen Rasterweg. Das ersetzt keinen Abgleich mit Rangierfläche, Rampenprofil, Türblatt und Griff vor Ort.

Die [Anbieter-STEP-Datei](https://drive.google.com/uc?export=download&id=1cxHzculW9LUpfvPu946n2OF9_9Lmv8fR) zeigt nur eine Pedalstellung. In dieser Stellung liegt die Unterkante der Gabel im CAD rund 21,5 mm, die der vorstehenden Achsbefestigung rund 20,5 mm über der ebenen Aufstandsebene. Die Trittfläche reicht in Längsprojektion knapp 97 mm ab der Lenkachse. Diese CAD-Maße gelten unbelastet. Die zweite Pedalstellung und der vollständige Bedienweg sind damit weiterhin offen.

Für die in [#1](https://github.com/ChrisLasar/regalplanung/issues/1) erfasste Fuge bis 5 mm ergibt das Starradmodell höchstens rund 0,084 mm Absenkung, wenn beide Fugenränder auf gleicher Höhe tragen. Das [C3-Aufmaß](https://github.com/ChrisLasar/regalplanung/blob/b9f9c62/Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3) enthält kein separates Höhenprofil der Spur. Eine einseitig nachgiebige Kante kann mit dem Fugenmodell nicht bewertet werden.

Nachrechnen: `python3 Planung/KLT/klt_c3_fahrwerk.py --inter-rollen`. Die CAD-Hülle lässt sich mit `python3 Planung/M1-M3/rollen_cad_huelle.py 510.231.step --platte 13 --rad 1 --halbbreite 24` wiederholen.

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

Auf dem [80 mm tiefen Querriegel](KLT-C3-Grundrahmen.md#aufbau-des-grundrahmens) ragt die Platte bei zentrischer Lage beidseitig 12,5 mm über. Die Lochmitten liegen je nach Lochabstand nur 2,5 mm von der Holzkante entfernt oder direkt darauf. Eine Drehung um 90° vergrößert die benötigte Auflagertiefe auf 137 mm. Auf der linken Seite reicht die längs ausgerichtete Platte bei der aktuellen Achslage zudem 28,5 mm über den Riegelstoß zum Längsholm. Die Delta braucht eine anders ausgelegte Rollenaufnahme. Welche Befestigung und welche Randabstände erforderlich sind, bestimmt die Anschlussbemessung.

### Rohr, Gitter und Fahrweg der Delta

**Der kleinste ausgewiesene Nennabstand ist seitlich am Rohr.** Die folgenden Werte verbinden das [Nutzeraufmaß zu Rohr und Kabelschacht](../../Messpunkte/Messpunkte.md#bodenhindernisse-an-c3-rohr-und-kabelschacht) mit den [Planachsen der Prüfposition](KLT-C3-Fahrwerk.md#prüfposition-zwischen-p1-und-wand). Sie gelten für die Parkposition und, soweit angegeben, für die gerade Einschubspur ohne Seitenversatz. Sie sind keine vor Ort gemessenen Abstände.

| Prüfstelle | Nennvergleich mit der Delta | Was für die Endauswahl fehlt |
|---|---|---|
| Rohr neben der rechten Rollenspur | Hülle bei Achse `x = 920`: `x = 802,5 bis 1037,5 mm`. Zur Rohrkante bei `x = 797,5 mm` bleiben 5 mm, zum Kabelschacht bei `x = 1047,5 mm` 10 mm. | Reale Konturen auf Höhen von Rad, Gabel und Pedal; Seitenspiel, Spurabweichung und Schwenken beim Einfädeln. |
| Rohr unter dem Rahmen | Die 28 mm aus dem Höhenvergleich gelten nur ohne tiefer liegende Teile über dem Rohr. Maßgebend ist der kleinste vertikale Abstand des jeweils tiefsten Teils zur Rohroberkante an derselben Stelle des Fahrwegs. | Höhe jedes Beschlags im Rohrbereich, Bodenprofil, Radabsenkung und Verformung unter Last. Die nominale Bauhöhe darf diese Abzüge nicht ersetzen. |
| Gitterkante im Parkzustand | Vorne rechts liegt die Lenkachse bei `(920, 850)`. Die Mitte des Radaufstands läuft beim Schwenken nominal auf R 55 mm, also bis `y = 905 mm`. Hinten rechts kann die Schwenkhülle bis `y = 972,5 mm` reichen und damit die Gitterkante bei `y = 1000 mm` überdecken. Die Mitte des hinteren Radaufstands bleibt bei ebenem Boden ab `y = 1035 mm` außerhalb. In der geraden Spur bleibt die rechte Hülle mindestens 262,5 mm von den bekannten Öffnungen P1 und P2 entfernt. Die linke Hülle bleibt außerhalb des Gitters. | Tatsächliche Übergangskante und Auflager; tragfähige Auflage der Vorderrolle für die gesamte belegte Aufstandszone und die maßgebende Einzelradlast. |
| Masche und Fuge | [G01 und G03](../../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) nennen 33 mm lichte Maschenweite und etwa 2 bis 3 mm Fuge ohne gemeldeten Niveauversatz. Die Diagonale der idealisierten quadratischen Masche beträgt 46,7 mm. Die 50 mm Nennbreite der Delta liegt nur 3,3 mm darüber. | Wirksame Auflagebreite und lokales Gitterprofil bei verschiedenen Radstellungen prüfen. Die Nennbreitendifferenz belegt weder das Überrollen noch die Tragfähigkeit oder die Parkauflage. |
| D1 und Kurvenweg | Die Hülle ragt an beiden Längsseiten 17,5 mm über den 440 mm tiefen Rahmen hinaus. Gerade mit dem schmalen Ende voraus sind damit 475 mm in Querrichtung anzusetzen. Am wandseitigen Rahmenende reicht die Hülle bis `x = 1875,5 mm`, nominal 24,5 mm vor der nur an P4 erfassten Wandlinie. | Den tatsächlichen Rangierbereich, die Kurven und den Rampenanschluss mit der größeren Hülle abgleichen. |

An D1 sind 60 mm Höhenwechsel an einer einzelnen Kante [erfasst](../../Messpunkte/Messpunkte.md#a-kurve-im-flur-treppenhaus-und-übergang-an-d1). Für die idealisierte bündige Rampe liefert das [C3-Rampenmodell](klt_c3_fahrwerk.py) mit Delta-Rad, 55 mm Ausladung und unveränderten Planachsen bei 250 und 200 mm waagerechtem Lauf jeweils **118,0 mm minimale Rahmenfreiheit** und **1740,0 mm maximale Hüllhöhe über dem oberen Flurboden**. Die für D1 [berichteten 1965 mm lichte Höhe](../M1-M3/D1-und-Gitter-Pruefblatt.md#freigang-an-d1) ergeben je nach Bodenbezug rechnerisch rund 225 oder 165 mm Höhenreserve. Gabel, Bremse, Rampenlippen, Türblatt, Griff und nutzbare Rampenbreite fehlen im Modell. Nachrechnen: `python3 Planung/KLT/klt_c3_fahrwerk.py --delta`.

Für die Kurven A und B findet das [Transport-Rastermodell](../transportmodell.py) mit der umschließenden Rechteckhülle **1302,5 × 475 mm** einen Weg in allen vier Modellfällen. Die Hülle umfasst den seitlichen Beschlagüberstand am Holzrahmen und den weiter auskragenden Schwenkkreis auf der Wandseite. Das Modell enthält keinen Stellplatz, keine Rampe und kein Türblatt in Offenstellung.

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
| [#1: Stellplatz und Fahrweg](https://github.com/ChrisLasar/regalplanung/issues/1) | [Nennhülle und Radaufstandszone](#prüfaufnahme-für-die-inter-rollen-510231) | P1, Wand, Übergänge und Parkauflager entlang der realen Spur erfassen; freie Rangier- und Rampenbreite prüfen. |
| [#3: Stand-, Park- und Fahrzustände](https://github.com/ChrisLasar/regalplanung/issues/3) | [Radaufstand und Radbremse](#prüfaufnahme-für-die-inter-rollen-510231), [Nenntraglast](#vergleich-der-kandidaten) | Einzelradlast und Gitterauflage prüfen, einschließlich Verlust des vorderen rechten Aufstands. Fixierung bei freiem Lenkkranz nachweisen. |
| [#4: Grundrahmen und Anschlüsse](https://github.com/ChrisLasar/regalplanung/issues/4) | [Abgesenkte Aufnahme, Platte und Lochbild](#prüfaufnahme-für-die-inter-rollen-510231) | Aufnahme und Befestiger bemessen und deren endgültige Kontur gegen Rohr und Schwenkhülle prüfen. |
EOF
