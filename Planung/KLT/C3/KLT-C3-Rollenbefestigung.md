# C3: Rollen-Direktverschraubung am durchlaufenden Querträger

**Prüfstand für [#22](https://github.com/ChrisLasar/regalplanung/issues/22), nicht zur Ausführung.** Für die öffentlich dokumentierten Kandidaten TENTE Kappa und Delta gibt es derzeit **keinen abnahmefähigen Nachweis für eine direkte Rollenaufnahme**. Der isolierte statische Holz-/Scheibenvergleich reicht für die genannten Prüfmomente rechnerisch aus. Die volle Scheibenauflage über den Langloch-Verstellweg, einzelne Holzrandabstände, Plattendaten und der Einbauraum verhindern dagegen einen Gesamtnachweis. [Anschlusszeichnung](KLT-C3-Rollenbefestigung.svg) · [Rechenmodell](klt_c3_rollenbefestigung.py).

Keine Bestellung, Bohrung, Probemontage oder Fahrprobe ableiten. Die Werte aus [#3](KLT-C3-Lastfaelle.md#statische-radreaktionen-und-vorläufige-übergabe) bleiben statische Vorwerte, keine bestätigten Betriebs-, Brems- oder Stoßlasten. Die reale Fahr-/Parkprüfung bleibt bei [#7](https://github.com/ChrisLasar/regalplanung/issues/7).

## Ergebnis und Abnahmestatus

| Prüfpunkt | Stand in diesem Blatt |
|---|---|
| Öffentliche Platten- und Befestigerunterlagen, Lochbild und Anschlusszeichnung | Vorhanden und verlinkt; die gezeigte M10-Durchgangsverschraubung ist ein **Prüfkonzept**, keine Teileauswahl. |
| Platte, Kopfauflage, Randabstände und Durchgangsverschraubung für einen geeigneten Kandidaten belegt | **Offen.** Bei Kappa und Delta entstehen über den öffentlichen Verstellweg negative Auflagereserven; Plattendicke, Stahlgüte und Toleranzen fehlen. |
| Kraft-/momentenbezogener Nachweis für ein abgegrenztes Holzprofil | **Nur isolierte Einzelvergleiche.** Holzscheibe und Lochleibung sind gerechnet; Plattenstahl, Kontaktverteilung, Interaktion, Vorspannung, Spiel und Lastwechsel sind nicht nachgewiesen. |
| Übergabe an [#4](https://github.com/ChrisLasar/regalplanung/issues/4) | Achsen, Holzbedingungen, Befestiger-/Werkzeughüllen, Prüfkräfte und Grenzen stehen unter [Übergabe an #4](#übergabe-an-4). Der gemeinsame Abgleich bleibt offen. |

## Gemeinsamer Prüfbezug und Quellen

Unverändert sind die Achsen `x = 342,5 / 1058 mm` ab rechter Rahmenkante und `y = 100 / 340 mm` ab Bedienfront aus dem [bevorzugten Querträger-Prüfentwurf](KLT-C3-Quertraeger-unter-Holmen.md#neuer-bevorzugter-prüfentwurf-längsholme-außen-unten). Der dortige Querträger ist nominal **1278 × 180 × 60 mm**, mit 80 mm Achsabstand zum näheren Längsrand und 100 mm zum anderen. Für diesen Anschlussvergleich wird **Nadelholz C24** mit `ρk = 350 kg/m³` und `fc,90,k = 2,5 N/mm²` angenommen. Das ist eine Nachweisbedingung, keine bestätigte Holzwahl oder Freigabe durch [#21](https://github.com/ChrisLasar/regalplanung/issues/21).

| Kandidat und öffentliche Maßquelle | Bauhöhe / Ausladung | Platte / Dom | Lochbild |
|---|---:|---:|---:|
| [TENTE Kappa load 9652ITP125P63 CL67, Datenblatt S. 1–2](https://www.tente.com/media/e2/30/02/1795053173/TI_990838841_9652ITP125P63CL67_en_gb.pdf) | 170 / 48 mm | 135 × 110 mm / Ø111 mm | 105 × 80/75 mm, Öffnung 11 mm |
| [TENTE Delta 3642ITP125P63 f.d-lock, Produktseite](https://www.tente.com/en-de/swivel-castor-with-total-lock-head-end-of-castor-125-mm/3642itp125p63-f.d-lock) und [öffentliches Datenblatt, Spiegel](https://ehandel.mw.dk/document/f18565df-4666-475e-ae8a-3107b2a8cac5/hjul3642itp125p63fdl-datablad.pdf/download) | 178 / 55 mm | 137 × 105 mm / Ø94 mm | 105 × 80/75 mm, Öffnung 11 mm |

Die [allgemeine TENTE-Montagevorgabe](https://www.tente.com/de-de/rechtliches/montagehinweis) verlangt direkten Kontakt der Rollenaufstandsfläche, Schrauben mindestens der Festigkeitsklasse 8.8 und dauerhafte Sicherung gegen selbstständiges Lösen. Der [Kappa-Katalog, S. 18](https://www.tente.com/media/f1/f1/d5/1776792084/kappa-en.pdf#page=18) nennt ausdrücklich vier Schrauben **mit Sicherungsmuttern**. Der [Delta-Katalog, S. 18](https://www.tente.com/media/29/65/19/1770249202/Delta.pdf#page=18) nennt vier Schrauben; die Sicherungsmutter ist hier die projektseitige Auswahl aufgrund der allgemeinen Montagevorgabe, kein wörtlich zitiertes Delta-Detail.

## Prüfkonzept und öffentlich fehlende Angaben

Das gezeichnete Prüfkonzept verwendet je Rolle vier:

- **M10 × L, DIN 933, Festigkeitsklasse 8.8**, SW17, Kopfhöhe 6,4 mm;
- je eine **quadratische Scheibe DIN 436, 11 × 30 × 3 mm** unter Kopf und Mutter;
- eine **Sicherungsmutter M10, DIN 985**, SW17, Höhe 10 mm.

Die Maßbeispiele stammen aus den [INDEX-Standardteilen](https://www.indexfix.com/wp-content/uploads/docs/FT_MET_en.pdf) und dem [Würth-Produktblatt DIN 436](https://eshop.wuerth.de/Washer-square-DIN-436-steel-plain-WSH-SQUAR-DIN436-11X30X3/0453115.sku/en/US/EUR/). Die [öffentlich wiedergegebenen DIN-436-Toleranzen](https://www.westfieldfasteners.co.uk/Standards/Washer-SqPlate-M.pdf) reichen bei M10 von 28,7 bis 30 mm Seitenlänge und 2,4 bis 3,6 mm Dicke. Gerechnet wird mit den Nennmaßen 30/3 mm; garantierte Mindestmaße und ihre Auswirkung sind nicht belegt.

Für den Holzbau sind in [EC5, Abschnitte 8.2.3, 8.5 und 10.4.3](https://www.phd.eng.br/wp-content/uploads/2015/12/en.1995.1.1.2004.pdf) sowie den [HSBi-Bemessungshilfen, besonders S. 4, 6, 8–9](https://www.hsbi.de/media/fachbereiche/campus-minden/ueber-uns/labore-lehrgebiete/labore/labor-konstruktiver-ingenieurbau/leporello/leporello-2-verbindungsmittel-ec5-nach-einfuehrungserlass-in-nrw-bsh-nach-din-en-14080-anpassungen-2019-09.pdf?download=1) unter anderem volle Scheibenauflage, mindestens `3d` Scheibengröße und `0,3d` Dicke sowie Loch- und Randbedingungen zu prüfen. Daraus folgen für M10 nominal **30 mm und 3 mm**, nicht die in manchen Rollen-Montagesets enthaltenen DIN-125-Scheiben 20 × 2 mm.

**Öffentlich nicht ausreichend dokumentiert:** Plattendicke und Stahlgüte, Loch-/Langloch- und Plattentoleranzen, Eckenradien, Höhe der Dom-/Gabelkonturen an den Schraubachsen, beide Pedalstellungen und Bedienräume, erforderliches Anzugsmoment/Vorspannkraft sowie zulässige Wechsel- und Stoßlasten. Die Hersteller-CAD-Dateien sind auf den Produktseiten nur nach Login angeboten; sie wurden nicht als öffentliche Maßquelle unterstellt.

## Lochbild, Scheibenauflage und Holzrandabstände

Die Herstellerzeichnung auf Seite 2 zeigt Langlöcher mit zwei Endzentren. Aus 75/80 mm Endzentren und 11 mm Lochbreite folgen **5 mm Verstellweg** und abgeleitet **16 × 11 mm Langlochgröße**. Die 16 mm sind eine geometrische Ableitung, kein separat bemaßtes Herstellermaß. Bei M10 verbleiben nominal **0,5 mm Schaftspiel je Richtung** zusätzlich zum Verstellweg.

Für eine kreisrunde Hüllbetrachtung der 30-mm-Scheibe gelten folgende Reserven bis zur Plattenkante. Negative Werte bedeuten Überstand und damit keine volle Auflage. Die Rechnung nutzt zunächst die rechteckige Plattenhülle; nicht bemaßte Eckenradien können die tatsächliche Auflage weiter verkleinern.

| Kandidat / Schraubenlage | Reserve in x | Reserve in y |
|---|---:|---:|
| Kappa, inneres Endzentrum 75 mm | 0 mm | 2,5 mm |
| Kappa, äußeres Endzentrum 80 mm | 0 mm | 0 mm |
| **Kappa, zusätzliches volles Schaftspiel nach außen** | **−0,5 mm** | **−0,5 mm** |
| Delta, inneres Endzentrum 75 mm | 1 mm | 0 mm |
| Delta, äußeres Endzentrum 80 mm | 1 mm | −2,5 mm |
| **Delta, zusätzliches volles Schaftspiel nach außen** | **+0,5 mm** | **−3 mm** |

Für volle Auflage über den gesamten nominellen Verstellweg wäre eine rechteckige Plattenhülle von mindestens **136 × 111 mm ohne jede Zusatzreserve**, für 2 mm Reserve je Richtung **140 × 115 mm** erforderlich. Weder 135 × 110 mm noch 137 × 105 mm erfüllen das. Bei der tatsächlich quadratischen Scheibe kommen Diagonalen und Eckenradien hinzu; die genannten Hüllmaße sind daher notwendig, aber nicht allein ausreichend. Eine kleinere Schraube löst das Problem nicht ohne neue Prüfung: M8 hätte in der 11-mm-Öffnung 3 mm Durchmesserdifferenz statt des in der EC5-Bemessungshilfe genannten höchstens 2 mm und vergrößert das Verschiebespiel.

Am Holz liegt der äußere Schraubenachsabstand zum näheren Querträgerrand nominal bei `80 − 40 = 40 mm`. Mit vollem Schaftspiel nach außen sind es **39,5 mm**. Für die umkehrende Querkraft ist der beanspruchte Rand mit `max((2 + 2 sin 90°)d; 3d) = 40 mm` anzusetzen; damit fehlen im ungünstigsten nominellen Verschiebefall **0,5 mm**. Das innere Endzentrum allein mit 42,5 mm zu bewerten wäre nicht vollständig, weil das Langloch die Bewegung nach außen zulässt. Die 30-mm-Scheibe selbst bleibt auf dem Holz dabei nominal `80 − 40,5 − 15 = 24,5 mm` innerhalb der Kante; beanstandet wird der normative **Achsabstand**, nicht ein Scheibenüberstand am Holz. Für nominelle Einhaltung über den ganzen Verstellweg wären **180,5 mm Tiefe des Querträgers** erforderlich, also **181 mm als ganzzahliger Mindestwert ohne weitere Reserve über das Aufrunden hinaus**; für 2 mm zusätzliche Reserve rechnerisch 182,5 mm, aufgerundet 183 mm. Das ist eine geometrische Übergabebedingung, keine Bemessung des Rahmens durch dieses Blatt.

Die übrigen Nennwerte sind günstiger: kleinster Achsabstand 104 mm in Faserrichtung statt erforderlich 50 mm, 74 mm quer dazu statt 40 mm; der kleinste Endabstand bleibt etwa 167 mm statt erforderlich `max(7d; 80 mm) = 80 mm`. Diese Einzelwerte heben den kritischen Randnachweis nicht auf.

### Dom- und Werkzeugprojektion

Über das gesamte nominelle Loch- und Schaftspiel liegt der kleinste radiale Schraubenabstand bei `R = 63,82 mm`. Mit der 30-mm-Scheibenhälfte ergeben sich:

| Kandidat | Erforderlicher Radius für Dom + Scheibe | Projektionsreserve | Aussagegrenze |
|---|---:|---:|---|
| Kappa | `55,5 + 15 = 70,5 mm` | **−6,68 mm** | Überschneidung in der Draufsicht; eine reale Kollision ist wegen fehlender Höhenkontur nicht bewiesen. |
| Delta | `47 + 15 = 62 mm` | **+1,82 mm** | Nur Projektionsreserve, keine Montage- oder Toleranzfreigabe. |

Als öffentliches Werkzeug-Maßbeispiel dient die [HAZET 880LG-17, SW17](https://www.hoffmann-group.com/DE/de/hom/p/880LG-17-): Länge 60 mm, Durchmesser 23 mm am Abtrieb und 18,5 mm am Antrieb. Die Zeichnung zeigt diese Nuss als Prüfhülle. Für Ratsche/Verlängerung ist zusätzlich **Ø36 mm bis 110 mm ab dem Kopf** als ausdrückliche Montageannahme eingetragen. Der tatsächliche Griff- und Schwenkraum ist am vorhandenen Werkzeug zu messen; aus der Bit- oder Nusslänge allein folgt kein freier Zugang.

## Statischer Anschlussvergleich – keine Betriebslastfreigabe

### Einwirkungen und Schraubengruppenmodell

Geprüft werden die statischen Vorwerte `V = 1,6 / 2,6 / 0,7 kN` und getrennt davon die bereits bisherige Horizontalsensitivität `H = 160 N`. Auch die Kombination `V + H` ist nur eine rechnerische Hülle, keine bestätigte Lastkombination. Mit Rollenbauhöhe `h` und Ausladung `e` wird das resultierende Kippmoment `M = V·e + H·h` angesetzt.

Wie im [bisherigen C3-Schraubengruppenvergleich](klt_c3_zuschnitt.py) wirken vier Achsen nominal bei `x = ±52,5 mm`, `y = ±37,5 mm`. Für die ungünstigste Resultierendenrichtung gelten im elastischen Vierergruppenvergleich:

- `T = M × √[(1/(4x))² + (1/(4y))²]` als Zug in der am stärksten beanspruchten Schraube;
- `Q = H/4 + H·e/(4√(x²+y²))` als Schubhülle je Schraube.

Druckkontakt und Reibung werden nicht entlastend gutgeschrieben. Das Modell bildet weder die reale Plattensteifigkeit noch Vorspannung, teilweise offene Fugen oder ungleiches Langlochspiel ab. Es ist eine vereinfachende Vergleichsrechnung, kein allgemeiner Kontakt- oder Ermüdungsnachweis; für beliebige asymmetrische Lochlagen ist sie nicht als obere Hülle belegt.

| Lastfall, jeweils V / H | Kappa: M / T / Q | Delta: M / T / Q |
|---|---:|---:|
| Stand 90 kg + H, 1,6 / 0,16 kN | 104,00 Nm / 0,852 / 0,070 kN | 116,48 Nm / 0,954 / 0,074 kN |
| Stand 150 kg, nur V, 2,6 / 0 kN | 124,80 Nm / 1,022 / 0 kN | 143,00 Nm / 1,172 / 0 kN |
| Stand 150 kg + H, 2,6 / 0,16 kN | 152,00 Nm / 1,245 / 0,070 kN | 171,48 Nm / 1,405 / 0,074 kN |
| Leer, nur statischer Anteil + H, 0,7 / 0,16 kN | 60,80 Nm / 0,498 / 0,070 kN | 66,98 Nm / 0,549 / 0,074 kN |

### Isolierte Widerstände im gleichen Faktoransatz

Verwendet werden ausschließlich für diesen Vergleich `kmod = 0,60` und `γM = 1,30`. Sie sind Projektannahmen, keine bestätigte Lasteinwirkungsdauer oder normative Gesamtbemessung des mobilen Regals.

| Einzelprüfung | Rechnerischer Wert | Bewertung und Grenze |
|---|---:|---|
| Holzpressung unter der Scheibe | Nur einbeschriebene Kreisfläche `A = π(30²−11²)/4 = 611,8 mm²`; `F_Rk = 3·fc,90,k·A = 4,589 kN`; `F_Rd = 2,118 kN` | Größter Prüfzug 1,405 kN liegt darunter. Das Momentenäquivalent beträgt 258,5 Nm. **Nur isolierter Scheibenvergleich und keine freigegebene Betriebsgrenze.** Die volle Quadratfläche wird nicht angesetzt. |
| Lochleibung und Bolzenfließen M10 in C24, 60 mm Holz | `fh,0,k = 25,83`, `fh,90,k = 17,22 N/mm²`; `My,Rk = 95,55 Nm`. Dünnblech-Untergrenze: parallel 6,199 kN charakteristisch / 2,861 kN Bemessungswert; quer 4,133 / 1,907 kN | Größte Schubhülle 0,074 kN liegt darunter. Wegen fehlender Plattendicke ist keine Dünn-/Dickblech-Einstufung und kein Stahlplattennachweis möglich; Seileffekt nicht angesetzt. |
| Direkter Holzkontakt bei 2,6 kN | Erforderliche effektive Fläche im gleichen Faktoransatz **2253 mm²**; rechnerische Mittelwerte auf ganzer Platte etwa 0,175/0,181 N/mm² | Die exzentrische Resultierende liegt außerhalb des mittleren Drittels. Mittelwerte belegen weder ausreichende effektive Fläche noch Spitzendruck oder Plattenbiegung. |

**Damit existiert noch kein nachgewiesener zulässiger Kraft-/Momentenbereich für den Gesamtanschluss.** Insbesondere fehlen der Nachweis der Rollenplatte selbst, die kombinierte Zug-/Schubbeanspruchung, Kontaktverteilung, Vorspannung und Sicherung gegen Wanderung im Langloch, Lastwechsel, Schwinden/Nachziehen sowie Stoß und Ermüdung. Die 258,5 Nm sind nur die Umrechnung des isolierten Scheibenwiderstands mit dem oben genannten Gruppenbeiwert.

## Einbauraum und Höhenübergabe

Die Zeichnung wählt für den Prüfschnitt **Kopf unten und Sicherungsmutter oben**. So bleibt die Rollenplatte direkt am Holz; Scheiben liegen nicht zwischen Platte und Holz. Für Plattendicke `t` und Gewindeüberstand `p` hinter der Mutter gilt für die Bolzenlänge unter dem Kopf:

`L = 3 + t + 60 + 3 + 10 + p = 76 + t + p`  (alle Maße in mm).

Ein Überstand von `p = 3 mm` entspricht zwei Gewindegängen bei M10 und ist hier nur eine **Rechenannahme**, keine öffentlich belegte TENTE-Vorgabe. Die obere Hülle aus Scheibe, Mutter und Überstand beträgt `13 + p`; die untere Hülle aus Plattendicke, Scheibe und Kopf beträgt `t + 9,4` unter der Rollen-Montageebene. Eine Standardlänge darf erst nach Bestätigung von `t`, erforderlichem `p` und lieferbarer Länge festgelegt werden; Metall kürzen ist ausgeschlossen.

Das reine Rechenbeispiel **t = 6 mm, M10 × 90** ergibt `p = 8 mm` und folgende Hüllen. Es ist weder eine Plattendickenangabe noch eine Bestellempfehlung oder Freigabe für `p = 8 mm`:

| Größe im Beispiel | Kappa | Delta |
|---|---:|---:|
| Tiefster Punkt aus Kopf und unterer Scheibe über Boden | 154,6 mm | 162,6 mm |
| Nomineller Abstand über der 150-mm-Rohroberkante | 4,6 mm | 12,6 mm |
| Obere Hülle aus Scheibe, Mutter und Gewindeüberstand | 21 mm | 21 mm |
| Bisherige Ablagehöhe 248/256 mm bei direkter Auflage | **entfällt** | **entfällt** |
| Reine Addition derselben 21 mm auf die bisherige Ablagehöhe, nur als Geometrievergleich | 269 mm | 277 mm |

Die letzte Zeile ist kein neuer Regalentwurf. [#4](https://github.com/ChrisLasar/regalplanung/issues/4) muss einen höheren Ablageaufbau oder eine andere Lösung mit unveränderten Kaufteilen festlegen und dabei Pfostenfüße, KLT-Lichtraum, Gesamthöhe und Werkzeugzugang gemeinsam prüfen. Ein Einlass oder eine Aussparung wird in diesem Blatt nicht als fertigungskonform vorausgesetzt. Auch die unteren 4,6/12,6 mm sind Nennwerte ohne Toleranzabzug und ohne bestätigte Plattendicke.

## Übergabe an #4

| Übergabegröße | Wert und verbindliche Grenze |
|---|---|
| Loch-/Achsbezug | Achsen unverändert `x = 342,5/1058`, `y = 100/340 mm`; Langloch nominal abgeleitet 16 × 11 mm, Endzentren 105 × 75/80 mm; M10-Schaftspiel zusätzlich 0,5 mm je Richtung. |
| Benötigte Holzabmessungen | Ausgangsvergleich 180 × 60 mm, C24 angenommen. Über den ganzen Verstellweg werden am beanspruchten Rand 39,5 statt 40 mm erreicht; geometrisch mindestens 180,5 mm Tiefe, ganzzahlig 181 mm als Mindestwert ohne weitere Reserve über das Aufrunden hinaus beziehungsweise 183 mm für 2 mm Reserve. Tragfähigkeit und Anschlüsse bleiben bei #21. |
| Plattenbedingung | Für die betrachtete 30-mm-Scheibe über den ganzen Verstellweg als notwendige rechteckige Hülle mindestens 136 × 111 mm ohne Reserve oder 140 × 115 mm für 2 mm Reserve je Richtung, noch ohne Diagonalen-/Eckenprüfung. Eckenradien, Dom, Gabel und Werkzeug kommen zusätzlich. Die aktuellen Kappa-/Delta-Platten erfüllen das nicht. |
| Befestiger- und Werkzeughülle | Prüfkonzept M10 8.8, DIN-933-Kopf mit SW17/6,4 mm, je zwei DIN-436-Scheiben 30 × 30 × 3 mm und DIN 985 SW17/10 mm. Nuss-Maßbeispiel Ø23 × 60 mm; zusätzlicher Antrieb Ø36 bis 110 mm ist Annahme. Obere Hülle `13 + p`, untere `t + 9,4` mm. |
| Kräfte und Momente | Größter gerechneter Prüffall Delta: `M = 171,48 Nm`, `T = 1,405 kN`, `Q = 0,074 kN`; Kappa: 152,00 Nm, 1,245 kN, 0,070 kN. Dies sind statische Vorwerte mit unbestätigter H-Sensitivität. |
| Rechnerischer Widerstand und Grenzen | Isoliert Holzscheibe `F_Rd = 2,118 kN` beziehungsweise Momentenäquivalent 258,5 Nm; Dünnblech-Lochleibungsuntergrenze quer `F_Rd = 1,907 kN`. **Kein nachgewiesener Betriebsbereich**, weil Plattenstahl, volle Auflage, Kontakt, Interaktion, Vorspannung, Spiel, Lastwechsel und Toleranzen offen sind. |
| Offene Betriebskonturen | Zweite Pedalstellung, Bedienweg, reale Dom-/Gabelhöhen und tatsächliche Werkzeugkontur sind nicht öffentlich erfasst. Reale Fahr-/Parkprüfung bleibt bei #7. |

**Nächster Schritt:** In #4 gemeinsam mit #21 entscheiden, ob eine andere öffentlich dokumentierte Rolle/Platte oder eine formschlüssige Lagefixierung mit unveränderten Kaufteilen die genannten Hüllen erfüllt, und den Ablageaufbau abstimmen. Bis dahin #22 offen halten. Fehlende Maße nicht durch Skalieren der PDF-Bilder ergänzen.

## Weitere geprüfte Rollenkandidaten

Die Suche wurde über Kappa und Delta hinaus geführt, ohne daraus eine aktive Teileauswahl abzuleiten:

| Kandidat und öffentliche Quelle | Anschlussgeometrie | Grund der Nichtübernahme für den aktuellen C3-Prüfbezug |
|---|---|---|
| [Blickle LH-ALTH 127K FI](https://docs.rs-online.com/d786/A700000016162470.pdf): 170 mm hoch, Ausladung 58 mm, 750 kg, Platte 140 × 110 mm, Lochbild 105 × 75–80 mm, Öffnung 11 mm | Mit demselben M10-/30-mm-Ansatz und vollem Verstellweg ergeben sich rechnerisch `140/2 − (52,5 + 0,5 + 15) = +2 mm` in x, aber `110/2 − (40 + 0,5 + 15) = −0,5 mm` in y. | Die volle Scheibenauflage ist auch hier nicht über den ganzen Verstellweg gegeben. Dom, Pedal und Werkzeug wären erst nach einer geänderten Platten-/Befestigerlösung zu prüfen. |
| [Blickle LHD-ALB 125K](https://asset.conrad.com/media10/add/160267/c1/-/de/003053333DS00/podatkovna-tablica-3053333-blickle-942198-lhd-alb-125k-dvostruki-okretni-kotac-od-celicnog-lima-promjer-kotaca-125-mm-nosivost-maks-900-kg-1-s.pdf): 170 mm hoch, Ausladung 50 mm, 900 kg, Doppelrad, Platte 140 × 110 mm, gleiches Lochbild | Gleiche kritische y-Reserve −0,5 mm wie beim LH-ALTH. | Gleicher geometrischer Ausschluss; die Doppelradausführung ändert die Plattenrandbedingung nicht. |
| [France Roulettes XB859E](https://www.franceroulettes.com/article/xb859e) mit [technischer SVG](https://www.franceroulettes.com/storage/article/325/dessin_technique/1371/dessin-technique-xb859e.svg): 170 mm hoch, Ausladung 70 mm, 450 kg, Platte 140 × 115 mm, Lochabstand 105 × 80 mm, Schraubendurchmesser 10 mm, **R 134 mm** | Die größere Platte allein wäre kein Ausschlussgrund. Lochdurchmesser und -toleranzen sowie Plattendicke sind für einen Anschlussnachweis weiter offen. | **R 134 mm überschreitet den verfügbaren Korridor von rund 125 mm je Seite** zwischen Rohr und Kabelschacht bereits in der Draufsicht. Für die unveränderten C3-Achsen und den geraden hindernisübergreifenden Fahrweg daher nicht weiterverfolgt. |
| [France Roulettes MB952](https://www.franceroulettes.com/article/mb952): 164 mm hoch, Ausladung 43 mm, 250 kg, Platte 140 × 115 mm, Lochabstand 105 × 80 mm, Schraubendurchmesser 10 mm, **R 127 mm** | Auch hier bleiben Loch- und Plattentoleranzen für den Anschlussnachweis offen. | R 127 mm liegt ebenfalls über dem rund 125-mm-Seitenkorridor; zusätzlich liegt die genannte Traglast von 250 kg unter dem statischen Vorwert 2,6 kN ≈ 265 kg. Keine stillschweigende statische Höherbewertung angesetzt. |

Die Beispiele zeigen, dass eine größere Platte allein weder Scheibenauflage und Toleranzen noch Schwenkraum und Traglast ersetzt. Sie werden nicht als neue Vorentwürfe in die Übersicht oder das Fahrwerksmodell übernommen.

## Nicht weiterverfolgte Ansätze

- **Nur Holzbauschrauben ohne Mutter:** Für Kappa widerspricht das der ausdrücklich mit Sicherungsmuttern beschriebenen Plattenmontage; für beide Kandidaten fehlt ein öffentlicher Nachweis für die hier erforderliche Wechsel-/Momentenübertragung.
- **DIN-125-Scheiben 20 × 2 mm aus Standard-Rollensets:** Sie erreichen nicht die im EC5-Vergleich angesetzten 30 × 3 mm und werden nicht stillschweigend als gleichwertig behandelt.
- **M8 in derselben 11-mm-Öffnung:** 3 mm Durchmesserdifferenz und größeres Verschiebespiel; die volle Auflage und die Lochbedingung werden damit nicht gelöst.

Rechnen und Zeichnung prüfen: `python3 -B -m Planung.KLT.C3.klt_c3_rollenbefestigung` beziehungsweise denselben Befehl mit `--check`.
