#!/usr/bin/env python3
"""Erzeugt das maßstäbliche Übersichtsblatt der beiden KLT-Regale als SVG."""

import argparse
from dataclasses import dataclass
from html import escape
from pathlib import Path

MASSSTAB = 0.30
GESAMTHOEHE = 1610
ABLAGEN = (150, 650, 1150)
FESTER_AUFBAU = 60
KOPFPLATTE = 18
PFOSTEN_BREITE = 30
PFOSTEN_TIEFE = 45
RUECKSEITIGE_ZONE = 12
RUECKPFOSTEN_VERSATZ = 7  # Platz für das Zugkreuz auf der Rückseite
PLATTENABSTAND_TIEFE = 6  # Zwischenbodenabstand zu beiden Enden der lichten Tiefe
ZWISCHENBODEN_HINTEN = RUECKSEITIGE_ZONE + PLATTENABSTAND_TIEFE
ZWISCHENBODEN_UNTERKANTE = 202
BESCHLAG_UEBERSTAND = 7
KNOTEN_UNTEN = 170  # Prüfmaß, kein Bohrpunkt
KNOTEN_OBEN = 1545
RUECKKNOTEN_VERSATZ = 20  # Prüfgeometrie für getrennte Befestiger, kein Bohrmaß
C3_RIEGEL_HOEHE = 45
C3_HOLZAUFLAGE = 204  # Riegeloberkante über fester Ablage
C3_HOLZAUFLAGE_BREITE = 14  # je Seite
C3_HOLZAUFLAGE_DICKE = 36
FUSSBODEN = 645
DRAUFSICHT_Y = 745


@dataclass(frozen=True)
class Regal:
    name: str
    stellplatz: str
    x: int
    breite: int
    tiefe: int
    klt_breite: int
    klt_tiefe: int
    zwischenboden: int

    @property
    def einsatz_unten(self):
        return C3_HOLZAUFLAGE if self.stellplatz == 'C3' else ZWISCHENBODEN_UNTERKANTE

    @property
    def einsatz_oben(self):
        aufbau = C3_HOLZAUFLAGE_DICKE if self.stellplatz == 'C3' else self.zwischenboden
        return self.einsatz_unten + aufbau

    @property
    def lichte_breite(self):
        return self.breite - 2 * PFOSTEN_BREITE

    @property
    def seitenachsabstand(self):
        return self.tiefe - PFOSTEN_TIEFE - RUECKPFOSTEN_VERSATZ

    @property
    def lichte_tiefe(self):
        return self.tiefe - RUECKSEITIGE_ZONE


REGALE = (
    Regal('Breit und flach · C3 / M1', 'C3', 135, 1278, 440, 600, 400, 40),
    Regal('Schmal und tief · C4 / M3', 'C4', 682, 878, 640, 400, 600, 31),
)


