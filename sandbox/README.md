# Arbeitsumgebung

[`sbxenv.yaml`](../sbxenv.yaml) beschreibt, was beim Anlegen einer Sandbox aktiviert wird: Pi und Sitzungen, die Frage-Erweiterung, Projekt-Prompts, Python, Providerzugang und lesender Webzugriff. Die [Pi-Projekteinstellungen](../.pi/settings.json) bleiben am von Pi erwarteten Ort. In diese Dateien gehören keine Zugangsdaten.

Die nicht eingebundenen Vorschau-Kits liegen separat unter [`optional/`](optional/): [Jekyll](optional/jekyll/jekyll.yaml) für Webseiten-Vorschauen und [Headless Browser](optional/headless-browser/headless-browser.yaml) für Renderprüfungen. Keines ist für den Projektcheck oder die normalen Zeichnungen erforderlich.

## Sitzung wechseln oder komprimieren

- **Gleiche Aufgabe, viel Gesprächsverlauf:** Pi komprimiert normalerweise automatisch, wenn der Kontext knapp wird. Bei Bedarf fasst `/compact` den älteren Verlauf zusammen, ohne die Sitzung zu wechseln.
- **Neues Thema oder geprüfter Zwischenstand mit klarem nächsten Schritt:** Der Agent empfiehlt bei Bedarf `/new`. In der neuen Sitzung genügen das verlinkte Issue bzw. der letzte Wiedereinstieg und das zuständige Fachblatt. Der alte Gesprächsverlauf muss nicht kopiert werden.

Welche Angaben der Agent vorher festhält, steht in den [Arbeitsregeln](../AGENTS.md). Die Sitzungsgröße musst du nicht selbst überwachen.
