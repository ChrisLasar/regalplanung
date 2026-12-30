#!/usr/bin/env python3
"""Erzeugt dasselbe Entwurfsblatt als SVG und als ASCII-DXF R12 (Maße in mm)."""

from html import escape
from pathlib import Path

from hoehenpruefung import M1_HINTEN, MODULE, ROLLENEINRUECKUNG

RAHMEN_B, RAHMEN_H = 3100, 2380
FARBEN = {'UMRISS': ('#172435', 7), 'ZONE': ('#52738c', 4),
          'MODUL': ('#087b49', 3), 'HINWEIS': ('#a54800', 30)}
svg, dxf = [], []


def d(code, value):
    dxf.extend((str(code), str(value)))


def linie(x1, y1, x2, y2, ebene='UMRISS'):
    farbe = FARBEN[ebene][0]
    svg.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{farbe}" stroke-width="5"/>')
    for code, wert in [(0, 'LINE'), (8, ebene), (10, x1), (20, RAHMEN_H - y1),
                       (30, 0), (11, x2), (21, RAHMEN_H - y2), (31, 0)]:
        d(code, wert)


def rechteck(x, y, b, h, ebene='UMRISS'):
    linie(x, y, x+b, y, ebene)
    linie(x+b, y, x+b, y+h, ebene)
    linie(x+b, y+h, x, y+h, ebene)
    linie(x, y+h, x, y, ebene)


def text(x, y, wert, groesse=33, ebene='UMRISS'):
    farbe = FARBEN[ebene][0]
    svg.append(f'<text x="{x}" y="{y}" font-size="{groesse}" fill="{farbe}">{escape(wert)}</text>')
    ascii_wert = wert.translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'Ä': 'Ae',
                                             'Ö': 'Oe', 'Ü': 'Ue', 'ß': 'ss', '×': 'x', '·': '/'}))
    ascii_wert.encode('ascii')
    for code, eintrag in [(0, 'TEXT'), (8, ebene), (10, x), (20, RAHMEN_H - y),
                          (30, 0), (40, groesse * .74), (1, ascii_wert)]:
        d(code, eintrag)


def pfeil(x, y, ende):
    linie(x, y, x, ende, 'MODUL')
    linie(x-18, ende+24, x, ende, 'MODUL')
    linie(x+18, ende+24, x, ende, 'MODUL')


def layout():
    text(70, 95, 'Regalplanung · Modulaufteilung', 65)
    text(70, 149, 'Vorentwurf, nicht zur Fertigung. Maße in mm.', 39, 'HINWEIS')
    text(70, 206, 'Draufsicht: Rechtecke maßhaltig, Lage zwischen den Stellflächen schematisch.', 39)
    rechteck(70, 300, 1300, 500, 'ZONE')
    rechteck(70, 800, 1950, 350, 'ZONE')
    rechteck(2180, 400, 850, 750, 'ZONE')
    text(88, 285, 'C3 · 1300 × 500', 38, 'ZONE')
    text(78, 857, 'C1/C2 · 1950 × 350', 38, 'ZONE')
    text(2188, 385, 'C4 · 850 × 750', 38, 'ZONE')
    rechteck(130, 320, 1020, 460, 'MODUL')
    text(175, 519, 'M1 · Behälter', 42, 'MODUL')
    text(175, 571, '1020 × 460', 38, 'MODUL')
    rechteck(1430, 805, 550, 340, 'MODUL')
    text(1450, 970, 'M2 · schmal', 37, 'MODUL')
    text(1450, 1015, '550 × 340', 34, 'MODUL')
    rechteck(2275, 558, 650, 550, 'MODUL')
    text(2300, 813, 'M3 · rechts', 41, 'MODUL')
    text(2300, 864, '650 × 550', 37, 'MODUL')
    pfeil(640, 1135, 805)
    pfeil(1705, 1270, 1165)
    pfeil(2600, 1270, 1165)
    text(100, 1199, 'Zugang zu M1 freihalten', 38, 'HINWEIS')
    text(100, 1252, 'Grüne Pfeile: Bedienseiten vom Gang.', 34)

    # Fronten bewusst auf separatem, verkleinertem Maßstab (1:2 zum Grundriss).
    text(70, 1390, 'Frontansichten · Maßstab 1:2 gegenüber der Draufsicht', 43)
    boden = 2320
    for name, x in [('M1', 80), ('M2', 1230), ('M3', 2040)]:
        b, _, h, _ = MODULE[name]
        oben = boden - h / 2
        rechteck(x, oben, b / 2, h / 2 - 45, 'MODUL')
        hinten = M1_HINTEN if name == 'M1' else ROLLENEINRUECKUNG
        for radmitte in (x + hinten / 2, x + (b - ROLLENEINRUECKUNG) / 2):
            rechteck(radmitte - 11, boden-45, 22, 40, 'UMRISS')
        text(x + b/2 + 45, oben + 45, f'{name} · Höhe {h}', 37)
    rechteck(90, 1994, 490, 228, 'HINWEIS')
    text(635, 2099, 'Behälterfach: Ziel licht', 33, 'HINWEIS')
    text(635, 2145, '980 × 425 × 455 (B × T × H)', 31, 'HINWEIS')
    text(80, 2349, 'Radpositionen schematisch.', 32)
    text(1260, 2349, 'Weitere Fachaufteilung offen.', 32)


def main():
    ordner = Path(__file__).resolve().parent
    for code, wert in [(0, 'SECTION'), (2, 'HEADER'), (9, '$ACADVER'), (1, 'AC1009'),
                       (0, 'ENDSEC'), (0, 'SECTION'), (2, 'TABLES'), (0, 'TABLE'),
                       (2, 'LAYER'), (70, len(FARBEN))]:
        d(code, wert)
    for name, (_, aci) in FARBEN.items():
        for code, wert in [(0, 'LAYER'), (2, name), (70, 0), (62, aci), (6, 'CONTINUOUS')]:
            d(code, wert)
    for code, wert in [(0, 'ENDTAB'), (0, 'ENDSEC'), (0, 'SECTION'), (2, 'ENTITIES')]:
        d(code, wert)
    layout()
    for code, wert in [(0, 'ENDSEC'), (0, 'EOF')]:
        d(code, wert)
    (ordner / 'Vorentwurf.dxf').write_text('\n'.join(dxf) + '\n', encoding='ascii')
    (ordner / 'Vorentwurf.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" '
        f'viewBox="0 0 {RAHMEN_B} {RAHMEN_H}" font-family="system-ui,sans-serif">\n'
        f'<rect width="{RAHMEN_B}" height="{RAHMEN_H}" fill="white"/>\n'
        + '\n'.join(svg) + '\n</svg>\n', encoding='utf-8')


if __name__ == '__main__':
    main()
