# C3: rollender Grundrahmen und Gitterquerung

## Fertigungsvorgabe

Für C3 gilt die [projektweite Fertigungsvorgabe](../../README.md#fertigungsvorgabe): gerade Zuschnitte, einfache Befestigungsbohrungen im Holz und Verschraubungen mit unveränderten Kaufteilen.

Weder die unten beschriebene geschweißte Rollenaufnahme noch der [Holzvergleich mit ausgearbeiteten Absätzen](KLT-C3-Holzaufnahme.md) und [Holznase](KLT-C3-Kaufanschluesse.md) werden weiterverfolgt. Die [aktuelle Zuschnittvariante](KLT-C3-Zuschnitt.md) prüft gerade Querträger, einzelne Distanzhölzer und sichtbare Kaufverbinder. Das dort dokumentierte [Auflagerbild](KLT-C3-Zuschnitt.md#vorläufiges-auflagerbild-und-nächste-prüfungen) ersetzt die frühere Prüfgeometrie für #5, ist aber nicht freigegeben.

Der [Grundrahmen](KLT-C3-Grundrahmen.svg) verbindet alle vier Pfosten mit den eingerückten Rollen. Die rechte Rollenspur liegt im [Stellplatzvergleich](KLT-C3-Fahrwerk.md#prüfposition-zwischen-p1-und-wand) zwischen Rohr und Kabelschacht und verfehlt die Gitteröffnungen P1 und P2. **Kritisch bleibt die tragfähige Auflage der rechten Vorderrolle beim Parken:** Fällt diese Auflage aus, liegt bereits eine mittige Last im Modell außerhalb des verbleibenden Aufstandsdreiecks. Eine Park- oder Fahrfreigabe folgt daraus nicht.

## Fertigungsvorgabe

Für C3 gilt laut Nutzerangabe vom 2027-01-01 in [#4](https://github.com/ChrisLasar/regalplanung/issues/4): Es sind nur Holzarbeiten und das Verbauen fertig kaufbarer Teile vorgesehen. Schweißen – auch als Auftragsarbeit – und Metallsonderanfertigungen sind ausgeschlossen. Die offenen Anschluss- und Freigangnachweise bleiben bestehen.

## Aufbau des Grundrahmens

**Verworfener Stahlvergleich.** Die folgenden Maße sind nicht die Zuschnittvariante.

Zwei seitliche Längsholme tragen die vier Pfosten direkt. Zwei Querriegel zwischen den Holmen liegen auf den vorderen und hinteren Rollenachsen. Sie tragen die Rollen und die unterste Sperrholzablage. Die Rollen sitzen **unter den Querriegeln**, nicht unter den vier Pfosten. Es braucht weder einen zusätzlichen Sockel noch einen zweiten Satz Riegel unter der Ablage. Die Ablage liegt auch auf den über die Pfostenflucht nach innen reichenden Holmen.

| Anzahl | Teil | Prüfmaß |
|---:|---|---|
| 2 | Seitliche Längsholme | 433 × 60 × 60 mm; hinten 7 mm eingerückt |
| 2 | Querriegel für die Rollen | 1158 × 80 × 60 mm; Achsen je 100 mm von Vorder- bzw. Hinterkante des Regals |
| 1 | Unterste Sperrholzablage | 1218 × 428 × 18 mm; auf den Rahmen gelegt |
| 4 | Rollenaufnahmen | Rechts 340 mm, links 100 mm vom jeweiligen Rahmenende nach innen. Lokale Stahlaufnahmen für die Inter-Rollen 510.231. |

Die [Anschlusszeichnung](KLT-C3-Grundrahmen-Anschluesse.svg) zeigt die abgesenkte Rollenaufnahme, die Winkelpaare an den Querriegelstößen und zwei orthogonale Laschen je Pfostenfuß. Das [Anschlussblatt](KLT-C3-Grundrahmen-Anschluesse.md) enthält Lastpfad, Vorbemessung, Einbaumaße und Grenzen. Das [Fußdetail des stehenden Vergleichs](KLT-C3-Fussknoten.md) ist nicht übertragbar. Die C3-Anschlüsse und -Rollenlage gelten nicht für C4.

Die Montagefläche liegt **70 mm unter dem Holz**, bei `z = 105 mm`; damit bleiben Holzunterkante `z = 175 mm` und Unterkante der Ablage `z = 235 mm`. Die Ablageoberkante liegt rechnerisch bei **253 mm**. Im Rohrband bleibt nominal das Holz das tiefste Bauteil. Seitlich auskragende Aufnahmeteile und Befestiger sind im [Freigangsnachweis des Entwurfs](KLT-C3-Grundrahmen-Anschluesse.md#freigang-auf-der-geraden-spur-und-an-d1) berücksichtigt.

## Rechte Rollenspur auf dem Gitter

Das [Gitteraufmaß G01 bis G04](../../Messpunkte/Messpunkte.md#b07-maschen-rahmen-und-übergänge) nennt 33 mm lichte Maschenweite und keinen allgemeinen Niveauversatz. Für die C3-Spur meldet der Nutzer [höhengleiche Fugen bis 5 mm und keine zusätzlichen Stege am Parkpunkt](../../Messpunkte/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3). Die rechte Rollenachse fährt im Prüfgrundriss bei `x = 920 mm`. In der verfügbaren CAD-Pedalstellung reicht der Schwenkkreis R 101 mm von `x = 819` bis `1021 mm`; mit Stahlaufnahme reicht die Einbauhülle bis `x = 1023 mm`. Die am weitesten nach links reichende der beiden bekannten Gitteröffnungen endet bei `x = 540 mm`. Der Abstand der Hülle zur Öffnung beträgt in `x` damit mindestens 279 mm. Das gilt für die gerade Spur, nicht für das Rangieren bis in diese Spur.

Beim vollständigen Einschieben vom Gang über `y = 0` überqueren beide rechten Rollen die vordere Gitterkante. Die hintere rechte Rolle verlässt das Gitter bei `y = 1000`; die vordere bleibt in der Prüfparkposition bei `y = 850` auf dem Gitter. Die linke Rollenhülle beginnt bei `x = 1657 mm` und bleibt außerhalb des Gitters. Die Koordinaten bezeichnen die Drehachsen, nicht die tatsächlichen Radaufstände. Deren Lage zu Stegen und Gitterkanten wird mit der konkreten Rolle abgeglichen.

Für ein starres Vergleichsrad **Ø 125 mm** ergibt das [Modell](klt_c3_grundrahmen.py) rund 0,05 mm Absenkung über einer beidseitig tragenden 5-mm-Fuge, 2,22 mm über einer geraden 33-mm-Öffnung und 4,52 mm über der idealisierten Maschendiagonale. Diese Werte beschreiben nur zwei feste Auflagerkanten im Querschnitt. Sie belegen weder eine ausreichende Laufflächenbreite noch die Auflage auf den realen Stegen, die Verformung der Lauffläche oder die Tragfähigkeit. Für die Rollenwahl ist daher die Breite **einer durchgehenden Lauffläche** zu prüfen, nicht bloß die Gesamtbreite eines Doppelrads.

## Parkauflage und nächste Entscheidung

Bei gleichmäßig verteilter, mittig angenommener Gesamtlast gehen wegen der nach innen gerückten rechten Rollen rund **64 % der statischen Last auf die rechte Seite**. Das ist die Summe beider Rollenreaktionen, keine garantierte Aufteilung zwischen ihnen. Der Vergleich setzt die Radaufstände in die Drehachsen und vernachlässigt Schwenkstellung, Bodenunebenheiten und Lastversatz.

Fällt die vordere rechte Rolle auf dem Gitter als Auflager aus, liegt die mittige Lastprojektion bei dieser Geometrie **33 mm außerhalb des Dreiecks** aus den drei übrigen Rollen. Daher muss die rechte Vorderrolle am Parkpunkt dauerhaft tragfähig aufliegen und fixiert sein. Alternativ braucht C3 eine anders gewählte Parklage oder eine zusätzliche nachgewiesene Parkauflage auf tragfähigem Boden. Eine Radbremse allein löst einen fehlenden Aufstand nicht.

**Hinweis zur Tragfähigkeit:** Die betroffenen Gitterbereiche müssen die maßgebende Einzelradlast beim Befahren und am Parkpunkt aufnehmen können. Die Tragfähigkeit ist nicht nachgewiesen. Das geometrische Aufmaß ersetzt diesen Nachweis nicht und gibt weder das Parken noch das Befahren des Gitters frei.

Die Gitterübergänge und die Parkzone mit dem bevorzugten Rollenkandidaten abgleichen. Die Parkzone ohne Annahme einer günstigen Lage zu einzelnen Stegen bewerten. Die tragende Gitterkante und den Parkauflagerbereich bestätigen und die abgesenkte Aufnahme am Muster prüfen. Dazu Montageplatte, Schwenkhülle und Laufbreite mit den tatsächlichen Verhältnissen abgleichen. Die [statischen Prüfwerte und Hebelarme aus den C3-Lastfällen](KLT-C3-Lastfaelle.md#statische-radreaktionen-und-vorläufige-übergabe) liegen der Vorbemessung zugrunde. Die maßgebenden Radlasten für Parken und Querung bleiben bis zum örtlichen Abgleich offen; dort sind auch die Befestigerdaten und die reale Einbauhülle zu bestätigen.

Das frühere Auflagerbild der Stahlvariante und der stehende Sockelvergleich gelten nicht für #5.

Beide Zeichnungen neu erzeugen: `python3 -B Planung/KLT/klt_c3_grundrahmen.py`; prüfen mit `--check`.
