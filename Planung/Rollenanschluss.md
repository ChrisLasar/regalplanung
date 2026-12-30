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

## Anschluss für M2 mit Inter-Rollen 510.230

Der [M2-Fahrwerksentwurf](M2-Fahrwerk.md) lässt eine schmale unterseitige Verschraubung zu. In der STEP-Datei ist die äußere Befestigungsplatte 4 mm dick. Für das mittige Lochbild von 80 × 60 mm liegt die Sollposition jedes Bolzens 50 mm von der Lenkachse entfernt. Im CAD schneidet eine zylindrische Hülle von **Ø 16 mm und 12 mm Tiefe** unter der Anlagefläche der Rollenplatte kein anderes Bauteil über 360° Schwenkwinkel. Bei Ø 16 mm und 15 mm Tiefe schneidet die Hülle die Gabel. Bei Ø 20 mm und 10 mm Tiefe schneidet sie ein Bauteil am Lenkkranz. Gemessen wird jeweils ab der unteren Anlagefläche der Rollenplatte, nicht ab dem Multiplex. Die Hülle umfasst Scheibe, Mutter, Schraubenüberstand und gegebenenfalls eine außermittige Lage; Werkzeugfreiraum und Fertigungstoleranzen sind darin nicht geprüft.

Mit der [STEP-Datei](https://drive.google.com/uc?export=download&id=1Lty9U9j044JIrNZ-h3wia3rZLdf6_f4s) lässt sich der freie Fall prüfen: `python3 Planung/rollen_cad_huelle.py 510.230.step --platte 13 --anschluss 47.148185 50 8 12`. Die Zahlen sind CAD-Eingaben, keine Schraubenvorgabe. Der in der Datei modellierte Überstand am Lenkkranz ist Teil der Prüfung. Eine größere Scheibe unter der Rollenplatte ist nicht mit einer bündig eingelassenen Senkscheibe auf der Holzoberseite zu verwechseln.

Für den Anschlussvergleich wird bei M2 konservativ die gesamte angesetzte Bruttomasse von 80 kg auf eine Rolle angesetzt, statisch rund 785 N. Mit den oben definierten Querlastannahmen liefert das Modell rund **401 N Zug und 79 N Schub** je höchstbelastetem Bolzen bei 30 %, bei 50 % rund **572 N Zug und 132 N Schub**. Das ist kein Nachweis gegen Stoß, Durchziehen oder Versagen der Holzverbindung. Für den [Plattenkandidaten Metsä Wood Birch](Bodenplatte-und-Rollen.md#plattenkandidat-und-zuschnitte) ergibt eine 90°-Senkung von Ø 9 auf Ø 16 mm eine Tiefe von 3,5 mm. Bei 28,1 mm Mindestplattendicke bleiben rechnerisch 24,6 mm unter der Senkung. Das prüft die Geometrie, nicht den Widerstand gegen Durchziehen. Die Leistungserklärung gibt Materialkennwerte für die Platte an, aber keinen Durchziehwiderstand für diese Senkkopf-Durchgangsschraube. **Variante B mit einzelner bündig eingelassener Senkscheibe bleibt deshalb die bevorzugte Prüfvariante**, nicht die freigegebene Ausführung. Für den Nachweis fehlen die Maße der konkreten Senkscheibe und die Tragfähigkeit des tatsächlichen Anschlusses.

### Prüfbestückung und Maßkette

Für Variante B ist die **Schrauben-Jäger N0082, Art.-Nr. 7089294**, ein Maßkandidat. Der [Katalogeintrag](https://eshop.schrauben-jaeger.de/N0082-Senkscheibe-90-Edelstahl-fuer-M8-7089294.html) nennt Vollmetall, 90°, Ø 9 mm innen, Ø 22 mm außen und 4,5 mm Gesamthöhe. Bei bündigem Sitz bleiben unter der flachen Tasche **mindestens 23,6 mm Multiplex**. Die projizierte Ringfläche beträgt rund 317 mm², gegenüber rund 137 mm² beim oben gerechneten Ø-16-mm-Kopf. Die Werte setzen volle Auflage voraus; aus ihnen folgt kein Durchziehwiderstand. Vor der Wahl prüfen, ob der konkrete Kopf in der Scheibe vollflächig und bündig sitzt. Außenmaß, Winkel und Gesamthöhe allein reichen dafür nicht.

Für den Längenvergleich sind eine [M8-Senkschraube ISO 10642](https://eshop.boellhoff.de/out/media/pdf/ISO_10642_Stahl_8.8___en.pdf) und eine [flache M8-Sicherungsmutter DIN 985](https://eshop.boellhoff.de/out/media/pdf/DIN_985_Stahl_08_gv___de.pdf) mit maximal 8,0 mm Höhe angesetzt. Bei bündigem Kopf zählt die Dicke der oberen Senkscheibe **nicht zusätzlich** zur Plattendicke. Der Überstand ist die Schraubenlänge einschließlich Kopf minus Holzdicke minus 4 mm CAD-Plattendicke. Die Tabelle berücksichtigt die Längentoleranz des verlinkten Schraubenblatts, aber noch keine Toleranz der Rollenplatte oder des Kopf- und Scheibensitzes.

| Schraubenlänge | Überstand ab Unterseite der Rollenplatte | Ergebnis |
|---|---:|---|
| M8 × 40 | 5,6 bis 8,4 mm | Über die Plattenspanne kein verlässlicher Eingriff in das Sicherungselement. |
| M8 × 45 | 10,6 bis 13,4 mm | Engere Vorauswahl. Ohne untere Scheibe verbleiben rechnerisch mindestens 2,6 mm ab Stirnfläche der maximal hohen Mutter. Vollständigen Gewindeeingriff und Auflage am Bauteil prüfen. |

Eine ergänzende CAD-Rechnung bleibt für **Ø 17 × 13,5 mm** ohne Volumenkollision. **Ø 17 × 14 mm** schneidet die Gabel. Nachrechnen mit `python3 Planung/rollen_cad_huelle.py 510.230.step --platte 13 --anschluss 47.148185 50 8.5 13.5`. Mit 13,4 mm rechnerischem Höchstüberstand verbleiben zur geprüften Hülle nur **0,1 mm**. Die 45-mm-Schraube passt deshalb nicht pauschal. Den tatsächlichen Überstand einschließlich bündigem Sitz messen und Schwenk- und Werkzeugfreiraum am Bauteil prüfen.

Das STEP-Modell zeigt vier **9 × 10,5 mm große Langlöcher**. Ihre äußeren Halbkreise liegen bei ±40 mm in x, die inneren bei ±38,5 mm; beide Lochreihen liegen bei ±30 mm in y. Die Kollisionsrechnung bezieht sich auf die **80 × 60 mm**-Bolzenposition, nicht auf den ganzen Verstellweg. Ob die Mutter am Langloch ausreichend aufliegt und ob eine unterseitige Scheibe erforderlich ist, bleibt offen. Eine solche Scheibe verbraucht Gewindeüberstand und seitlichen Freiraum. **Keine Schraubenbestellung und kein Bohrbild aus dieser Vorauswahl ableiten.**

## Freigabe vor dem Bohren

1. Aus der Rollenzeichnung werden Lochbild, Versatz der Lenkachse, Einbauhöhe, Materialstärke der Rollenplatte und die freie Höhe unter den Montagelöchern übernommen.
2. Für das konkrete Multiplex sind der Hersteller, der Plattentyp und die zulässige Beanspruchung der Verbindung zu bestimmen. Zu prüfen sind insbesondere Durchziehen des Kopfes oder der Scheibe, Lochleibung, verbleibende Dicke nach dem Senken und die Randabstände.
3. Erst dann werden Schraubendurchmesser, Senkung, Schraubenlänge und Sicherung festgelegt. Eine Schnittansicht muss zeigen, dass die Oberseite plan und die Rolle unten über den gesamten Schwenkbereich frei bleibt.
4. Ein geprüftes Befestigungsdetail darf auf ein anderes Modul nur übertragen werden, wenn Last, Lochbild und Freiraum abgedeckt sind. Ohne diesen Abgleich bleiben die Bohrmaße vorläufig.