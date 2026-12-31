#!/usr/bin/env python3
"""Erzeugt den C3-Rahmenplan und gibt die Anschlussmaße aus."""

import argparse
from pathlib import Path

from klt_zwischenboden import G, ZULADUNG_FESTE_ABLAGE
from klt_uebersicht import (
    ABLAGEN, C3_HOLZAUFLAGE, C3_RIEGEL_HOEHE, FESTER_AUFBAU, GESAMTHOEHE,
    KNOTEN_OBEN, KNOTEN_UNTEN, KOPFPLATTE, PFOSTEN_BREITE, PFOSTEN_TIEFE,
    REGALE, RUECKKNOTEN_VERSATZ, RUECKPFOSTEN_VERSATZ, RUECKSEITIGE_ZONE,
    Blatt,
)

C3 = REGALE[0]
BODEN_DICKE = 18  # mm, Prüfmaß
FESTRIEGEL_H = FESTER_AUFBAU - BODEN_DICKE
PFOSTEN_U = ABLAGEN[0] - FESTER_AUFBAU
PFOSTEN_O = GESAMTHOEHE - KOPFPLATTE
SEITEN_L = C3.tiefe - RUECKPFOSTEN_VERSATZ - 2 * PFOSTEN_TIEFE
DUEBEL_Z = (10.5, 34.5)  # relativ zur Zwischenbodenriegel-Unterkante
HOLZ_E = 9000  # N/mm², Annahme für den isolierten Querträger


def feste_riegel():
    return tuple((z - FESTER_AUFBAU, z - BODEN_DICKE) for z in ABLAGEN)


def einsatzriegel():
    return tuple((z + C3_HOLZAUFLAGE - C3_RIEGEL_HOEHE, z + C3_HOLZAUFLAGE) for z in ABLAGEN)


def durchbiegung_quertraeger():
    i = PFOSTEN_TIEFE * FESTRIEGEL_H**3 / 12
    return ZULADUNG_FESTE_ABLAGE * G * C3.lichte_breite**3 / (48 * HOLZ_E * i)


def zeichne_ansicht(blatt, x, aussen, pfosten, rueck, seite):
    s = 0.50
    z = lambda h: 935 - s * h
    knoten = (KNOTEN_UNTEN, KNOTEN_OBEN)
    if not seite:
        knoten = tuple(h + RUECKKNOTEN_VERSATZ for h in knoten)
    rechts = aussen - pfosten

    def holz(von, bis, u, o, klasse='holz'):
        blatt.rect(x + s * von, z(o), s * (bis - von), s * (o - u), klasse)

    for links in (rueck, rechts):
        holz(links, links + pfosten, PFOSTEN_U, PFOSTEN_O)
    holz(0, aussen, PFOSTEN_O, GESAMTHOEHE)
    for (u, o), ablage in zip(feste_riegel(), ABLAGEN):
        holz(rueck + pfosten, rechts, u, o)
        holz(rueck + pfosten, rechts, o, ablage, 'platte')
    if seite:
        holz(rueck + pfosten, rechts, PFOSTEN_O - C3_RIEGEL_HOEHE, PFOSTEN_O)
        for u, o in einsatzriegel():
            holz(rueck + pfosten, rechts, u, o, 'auflage')
            for h in DUEBEL_Z:
                for stoss, richtung in ((rueck + pfosten, -1), (rechts, 1)):
                    blatt.line(x + s * (stoss - richtung * 20), z(u + h),
                               x + s * (stoss + richtung * 20), z(u + h), 'duebel')
    p, q = (x + s * (v + pfosten / 2) for v in (rueck, rechts))
    for unten, oben in (knoten, knoten[::-1]):
        blatt.line(p, z(unten), q, z(oben), 'seite' if seite else 'rueck')
    for h in knoten:
        for px in (p, q):
            blatt.knoten(px, z(h))
    blatt.line(x, z(0), x + s * aussen, z(0))
    blatt.rect(x + s * rueck, z(PFOSTEN_U), s * (aussen - rueck), s * PFOSTEN_U, 'holz')
    if seite:
        for h in (*knoten, *(o for _, o in einsatzriegel())):
            blatt.line(x + s * aussen, z(h), x + s * aussen + 9, z(h))
            blatt.text(x + s * aussen + 14, z(h) + 4, h, 'klein')
        blatt.text(x, 952, 'hinten', 'klein')
        blatt.text(x + s * aussen, 952, 'vorn', 'klein', 'end')
    else:
        oben_label = {GESAMTHOEHE: 121, PFOSTEN_O: 139, knoten[1]: 157}
        for h in (*knoten, *ABLAGEN, PFOSTEN_U, PFOSTEN_O, GESAMTHOEHE):
            y = oben_label.get(h, z(h))
            blatt.line(x, z(h), x - 9, y)
            blatt.text(x - 14, y + 4, h, 'klein', 'end')
        blatt.text(x + s * aussen / 2, z(45) + 4, 'Fester Sockel nur zum Vergleich · Fahrwerk offen', 'klein', 'middle')