class Blatt:
    def __init__(self):
        self.elemente = []

    def rect(self, x, y, w, h, klasse):
        self.elemente.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" class="{klasse}"/>')

    def knoten(self, x, y):
        self.elemente.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" class="knoten"/>')

    def line(self, x1, y1, x2, y2, klasse='masslinie'):
        self.elemente.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" class="{klasse}"/>')

    def text(self, x, y, wert, klasse='text', anker='start'):
        self.elemente.append(f'<text x="{x:.2f}" y="{y:.2f}" class="{klasse}" text-anchor="{anker}">{escape(str(wert))}</text>')

    def breite(self, x1, x2, y, label):
        self.line(x1, y, x2, y)
        for x in (x1, x2):
            self.line(x, y - 5, x, y + 5)
        self.text((x1 + x2) / 2, y - 7, label, 'mass', 'middle')

    def hoehe(self, x, y1, y2, label, rechts=False):
        self.line(x, y1, x, y2)
        for y in (y1, y2):
            self.line(x - 5, y, x + 5, y)
        versatz = 8 if rechts else -8
        self.text(x + versatz, (y1 + y2) / 2 + 4, label, 'mass', 'start' if rechts else 'end')

    def svg(self):
        kopf = '''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1600" viewBox="0 0 1080 1600" role="img" aria-labelledby="titel beschreibung">
  <title id="titel">Übersicht der beiden offenen KLT-Regale</title>
  <desc id="beschreibung">Vorderansichten, Draufsichten und Seitenansichten im gleichen Maßstab. Offene Rahmen mit rückseitigen und seitlichen Diagonalen; je ein entnehmbarer Zwischenboden ist eingesetzt.</desc>
  <style>
    .text, .klein, .titel, .kopf, .mass, .hinweis { font-family: sans-serif; fill: #17212b }
    .titel { font-size: 25px; font-weight: bold }
    .kopf { font-size: 16px; font-weight: bold }
    .text, .mass { font-size: 14px }
    .klein, .hinweis { font-size: 13px }
    .holz { fill: #e9c692; stroke: #815728; stroke-width: 1 }
    .einsatz { fill: #f0d8b4; stroke: #815728; stroke-width: 1; stroke-dasharray: 4 2 }
    .klt { fill: #d5e8f1; stroke: #37637f; stroke-width: 1 }
    .lage { fill: none; stroke: #617180; stroke-width: 1; stroke-dasharray: 5 3 }
    .verstrebung { fill: none; stroke: #6e506f; stroke-width: 1.5 }
    .hinten { fill: none; stroke: #6e506f; stroke-width: 1.5; stroke-dasharray: 5 3 }
    .knoten { fill: white; stroke: #6e506f; stroke-width: 1.3 }
    .masslinie { stroke: #617180; stroke-width: 1 }
    .boden { stroke: #384554; stroke-width: 1.5 }
    .grenze { stroke: #a9b5bf; stroke-width: 1 }
  </style>
  <rect width="1080" height="1600" fill="white"/>
'''
        return kopf + '  ' + '\n  '.join(self.elemente) + '\n</svg>\n'


def abstand(mm):
    return mm * MASSSTAB


def z(mm):
    return FUSSBODEN - abstand(mm)


