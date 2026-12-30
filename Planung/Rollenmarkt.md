# Rollenkandidaten für M1 und M3

**M1 braucht eine zusammenhängende, breite Lauffläche auf dem Gitter; M3 bleibt auf festem Boden.** Ziel sind rund 15 € je Rolle einschließlich Mehrwertsteuer vor Versand. Ein moderater Aufpreis ist möglich, wenn die besser dokumentierte Rolle die Anforderungen erfüllt. Die Preise sind Vergleichswerte aus den verlinkten Produktseiten, keine Bestellfreigabe.

## Breite Rollen für das offene Gitter

| Artikel | Rad und Nenntraglast laut Anbieter | Preis je Rolle | Bewertung |
|---|---|---:|---|
| [HUBWAGEN.DE RRM420-125](https://www.hubwagen.de/TPE-Lenkrolle-mit-Feststeller-und-Rollenlager-125-x-50-mm-Thermoplast-Gummirad) | 125 × 50 mm, TPE, 300 kg | 11,00 € | 156 mm Bauhöhe, 135 × 110 mm Platte, Lochbild 105 × 80 mm. Voller Schwenkradius, Ausladung und wirksame Auflagebreite fehlen; die veröffentlichte Schlitzmaßangabe ist für die Befestigung nicht verwendbar. |
| [Inter-Rollen 510.231](https://www.inter-rollen.de/schwerlast-lenkrolle-mit-bremse-75-mm-600-kg.html) | 75 × 50 mm, Polyamid, 600 kg | 21,18 € | 105 mm Bauhöhe, 17,5 mm Ausladung. Die [STEP-Datei](https://drive.google.com/uc?export=download&id=1cxHzculW9LUpfvPu946n2OF9_9Lmv8fR) ermöglicht die [Prüfung von Schwenkhülle und Lauffläche](Gitterpruefung.md#m1-breite-alternativrolle-mit-step-daten). Die Bremse sperrt nur das Rad. |
| [HORNBACH Tarrox 6807972](https://www.hornbach.de/p/tarrox-schwerlast-lenkrolle-feststellbar-75x50-mm-mit-kunststoffrad-bis-600-kg-plattengroesse-105x85-mm/6807972/) | 75 × 50 mm, Kunststoff, 600 kg | 34,75 € | 105 mm Bauhöhe, 17,5 mm Ausladung. Voller Schwenkradius nicht verifiziert. |
| [HORNBACH Tarrox 6807969](https://www.hornbach.de/p/tarrox-schwerlast-lenkrolle-125x50-mm-mit-alu-felge-pu-laufflaeche-und-feststellbremse-bis-450-kg-plattengroesse-100x85-mm/6807969/) | 125 × 50 mm, PU, 450 kg | 92,50 € | Radbreite als Suchwert erreicht, Preis deutlich über dem Ziel. |
| [TENTE 3477UER125P62](https://www.tente.com/en-de/swivel-castor-with-total-lock-125-mm/3477uer125p62) | 125 mm, elastischer Laufbelag, 250 kg bei 4 km/h | nicht ermittelt | Radius 123 mm, Ausladung 40 mm, Totalfeststeller. Im M1-Modell rund 22 mm Querreserve und 1896 mm Höhenbedarf einschließlich Zuschlägen; keine bestätigte Gitterlaufeignung. |

Die nominelle Radbreite belegt keine plane Auflage auf den Gitterstegen. Die Doppelrolle [MESO T4-D75Z](https://www.lenkrollenshop.de/schwarze-doppellenkrolle-mit-bremse-75-mm-150-kg.html) zu 10,59 € bleibt ein Vergleich für die Bauform, nicht für den direkten Gitterkontakt: Zwei getrennte Radlaufflächen bilden keine zusammenhängende Auflage. Die Angebotsangabe von 56 × 48 mm Lochabstand widerspricht den 55 × 48 mm in der Händlerzeichnung.

## M3 auf festem Boden

Die [MESO PC4-D75G](https://www.lenkrollenshop.de/grijs-dubbel-meubel-zwenkwiel-geremd-met-topplaat.html) bleibt mit 75 mm Raddurchmesser und 80 kg Nenntraglast je Rollenbock der Prüfkandidat. Vier Stück kosten **33,08 €**. Der Händler nennt eine 60 × 60 mm große Platte, 43 × 43 mm Lochabstand und Ø 6,3 mm Befestigungslöcher. Aus 1700 mm Gesamthöhe und 137 mm Rollenbauhöhe ergeben sich **1563 mm für den Holzkorpus einschließlich Bodenplatte**.

Die [Achslage](Rollenauswahl.md#geometrie-der-prüfkandidaten) setzt den angegebenen Bremshebelradius von 82 mm als volle Schwenkhülle an. Das [Rollenmodell](rollencheck.py) findet einen Rasterweg für Kurve A. Bei gerader Rampenfahrt ergibt es **1865 mm Höhenbedarf** mit Zuschlägen und statische Reserven von rund **48 mm längs und 125 mm quer** in den getrennten Vergleichsfällen. Auf ebenem Boden ergibt sich eine statische Obergrenze von **50,6 kg je Rollenbock** bei 80 kg brutto und bis zu 40 mm Schwerpunktversatz. Die Nennlast ersetzt weder den Nachweis der Verbindung und Bremsfunktion noch den Nachweis für Kantenstöße und beladene Rampenfahrt.

| Vergleich auf festem Boden | Preis je Rolle | Begrenzung der Prüfung |
|---|---:|---|
| [OBI 4182960](https://www.obi.de/p/4182960/apparate-doppel-lenkrolle-mit-platte-feststeller-und-kugellager-75-mm-100-kg), 75 mm / 100 kg | 14,99 € | Schwenkradius und Ausladung nicht veröffentlicht. |
| [HORNBACH Tarrox 6644770](https://www.hornbach.de/p/tarrox-transport-geraete-doppelrolle-bis-100-kg-75-x-101-x-25-mm/6644770/), 75 mm / 100 kg | 9,95 €, ab vier 9,15 € | Schwenkradius, Ausladung und genaue Feststellfunktion nicht veröffentlicht. |

## Kosten für acht Rollen

| Kombination | M1, vier Rollen | M3, vier Rollen | Summe inkl. MwSt. |
|---|---:|---:|---:|
| Günstigere M1-Option, Maße noch offen | 44,00 € | 33,08 € | **77,08 €** |
| Rechnerisch geprüfte M1-Option | 84,72 € | 33,08 € | **117,80 €** |

Alle Beträge ohne Versand und Befestigungsmittel.
