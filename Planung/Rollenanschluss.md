# Bündiger Rollenanschluss in der Multiplexplatte

Die Oberseite bleibt plan. Die Rollenplatte liegt unten direkt am Multiplex an. Von oben werden Senkkopf-Durchgangsschrauben eingesetzt, unten werden sie gesichert. Zu prüfen ist, ob die kleinen Schraubenköpfe dafür in der Platte allein genug Auflage haben. Als Alternative sind einzelne bündig eingelassene Senkscheiben vorgesehen. Eine durchgehende Gegenplatte ist kein Standardbauteil.

[Schnittskizze beider Varianten](Rollenanschluss.svg) · [Rechenmodell](rollenanschlussmodell.py) · [Vorauswahl der gemeinsamen Rolle](Rollenauswahl.md)

## Vergleich der beiden bündigen Anschlüsse

Die folgende Rechnung verwendet die statische Einzelradlast von M1 aus der kompakten Rollenvariante, rund 824 N. Für die Geometrie werden ein zentriertes Vierlochbild von 60 × 50 mm, 130 mm Einbauhöhe und 20 mm Kontaktausladung angenommen. Diese Maße sind **Beispiele, keine Produktvorgabe**. Die Querkräfte von 30 % und 50 % der Radlast dienen der Empfindlichkeitsrechnung. Sie sind weder ermittelte Rampenkräfte noch festgelegte Bemessungslasten.

| Angenommene Querkraft | Kippmoment am Lochbild | Zug am höchstbelasteten Bolzen | Geschätzter Schub am Bolzen |
|---|---:|---:|---:|
| 0 % der Radlast | 16,5 Nm | 215 N | 0 N |
| 30 % der Radlast | 48,6 Nm | 633 N | 93 N |
| 50 % der Radlast | 70,0 Nm | 912 N | 156 N |

Das Modell verteilt das Moment auf eine gleich steife Vierlochgruppe. Es berücksichtigt keine zusätzliche Hebelwirkung einer nachgiebigen Rollenplatte und keine Stoßlasten. Ein kleineres oder gegenüber der Lenkachse versetztes Lochbild erhöht die Beanspruchung: Bei 45 × 45 mm und 10 mm Versatz steigt der Bolzenzug im 30-%-Vergleich auf rund 893 N. Der Durchmesser und die Traglast der Rolle reichen deshalb für die Auswahl allein nicht aus.

Bei einer Beispielbohrung von 9 mm hat ein 16-mm-Senkkopf eine projizierte Ringfläche von rund **137 mm²**. Eine passende Senkscheibe mit 24 mm Außendurchmesser kommt im Vergleich auf rund **389 mm²**. Sie verteilt den Zug rechnerisch auf etwa die **2,8-fache Fläche**. Das ist ein Flächenvergleich und kein Nachweis gegen Durchziehen: tatsächliche Auflage, Schichtaufbau und verbleibende Plattendicke sind maßgeblich.

## Auswahl ohne überstehende Teile

| Variante | Wann sie weiterverfolgt wird | Aufwand |
|---|---|---|
| **A: Bündiger Senkkopf direkt im Multiplex** | Wenn die gewählte Platte und das Lochbild die Kopfauflage, Zug-/Schubbeanspruchung und Randabstände zulassen. | Eine normale Bohrung und eine passende Senkung pro Schraube. |
| **B: Bündig versenkte Senkscheibe pro Schraube** | Wenn A keine ausreichende Kopfauflage bietet und die Platte unter der flachen Ausnehmung ausreichend tragfähig bleibt. Die Senkung der Scheibe muss zum Schraubenkopf passen. | Zusätzlich eine flache Ausnehmung je Schraube. Keine durchgehende Gegenplatte. |

Die unterseitige Sicherung darf nicht in den Raum ragen, den Rad, Gabel oder Feststeller beim Schwenken überstreichen. Zu prüfen ist die komplette Einheit aus Schraubenende, Mutter, Rollenplatte und Bremspedal. Sie muss auch die angesetzte Bodenfreiheit einhalten. Kurze Schrauben oder Gewindeeinsätze nur von unten sind für den Prüfaufbau nicht vorgesehen.

## Anschlussvergleich für den Kandidaten CRP-99591

Die [Produktseite](https://www.rollenplus.de/Lenkrolle-m-Feststeller-Apparaterolle-Doppelrollen-75-mm-Rad-m-Kugellager-TPE-Laufflaeche), geprüft am 30.12.2026, nennt 100 mm Einbauhöhe, 32 mm Ausladung, eine 77 × 67 mm große Platte und ein Langlochbild von 56–61,5 × 46,5–51,5 mm. Angegeben ist ein Lochdurchmesser von 8,5 mm an der Rollenplatte. Das ist **kein Bohrdurchmesser für die Multiplexplatte**. Die Position der Lenkachse zum Lochbild und der Freiraum für Muttern sind nicht veröffentlicht.

Bei **angenommenen 73 mm Schwenkradius** ergibt sich für M1 statisch eine einzelne Radlast von rund 88 kg. Der Anschlussvergleich verwendet den kleinsten Lochabstand je Achse und setzt die Lenkachse vorläufig mittig zum Lochbild an. Unter denselben angenommenen Querkräften wie oben ergibt das rund **752 N bei 30 %** und **994 N bei 50 %** am höchstbelasteten Bolzen. Ein Achsversatz vergrößert das rechnerische Moment. Die Werte helfen bei der Wahl der Kopfauflage. Sie weisen keine Tragfähigkeit nach und geben weder Schraubengröße noch Bohrschablone frei.

Der Kandidat lässt sich mit `python3 Planung/rollenanschlussmodell.py --lochbild 56 46.5 --rollenhoehe 100 --schwenkradius 73 --ausladung 32` nachrechnen. Der Vergleich bleibt ein Rechenbeispiel. Die Rolle wird ohne veröffentlichten Schwenkradius nicht weiterverfolgt.

## Freigabe vor dem Bohren

1. Aus der Rollenzeichnung werden Lochbild, Versatz der Lenkachse, Einbauhöhe, Materialstärke der Rollenplatte und die freie Höhe unter den Montagelöchern übernommen.
2. Für das konkrete Multiplex sind der Hersteller, der Plattentyp und die zulässige Beanspruchung der Verbindung zu bestimmen. Zu prüfen sind insbesondere Durchziehen des Kopfes oder der Scheibe, Lochleibung, verbleibende Dicke nach dem Senken und die Randabstände.
3. Erst dann werden Schraubendurchmesser, Senkung, Schraubenlänge und Sicherung festgelegt. Eine Schnittansicht muss zeigen, dass die Oberseite plan und die Rolle unten über den gesamten Schwenkbereich frei bleibt.
4. Die gleiche geprüfte Verbindung kann anschließend an allen zwölf Rollen verwendet werden. Die Position der Bohrschablone ist je Modul unterschiedlich. Ohne Produktdaten bleiben beide Varianten Prüfvarianten und es werden keine Bohrmaße festgelegt.