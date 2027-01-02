# Regalplanung

Geplant werden zwei mobile KLT-Regale für die Stellplätze C3 und C4. Entwurfsmaße, Lastannahmen und Modellrechnungen sind keine Baufreigaben.

## Fertigungsvorgabe

Diese Vorgabe gilt für **alle Entwürfe im Projekt**: Holz aus geraden Lagerquerschnitten nur auf Länge oder Breite sägen. Einfache Befestigungsbohrungen im Holz, einschließlich Durchgangsbohrungen für Bolzen, und Verschraubungen mit fertigen Kaufteilen sind erlaubt. Keine gefrästen Taschen, Überblattungen, Holznasen oder aus dem Holz herausgearbeiteten Absätze und Aufkantungen. Metallteile unverändert montieren: kein individueller Metallzuschnitt, Bohren, Biegen oder Schweißen, auch nicht als Auftragsarbeit.

**Unkomplizierte Montage ist ein Planungsziel.** Bei gleichwertig nachgewiesenen Varianten die bevorzugen, bei der sich die Hölzer trocken ausrichten und fixieren lassen und die Befestigungslöcher von einer gemeinsamen Bezugskante oder direkt am angesetzten Beschlag übertragen werden können. Lösungen mit mehreren exakt fluchtenden Lochbildern, gleichzeitig einzuschiebenden Verbindern oder schwer zugänglichen Schrauben nur wählen, wenn einfachere Varianten nicht passen oder nicht ausreichend tragen. Wo Präzision nötig ist, Anschlag oder einfache Schablone und eine Probemontage vorsehen.

Ältere Entwürfe mit abweichender Fertigung bleiben als Vergleich erhalten. Vor der Übernahme eines Details prüfen, ob es diese Vorgabe erfüllt.

## Einstieg nach Aufgabe

| Aufgabe | Zuerst lesen | Bei Bedarf vertiefen |
|---|---|---|
| Offene KLT-Regale planen oder ändern | [KLT-Vorentwurf](Planung/KLT/KLT-Regal.md) · [Übersichtszeichnung](Planung/KLT/KLT-Regale-Uebersicht.svg) | [Zwischenboden](Planung/KLT/KLT-Zwischenboden.md) · [C4-Auflagewinkel](Planung/KLT/KLT-Auflager-Befestigung.md) · [Rahmenaussteifung](Planung/KLT/KLT-Rahmen-Aussteifung.md) |
| Stellplatz, Wartungszugang oder Transportweg prüfen | [Aufmaß](Messpunkte/Messpunkte.md) | [Stellflächen C1 bis C4](Messpunkte/Messpunkte.md#c-endgültiger-stellplatz-nach-dem-austausch-r06) · [Transportweg und Türen](Messpunkte/Messpunkte.md#transportweg) · [Stellplätze und Transportprüfung im KLT-Vorentwurf](Planung/KLT/KLT-Regal.md#außenmaße-und-mögliche-stellplätze) |
| Rollenlage und Rampenfreiheit für das KLT-Regal C3 prüfen | [C3-Fahrwerksvergleich](Planung/KLT/KLT-C3-Fahrwerk.md) | [Rollenvergleich und Montagehülle](Planung/KLT/KLT-C3-Rollenvergleich.md) · [Rollen- und Rampenzeichnung](Planung/KLT/KLT-C3-Fahrwerk.svg) · [C3-Lastfälle](Planung/KLT/KLT-C3-Lastfaelle.md) · [Aufmaßskizze für Stellplatz und Fahrweg](Messpunkte/C3-Stellplatz-Fahrweg-Aufmass.svg) |
| Rollenden Grundrahmen und unterste Ablage von C3 prüfen | [C3-Grundrahmen](Planung/KLT/KLT-C3-Grundrahmen.md) | [Aktuelle Zuschnittvariante](Planung/KLT/KLT-C3-Zuschnitt.md) · [Nicht weiterverfolgte Holzanschlüsse](Planung/KLT/KLT-C3-Kaufanschluesse.md) · [Verworfener Stahlvergleich](Planung/KLT/KLT-C3-Grundrahmen-Anschluesse.md) |
| Offene Prüfungen vor dem Bau finden | [KLT-Regale](Planung/KLT/KLT-Regal.md#was-vor-dem-bau-zu-prüfen-bleibt) | Von dort zu den jeweils zuständigen Prüfblättern und Rechenmodellen. |
| Einen Messpunkt im Bild nachvollziehen | [Bildindex und Zuordnung](Messpunkte/Messpunkte.md#bildindex) | [Aufbereitete Aufmaßbilder und Skizzen](Messpunkte/) · [Originalaufnahmen](raw-Bilder/) |

## Quellen und Zeichnungen

Das [Aufmaß](Messpunkte/Messpunkte.md) ist der Einstieg für die erfasste Geometrie und die Zuordnung der Fotos. Der KLT-Vorentwurf beschreibt die Entwurfsmaße und verlinkt die Zeichnungen. Detailblätter beschreiben die Annahmen und nennen die zugehörigen Rechenmodelle. Änderungen gehören in die jeweilige Quelle, nicht als zweite Fassung in diese Übersicht.

Die KLT-Übersicht entsteht aus [`Planung/KLT/klt_uebersicht.py`](Planung/KLT/klt_uebersicht.py). Nach Änderungen an den dargestellten Maßen, Fachaufteilungen oder Beschlagumrissen die Zeichnung neu erzeugen. Mit `--check` lässt sich prüfen, ob die SVG zum Zeichenmodell passt:

```sh
python3 Planung/KLT/klt_uebersicht.py
python3 Planung/KLT/klt_uebersicht.py --check
```

## Projektcheck

Nach Änderungen an Dokumenten oder Zeichnungen aus dem Repository-Stamm ausführen:

```sh
python3 tools/projektcheck.py
```

Der [Projektcheck](tools/projektcheck.py) prüft lokale Ziele in Markdown-Links und Markdown-Überschriftenanker. Für die KLT-Regale gleicht er sowohl die Übersichtszeichnung als auch die Maßtabellen im [KLT-Vorentwurf](Planung/KLT/KLT-Regal.md) mit dem Zeichenmodell ab. Der [Maßabgleich](Planung/KLT/klt_masscheck.py) umfasst Rahmenmaße, KLT-Grundmaße, lichte Breite und Tiefe sowie Ablagehöhen und lichte Fachhöhen. Der Projektcheck prüft auch, ob die [C3-Rahmenzeichnung](Planung/KLT/KLT-C3-Rahmen.svg) zum [zugehörigen Modell](Planung/KLT/klt_c3_rahmen.py) passt. Links in Codeblöcken und externe Ziele werden nicht geprüft.

## Verzeichnisübersicht

- [`Planung/KLT/`](Planung/KLT/): KLT-Vorentwurf, Detailprüfungen, Rechenmodelle und die zugehörigen Zeichnungen.
- [`Planung/transportmodell.py`](Planung/transportmodell.py): Rastermodell für den Grundrissvergleich der KLT-Regale in den Kurven A und B.
- [`tools/`](tools/): Prüfskripte für das Repository.
- [`Messpunkte/`](Messpunkte/): Aufmaß mit Messpunktkennungen, zugeordneten Fotos und Skizzen.
- [`raw-Bilder/`](raw-Bilder/): Originalaufnahmen. Bei Bedarf über den Bildindex einsteigen.
- [`sandbox/`](sandbox/) und [`sbxenv.yaml`](sbxenv.yaml): Konfiguration der Arbeitsumgebung.

[Arbeitsregeln für Agenten](AGENTS.md)
