# Regalplanung

Starte mit dem Vorentwurf für das Regal, an dem du arbeitest. Die KLT-Regale und die ursprünglichen Module M1/M3 sind getrennte Planungsstände. Sie betrachten teilweise dieselben Stellplätze. Maße, Lastannahmen und Prüfungen gelten für den jeweils beschriebenen Entwurf und sind keine Baufreigaben.

## Einstieg nach Aufgabe

| Aufgabe | Zuerst lesen | Bei Bedarf vertiefen |
|---|---|---|
| Offene KLT-Regale planen oder ändern | [KLT-Vorentwurf](Planung/KLT-Regal.md) · [Übersichtszeichnung](Planung/KLT-Regale-Uebersicht.svg) | [Zwischenboden](Planung/KLT-Zwischenboden.md) · [Auflagerbefestigung](Planung/KLT-Auflager-Befestigung.md) · [Rahmenaussteifung](Planung/KLT-Rahmen-Aussteifung.md) |
| Ursprüngliche Module M1/M3 planen oder vergleichen | [Vorentwurf M1/M3](Planung/Vorentwurf.md) | [Korpus und Anschlüsse](Planung/Korpus-Pruefentscheidung.md) · [Material und Kosten](Planung/Kostenvergleich.md) |
| Stellplatz, Wartungszugang oder Transportweg prüfen | [Aufmaß](Messpunkte/Messpunkte.md) | [Stellflächen C1 bis C4](Messpunkte/Messpunkte.md#c-endgültiger-stellplatz-nach-dem-austausch-r06) · [Transportweg und Türen](Messpunkte/Messpunkte.md#transportweg) · Transportabschnitt des jeweiligen Vorentwurfs |
| Rollen, Bodenfreiheit, Rampe oder Gitter für M1/M3 prüfen | [Fahrwerk](Planung/Fahrwerk.md) | [Rollenauswahl](Planung/Rollenauswahl.md) · [Rollenanschluss](Planung/Rollenanschluss.md) · [Prüfblatt für D1 und Gitterkontakt von M1](Planung/D1-und-Gitter-Pruefblatt.md) |
| Offene Prüfungen vor dem Bau finden | [KLT-Regale](Planung/KLT-Regal.md#was-vor-dem-bau-zu-prüfen-bleibt) · [M1/M3](Planung/Vorentwurf.md#was-vor-dem-bau-zu-prüfen-bleibt) | Von dort zu den jeweils zuständigen Prüfblättern und Rechenmodellen. |
| Einen Messpunkt im Bild nachvollziehen | [Bildindex und Zuordnung](Messpunkte/Messpunkte.md#bildindex) | [Aufbereitete Aufmaßbilder und Skizzen](Messpunkte/) · [Originalaufnahmen](raw-Bilder/) |

## Quellen und Zeichnungen

Das [Aufmaß](Messpunkte/Messpunkte.md) ist der Einstieg für die erfasste Geometrie und die Zuordnung der Fotos. Der jeweilige Vorentwurf beschreibt die Entwurfsmaße und verlinkt seine Zeichnungen. Detailblätter beschreiben die Annahmen und nennen die zugehörigen Rechenmodelle. Änderungen gehören in die jeweilige Quelle, nicht als zweite Fassung in diese Übersicht.

Die KLT-Übersicht entsteht aus [`Planung/klt_uebersicht.py`](Planung/klt_uebersicht.py). Nach Änderungen an den dargestellten Maßen, Fachaufteilungen oder Beschlagumrissen die Zeichnung neu erzeugen. Mit `--check` lässt sich prüfen, ob die SVG zum Zeichenmodell passt:

```sh
python3 Planung/klt_uebersicht.py
python3 Planung/klt_uebersicht.py --check
```

Zeichnungen oder Berechnungen für M1/M3 gelten nicht automatisch für die KLT-Regale. In den jeweiligen Prüfblättern nachsehen, bevor Annahmen oder Ergebnisse auf andere Regale übertragen werden.

## Projektcheck

Nach Änderungen an Dokumenten oder Zeichnungen aus dem Repository-Stamm ausführen:

```sh
python3 tools/projektcheck.py
```

Der [Projektcheck](tools/projektcheck.py) prüft lokale Ziele in Markdown-Links und Markdown-Überschriftenanker. Für die KLT-Regale gleicht er sowohl die Übersichtszeichnung als auch die Maßtabellen im [KLT-Vorentwurf](Planung/KLT-Regal.md) mit dem Zeichenmodell ab. Der [Maßabgleich](Planung/klt_masscheck.py) umfasst Rahmenmaße, KLT-Grundmaße, lichte Breite und Tiefe sowie Ablagehöhen und lichte Fachhöhen. Links in Codeblöcken und externe Ziele werden nicht geprüft.

## Verzeichnisübersicht

- [`Planung/`](Planung/): Vorentwürfe, Detailprüfungen, Rechenmodelle, Zeichnungen und Zuschnittlisten.
- [`Messpunkte/`](Messpunkte/): Aufmaß mit Messpunktkennungen, zugeordneten Fotos und Skizzen.
- [`raw-Bilder/`](raw-Bilder/): Originalaufnahmen. Bei Bedarf über den Bildindex einsteigen.
- [`sandbox/`](sandbox/) und [`sbxenv.yaml`](sbxenv.yaml): Konfiguration der Arbeitsumgebung.

[Arbeitsregeln für Agenten](AGENTS.md)
