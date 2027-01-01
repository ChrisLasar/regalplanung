# Rollenauswahl und Stückliste für M1 und M3

**M1 braucht eine Rolle für direkten Gitterkontakt; M3 bleibt auf festem Boden.** Beide Regale erhalten eine tragende Multiplex-Bodenplatte. Sie brauchen nicht dasselbe Rollenmodell oder Lochbild. Die [geprüften Kandidaten und Preise](Rollenmarkt.md) sind keine Bestellfreigabe.

## Geometrie der Prüfkandidaten

Die Koordinaten sind **keine Bohrmaße**. `x` läuft von der hinteren, waschküchenseitigen Modulkante in Richtung bergauf, `y` von einer Seitenkante quer dazu. Je Modul ergeben die beiden `x`- und beiden `y`-Werte vier Lenkachsen. Die [ältere Skizze](Rollenpositionen.svg) zeigt dagegen modellierte Bodenaufstandspunkte, keine Lenkachsen.

| Modul | Prüfkandidat | Schwenkradius / Ausladung im Modell | Lenkachsen x | Lenkachsen y |
|---|---|---|---|---|
| M1 | Inter-Rollen 510.231 | 101 / 17,5 mm | 290 und 914 mm | 106 und 354 mm |
| M3 | MESO PC4-D75G | 82 / 23 mm | 87 und 563 mm | 87 und 463 mm |

Die Einrückung umfasst 5 mm Planungszugabe zur Schwenkhülle. Beim Schwenken wandert der Bodenkontakt um die Ausladung. Das Modell berücksichtigt diese Wanderung und 40 mm Schwerpunktversatz. Für M1 ist ein Entwurfsfilter von 20 mm statischer Querreserve angesetzt. Er ersetzt keinen Standsicherheitsnachweis. Die [Gitterprüfung](Gitterpruefung.md#m1-breite-alternativrolle-mit-step-daten) überträgt die Achslage für M1 in die Draufsicht des Stellplatzes.

Nachrechnen: `python3 Planung/M1-M3/rollencheck.py --modul M1 --rolle 101 17.5` oder `python3 Planung/M1-M3/rollencheck.py --modul M3 --rolle 82 23`. Der Lauf prüft die Rollenlage sowie Kurve A am oberen Rampenende, nicht das Befahren des Gitters oder den realen Transport.

## Stückliste für die beiden Fahrwerke

| Teil | Menge | Vor der Bestellung |
|---|---:|---|
| Rechteckige Multiplex-Zuschnitte | 2 Stück, zusammen rund 0,827 m² | [Platte und Zuschnitt](Bodenplatte-und-Rollen.md#plattenkandidat-und-zuschnitte) mit dem konkreten Angebot abgleichen. |
| Lenkrollen | 8 Stück, 4 je Modul | Tatsächliche Schwenkhülle, Feststellfunktion und Eignung für die Bodenübergänge prüfen. |
| Senkkopf-Durchgangsschrauben und Sicherung | 8 Rollensätze, je 1 Satz pro Rolle | Satzinhalt und Größe nach [Anschlussprüfung](Rollenanschluss.md). |
| Senkscheiben oder lokale Gegenplatten | Nur bei Bedarf | Zusätzliche Auflage nur dort, wo sie erforderlich ist; bündig einlassen. |
| Bohrschablonen | Je ein Lochbild pro Rollenmodell | Erst nach Abgleich mit der Rollenplatte und freier Schwenkbewegung maßhaltig zeichnen. |

Die Rollenaufnahme braucht Angaben zur Montageplatte, Lenkachse, Einbauhöhe und zu allen Pedalstellungen. Der Feststeller dient zum Parken, nicht zum Bremsen auf der Rampe.