def zeichne_regal(blatt, regal):
    x = regal.x
    w, d = abstand(regal.breite), abstand(regal.tiefe)
    pfosten = abstand(PFOSTEN_BREITE)
    klt_b, klt_t = abstand(regal.klt_breite), abstand(regal.klt_tiefe)
    fugen = (w - 2 * pfosten - 2 * klt_b) / 3
    klt_x = [x + pfosten + fugen + i * (klt_b + fugen) for i in range(2)]
    blatt.text(x, 101, regal.name, 'kopf')
    blatt.breite(x, x + w, 151, f'{regal.breite} Rahmen')
    c3 = regal.stellplatz == 'C3'
    pfosten_oben = GESAMTHOEHE - KOPFPLATTE if c3 else GESAMTHOEHE
    pfosten_unten = ABLAGEN[0] - FESTER_AUFBAU if c3 else ABLAGEN[0]
    for seite in (x, x + w - pfosten):
        blatt.rect(seite, z(pfosten_oben), pfosten, abstand(pfosten_oben - pfosten_unten), 'holz')
    zeichne_kreuz(blatt, x + pfosten / 2, x + w - pfosten / 2, FUSSBODEN,
                   'hinten', RUECKKNOTEN_VERSATZ)
    rand = 0 if c3 else pfosten
    blatt.rect(x + rand, z(GESAMTHOEHE), w - 2 * rand, abstand(KOPFPLATTE), 'holz')
    for ablage in ABLAGEN:
        blatt.rect(x + pfosten, z(ablage), w - 2 * pfosten, abstand(FESTER_AUFBAU), 'holz')
        blatt.line(x + w, z(ablage), x + w + 10, z(ablage))
        blatt.text(x + w + 13, z(ablage) + 4, ablage, 'mass')
    sockelhoehe = ABLAGEN[0] - FESTER_AUFBAU
    blatt.rect(x, z(sockelhoehe), w, abstand(sockelhoehe), 'holz' if c3 else 'lage')
    unten = ABLAGEN[1] + regal.einsatz_unten
    oben = ABLAGEN[1] + regal.einsatz_oben
    blatt.rect(x + pfosten, z(oben), w - 2 * pfosten, abstand(oben - unten), 'einsatz')
    for kx in klt_x:
        for bodenhoehe, kistenhoehe in ((ABLAGEN[0], 280), (ABLAGEN[1], 147), (oben, 147)):
            blatt.rect(kx, z(bodenhoehe + kistenhoehe), klt_b, abstand(kistenhoehe), 'klt')
            blatt.text(kx + klt_b / 2, z(bodenhoehe + kistenhoehe / 2) + 5, kistenhoehe, 'text', 'middle')
    blatt.line(x - 13, FUSSBODEN, x + w + 13, FUSSBODEN, 'boden')
    blatt.hoehe(x - 19, z(GESAMTHOEHE), FUSSBODEN, GESAMTHOEHE)
    blatt.text(x + w / 2, FUSSBODEN + 21,
               'Sockel nur zum Vergleich · Fahrwerk offen' if c3 else 'Unterbau / Rollen schematisch', 'klein', 'middle')

    y = DRAUFSICHT_Y
    tiefe_pfosten = abstand(PFOSTEN_TIEFE)
    for px in (x, x + w - pfosten):
        for py in (y + abstand(RUECKPFOSTEN_VERSATZ), y + d - tiefe_pfosten):
            blatt.rect(px, py, pfosten, tiefe_pfosten, 'holz')
    blatt.rect(x, y, w, abstand(RUECKPFOSTEN_VERSATZ), 'hinten')
    # Beispielstellung, nicht die geprüfte Endlage am Rückkreuz.
    klt_y = y + abstand(ZWISCHENBODEN_HINTEN)
    for kx in klt_x:
        blatt.rect(kx, klt_y, klt_b, klt_t, 'klt')
        blatt.text(kx + klt_b / 2, klt_y + klt_t / 2, f'{regal.klt_breite} × {regal.klt_tiefe}', 'text', 'middle')
    blatt.breite(x + pfosten, x + w - pfosten, y - 9, f'{regal.lichte_breite} licht')
    blatt.hoehe(x + w + 22, y, y + d, regal.tiefe, rechts=True)
    blatt.text(x + w / 2, y + d + 21, 'Bedienfront', 'klein', 'middle')
    aussen = abstand(BESCHLAG_UEBERSTAND)
    for seite in (x - aussen, x + w):
        blatt.rect(seite, y + 10, aussen, d - 20, 'lage')
    blatt.text(x + w / 2, y + d + 40, f'≈ {regal.breite + 2 * BESCHLAG_UEBERSTAND} mit Musterbeschlägen', 'klein', 'middle')


def zeichne_kreuz(blatt, x1, x2, boden, klasse, knotenversatz=0):
    y1 = boden - abstand(KNOTEN_OBEN + knotenversatz)
    y2 = boden - abstand(KNOTEN_UNTEN + knotenversatz)
    blatt.line(x1, y1, x2, y2, klasse)
    blatt.line(x1, y2, x2, y1, klasse)
    for x in (x1, x2):
        for y in (y1, y2):
            blatt.knoten(x, y)


