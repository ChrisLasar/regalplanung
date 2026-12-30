# M2 mit vier kompakten Lenkrollen

M2 bleibt **550 × 340 × 900 mm** groß. Der Entwurf verwendet vier ungebremste Lenkrollen [Inter-Rollen 510.230](https://www.inter-rollen.de/schwerlast-lenkrolle-75-mm-600-kg.html) auf der Multiplex-Bodenplatte. Nach Nutzervorgabe wird davon ausgegangen, dass M2 am Stellplatz nicht wegrollt. Ein Parkriegel, zusätzliche Standfüße oder eine Gitterbrücke sind nicht vorgesehen. Die Annahme gilt nicht für die Rampenfahrt.

![Draufsicht auf die vier vorgesehenen Rollenachsen von M2](M2-Rollenachsen.svg)

## Rollen und vorläufige Achslage

| Merkmal | Maß oder Status |
|---|---|
| Rad | 75 × 50 mm, Polyamid, 17,5 mm Ausladung laut Anbieter. |
| Einbauhöhe | 105 mm. Für den Holzkorpus einschließlich Bodenplatte bleiben damit 795 mm. Oberhalb der 30-mm-Bodenplatte bleiben 765 mm. |
| Montageplatte | 105 × 85 mm, Lochbild 80 × 60 mm mit Ø 9 mm laut Anbieter. Die lange Seite liegt im Entwurf parallel zur 550-mm-Seite von M2. |
| Lenkachsen | Von einer Plattenecke aus bei `x = 72 / 478 mm` entlang der langen Seite und `y = 72 / 268 mm` quer dazu. Vier Positionen aus den beiden x- und y-Werten. |
| Preis | 4 × 19,10 € = **76,40 €** einschließlich Mehrwertsteuer und vor Versand, Preisstand 30.12.2026. |

Die [CAD-Prüfung](Rollenmarkt.md#cad-gegenprobe-für-m2) ergibt höchstens 66,29 mm Schwenkradius für die drehenden Teile. Mit 67 mm im Modell und 72 mm Einrückung der vier Lenkachsen bleiben bei den angenommenen Lasten rund 40 mm statische Querreserve. Für Kurve A wurde ein Rasterweg gefunden. Das nominelle Lochbild ergibt je Achse Bolzenpositionen bei ±40 mm in x und ±30 mm in y. Der jeweils ecknächste Bolzen liegt damit 32 mm von der Stirnkante und 42 mm von der Längskante der Bodenplatte entfernt. Ein bündig in der Regalecke stehender 44 × 44-mm-Pfosten läge über dieser Schraube. Ein solcher Eckpfosten muss im Korpusentwurf so angeordnet werden, dass er den Anschluss nicht verdeckt. Die [CAD-Prüfung des Mutterfreiraums](Rollenanschluss.md#anschluss-für-m2-mit-inter-rollen-510230) begrenzt die Auswahl der Sicherung. Kopfauflage, Senkung und Randabstände sind für die tatsächliche Multiplexplatte noch zu prüfen.

## Lauffläche auf dem offenen Gitter

Das nominell 50 mm breite Polyamidrad ist ballig. Die [STEP-Datei](https://drive.google.com/uc?export=download&id=1Lty9U9j044JIrNZ-h3wia3rZLdf6_f4s) ergibt 37,50 mm Radius in der Mitte und 35,50 mm bei jeweils 24 mm Seitenabstand. Über eine **48 mm breite Zone** verliert das Profil rund **2 mm Radius**. Diese Zone ist breiter als die knapp 47 mm große Diagonale einer 33-mm-Masche. Über einer ideal ebenen Masche liegt damit ein Teil der Lauffläche innerhalb dieser Zone über einem Steg, auch wenn die Radmitte über der Öffnung steht.

Das ist ein geometrischer Vergleich. Er belegt keinen ruhigen Lauf, keine schadfreie Standlast und keine Eignung für Rohröffnungen. Die Radbahnen müssen an beiden Rohröffnungen vorbeiführen. Mit `python3 Planung/rollen_cad_huelle.py 510.230.step --platte 13 --rad 1` lässt sich das Profil nachrechnen.

## Offene Prüfung vor der Ausführung

Die Rolle hat **keinen Feststeller**. Der Entwurf setzt für das Abstellen voraus, dass am ebenen Stellplatz keine Kräfte zum unbeabsichtigten Wegrollen wirken. Diese Annahme ist kein Nachweis für Kippsicherheit beim Be- und Entladen. Unverändert offen bleiben die kontrollierte Fahrt über die kurze Rampe, die wirkliche Auflage auf dem Gitter sowie die Festigkeit der durchgeschraubten und oben bündigen Rollenanschlüsse.
