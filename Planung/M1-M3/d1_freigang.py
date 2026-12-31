#!/usr/bin/env python3
"""Geometrischer Freigang bei gerader Fahrt durch die obere D1-Kantenebene."""

from argparse import ArgumentParser
from math import isfinite

from bodenfreiheit import kandidaten_geometrie, gesampelte_unterboeden
from hoehenpruefung import HOEHENZUGABE, MODULE, STUFE
from rampenlast import OEFFNUNG_D1

LAUF = 250


def ebenenhoehe(lage, hinten, vorn, radstand, radius, bauhoehe, hoehe, ebene=0):
    """Maximales z im Schnitt des rechteckigen Holzkorpus mit x = ebene."""
    x, z, c, s = lage
    ecken = [(x + u*c - v*s, z + u*s + v*c)
             for u, v in ((-hinten, bauhoehe-radius), (radstand+vorn, bauhoehe-radius),
                          (radstand+vorn, hoehe-radius), (-hinten, hoehe-radius))]
    schnitt = []
    for (xa, za), (xb, zb) in zip(ecken, ecken[1:] + ecken[:1], strict=True):
        if min(xa, xb) <= ebene <= max(xa, xb):
            schnitt.append(max(za, zb) if xa == xb else za + (zb-za)*(ebene-xa)/(xb-xa))
    return max(schnitt, default=float('-inf'))


def hoechsten(name, richtung, schritt=.25):
    hinten, vorn, radstand, radius, bauhoehe = kandidaten_geometrie(name, richtung)
    lagen = gesampelte_unterboeden(LAUF, radius, hinten, vorn, radstand, schritt)
    hoehe = MODULE[name][2]
    schnitt = max(ebenenhoehe(lage, hinten, vorn, radstand, radius, bauhoehe, hoehe) for lage in lagen)
    # x bergauf: die bergseitige obere Ecke ist stets die höchste.
    gesamt = max(z + (radstand+vorn)*s + (hoehe-radius)*c for _, z, c, s in lagen)
    return schnitt, gesamt


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--schritt', type=float, default=.25, help='Längsraster in mm')
    parser.add_argument('--lichte-hoehe-oben', type=float, help='Lichte Höhe an D1 ab Flurboden in mm')
    args = parser.parse_args()
    if any(not isfinite(v) or v <= 0 for v in (args.schritt, args.lichte_hoehe_oben)
           if v is not None):
        parser.error('Nur endliche positive Werte angeben.')
    for name, (_, tiefe, _, _) in MODULE.items():
        ergebnisse = [hoechsten(name, r, args.schritt) for r in (1, -1)]
        abstaende = [schnitt-STUFE for schnitt, _ in ergebnisse]
        bedarf = max(abstaende) + HOEHENZUGABE
        gesamtbedarf = max(gesamt for _, gesamt in ergebnisse) - STUFE + HOEHENZUGABE
        print(f'{name}: Korpus über Flurboden in der Kantenebene bergauf/bergab '
              f'{abstaende[0]:.1f}/{abstaende[1]:.1f} mm; Bedarf mit Zuschlag {bedarf:.1f} mm; '
              f'Seitenspiel je Seite {(OEFFNUNG_D1-tiefe)/2:g} mm in Modellöffnung.')
        print(f'  Höhenbedarf über Flurboden für die gesamte Fahrt mit Zuschlag: {gesamtbedarf:.1f} mm.')
        if args.lichte_hoehe_oben is not None:
            print(f'  Rest zur angegebenen Höhe mit Zuschlag: {args.lichte_hoehe_oben-bedarf:.1f} mm '
                  f'(Kantenebene), {args.lichte_hoehe_oben-gesamtbedarf:.1f} mm (gesamte Fahrt).')


if __name__ == '__main__':
    main()
