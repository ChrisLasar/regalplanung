# Arbeitsregeln für Agenten

1. Öffne die [Projektkarte](README.md#einstieg-nach-aufgabe) und lies zuerst den passenden Vorentwurf. Lade nur die verlinkten Detailblätter, Modelle und Messpunkte, die du für die Aufgabe brauchst. Suche Originalfotos über den Bildindex, statt alle Bilder zu öffnen.
2. Halte den KLT-Entwurf und M1/M3 auseinander. Übertrage Maße, Lasten oder Prüfergebnisse nur, wenn die Quelle die Übertragbarkeit begründet. Unterscheide Aufmaß, Nutzerangabe, Annahme, Modellrechnung und Freigabe.
3. Ändere eine Angabe in ihrem Fachdokument oder Modell. Index und Querverweise sollen dorthin führen. Wenn du einen Pfad änderst, prüfe auch Verweise aus Markdown, Zeichnungen und Skripten.
4. Führe bei Planungsänderungen die passende Regalzeichnung mit. Für die KLT-Regale das [Zeichenmodell](Planung/KLT/klt_uebersicht.py) und die [SVG](Planung/KLT/KLT-Regale-Uebersicht.svg) gemeinsam pflegen. Erzeuge die SVG mit `python3 Planung/KLT/klt_uebersicht.py` neu und prüfe sie mit `python3 Planung/KLT/klt_uebersicht.py --check`. Wenn eine Änderung ein Detailblatt oder eine Detailzeichnung betrifft, aktualisiere auch diese.
5. Prüfe Änderungen an Dokumenten und Zeichnungen mit `python3 tools/projektcheck.py`. Prüfe zusätzlich fachliche Zuordnungen wie Modul, Tür, Bezugsniveau und Status; der Projektcheck erkennt nicht jeden semantischen Widerspruch.
6. Nutze für technische Dokumentation den Skill `technical-writing`, sofern er verfügbar ist.
7. Übernimm neue Nutzervorgaben sofort ins zuständige Fachdokument und bei Issue-Arbeit zusätzlich ins Issue; Chatverläufe und nicht gemergte Entwürfe sind kein verbindlicher Main-Stand.
8. Schließe Issues nur gegen ihre Abnahmekriterien. Begrenzt du den Umfang bewusst, übertrage Restpunkte in ein verlinktes Issue und benenne die weiterhin fehlenden Freigaben ausdrücklich.
