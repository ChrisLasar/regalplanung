# C3: Anschlüsse des rollenden Grundrahmens

**Verworfener Vergleich – nicht bauen.** Die hier beschriebene Sonderanfertigung aus Stahl ist mit der Fertigungsvorgabe unvereinbar. Auch der spätere [Holzvergleich mit ausgearbeiteten Absätzen](KLT-C3-Holzaufnahme.md) ist verworfen. Maßgebend für die Weiterplanung ist der [aktuelle Zuschnittentwurf](../../C3/KLT-C3-Zuschnitt.md).

Die [Anschlusszeichnung](KLT-C3-Grundrahmen-Anschluesse.svg) ergänzt die [Grundrahmenzeichnung](KLT-C3-Grundrahmen.svg). Der Entwurf verwendet eine geschweißte Stahlaufnahme je Rolle, Winkelpaare an den vier Querriegelstößen und zwei bündig eingelassene Laschen je Pfosten. Er gilt für C3 und die Inter-Rollen 510.231 als Prüfkandidat, nicht für den stehenden Sockel oder die C4-Rollenlage. **Die Vorbemessung ersetzt weder den Anschlussnachweis noch die Bohr-, Bau-, Park- oder Fahrfreigabe.**

## Aufbau des Grundrahmens im Stahlvergleich

Zwei seitliche Längsholme tragen die vier Pfosten direkt. Zwei Querriegel zwischen den Holmen liegen auf den Rollenachsen und tragen die Rollen und die unterste Sperrholzablage. Die Ablage liegt auch auf den über die Pfostenflucht nach innen reichenden Holmen. Ein zusätzlicher Sockel oder zweiter Satz Riegel ist nicht vorgesehen.

| Anzahl | Teil | Prüfmaß des verworfenen Vergleichs |
|---:|---|---|
| 2 | Seitliche Längsholme | 433 × 60 × 60 mm; hinten 7 mm eingerückt |
| 2 | Querriegel für die Rollen | 1158 × 80 × 60 mm; Achsen je 100 mm von Vorder- bzw. Hinterkante |
| 1 | Unterste Sperrholzablage | 1218 × 428 × 18 mm; auf dem Rahmen |
| 4 | Stahlaufnahmen für Inter-Rollen 510.231 | Rollenachsen 340 mm ab rechts, 100 mm ab links |

Die Rollenanlage liegt 70 mm unter dem Holz bei 105 mm über Boden. Die Holzunterkante liegt damit bei 175 mm, die Ablageunterkante bei 235 mm und die Ablageoberkante rechnerisch bei 253 mm.

## Lasten und Vorbemessung

