# C3: Rollenaufnahme aus Holz statt geschweißter Stahlaufnahme

**Fertigungsvorgabe:** Nur Holzbearbeitung und Montage fertig kaufbarer Teile. Keine Schweißarbeiten, auch nicht als Auftragsarbeit, und keine individuell gefertigten Metallteile. Der [frühere Stahlentwurf](KLT-C3-Grundrahmen-Anschluesse.md) ist damit verworfen. Seine Lastannahmen und Maßbezüge bleiben als Vergleich lesbar, seine Beschläge und Abmessungen sind keine Baugrundlage.

## Prüfoption: durchgehender Rollenquerriegel mit Holzabsatz

Die [Prinzipskizze](KLT-C3-Holzaufnahme-Prinzip.svg) zeigt Absätze und Rollenplatten. Sie entsteht zusammen mit den Grundrahmenzeichnungen aus `python3 -B Planung/KLT/klt_c3_grundrahmen.py`.

Die Inter-Rollen 510.231 bleibt ein **Prüfkandidat**, kein ausgewähltes Kaufteil. Ihre Platte wird direkt gegen einen örtlich dickeren Abschnitt des Holzriegels geschraubt. Der Absatz gehört zu einem durchgehenden, aus Holz bearbeiteten Querriegel; kein loser Abstandsklotz und kein unter dem Rohr durchlaufender Unterzug. Die 70 mm Absenkung entstehen im Holz. Für die Verbindung kommen nur fertig kaufbare Durchgangsbolzen bzw. Maschinenschrauben, Scheiben und Muttern infrage. Auch Querriegelstöße und Pfostenfüße brauchen reine Holzverbindungen oder unveränderte Kaufverbinder; dafür gibt es noch keine Auswahl.

| Prüfmaß | Ansatz und Begründung |
|---|---|
| Höhe | Riegel 60 mm außerhalb der Rollenabsätze und insgesamt 130 mm an den Absätzen. Rahmenunterkante dadurch im Rohrband bei 175 mm, Rollenanlage bei 105 mm, Ablageoberkante weiterhin bei 253 mm. |
| Absatz je Rolle | 220 × 150 mm im Grundriss, mittig zur Lenkachse, nur im Bereich der rechten und linken Radspur. Der Absatz ist kein separates Teil. |
| Plattenorientierung | 105-mm-Kante **in Einschubrichtung**, 85-mm-Kante quer dazu. Beim CAD-Nennlochbild liegen die Achsen bis ±30 mm quer und ±40 mm in Einschubrichtung. Daraus folgen mindestens 80/35 mm von der Lochachse bis zum Absatzrand. Das sind geometrische Abstände, keine freigegebenen Holzrandabstände. |
| Rollenachsen | Rechts wie bisher 340 mm ab Rahmenende; links **als Prüfmaß 110 statt 100 mm** ab Rahmenende. So endet der linke Absatz an der Rahmenaußenkante. Abstand zur Vorder-/Hinterkante weiterhin 100 mm. Die neue linke Spur sowie die Eckreaktionen sind neu zu rechnen. |
| Riegelverlauf | Querholz über die Rollenabsätze bis zu den Rahmenenden durchgehend vorsehen. Die Längsholme weiter unmittelbar unter den Pfosten anordnen. Erst den Holzstoß zwischen Längsholm und verbreitertem Querriegel festlegen; keine Bohrung an der Hirnholzfuge und keine nachträgliche Schwächung des Absatzes durch einen ungeprüften Überblattungsstoß. |

In der geraden Nennspur reicht der rechte Absatz ab P0 von `x = 810` bis `1030 mm`. Die [Rohrkante](../../Messpunkte/Messpunkte.md#bodenhindernisse-an-c3-rohr-und-kabelschacht) bei `x = 797,5 mm` und die Schachtkante bei `1047,5 mm` lassen somit **12,5 mm zum Rohr und 17,5 mm zum Schacht**. Die bisher gerechnete CAD-Schwenkhülle R 101 bleibt innerhalb dieses Quermaßes. Das gilt nur für die dokumentierte Pedalstellung und die gerade Spur ohne Abweichung. Der **vertikale Nennabstand über dem Rohr bleibt 25 mm**, sofern dort weder ein Verbinder noch der 70-mm-Absatz hineinragt. Für Rangieren und D1 gilt noch kein Freigangsnachweis der Holzvariante.

## Was vor der Auswahl zu prüfen ist

1. Am Rollenexemplar Platte, Lochbild, Zugang zu allen Schraubenköpfen und Schwenken in beiden Pedalstellungen prüfen. Die gedrehte Platte löst die geometrische Platzfrage, belegt aber noch nicht den Zugang am Drehkranz. Befestiger nur mit nachgewiesenen Rand- und Achsabständen sowie bündiger Oberfläche zur Ablage auswählen.
2. Machbaren Holzquerschnitt und Verfügbarkeit prüfen; bei einem verleimten Aufbau ist eine tragende, nachgewiesene Verklebung erforderlich. Insbesondere Übergänge von 130 auf 60 mm auf Querzug, Spalten, Schub und Biegung prüfen. Nicht einfach einen 130-mm-Riegel mit abrupten tiefen Ausklinkungen zusägen. Lokale Pressung, Durchgangsbolzen und Lastpfad der Zugbänder bis zu den Rollen nachweisen.
3. Falls der breitere Absatz für die Spur oder die Holzbearbeitung nicht funktioniert, Kaufrolle mit passender Bauhöhe zur Direktmontage neu vergleichen. Der frühere Delta-Vergleich hat dafür nur 5 mm seitlichen Nennabstand zum Rohr; die Delta ist kein bestätigter Ersatz.
4. Mit dem endgültigen Holzstoß das Auflagerbild der untersten Ablage an [#5](https://github.com/ChrisLasar/regalplanung/issues/5) neu übergeben. Die für den früheren Stahlentwurf gemeldeten Auflagerstreifen sind kein Prüfstand für die neue Variante. Gemeinsame Zielhöhe mit C4 beibehalten; keine C3-Rollenlage auf C4 übertragen.

Die Holzvariante ist ein Anschlussprinzip mit geometrischen Prüfmaßen, **keine Zuschnitt-, Bohr- oder Bestellgrundlage**.
