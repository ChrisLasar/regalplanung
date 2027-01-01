# Material- und Kostenvergleich für M1 und M3

**Für beide Regale zusammen liegt Holzvariante A im Rechenbudget unter B.** Bei Abrechnung nach Zuschnittfläche beträgt der Unterschied rund 70 bis 110 €. Den größeren Einfluss hat die Bezugsform: Das Modell vergleicht einzeln abgerechnete Plattenzuschnitte mit ganzen Rohplatten. Die Beträge sind Budgetwerte und keine Angebote.

| Bezugsform der Platten | A: Holzrahmen | B: Plattenwangen |
|---|---:|---:|
| Plattenzuschnitte nach Nettofläche, inklusive angesetztem Zuschnittzuschlag | ca. 535 bis 885 € | ca. 605 bis 990 € |
| Ganze Platten, Eigenzuschnitt ohne angesetzte Arbeitszeit | ca. 875 bis 1420 € | ca. 980 bis 1570 € |

Die Beträge gelten jeweils für **ein M1 und ein M3 derselben Holzvariante**, einschließlich Rollen und eines Beschlagbudgets, mit Mehrwertsteuer und vor Versand. Rampe, Werkzeug und zusätzliche Verstärkungen aus den offenen Nachweisen sind nicht eingerechnet. Das obere Budgetende ist keine Preisobergrenze.

## Materialbedarf

Die [Zuschnittlisten für M1](M1-Zuschnitte.csv) und [M3](M3-Zuschnitte.csv) liefern die Stückmaße. Das [Rechenmodell](kostenmodell.py) fasst sie nach Stärke und Querschnitt zusammen. Bei den erhöhten Fachböden läuft die Deckfaser für diese Belegung parallel zur Regaltiefe, bei den [Bodenplatten](Bodenplatte-und-Rollen.md#plattenkandidat-und-zuschnitte) parallel zur Modulbreite.

| Plattenmaterial | A: Stück / Nettofläche / Rohplatten | B: Stück / Nettofläche / Rohplatten |
|---|---:|---:|
| 30 mm Birke-Multiplex, tragende Bodenplatten | 2 / 0,827 m² / 1 | 2 / 0,827 m² / 1 |
| 18 mm Sperrholz, Korpusteile | 18 / 3,624 m² / 2 | 18 / 6,089 m² / 3 |
| 12 mm Sperrholz, Rückwandbänder | 4 / 0,759 m² / 1 | 4 / 0,782 m² / 1 |

| Nadelholzquerschnitt | A: Nettolänge / Rohstäbe | B: Nettolänge / Rohstäbe |
|---|---:|---:|
| 30 × 60 mm, Fachbodenträger | 9,276 m / 5 | 9,588 m / 5 |
| 44 × 44 mm, M3-Pfosten | 6,060 m / 4 | entfällt |
| 44 × 60 mm, M3-Seitenriegel | 1,848 m / 1 | entfällt |
| 44 × 70 mm, M3-Griffholz | 0,924 m / 1 | 0,740 m / 1 |

Die Belegung verwendet Platten von **2500 × 1250 mm**, Stäbe von **2500 mm**, 3 mm Schnittfuge und 10 mm Randbeschnitt je Außenkante bzw. Stabende. Das Modell findet einen Streifenzuschnitt mit den angegebenen Anzahlen. Es beweist kein Verschnittminimum. Andere Lieferformate oder verfügbare Reste können den Einkauf ändern.

## Preisansätze und offene Positionen

| Position | Ansatz einschließlich Mehrwertsteuer | Grundlage |
|---|---:|---|
| 30 mm Birke-Multiplex | 75 bis 115 €/m² | Budgetannahme. Kein bestätigter Preis für die vorgesehene Metsä-Platte. |
| 18 mm Sperrholz | 45 bis 75 €/m² | Budgetannahme. Produkt und Eignung für die Fachböden offen. |
| 12 mm Sperrholz | 30 bis 55 €/m² | Budgetannahme. Produkt und Eignung für die Aussteifung offen. |
| Nadelholz je nach Querschnitt | 3 bis 9 €/m | Budgetannahme. Die Berechnung kauft ganze Stäbe und setzt für jeden Querschnitt eigene Sätze an. |
| Einzelzuschnitt | 20 bis 60 € gesamt | Budgetannahme. Der Betrag kommt beim Nettoflächen-Szenario hinzu. |
| Korpus- und Rollenbeschläge | 60 bis 120 € gesamt | Budgetannahme, keine bestellbare Stückliste. |
| Acht Rollen | 117,80 € vor Versand | [Dokumentierte Vergleichspreise](Rollenmarkt.md#kosten-für-acht-rollen) für 4 × Inter-Rollen 510.231 und 4 × MESO PC4-D75G. |

Der Beschlagansatz enthält die Durchgangsverbindungen am Fahrwerk und übliche Verbindungsmittel am Korpus. Aus den Lochbildern ergeben sich rechnerisch vier Verbindungen je Rollenplatte, also **16 je Modul und 32 insgesamt**. Schraubenlängen, Muttern, versenkte Scheiben und Korpusverbinder bleiben offen. Die [rollenspezifischen Anschlussprüfungen](Rollenanschluss.md) sind maßgeblich; aus dem Budget folgt keine Bestellfreigabe.

[HORNBACH](https://www.hornbach.de/c/holz-fenster-tueren/moebelbau-holzplatten/multiplexplatten/S24529/) nennt Zuschnitt für bestimmte Multiplexplatten. Für die geplanten Plattenqualitäten lagen bei HORNBACH und [OBI](https://www.obi.de/search/multiplexplatte/) keine bestätigten Preise oder Abrechnungsbedingungen vor. Die Zuschnittvariante lohnt sich nur zu den tatsächlichen Abrechnungsbedingungen: Der Händler kann Nettofläche, Mindestfläche oder ein ganzes Ausgangsformat abrechnen. Die günstigere M1-Rolle bleibt beim Vergleich außen vor, da ihre Geometrie noch nicht für den Entwurf bestätigt ist.

Nachrechnen: `python3 Planung/M1-M3/kostenmodell.py`.
