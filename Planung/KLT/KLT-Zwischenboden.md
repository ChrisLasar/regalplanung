# Herausnehmbare Zwischenböden für C3 und C4

**C3 erhält einen ausgeklinkten Sperrholz-Zwischenboden direkt auf den Holzriegeln.** Die Vorderpfosten blockieren gerades Herausziehen. Die Platte bleibt zum Ausbau anhebbar; eine Niederhaltung ist nicht vorgesehen. Für C4 bleibt die [Winkelauflage](#c4-winkelauflage) ein eigener Prüfentwurf.

## C3: direkte Holzauflage

Die [Detailzeichnung](KLT-Holzauflage-Muster.svg) zeigt den Zuschnitt und die Einlegebewegung. Der Zwischenboden liegt auf zwei Riegeln von 30 × 45 mm, hochkant und bündig in der Pfostenflucht. So bleibt das Fach ohne Zwischenboden seitlich frei. Die Riegeloberkanten liegen 204 mm und die Plattenoberkante 240 mm über der festen Ablage.

| C3-Zuschnitt je Fach | Nennmaß |
|---|---|
| Sperrholzplatte, größtes Rechteck | 1246 × 416 × 36 mm, steife Spannrichtung quer zur Einschubrichtung; Elastizitätsmodul in Spannrichtung mindestens 9000 N/mm² laut Datenblatt |
| Vier Ausklinkungen | Je 35 mm quer zur Einschubrichtung; an den vorderen Ecken 43 mm und an den hinteren Ecken 38 mm tief. Die Plattenenden bleiben 1176 mm breit. |
| Seitliche Auflage | Je 14 mm breit und 335 mm lang. Lage 56 bis 391 mm ab hinterer Rahmenkante. |
| Auflageriegel | Zwei Stück 343 × 30 × 45 mm nominal. Innenflächen bündig mit den Pfosten. |
| Lichte Höhe unbelastet im kleinsten Fach | 204 mm unten und 200 mm oben |

Je Riegelende sind zwei verleimte Holzdübel Ø 8 × 40 mm vorgesehen. Sie sitzen mittig in der 30-mm-Breite und auf 10,5 und 34,5 mm Höhe über der Riegelunterkante. Die Dübel greifen nominal je 20 mm in Riegel und Pfosten. Der einseitige Lastansatz ergibt rund 260 N vertikale Auflagerreaktion an einem Riegel aus 20 kg Zuladung und der halben Plattenmasse. Der Anschluss muss auch den exzentrischen Angriff aufnehmen. Bei Last nahe einem Pfosten kann fast die ganze Reaktion dort ankommen. Der [Biegevergleich](klt_holzauflage.py) ergibt mit einem 100-mm-Ersatzstreifen rund 3,2 mm Absenkung aus Platte und Riegel zusammen. Unten bleiben rechnerisch 200,8 mm lichte Höhe. Die Rechnung berücksichtigt weder den Dübelanschluss noch Setzungen oder die Bewegung der festen Ablagen.

Das Modell lässt die Platte mit 15,5° Neigung passieren. In Einschubtiefe wird sie flacher gedreht, angehoben, mittig ausgerichtet und waagerecht auf beide Riegel abgesenkt. Die Stichprobe ergibt rund 2,9 mm Nennluft in der Frontöffnung und 4,0 mm zur seitlichen Rahmenebene. Flach eingelegt treffen die Auflageflügel nach nominal 4 mm Vorwärtsbewegung auf die Vorderpfosten. Zum Ausbau die leere Platte anheben, kippen und nach vorne herausnehmen. Beim Nachpassen nur die streifende Ausklinkung bearbeiten. Die tragenden 14 mm je Seite müssen erhalten bleiben. In Gebrauch muss die Platte auf beiden Riegeln aufliegen; alle KLT-Füße müssen vollständig aufstehen.

Für den gemeinsamen Lastversuch am untersten Hauptfach das Auflagerbild der untersten festen Ablage mit dem [vorläufigen Auflagerbild der Holzvariante](Archiv/C3/KLT-C3-Holzaufnahme.md#auflagerbild-für-5) abgleichen. Weder der stehende Vergleich noch der verworfene Stahlentwurf legt dieses Auflagerbild fest.

## C4: Winkelauflage

Die [Maßskizze](KLT-Zwischenboden-Auflager.svg) setzt pro Seite einen durchgehenden Auflagewinkel von 20 × 20 × 3 mm an. Sein senkrechter Schenkel zeigt nach oben. Die Köpfe der [Winkelbefestigung](C4/KLT-Auflager-Befestigung.md) müssen dort bündig sitzen. Eine Niederhaltung ist nicht vorgesehen. Wie die Platte gegen gerades Herausziehen gesichert wird und ob der Winkel den hohen KLT behindert, bleibt für C4 offen.

| Prüfmaß | C4 |
|---|---:|
| Sperrholzplatte, Breite × Tiefe × Dicke | 810 × 616 × 27 mm |
| Winkelauflage über der festen Ablage | 206 mm |
| Plattenoberkante über der festen Ablage | 233 mm |
| Lichte Höhe im kleinsten Fach unbelastet | 202 mm unten mit 4 mm Beschlagbudget und 207 mm oben |

Je Seite bleiben 4 mm bis zur inneren Rahmenflucht und damit nominell 1 mm Einschubspiel neben dem Winkelschenkel. Die Platte liegt rechnerisch 16 mm auf jedem Winkel auf, vor Abzug von Biegeradius und Toleranzen. Die Hauptsteifigkeit der Platte liegt quer zur Einschubrichtung.

Das [C4-Rechenmodell](klt_zwischenboden.py) setzt 20 kg mittig an und verteilt das Eigengewicht der Platte gleichmäßig. Mit angenommenen 6000 N/mm² Elastizitätsmodul und 700 kg/m³ Dichte ergeben sich 1,47 mm Durchbiegung bei einem 200 mm breiten Ersatzstreifen und 2,94 mm bei 100 mm. Unten verbleiben rechnerisch 200,53 bzw. 199,06 mm. Die Rechnung erfasst weder das Nachgeben der Winkelanschlüsse noch die Bewegung der fest eingebauten Ablagen. Die [Zielhöhe und der tatsächlich verfügbare Griffraum](KLT-Regal.md#fachhöhe-und-zwischenboden) sind für beide Teilfächer zu beurteilen.

## Hinterer KLT-Anschlag

**Der Zwischenboden bleibt ohne Leiste.** Das [Rückkreuz soll den Einschub begrenzen](KLT-Rahmen-Aussteifung.md#rückkreuz-als-klt-anschlag). Der Zwischenboden endet nominal 18 mm vor der hinteren Rahmenkante. Beim Einschieben bis zum Band kann die KLT-Rückwand hinter der Plattenkante stehen. Die [Seitenskizze](KLT-Anschlag-Detail.svg) zeigt diesen Überstand.

Am Muster prüfen, dass in Endlage alle KLT-Füße auf dem Boden stehen und jeder KLT einzeln gegriffen und herausgezogen werden kann. Falls die Füße die Plattenkante erreichen, die Plattentiefe oder die Lage des Rückkreuzes prüfen. Die gezeichnete KLT-Stellung ist keine bestätigte Endlage.
