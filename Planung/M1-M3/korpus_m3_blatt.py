#!/usr/bin/env python3
"""Erstellt das M3-Prüfblatt als SVG und DXF R12 aus den Korpusmaßen."""

from html import escape
from pathlib import Path

import ezdxf

import korpus_m3 as m

BLATT_B, BLATT_H, BODEN = 2860, 2022, 1940
EBENEN = {'HOLZ': ('#233e51', 7), 'GRIFF': ('#14764e', 3), 'HINWEIS': ('#9a421a', 1)}


def main():
    doc = ezdxf.new('R12', units=0)  # R12 speichert keine Zeichnungseinheit.
    raum = doc.modelspace()
    svg = []
    for name, (_, farbcode) in EBENEN.items():
        doc.layers.new(name, dxfattribs={'color': farbcode})

    def rechteck(x, z, b, h, ebene='HOLZ', fuellung='none'):
        farbe = EBENEN[ebene][0]
        y = BODEN - z
        svg.append(f'<rect x="{x}" y="{y-h}" width="{b}" height="{h}" '
                   f'fill="{fuellung}" stroke="{farbe}" stroke-width="4"/>')
        punkte = [(x, z), (x+b, z), (x+b, z+h), (x, z+h), (x, z)]
        for start, ende in zip(punkte, punkte[1:]):
            raum.add_line(start, ende, dxfattribs={'layer': ebene})

    def text(x, y, s, h=34, ebene='HOLZ'):
        farbe = EBENEN[ebene][0]
        svg.append(f'<text x="{x}" y="{y}" font-size="{h}" fill="{farbe}">{escape(s)}</text>')
        s = s.translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss', '×': 'x', '·': '/'}))
        raum.add_text(s, dxfattribs={'layer': ebene, 'height': .73*h, 'insert': (x, BODEN-y)})

    def deckel_basis(x, b):
        rechteck(x, m.ROLLENHOEHE, b, m.BASIS, fuellung='#e7edf2')
        rechteck(x, m.OBERKANTE, b, m.WANDE, fuellung='#e7edf2')

    def front(x, variante):
        b = m.fachbreite(variante)
        t = (m.BREITE - b) // 2
        text(x, 210, f'{variante} · Front · {m.BREITE} breit', 40)
        deckel_basis(x, m.BREITE)
        for kante in (x, x + m.BREITE - t):
            if variante == 'A':
                rechteck(kante, m.UNTERKANTE, t, m.RAHMENHOEHE)
            else:
                for u, o in ((m.UNTERKANTE, m.HAND_VON), (m.HAND_VON, m.HAND_BIS),
                             (m.HAND_BIS, m.OBERKANTE)):
                    rechteck(kante, u, t, o-u)
        for z in m.FACHOBERKANTEN:
            rechteck(x+t, z-m.WANDE, b, m.WANDE, fuellung='#e7edf2')
            rechteck(x+t, z-m.WANDE-m.TRAEGER_H, b, m.TRAEGER_H)
            text(x+100, BODEN-z-23, f'Fachoberkante: {z}')
        text(x+100, BODEN-335, f'Fachbodenbreite: {b}', 34)
        text(x+100, BODEN-280, f'Fachbodentiefe: {m.LICHT_T}', 34)

    def stirn(x, variante):
        t = m.TIEFE
        rand = m.PFOSTEN if variante == 'A' else m.WANGENSTREIFEN
        text(x, 210, f'{variante} · Stirn · {m.TIEFE} tief', 40)
        deckel_basis(x, t)
        for kante in (x, x+t-rand):
            rechteck(kante, m.UNTERKANTE, rand, m.RAHMENHOEHE)
        if variante == 'A':
            for z in (m.UNTERKANTE, m.OBERKANTE-m.TRAEGER_H):
                rechteck(x+rand, z, t-2*rand, m.TRAEGER_H)
        else:
            rechteck(x+rand, m.UNTERKANTE, t-2*rand, m.HAND_VON-m.UNTERKANTE, fuellung='#e7edf2')
            rechteck(x+rand, m.HAND_BIS, t-2*rand, m.OBERKANTE-m.HAND_BIS, fuellung='#e7edf2')
        rechteck(x+rand, m.HAND_VON, t-2*rand, m.HAND_BIS-m.HAND_VON, 'GRIFF', '#f1faf4')
        rechteck(x+rand, m.GRIFF_MITTE-m.GRIFF_H//2, t-2*rand, m.GRIFF_H, 'GRIFF', '#a2d6ba')
        if variante == 'A':
            for z in m.FACHOBERKANTEN:
                rechteck(x+rand, z-m.WANDE, t-2*rand, m.WANDE)
        text(x+rand+21, BODEN-m.GRIFF_MITTE+11, f'Griffachse: {m.GRIFF_MITTE}', 34, 'GRIFF')
        text(x+58, BODEN-85, f'Grifffeld: {m.HAND_VON} bis {m.HAND_BIS}', 32, 'GRIFF')

    text(72, 79, 'M3 · Vorratsregal mit tiefem Griff', 60)
    text(72, 141, 'Höhen ab ebenem Boden. Alle Maße in mm. Prüfblatt, keine Fertigungsfreigabe.', 39, 'HINWEIS')
    front(76, 'A')
    stirn(783, 'A')
    front(1503, 'B')
    stirn(2210, 'B')
    text(76, 1990, f'Bodenplatte nominal {m.BASIS} · Rollen und Beschläge nicht dargestellt. Gesamtbauhöhe: {m.HOEHE}.', 34)

    ziel = Path(__file__).resolve().parent / 'M3-Korpus'
    doc.saveas(ziel.with_suffix('.dxf'))
    ziel.with_suffix('.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" '
        f'viewBox="0 0 {BLATT_B} {BLATT_H}" font-family="sans-serif">\n'
        f'<rect width="{BLATT_B}" height="{BLATT_H}" fill="white"/>\n'
        + '\n'.join(svg) + '\n</svg>\n', encoding='utf-8')


if __name__ == '__main__':
    main()