def erzeuge():
    blatt = Blatt()
    blatt.text(32, 38, 'C3 · Holzrahmen und hinterer Pfosten', 'titel')
    blatt.text(32, 65, 'Prüfentwurf · Maße in mm · Höhen z ab Fußboden · kein Bohrplan', 'text')
    blatt.text(75, 103, 'Rückansicht · 1278 breit', 'kopf')
    blatt.text(768, 103, 'Seitenansicht · 440 tief', 'kopf')
    zeichne_ansicht(blatt, 75, C3.breite, PFOSTEN_BREITE, 0, False)
    zeichne_ansicht(blatt, 768, C3.tiefe, PFOSTEN_TIEFE, RUECKPFOSTEN_VERSATZ, True)
    blatt.text(32, 981, 'Braun: Pfosten und Rahmenriegel · hell: feste Platten · orange: Zwischenbodenriegel', 'text')
    blatt.text(32, 1004, 'Violett: Rückkreuz · blau: Seitenkreuz · Kreise: Bandachsen, keine Bohrpunkte', 'text')
    blatt.text(32, 1027, 'Kurze dunkle Striche: Dübel der Zwischenbodenriegel, nur in der Seitenprojektion.', 'text')
    blatt.text(32, 1067, 'Draufsicht auf den Rahmen einer festen Ablage · Platte ausgeblendet', 'kopf')
    x, y, s = 75, 1106, 0.5

    def plan(von_x, von_y, b, t, klasse='holz'):
        blatt.rect(x + s * von_x, y + s * von_y, s * b, s * t, klasse)

    for px in (0, C3.breite - PFOSTEN_BREITE):
        for py in (RUECKPFOSTEN_VERSATZ, C3.tiefe - PFOSTEN_TIEFE):
            plan(px, py, PFOSTEN_BREITE, PFOSTEN_TIEFE)
        plan(px, RUECKPFOSTEN_VERSATZ + PFOSTEN_TIEFE, PFOSTEN_BREITE, SEITEN_L)
    for py in (RUECKPFOSTEN_VERSATZ, C3.tiefe - PFOSTEN_TIEFE):
        plan(PFOSTEN_BREITE, py, C3.lichte_breite, PFOSTEN_TIEFE)
    plan(PFOSTEN_BREITE, RUECKSEITIGE_ZONE, C3.lichte_breite, C3.lichte_tiefe, 'plattenkante')
    blatt.breite(x + s * PFOSTEN_BREITE, x + s * (C3.breite - PFOSTEN_BREITE), y + 90,
                 f'{C3.lichte_breite} zwischen Pfosten')
    blatt.text(x + 330, y - 8, 'hinten', 'klein', 'middle')
    blatt.text(x + 330, y + 242, 'vorn', 'klein', 'middle')
    blatt.text(750, y + 38, 'Plattenkontur gestrichelt.', 'text')
    blatt.text(750, y + 63, 'Auflager: beide Querriegel.', 'text')
    blatt.text(750, y + 103, 'Am hinteren Pfosten treffen', 'text')
    blatt.text(750, y + 125, 'Quer- und Seitenriegel rechtwinklig.', 'text')
    blatt.text(750, y + 147, 'Deren Befestiger sind noch offen.', 'text')
    original = blatt.svg()
    return (original.replace('height="1600" viewBox="0 0 1080 1600"', 'height="1370" viewBox="0 0 1080 1370"')
            .replace('height="1600" fill="white"', 'height="1370" fill="white"')
            .replace('Übersicht der beiden offenen KLT-Regale', 'Rahmenplan des KLT-Regals C3')
            .replace('Vorderansichten, Draufsichten und Seitenansichten im gleichen Maßstab. Offene Rahmen mit rückseitigen und seitlichen Diagonalen; je ein entnehmbarer Zwischenboden ist eingesetzt.',
                     'Rückansicht, Seitenansicht und Grundriss eines festen Ablagerahmens im gleichen Maßstab. Die Zeichnung zeigt Anschlusshöhen, kein Bohrbild.')
            .replace('  </style>', '''    .platte { fill: #f4e2c1; stroke: #815728 }
    .auflage { fill: #ffc982; stroke: #9b5516 }
    .duebel { stroke: #784511; stroke-width: 2 }
    .seite { stroke: #2676a1; stroke-width: 1.5 }
    .rueck { stroke: #795184; stroke-width: 1.5 }
    .plattenkante { fill: none; stroke: #617180; stroke-dasharray: 5 3 }
  </style>'''))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Prüft die Zeichnung ohne Änderungen.')
    args = parser.parse_args()
    ziel = Path(__file__).with_name('KLT-C3-Rahmen.svg')
    svg = erzeuge()
    if args.check:
        if not ziel.is_file() or ziel.read_text(encoding='utf-8') != svg:
            parser.exit(1, f'{ziel.name} neu erzeugen.\n')
    else:
        ziel.write_text(svg, encoding='utf-8')
    print(f'Pfostenlänge: {PFOSTEN_O - PFOSTEN_U} mm; Seitenriegel: {SEITEN_L} mm')
    for fest, (unten, oben) in zip(feste_riegel(), einsatzriegel()):
        print(f'Feste Riegel: {fest}; Auflageriegel: {unten} bis {oben}; '
              f'Dübelachsen: {tuple(unten + h for h in DUEBEL_Z)} mm')
    print(f'Isolierter Querträger: {durchbiegung_quertraeger():.2f} mm Absenkung im Vergleich')


if __name__ == '__main__':
    main()
