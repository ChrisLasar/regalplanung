#!/usr/bin/env python3
"""Erstellt das M1-Prüfblatt als SVG und DXF R12 aus den Korpusmaßen."""

from html import escape
from pathlib import Path

import ezdxf

from korpus_m1 import (BASIS, BREITE, FACHOBERKANTEN, LICHT_B, LICHT_H_UNTEN, LICHT_T,
                       RAHMENHOEHE, TIEFE, TRAEGER_H, WANDE)

BREITE_BLATT, HOEHE_BLATT = 2700, 1909
FARBEN = {'HOLZ': ('#243e4e', 7), 'MASS': ('#aa4d1a', 1), 'PLAN': ('#14764e', 3)}


def main():
    doc = ezdxf.new('R12')
    raum = doc.modelspace()
    svg = []
    for name, (_, farbcode) in FARBEN.items():
        doc.layers.new(name, dxfattribs={'color': farbcode})

    def rechteck(x, y, b, h, ebene='HOLZ', strich=False):
        farbe = FARBEN[ebene][0]
        attr = ' stroke-dasharray="14 9"' if strich else ''
        svg.append(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" '
                   f'fill="none" stroke="{farbe}" stroke-width="4"{attr}/>')
        punkte = [(x, y), (x+b, y), (x+b, y+h), (x, y+h), (x, y)]
        for (x0, y0), (x1, y1) in zip(punkte, punkte[1:]):
            raum.add_line((x0, HOEHE_BLATT-y0), (x1, HOEHE_BLATT-y1), dxfattribs={'layer': ebene})

    def text(x, y, s, h=34, ebene='HOLZ'):
        farbe = FARBEN[ebene][0]
        svg.append(f'<text x="{x}" y="{y}" font-size="{h}" fill="{farbe}">{escape(s)}</text>')
        ascii_text = s.translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'Ä': 'Ae',
                                               'Ö': 'Oe', 'Ü': 'Ue', 'ß': 'ss', '×': 'x', '·': '/'}))
        raum.add_text(ascii_text, dxfattribs={'layer': ebene, 'height': .73*h,
                                             'insert': (x, HOEHE_BLATT-y)})

    text(70, 79, 'M1 · Behälterfach und Korpus', 60)
    text(70, 143, 'Prüfblatt für beide Holzvarianten. Maße in mm. Keine Fertigungsfreigabe.', 39, 'MASS')
    text(100, 218, 'Front · Korpus über Bodenplatte', 40)
    x, y = 100, 1825
    rechteck(x, y, BREITE, BASIS)
    rechteck(x, y-RAHMENHOEHE, WANDE, RAHMENHOEHE)
    rechteck(x+BREITE-WANDE, y-RAHMENHOEHE, WANDE, RAHMENHOEHE)
    rechteck(x, y-RAHMENHOEHE-WANDE, BREITE, WANDE)
    for z in FACHOBERKANTEN:
        rechteck(x+WANDE, y-z, BREITE-2*WANDE, WANDE)
        rechteck(x+WANDE, y-z+WANDE, BREITE-2*WANDE, TRAEGER_H)
    rechteck(x+(BREITE-950)/2, y-430, 950, 430, 'PLAN', True)
    text(218, y-275, 'Behälter · 950 × 400 × 430', 46, 'PLAN')
    text(218, y-181, f'Fach unten: {LICHT_B} × {LICHT_T} × {LICHT_H_UNTEN} licht', 42, 'MASS')
    text(218, y-106, 'B × T × H, ohne Beschläge im Durchlass', 34, 'MASS')
    text(100, 1894, 'Bodenplatte nominal 30 · Rollen nicht dargestellt', 31)

    text(1400, 218, 'Draufsicht · lichte Fachtiefe', 40)
    rechteck(1400, 275, BREITE, TIEFE)
    rechteck(1400, 275, WANDE, TIEFE)
    rechteck(1400+BREITE-WANDE, 275, WANDE, TIEFE)
    rechteck(1400+WANDE, 275, BREITE-2*WANDE, TIEFE-LICHT_T)
    text(1550, 386, 'Rückwandband bündig hinten', 35)
    rechteck(1435, 335, 950, 400, 'PLAN', True)
    text(1520, 525, 'Behälter · Grundriss', 40, 'PLAN')
    text(1400, 790, 'Bedienseite · nach vorn entnehmen', 42)
    text(1400, 938, 'Fachböden · Oberkanten über Bodenplatte', 40)
    for i, z in enumerate(FACHOBERKANTEN, 1):
        text(1400, 960+62*i, f'{i}. Fachboden: {z}')
    text(1400, 1245, 'Längsträger vorn und hinten je 30 × 60.', 37)
    text(1400, 1307, 'Anschlüsse und Aussteifung noch offen.', 37, 'MASS')
    text(1400, 1407, 'A: Rahmen aus schmalen Seitenstreifen.', 34)
    text(1400, 1469, 'B: Durchgehende Plattenwangen.', 34)
    text(1400, 1531, 'Die Frontansicht zeigt ihre gemeinsamen Innenmaße.', 32)

    ziel = Path(__file__).resolve().parent / 'M1-Korpus'
    doc.saveas(ziel.with_suffix('.dxf'))
    ziel.with_suffix('.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" '
        f'viewBox="0 0 {BREITE_BLATT} {HOEHE_BLATT}" font-family="sans-serif">\n'
        f'<rect width="{BREITE_BLATT}" height="{HOEHE_BLATT}" fill="white"/>\n'
        + '\n'.join(svg) + '\n</svg>\n', encoding='utf-8')


if __name__ == '__main__':
    main()
