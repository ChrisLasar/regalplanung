# Arbeitsumgebung

[`sbxenv.yaml`](../sbxenv.yaml) beschreibt, was beim Anlegen einer Sandbox aktiviert wird: Pi und Sitzungen, die Frage-Erweiterung, Projekt-Prompts, Python, Projektwerkzeuge, Providerzugang und lesender Webzugriff. Die [Pi-Projekteinstellungen](../.pi/settings.json) bleiben am von Pi erwarteten Ort. In diese Dateien gehören keine Zugangsdaten.

## Automatisch installierte Projektwerkzeuge

Das Kit [`regal-tools`](regal-tools/regal-tools.yaml) installiert die Werkzeuge beim Anlegen einer neuen Sandbox. Bestehende Sandboxes werden durch die Konfigurationsänderung nicht automatisch nachgerüstet.

Auswertung: 39 frühere, lokal verfügbare Pi-Sitzungsdateien zur Regalplanung. Die Rangfolge zählt Sitzungen mit einem konkreten Fehlbefund oder einer Nachinstallation, nicht die Zahl der Aufrufe. Aus Sitzungszweigen kopierte Ereignisse zählen nur einmal; erfolgreiche Verfügbarkeitsprüfungen zählen nicht. Die Zahlen sind belegte Mindestwerte, keine vollständige Nutzungshistorie.

| Sitzungen | Werkzeuge | Zweck |
|---:|---|---|
| 3 | `file` | Dateitypen von Aufmaßfotos und Herstellerdownloads prüfen |
| 3 | `rsvg-convert` (`librsvg2-bin`) | SVG-Zeichnungen ohne Browser als Bild prüfen |
| 2 | `pdftotext`, `pdftoppm` (`poppler-utils`) | Hersteller-PDFs lesen und Seiten als Bild prüfen |
| 2 | `magick`, `heif-convert` (ImageMagick, `libheif-examples`) | Aufmaßfotos einschließlich HEIC sichten und umwandeln |
| 2 | `gmsh` als Python-Modul (`python3-gmsh`) | STEP-Geometrie mit dem [C3-Rollenmodell](../Planung/KLT/C3/rollen_cad_huelle.py) auswerten |
| 1 | `exiftool` (`libimage-exiftool-perl`) | Metadaten und Ausrichtung von Aufmaßfotos prüfen |

CairoSVG und PyMuPDF wurden als Alternativen für SVG- bzw. PDF-Vorschauen geprüft; dafür genügen die Standardwerkzeuge in der Tabelle. DXF- und Browser-Versuche waren Einzelaufgaben. [Jekyll](optional/jekyll/jekyll.yaml) und [Headless Browser](optional/headless-browser/headless-browser.yaml) bleiben optionale Kits und sind für den Projektcheck nicht erforderlich. Fehlende Pi-Toolaufrufe oder das Host-CLI `sbx` werden nicht durch zusätzliche Debian-Pakete für dieses Projekt behoben.

## Sitzung wechseln oder komprimieren

- **Gleiche Aufgabe, viel Gesprächsverlauf:** Pi komprimiert normalerweise automatisch, wenn der Kontext knapp wird. Bei Bedarf fasst `/compact` den älteren Verlauf zusammen, ohne die Sitzung zu wechseln.
- **Neues Thema oder geprüfter Zwischenstand mit klarem nächsten Schritt:** Der Agent empfiehlt bei Bedarf `/new`. In der neuen Sitzung genügen das verlinkte Issue bzw. der letzte Wiedereinstieg und das zuständige Fachblatt. Der alte Gesprächsverlauf muss nicht kopiert werden.

Welche Angaben der Agent vorher festhält, steht in den [Arbeitsregeln](../AGENTS.md). Die Sitzungsgröße musst du nicht selbst überwachen.
