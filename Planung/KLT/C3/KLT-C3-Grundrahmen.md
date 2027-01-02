# C3: rollender Grundrahmen und Gitterquerung

## Fertigungsvorgabe

Für C3 gilt die [projektweite Fertigungsvorgabe](../../../README.md#fertigungsvorgabe): gerade Zuschnitte, einfache Befestigungsbohrungen im Holz und Verschraubungen mit unveränderten Kaufteilen. Laut Nutzervorgabe in [#4](https://github.com/ChrisLasar/regalplanung/issues/4) vom 2027-01-01 sind Schweißen und Metallsonderanfertigungen auch als Auftragsarbeit ausgeschlossen.

## Aufbau des Grundrahmens

Auf Nutzervorgabe wird ohne Herstelleranfragen umgeplant. Im [neuen Prüfentwurf](KLT-C3-Quertraeger-unter-Holmen.md#neuer-bevorzugter-prüfentwurf-längsholme-außen-unten) tragen durchlaufende Querträger direkt auf den Rollen und die tieferen Längsholme liegen seitlich neben dem Rohr. Weder K378 noch lokale Distanzblöcke sind nötig. Für die Rollenaufnahme liegt der [aktuelle Prüfstand zur Direktverschraubung](KLT-C3-Rollenbefestigung.md) vor; ein abnahmefähiger Gesamtanschluss ist wegen Plattenauflage, Toleranzen und Einbauraum weiterhin offen. Im Gegenvergleich kollidiert ein tiefer, durchlaufender Querträger auf der niedrigen Direktrolle mit dem Rohr. Der [frühere Zuschnittentwurf](KLT-C3-Zuschnitt.md) samt Inter-Rollen-Aufnahme und Kaufverbindern ist keine Anschlussgrundlage mehr. Seine Radachsen und sein [Auflagerbild für #5](KLT-C3-Zuschnitt.md#vorläufiges-auflagerbild-und-nächste-prüfungen) bleiben bis zum Variantenabgleich unveränderte Vergleichsgrößen, keine Freigabe. Für C4 wird nichts übernommen.

Die ältere [Prüfgeometrie des Stahlvergleichs](../Archiv/C3/KLT-C3-Grundrahmen-Anschluesse.md#aufbau-des-grundrahmens-im-stahlvergleich) bleibt nur als Bezugsstand für bereits dokumentierte Modellrechnungen erhalten.

## Rechte Rollenspur auf dem Gitter

**Bezugsstand der folgenden Spur- und Lastvergleiche:** frühere Prüfposition, nicht das aktuelle Auflagerbild aus dem Zuschnittentwurf.

Das [Gitteraufmaß G01 bis G04](../../../Aufmass/Messpunkte.md#b07-maschen-rahmen-und-übergänge) nennt 33 mm lichte Maschenweite und keinen allgemeinen Niveauversatz. Für die C3-Spur meldet der Nutzer [höhengleiche Fugen bis 5 mm und keine zusätzlichen Stege am Parkpunkt](../../../Aufmass/Messpunkte.md#stellplatz-gitterspur-und-fahrweg-von-c3). Die rechte Rollenachse fährt im Prüfgrundriss bei `x = 920 mm`. In der verfügbaren CAD-Pedalstellung reicht der Schwenkkreis R 101 mm von `x = 819` bis `1021 mm`; mit Stahlaufnahme reicht die Einbauhülle bis `x = 1023 mm`. Die am weitesten nach links reichende der beiden bekannten Gitteröffnungen endet bei `x = 540 mm`. Der Abstand der Hülle zur Öffnung beträgt in `x` damit mindestens 279 mm. Das gilt für die gerade Spur, nicht für das Rangieren bis in diese Spur.

Beim vollständigen Einschieben vom Gang über `y = 0` überqueren beide rechten Rollen die vordere Gitterkante. Die hintere rechte Rolle verlässt das Gitter bei `y = 1000`; die vordere bleibt in der Prüfparkposition bei `y = 850` auf dem Gitter. Die linke Rollenhülle beginnt bei `x = 1657 mm` und bleibt außerhalb des Gitters. Die Koordinaten bezeichnen die Drehachsen, nicht die tatsächlichen Radaufstände. Deren Lage zu Stegen und Gitterkanten wird mit der konkreten Rolle abgeglichen.

Für ein starres Vergleichsrad **Ø 125 mm** ergibt das [Modell](klt_c3_grundrahmen.py) rund 0,05 mm Absenkung über einer beidseitig tragenden 5-mm-Fuge, 2,22 mm über einer geraden 33-mm-Öffnung und 4,52 mm über der idealisierten Maschendiagonale. Diese Werte beschreiben nur zwei feste Auflagerkanten im Querschnitt. Sie belegen weder eine ausreichende Laufflächenbreite noch die Auflage auf den realen Stegen, die Verformung der Lauffläche oder die Tragfähigkeit. Für die Rollenwahl ist daher die Breite **einer durchgehenden Lauffläche** zu prüfen, nicht bloß die Gesamtbreite eines Doppelrads.

## Parkauflage und nächste Entscheidung

Bei gleichmäßig verteilter, mittig angenommener Gesamtlast gehen wegen der nach innen gerückten rechten Rollen rund **64 % der statischen Last auf die rechte Seite**. Das ist die Summe beider Rollenreaktionen, keine garantierte Aufteilung zwischen ihnen. Der Vergleich setzt die Radaufstände in die Drehachsen und vernachlässigt Schwenkstellung, Bodenunebenheiten und Lastversatz.

Fällt die vordere rechte Rolle auf dem Gitter als Auflager aus, liegt die mittige Lastprojektion bei dieser Geometrie **33 mm außerhalb des Dreiecks** aus den drei übrigen Rollen. Daher muss die rechte Vorderrolle am Parkpunkt dauerhaft tragfähig aufliegen und fixiert sein. Alternativ braucht C3 eine anders gewählte Parklage oder eine zusätzliche nachgewiesene Parkauflage auf tragfähigem Boden. Eine Radbremse allein löst einen fehlenden Aufstand nicht.

**Hinweis zur Tragfähigkeit:** Die betroffenen Gitterbereiche müssen die maßgebende Einzelradlast beim Befahren und am Parkpunkt aufnehmen können. Die Tragfähigkeit ist nicht nachgewiesen. Das geometrische Aufmaß ersetzt diesen Nachweis nicht und gibt weder das Parken noch das Befahren des Gitters frei.

Die Gitterübergänge und die Parkzone mit dem bevorzugten Rollenkandidaten abgleichen. Die Parkzone ohne Annahme einer günstigen Lage zu einzelnen Stegen bewerten. Die tragende Gitterkante und den Parkauflagerbereich bestätigen und die abgesenkte Aufnahme am Muster prüfen. Dazu Montageplatte, Schwenkhülle und Laufbreite mit den tatsächlichen Verhältnissen abgleichen. Die [statischen Prüfwerte und Hebelarme aus den C3-Lastfällen](KLT-C3-Lastfaelle.md#statische-radreaktionen-und-vorläufige-übergabe) liegen der Vorbemessung zugrunde. Die maßgebenden Radlasten für Parken und Querung bleiben bis zum örtlichen Abgleich offen; dort sind auch die Befestigerdaten und die reale Einbauhülle zu bestätigen.

Das frühere Auflagerbild der Stahlvariante und der stehende Sockelvergleich gelten nicht für #5.

Aktuelle Zuschnittzeichnungen neu erzeugen: `python3 -B -m Planung.KLT.C3.klt_c3_grundrahmen`; prüfen mit `--check`.