Aus der [historischen Übergabe von #3](https://github.com/ChrisLasar/regalplanung/blob/4ed2bbd/Planung/KLT/C3/KLT-C3-Lastfaelle.md#statische-radreaktionen-und-vorläufige-übergabe) kamen 1,4 / 2,4 kN für Stand/Parken und 0,5 kN als statischer Anteil der Leerfahrt, jeweils **an einer Radstelle**, nicht gleichzeitig an vier Rollen. Der gerundete CAD-Kontaktradius von 31 mm liefert die vertikale Exzentrizität. Ein horizontaler Radkontakt `H` wird zusätzlich als eigener Parameter geführt. Die gewählten Stahlteile wiegen rechnerisch **15,1 kg brutto ohne Befestiger**. Werden versuchsweise 16 kg zusätzlich zur bisherigen Gesamtmasse angesetzt (ohne Abzug der bisherigen Beschlagpauschale), ergibt die Rundung der Gewichtshülle 0,65 / 1,55 / 2,50 kN statt 0,50 / 1,40 / 2,40 kN. Das ist keine gewogene Obergrenze. Die beiden 2,50-kN-Zeilen prüfen die mit dieser Aufnahme schwerste statische Konfiguration. Die Vergleichszeile `H = 160 N` zeigt den Einfluss, **nicht** einen nachgewiesenen Wert für Bremsen, Anfahren oder Stoß. Sie setzt am Boden an; die gleich große Vergleichskraft aus der Bandrechnung setzt am oberen Rahmen an und darf nicht einfach dazu addiert werden.

| Einzelrad `Fz` / `H` | Moment an Rolle / Holzunterkante | Größter vertikaler Stoßschub | Größtes Biegemoment Querholz | Normalspannung Offsetprofil | Zug / Schub je Rollenbolzen |
|---|---:|---:|---:|---:|---:|
| 0,5 kN / 0 N | 15,5 / 15,5 Nm | 0,50 kN | 118 Nm | 4,0 N/mm² | 0,16 / 0 kN |
| 1,4 kN / 0 N | 43,4 / 43,4 Nm | 1,39 kN | 330 Nm | 11,1 N/mm² | 0,46 / 0 kN |
| 2,4 kN / 0 N | 74,4 / 74,4 Nm | 2,38 kN | 566 Nm | 19,0 N/mm² | 0,79 / 0 kN |
| 2,5 kN / 0 N | 77,5 / 77,5 Nm | 2,48 kN | 590 Nm | 19,8 N/mm² | 0,82 / 0 kN |
| 2,5 kN / 160 N, Sensitivität | 94,3 / 105,5 Nm | 2,51 kN | 611 Nm | 25,4 N/mm² | 1,00 / 0,07 kN |

Das [Rechenmodell](klt_c3_anschluesse.py) bildet die Momentenhülle als `31 × Fz + h × H` mit `h = 105/175 mm` und das Torsionsmoment um die Lenkachse als `31 × H`. Der Querriegel ist ein Einfeldträger über 1158 mm. Die beiden möglichen Einzelradpositionen liegen 280/1118 mm vom rechten Stoß; das Modell prüft beide Vorzeichen des Moments. Die Tabelle enthält keine Ablagelasten, keine Knotensteifigkeit und keine Bandkräfte. Für die Rollenbolzen wird eine elastische Stahlgruppe mit Zentren `±38,5 / ±30 mm` angesetzt; örtliches Aufbiegen, Spiel, Reibung und Querlast im Langloch sind nicht nachgewiesen. Beim Profil ist die schwache Achse angesetzt; die Spannung enthält Normalkraft und Biegung, aber keinen Nachweis der Nähte, der Platten oder der Schub-/Torsionsinteraktion.

### A · Rollenaufnahme

- **Lastweg:** Rollenplatte → Stahlsohle → angeschweißtes Hohlprofil → Kopfplatte → Holzpressung am Riegel und vier Durchgangsbolzen. Zug und Kippen dürfen weder über Reibung am Holz noch über Holzschrauben in Hirnholz angesetzt werden.
- **Stahl-Prüfquerschnitt:** S235, Sohle 120 × 100 × 12 mm, Profil 50 × 30 × 4 mm (38 mm freie Höhe), Kopf 138 × 80 × 20 mm. Nähte am Profil umlaufend, `a = 3 mm` als Prüfmaß. Einschließlich 12/20 mm Platte ergibt sich der feste Höhenversatz von 70 mm. Vor Fertigung Plattenbiegung, Nahtanschlüsse, Kontaktpressung, Torsion und das Aufhebeln der Schrauben nachweisen.
- **Rollenplatte:** Die 105-mm-Kante liegt parallel zum Riegel. Vier M8 von unten in die Sohle (Gewindebohrungen), Nennbild 77 × 60 mm in der Mitte der CAD-Langlöcher. Nennabstände vom Gewindezentrum bis zur Sohlenkante: 21,5 / 20 mm. Für die Holzkante ist das nicht maßgebend, weil diese Schrauben nicht ins Holz gehen. Gewindetragfähigkeit, Mindesteingriff, passende Scheiben, Schraubenlänge und Werkzeugzugang am wirklichen Drehkranz festlegen. Die gesamte Kopfhülle muss innerhalb 10 mm unter der Montageebene bleiben; kein Teil darf weiter zur Gabel hineinragen als am Muster bestätigt.
- **Holzanschluss:** `u` beginnt an der Rollenachse und zeigt zur Rahmenmitte. Kopf von `u = −35` bis `+103 mm`, Holzbolzen M8 mit Ø9-Prüfbohrungen bei `u = 40/88`, jeweils `y = ±20 mm` ab Riegelachse. Abstand quer zur Faser: beidseitig 20 mm; Achsraster 48 × 40 mm; kürzester Abstand zum Riegelende 80 mm am linken Stoß. Oben bündige Stahl-Senksitze oder gleichwertige nachgewiesene Lastverteilung im Riegel, unten Scheiben und Muttern innerhalb der 20-mm-Hülle unter der Kopfplatte. Kopf und Lochbild links/rechts spiegeln. Die Exzentrizität der Bolzengruppe zur Lenkachse mit Kontaktzone und Druckpressung nachweisen; die Rollenbolzenwerte aus der Tabelle gelten **nicht** für diese Gruppe.

### B · Querriegelstöße

Der Stumpfstoß überträgt Druck im Holzkontakt. Zwei Winkel aus 6 mm Stahl pro Stoß halten gegen Abheben, Schub und Verdrehung. Prüfmaß je Winkel: Schenkel 75 mm am Querriegel und 32 mm am Holm, 60 mm hoch. Ein gemeinsamer M8-Bolzen quer durch beide Winkel und den Riegel sitzt 60 mm ab Stoß und 30 mm über Unterkante. Die beiden Holmschenkel sitzen auf der Innenseite des Längsholms. Je zwei Holzbauschrauben Ø6 × 50 je Schenkel liegen 60 mm vor bzw. hinter der Riegelachse, auf Höhen 15/45 mm ab Unterkante. Das ergibt nominal 44 mm Holzeingriff ohne Anrechnung der Spitze, 15 mm Abstand zur Ober-/Unterkante und mindestens 33 mm zum hinteren bzw. 40 mm zum vorderen Holmende. Es gibt keinen Befestiger ins Hirnholz. Am linken Riegel liegt der Querbolzen in `x` 20 mm von der nächsten vertikalen Bohrung der Rollenaufnahme entfernt; Schwächung und Kraftüberlagerung zusammen prüfen. Winkel, Schrauben und Muttern müssen oberhalb der Holzunterkante bleiben.

Als Verbindungsanforderung aus dem Radvergleich: bis zu **2,51 kN vertikaler Schub** plus Verdrehung. Setzt man die ganzen 105,5 Nm als Torsion an einem Stoß an, ergeben sich bei 80 mm Hebel rund 1,32 kN gegenläufig je Winkelschenkel; mit hälftigem Vertikalschub als Screening bis rund **2,58 kN an einem Schenkel**, noch ohne untere Bandknoten und Ablagelast. Der Querbolzen darf nicht nur auf Stahlabscherung geprüft werden: Holzlochleibung, Spalten und Winkelbiegung können maßgebend sein. Für die Holmschrauben Quer- und Zugtragfähigkeit einschließlich beanspruchter Endkante und Gruppenwirkung mit produktspezifischen Daten prüfen. Die eingezeichneten Randabstände sind Geometriewerte, keine zugelassenen Mindestabstände.

Querholz: `W = 48 000 mm³` brutto, damit bei 2,5 kN 12,3 N/mm² rein statisch bzw. 12,7 N/mm² im Vergleich mit `H = 160 N`. Die Spannungen stammen aus Modelllasten ohne Teilsicherheitsbeiwerte für Einwirkungen. Das ist für eine ungeprüfte 60-mm-Holzhöhe keine ausreichende Reserve: Ein reiner Langzeitvergleich mit `kmod = 0,60`, `γM = 1,30` ergibt für C24 nur 11,1 N/mm². **C30 als Prüfoption** liefert unter gleichen Annahmen 13,8 N/mm² brutto; Nettoquerschnitt, Dauer-/Feuchteklasse, Durchbiegung, Lochleibung, Torsion und kombinierte Lasten sind dadurch nicht abgedeckt. Bei unzureichender Reserve zuerst breiter oder steifer auslegen, nicht nach unten in den Rohrfreiraum verstärken. Jede Änderung der Auflagerflächen an #5 weitergeben.

### C · Pfostenfüße und Zugbänder

Druck geht direkt vom Pfosten auf den Holm. Für 2,5 kN als konzentrierte Vergleichskraft und die verbleibende einfache Druckfläche `26 × 41 mm²` (beide 4-mm-Einlassungen abgezogen) ergibt die Modellpressung etwa 2,35 N/mm²; die einzelne Pfostenlast ist nicht mit der Radlast gleichzusetzen und umfasst den Bandknoten. Pressung quer zur Holm-Faser mit tatsächlicher Kraftverteilung, Kontaktfläche und Aussparung nachweisen. Ein Holm-Überhang von 77,5 mm ergäbe bei derselben konzentrierten Vergleichskraft 194 Nm oder 5,4 N/mm² Biegung brutto; die Exzentrizität der Pfosten zur Holmachse und die Anschlussöffnungen sind dabei nicht enthalten.

Das [Seitenband](../../KLT-Rahmen-Aussteifung.md#lastweg-und-anschlussprüfung) liefert im getrennten Vergleich ca. **567 N vertikal und 160 N in Tiefenrichtung**. Das Rückband liefert ca. **176 N vertikal und 160 N quer**. Das jeweilige untere Bandende leitet über den Pfosten in die entsprechende Laschenebene, weiter in den Längsholm, die Querriegelstöße und schließlich die Rollenaufnahmen. In der Druckecke wirkt zusätzlich Holzpressung. An der abhebenden Ecke müssen Pfostenlasche und Stoß zugfest bleiben; der Fachboden wird dafür nicht angesetzt. Die orthogonale Last wird nicht als Tragwirkung aus der Ebene der Seitenlasche angesetzt.

Je Fuß zwei 4 mm eingelassene, bündige Stahllaschen: Seite 36 × 80 mm mittig auf der 45-mm-Fläche; quer 26 × 90 mm auf der 30-mm-Fläche, außen vorn bzw. hinten. Je zwei Senkkopf-Holzschrauben Ø5 × 25 in Pfosten und Holm als **Hüllmaß**, Nenneingriff 21 mm ohne Spitzenabzug. Die gestaffelten Achsen in der Zeichnung haben am Pfosten 22,5 bzw. 15 mm Abstand zu den Längskanten sowie mindestens 10 bzw. 18 mm zum Stoß. Der vertikale Lochabstand in der oberen Querknotenreihe ist nur 12 mm. Geeignete Schraube, erforderliche Abstände, kombinierter Zug/Schub, Lascheneinlass, reale Bandlöcher und Schraubenhüllen gehören zur Muster- und Anschlussprüfung; bei Konflikt Anschluss neu auslegen, nicht einfach weitere Löcher setzen. Seiten- und Rückbandachsen liegen 38/58 mm oberhalb des Stoßes. Das sind keine Bohrhöhen. Vorn gibt es kein Rückband; die Querlasche hält den Pfostenfuß dennoch in Querrichtung. Die Front bleibt bündig.

## Freigang auf der geraden Spur und an D1

Das [Hindernisaufmaß](../../../../Aufmass/Messpunkte.md#bodenhindernisse-an-c3-rohr-und-kabelschacht) ergibt für das 150 mm hohe Rohr das Band `x = 702,5…797,5 mm` ab P0, für den 40 mm hohen Schacht `x = 1047,5…1132,5 mm`. In der geraden Nennspur liegt die rechte Lenkachse bei `x = 920 mm`. Die bewegte CAD-Hülle R 101 reicht von `819` bis `1021 mm`. Die Sohle, Schraubenköpfe und die überstehende Kopfplatte einschließlich Muttern bleiben in `x = 860…1023 mm`. Gemeinsam verbleiben **21,5 mm zum Rohr und 24,5 mm zum Schacht**. Die Verbinder der Stöße und Füße ragen nicht unter `z = 175 mm`. Damit bleibt über dem Rohr **25 mm vertikaler Nennabstand**, auch wo das Rohr unter einem Querriegelstoß durchläuft.

Auf der bündigen D1-Nennrampe (60/250 mm, gerade Fahrt) bleiben für die Sohle einschließlich Köpfen mindestens 77,5 mm und für die Kopfplatte einschließlich Befestigern 115,6 mm senkrechter Bodenabstand im Quadervergleich. Die [Gabel in der verfügbaren CAD-Stellung](../../C3/KLT-C3-Rollenvergleich.md#abgleich-mit-dem-vorhandenen-aufmaß) bleibt mit 7,3 mm näher am Boden. Das ersetzt nicht den Abgleich aus [#7](https://github.com/ChrisLasar/regalplanung/issues/7): Spurabweichung und Montageüberstände seitlich, Niveau, Radabsenkung, Einbautoleranz und Verformung vertikal abziehen. Beide Pedalstellungen, Bedienweg und vollständige Hülle am Muster prüfen. Beim Rangieren darf kein abgesenkter Teil in das Rohrband gelangen; dafür ist kein Mindestabstand nachgewiesen. Aus den Nennreserven folgt keine zulässige Toleranz und keine Fahrfreigabe.

## Auflagerbild für die unterste Ablage

**Frühere Übergabe an [#5](https://github.com/ChrisLasar/regalplanung/issues/5), für den neuen Holzaufbau überholt:** 18-mm-Sperrholz, 1218 × 428 mm; Unterseite auf `z = 235 mm`, Oberkante `z = 253 mm`. Planmaße ab rechter Außenkante (`x` nach links) und ab Bedienfront (`y` nach hinten):

| Fläche | `x` in mm | `y` in mm |
|---|---:|---:|
| Ablagenkontur | 30–1248 | 0–428 |
| Auflage auf rechtem/linkem Holm | 30–60 / 1218–1248 | 0–428 |
| Auflage auf vorderem/hinterem Querriegel | 60–1218 | 60–140 / 300–380 |

Freies mittleres Feld **1158 × 160 mm**, zwischen den Querriegeln; freier Plattenrand vor dem vorderen Riegel 60 mm und dahinter 48 mm, jeweils mit seitlicher Auflage. Keine zusätzlichen Ablageriegel. Die Kopfverschraubung der Rollenaufnahme muss in der Auflagefläche bündig sein. Für #5 die tatsächliche Ebenheit und Streifenauflage, die Plattenorientierung, 30 kg Zuladung einschließlich einseitiger Belastung sowie die Nachgiebigkeit der Riegel und Stöße berücksichtigen. Ohne Nachweis wird der Platte keine aussteifende Mitwirkung zugerechnet; Plattenbefestigung und KLT-Entnahme bleiben Gegenstand der Ablageprüfung.

## Vor der Freigabe

1. Bevorzugte Rolle und Lastkombinationen aus #7 bestätigen, einschließlich tatsächlicher Radaufstände und Übergangs-, Quer- und Bremslasten. Masse und Schwerpunkte mit den Stahlaufnahmen aktualisieren; die 5-kg-Beschlagpauschale aus #3 ist keine Obergrenze.
2. Holzsortierung, Befestiger und Stahlverbindungen konkretisieren. Alle Schnittkräfte aus Rad, Pfosten und Zugbändern für zusammengehörige Lastfälle nachweisen. Insbesondere Aufbiegen, Lochleibung/Spalten, Schraubengruppen, Holzpressung, Nahtkräfte und die Interaktion an Stößen prüfen.
3. Trockenprobe für Lochbild, Schraubenwege, Montagezugang, Ebenheit der Auflager einschließlich bündiger Befestiger und Freigang; danach den örtlichen Abgleich einschließlich D1 und Gitter führen. Bis dahin sind dies Prüfmaße.

Archivzeichnungen bei Bedarf reproduzieren: `python3 -B -m Planung.KLT.Archiv.C3.klt_c3_grundrahmen_vergleich`; mit `--check` nur vergleichen. Der normale Projektcheck berechnet die historischen Modelle nicht.
