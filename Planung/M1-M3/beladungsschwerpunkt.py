#!/usr/bin/env python3
"""Schwerpunkt des Korpus-Grundentwurfs und frei ansetzbarer Massen, ohne Freigabe."""

from argparse import ArgumentParser
from math import fsum, isfinite

import korpus_m1 as m1
import korpus_m3 as m3
from rampen_schwerpunkt import achslinien

MODULE = {'M1': m1, 'M3': m3}
GRIFF = {'M1': 900, 'M3': 500}


def holzgruppen(name, variante):
    """Masse und Schwerpunkthöhe pro Stück; Holzgruppen sind längs symmetrisch."""
    m = MODULE[name]
    u = m.ROLLENHOEHE + m.BASIS  # Oberseite Bodenplatte
    o = m.HOEHE - m.WANDE  # Unterseite Kopfplatte
    fach = tuple(z + u for z in m1.FACHOBERKANTEN) if name == 'M1' else m3.FACHOBERKANTEN
    gruppen = []
    for bauteil, n, l, b, d, mat in m.zuschnitte(variante):
        if bauteil == 'Tragende Bodenplatte':
            z_liste = (u - d/2,)
        elif bauteil == 'Kopfplatte':
            z_liste = (o + d/2,)
        elif bauteil == 'Erhöhter Fachboden':
            z_liste = tuple(z - d/2 for z in fach)
        elif bauteil == 'Längsträger vorn/hinten':
            z_liste = tuple(z - m.WANDE - b/2 for z in fach for _ in range(2))
        elif bauteil == 'Rückwandband unten/oben':
            z_liste = (u + b/2, o - b/2)
        elif bauteil in ('Seitenstiel vorn/hinten', 'Plattenwange links/rechts',
                         'Eckpfosten', 'Durchlaufender Wangenstreifen'):
            z_liste = ((u + o)/2,) * n
        elif bauteil == 'Seitenriegel im Trägerbereich':
            z_liste = tuple(z - m.WANDE - m.TRAEGER_H/2 for z in fach for _ in range(2))
        elif bauteil == 'Griffholz links/rechts':
            z_liste = (m3.GRIFF_MITTE,) * n
        elif bauteil == 'Seitlicher Riegel unten/oben':
            z_liste = (u + b/2, o - b/2) * 2
        elif bauteil == 'Wangenfüllfeld unten':
            z_liste = ((u + m3.HAND_VON)/2,) * n
        elif bauteil == 'Wangenfüllfeld oben':
            z_liste = ((m3.HAND_BIS + o)/2,) * n
        else:
            raise ValueError(f'Keine Schwerpunktlage für {bauteil}.')
        if len(z_liste) != n:
            raise ValueError(f'Stückzahl und Höhenzuordnung widersprechen sich: {bauteil}.')
        einzel = m1.masse((bauteil, 1, l, b, d, mat))
        gruppen.extend((einzel, 0., z) for z in z_liste)
    return gruppen


def schwerpunkt(gruppen):
    """Massengruppen als (kg, Längsversatz mm, Höhe mm)."""
    gruppen = tuple(gruppen)
    masse = fsum(kg for kg, _, _ in gruppen)
    return (masse, fsum(kg*x for kg, x, _ in gruppen)/masse,
            fsum(kg*z for kg, _, z in gruppen)/masse)


def kleinster_anteil(linien, versatz, hoehe):
    """Mindestanteil an beiden Achsen, mit beiden Orientierungen der Beladung."""
    f = (a + b * hoehe + c * dx for a, b, c in linien for dx in (-abs(versatz), abs(versatz)))
    return min(min(v, 1 - v) for v in f)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--modul', choices=MODULE, help='Ohne Angabe beide Module ausgeben')
    parser.add_argument('--masse', nargs=3, type=float, action='append', metavar=('KG', 'X', 'Z'),
                        help='Zusatzgruppe (z. B. Ladung oder Rollen) in kg, mit Längsversatz und Höhe in mm. Wiederholbar.')
    args = parser.parse_args()
    namen = [args.modul] if args.modul else MODULE
    if args.masse and any(not all(isfinite(v) for v in (kg, x, z)) or kg <= 0 or not 0 <= z <= 1700
                          or any(abs(x) > MODULE[n].BREITE/2 for n in namen) for kg, x, z in args.masse):
        parser.error('Masse positiv, Schwerpunkt innerhalb der Modulbreite und 0 bis 1700 mm hoch angeben.')
    beispiele = [('Holz allein', []), ('30 kg tief, mittig', [(30, 0, 350)]),
                 ('30 kg hoch, mittig', [(30, 0, 1400)]), ('30 kg hoch, versetzt', [(30, 200, 1400)])]
    if args.masse:
        beispiele = [("Holz plus eingegebene Zusatzmassen", args.masse)]
    for name in namen:
        linien = tuple(achslinien(name, 250, GRIFF[name], .1))
        for variante in ('A', 'B'):
            holz = holzgruppen(name, variante)
            for titel, extra in beispiele:
                kg, x, z = schwerpunkt(holz + extra)
                anteil = kleinster_anteil(linien, x, z)
                print(f'{name} {variante} | {titel}: {kg:.2f} kg, X {x:.1f} mm, Z {z:.1f} mm, '
                      f'kleinster vertikaler Achsanteil {anteil:.1%}.')
    print('Rollen und Beschläge nur bei Eingabe berücksichtigt. Kein Nachweis für Transport oder Zuladung.')


if __name__ == '__main__':
    main()
