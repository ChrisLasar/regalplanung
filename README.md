# Regalplanung

**Für den Anwender: [Regalstatus, Zeichnung und nächste Handlung](Regalstatus.md).**

Geplant werden zwei mobile Regale für Kleinladungsträger (KLT, hier: Stapelkisten). Diese README ist die Projektkarte für die Planung. Entwurfsmaße, Lastannahmen und Modellrechnungen sind keine Baufreigaben.

## Fertigungsvorgabe

Diese Vorgabe gilt für **alle Entwürfe im Projekt**: Holz aus geraden Lagerquerschnitten nur auf Länge oder Breite sägen. Einfache Befestigungsbohrungen im Holz, einschließlich Durchgangsbohrungen für Bolzen, und Verschraubungen mit fertigen Kaufteilen sind erlaubt. Keine gefrästen Taschen, Überblattungen, Holznasen oder aus dem Holz herausgearbeiteten Absätze und Aufkantungen. Metallteile unverändert montieren: kein individueller Metallzuschnitt, Bohren, Biegen oder Schweißen, auch nicht als Auftragsarbeit.

**Unkomplizierte Montage ist ein Planungsziel.** Bei gleichwertig nachgewiesenen Varianten die bevorzugen, bei der sich die Hölzer trocken ausrichten und fixieren lassen und die Befestigungslöcher von einer gemeinsamen Bezugskante oder direkt am angesetzten Beschlag übertragen werden können. Lösungen mit mehreren exakt fluchtenden Lochbildern, gleichzeitig einzuschiebenden Verbindern oder schwer zugänglichen Schrauben nur wählen, wenn einfachere Varianten nicht passen oder nicht ausreichend tragen. Wo Präzision nötig ist, Anschlag oder einfache Schablone und eine Probemontage vorsehen.

Nicht weiterverfolgte Bauweisen stehen mit ihren Ausschlussgründen im [Archiv](Planung/KLT/Archiv/README.md). Sie sind keine Vorlagen für den Bau.

## Einstieg nach Aufgabe

| Aufgabe | Zuerst lesen | Bei Bedarf vertiefen |
|---|---|---|
| Offene KLT-Regale planen oder ändern | [KLT-Vorentwurf](Planung/KLT/KLT-Regal.md) · [Übersichtszeichnung](Planung/KLT/KLT-Regale-Uebersicht.svg) | [Zwischenboden](Planung/KLT/KLT-Zwischenboden.md) · [C4-Auflagewinkel](Planung/KLT/C4/KLT-Auflager-Befestigung.md) · [Rahmenaussteifung](Planung/KLT/KLT-Rahmen-Aussteifung.md) |
| Stellplatz, Wartungszugang oder Transportweg prüfen | [Aufmaß](Aufmass/Messpunkte.md) | [Stellflächen C1 bis C4](Aufmass/Messpunkte.md#c-endgültiger-stellplatz-nach-dem-austausch-r06) · [Transportweg und Türen](Aufmass/Messpunkte.md#transportweg) · [Stellplätze und Transportprüfung im KLT-Vorentwurf](Planung/KLT/KLT-Regal.md#außenmaße-und-mögliche-stellplätze) |
| Rollenlage und Rampenfreiheit für das KLT-Regal C3 prüfen | [C3-Fahrwerksvergleich](Planung/KLT/C3/KLT-C3-Fahrwerk.md) | [Rollenvergleich und Montagehülle](Planung/KLT/C3/KLT-C3-Rollenvergleich.md) · [Rollen- und Rampenzeichnung](Planung/KLT/C3/KLT-C3-Fahrwerk.svg) · [C3-Lastfälle](Planung/KLT/C3/KLT-C3-Lastfaelle.md) · [Aufmaßskizze für Stellplatz und Fahrweg](Aufmass/Ansichten/C3-Stellplatz-Fahrweg-Aufmass.svg) |
| Rollenden Grundrahmen und unterste Ablage von C3 prüfen | [C3-Grundrahmen](Planung/KLT/C3/KLT-C3-Grundrahmen.md) | [Querträger und Ablagehöhen im Vergleich](Planung/KLT/C3/KLT-C3-Quertraeger-unter-Holmen.md) · [Rollen-Direktverschraubung](Planung/KLT/C3/KLT-C3-Rollenbefestigung.md) |
| Offene Prüfungen vor dem Bau finden | [KLT-Regale](Planung/KLT/KLT-Regal.md#was-vor-dem-bau-zu-prüfen-bleibt) | Von dort zu den jeweils zuständigen Prüfblättern und Rechenmodellen. |
| Einen Messpunkt im Bild nachvollziehen | [Bildindex und Zuordnung](Aufmass/Messpunkte.md#bildindex) | [Aufbereitete Aufmaßbilder und Skizzen](Aufmass/Ansichten/) · [Originalaufnahmen](Aufmass/Originalfotos/) |

## Quellen und Zeichnungen

Das [Aufmaß](Aufmass/Messpunkte.md) ist der Einstieg für die erfasste Geometrie und die Zuordnung der Fotos. Der KLT-Vorentwurf beschreibt die Entwurfsmaße und verlinkt die Zeichnungen. Detailblätter beschreiben die Annahmen und nennen die zugehörigen Rechenmodelle. Änderungen gehören in die jeweilige Quelle, nicht als zweite Fassung in diese Übersicht.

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

Der [Projektcheck](tools/projektcheck.py) prüft lokale Markdown-Links und Überschriftenanker, auch im Archiv. Er gleicht die aktiven KLT-Zeichnungen und die Maßtabellen im [Vorentwurf](Planung/KLT/KLT-Regal.md) mit den Modellen ab. Die archivierten Modelle laufen dabei nicht. Links in Codeblöcken, externe Ziele und fachliche Freigaben prüft das Skript nicht.

## Verzeichnisübersicht

- [`Planung/KLT/`](Planung/KLT/): gemeinsamer KLT-Vorentwurf und gemeinsame Modelle. In [`C3/`](Planung/KLT/C3/) und [`C4/`](Planung/KLT/C4/) liegen die örtlichen Details, Zeichnungen und Skripte jeweils zusammen.
- [`Planung/transportmodell.py`](Planung/transportmodell.py): Rastermodell für den Grundrissvergleich der KLT-Regale in den Kurven A und B.
- [`tools/`](tools/): Prüfskripte für das Repository.
- [`Aufmass/`](Aufmass/): Messpunkte mit Bildindex, getrennt nach [Originalaufnahmen](Aufmass/Originalfotos/) und [bearbeiteten Ansichten](Aufmass/Ansichten/).
- [Arbeitsumgebung](sandbox/README.md): Sandbox-Konfiguration, optionale Werkzeuge und Sitzungswechsel.

[Arbeitsregeln für Agenten](AGENTS.md)
