#!/usr/bin/env python3
"""Schwerpunktfenster für die Achsauflage an D1, ohne Transportfreigabe."""

from argparse import ArgumentParser
from math import hypot, isfinite

from bodenfreiheit import kandidaten_geometrie, radkontakt, gesampelte_unterboeden
from hoehenpruefung import LASTVERSATZ, MODULE, RAMPENLAEUFE
from rampenlast import reaktionen

GRIFFHOEHEN = {'M1': (700, 900, 1400), 'M3': (500, 700, 900)}


def achslinien(name, lauf, griffhoehe, schritt=.5):
    """Vertikaler Lastanteil auf der Bergachse: a + b * Höhe + c * Längsversatz."""
    laenge, *_ = MODULE[name]
    for richtung in (1, -1):
        hinten, vorn, radstand, radius, _ = kandidaten_geometrie(name, richtung)
        for lage in gesampelte_unterboeden(lauf, radius, hinten, vorn, radstand, schritt):
            x, _, c, s = lage
            mh = radkontakt(x, lauf, radius)[1]
            mv = radkontakt(x + c * radstand, lauf, radius)[1]
            # Kraftseite und Fahrtrichtung sind unabhängig; beide Fälle verlangen.
            for griff_x in (-hinten, radstand + vorn):
                griff = (griff_x, griffhoehe - radius)
                nenner = radstand * (c + s * mv) - (griff_x * s + griff[1] * c) * (mv - mh)
                if nenner <= 0:
                    raise ValueError('Kein auswertbares Gleichgewicht für diese Kraftgeometrie.')
                cg0 = (laenge / 2 - hinten, -radius)
                _, _, n_vorn = reaktionen(lage, radstand, mh, mv, cg0, griff)
                yield n_vorn / hypot(1, mv), -s / nenner, c / nenner


def lineares_fenster(intervall, a, b, q):
    """Schneidet das Intervall mit q <= a + b*t <= 1-q."""
    lo, hi = intervall
    if abs(b) < 1e-10:
        return intervall if q <= a <= 1-q else (1., 0.)
    links, rechts = sorted(((q - a) / b, (1 - q - a) / b))
    return max(lo, links), min(hi, rechts)


def fenster(name, lauf, griffhoehe, versatz=LASTVERSATZ, hoehe=900, q=.10, schritt=.5):
    """Höhe bei +/- Versatz; Versatz bei fester Höhe. Nur geometrischer Schnitt."""
    laenge, _, h_max, _ = MODULE[name]
    h, x = (0., h_max), (-laenge/2, laenge/2)
    for a, b, c in achslinien(name, lauf, griffhoehe, schritt):
        for dx in (-versatz, versatz):
            h = lineares_fenster(h, a + c * dx, b, q)
        x = lineares_fenster(x, a + b * hoehe, c, q)
    return h, x


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--schritt', type=float, default=.5, help='Längsraster in mm')
    parser.add_argument('--reserve', type=float, default=10, help='Beispiel-Mindestanteil je Achse in Prozent')
    parser.add_argument('--versatz', type=float, default=LASTVERSATZ, help='Betrag des Längsversatzes für das Höhenfenster in mm')
    parser.add_argument('--hoehe', type=float, default=900, help='Schwerpunkthöhe für das Versatzfenster in mm')
    args = parser.parse_args()
    if not all(isfinite(x) for x in (args.schritt, args.reserve, args.versatz, args.hoehe)) or not (
            args.schritt > 0 and 0 <= args.reserve < 50 and args.versatz >= 0 and 0 < args.hoehe <= 1700):
        parser.error('Positives Raster, Reserve 0 bis unter 50 %, Versatz ≥0 und Höhe >0 bis 1700 mm erforderlich.')
    print(f'Je Achse mindestens {args.reserve:g} % vertikaler Gewichtsanteil; berg- und talseitiger Kraftangriff.')
    for lauf in RAMPENLAEUFE:
        for name, hoehen in GRIFFHOEHEN.items():
            for grip in hoehen:
                h, x = fenster(name, lauf, grip, args.versatz, args.hoehe, args.reserve / 100, args.schritt)
                fmt = lambda p: f'{p[0]:g} bis {p[1]:g} mm' if p[0] <= p[1] else 'kein Fenster'
                print(f'{name} | {lauf} mm | Griff {grip} mm: Höhe bei ±{args.versatz:g} mm: {fmt(h)}; '
                      f'Versatz bei {args.hoehe:g} mm Höhe: {fmt(x)}')


if __name__ == '__main__':
    main()