def zeichne_seite(blatt, regal):
    x = regal.x
    boden = 1520
    d = abstand(regal.tiefe)
    p = abstand(PFOSTEN_TIEFE)
    oben = boden - abstand(GESAMTHOEHE)
    unten = boden - abstand(ABLAGEN[0])
    blatt.text(x, 1025, regal.name, 'klein')
    ruecksprung = abstand(RUECKPFOSTEN_VERSATZ)
    riegel_start = x + ruecksprung + p
    riegel_l = d - 2 * p - ruecksprung
    c3 = regal.stellplatz == 'C3'
    decke = abstand(KOPFPLATTE)
    pfosten_oben = oben + decke if c3 else oben
    pfosten_unten = unten + abstand(FESTER_AUFBAU) if c3 else unten
    for seite in (x + ruecksprung, x + d - p):
        blatt.rect(seite, pfosten_oben, p, pfosten_unten - pfosten_oben, 'holz')
    if c3:
        blatt.rect(x, oben, d, decke, 'holz')
        blatt.rect(riegel_start, pfosten_oben, riegel_l, abstand(C3_RIEGEL_HOEHE), 'holz')
    else:
        blatt.rect(riegel_start, oben, riegel_l, decke, 'holz')
    for auflage in ABLAGEN:
        blatt.rect(riegel_start, boden - abstand(auflage), riegel_l, abstand(FESTER_AUFBAU), 'holz')
    if regal.stellplatz == 'C3':
        for ablage in ABLAGEN:
            blatt.rect(riegel_start, boden - abstand(ablage + C3_HOLZAUFLAGE),
                       riegel_l, abstand(C3_RIEGEL_HOEHE), 'holz')
        blatt.text(x + d + 15, 1280, 'C3: direkte Holzauflage', 'klein')
        blatt.text(x + d + 15, 1299, f'Riegeloberkante +{C3_HOLZAUFLAGE} über Ablage', 'klein')
    else:
        blatt.text(x + d + 13, 1299, 'Detailprüfung offen', 'klein')
    if c3:
        blatt.rect(x + ruecksprung, pfosten_unten, d - ruecksprung,
                   boden - pfosten_unten, 'holz')
    zeichne_kreuz(blatt, x + ruecksprung + p / 2, x + d - p / 2, boden, 'verstrebung')
    for hoehe in (KNOTEN_OBEN, KNOTEN_UNTEN):
        y = boden - abstand(hoehe)
        blatt.line(x + d, y, x + d + 10, y)
        blatt.text(x + d + 15, y + 4, f'{hoehe} Achse', 'mass')
    blatt.line(x - 10, boden, x + d + 10, boden, 'boden')
    blatt.text(x, boden + 19, 'hinten', 'klein')
    blatt.text(x + d, boden + 19, 'vorn', 'klein', 'end')


def erzeuge():
    blatt = Blatt()
    blatt.text(30, 39, 'KLT-Regale · Übersichtszeichnung', 'titel')
    blatt.text(30, 65, 'Offene Rahmen · Vorentwurf · Maße in mm · alle Ansichten im gleichen Maßstab', 'text')
    blatt.text(30, 126, 'Vorderansicht', 'klein')
    blatt.text(1050, 126, f'Rückkreuzachsen: {KNOTEN_UNTEN + RUECKKNOTEN_VERSATZ} / '
                           f'{KNOTEN_OBEN + RUECKKNOTEN_VERSATZ} über Boden', 'klein', 'end')
    blatt.text(30, 711, 'Draufsicht', 'kopf')
    blatt.text(1050, 711, 'Rückkreuz als Anschlag vorgesehen · KLT-Endlage noch zu prüfen', 'klein', 'end')
    blatt.text(30, 1012, 'Seitenansicht', 'kopf')
    for regal in REGALE:
        zeichne_regal(blatt, regal)
        zeichne_seite(blatt, regal)
    blatt.line(30, 1551, 1050, 1551, 'grenze')
    blatt.text(30, 1571, 'Rückseitige Diagonalen gestrichelt. Kreise markieren rechnerische Anschlussachsen, keine Bohrpunkte.', 'hinweis')
    blatt.text(30, 1591, f'Rückpfosten um {RUECKPFOSTEN_VERSATZ} mm eingerückt. Zwischenboden im mittleren Fach als Beispiel.', 'hinweis')
    return blatt.svg()


def main():
    ziel = Path(__file__).with_name('KLT-Regale-Uebersicht.svg')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Prüft, ob die Zeichnung aktuell ist.')
    if parser.parse_args().check:
        if not ziel.is_file() or ziel.read_text(encoding='utf-8') != erzeuge():
            parser.exit(1, f'{ziel.name} neu erzeugen.\n')
    else:
        ziel.write_text(erzeuge(), encoding='utf-8')


if __name__ == '__main__':
    main()
