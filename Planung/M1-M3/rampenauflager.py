#!/usr/bin/env python3
"""Lasten direkt auf der D1-Rampe, quasistatisch pro 10 kg Regalbruttomasse."""

from argparse import ArgumentParser
from math import hypot, isfinite

from bodenfreiheit import kandidaten_geometrie, radkontakt, gesampelte_unterboeden
from hoehenpruefung import LASTVERSATZ, MODULE, RAMPENLAEUFE, STUFE
from lastmodell import G
from rampenlast import reaktionen

GRIFF = {'M1': 900, 'M3': 500}


def rampenkontakt(x, lauf, radius):
    """Aufstandspunkt und lokale Kraftsteigung aus dem Kreiskontaktmodell."""
    _, m = radkontakt(x, lauf, radius)
    kontakt = x + radius * m / hypot(1, m)
    return kontakt, m, -lauf - 1e-8 <= kontakt <= 1e-8


def lastfaelle(name, lauf, schritt=.1):
    """Je Lage resultierende Rampenkraft und Momente, normiert durch das Regalgewicht."""
    laenge, _, _, schwerpunkt = MODULE[name]
    for richtung in (1, -1):
        hinten, vorn, radstand, radius, _ = kandidaten_geometrie(name, richtung)
        for lage in gesampelte_unterboeden(lauf, radius, hinten, vorn, radstand, schritt):
            x, _, c, _ = lage
            kontakte = (rampenkontakt(x, lauf, radius),
                        rampenkontakt(x + c * radstand, lauf, radius))
            if not any(auf_rampe for _, _, auf_rampe in kontakte):
                continue
            for versatz in (-LASTVERSATZ, LASTVERSATZ):
                cg = (laenge / 2 - hinten + versatz, schwerpunkt - radius)
                _, nh, nv = reaktionen(lage, radstand, kontakte[0][1], kontakte[1][1],
                                        cg, (-hinten, GRIFF[name] - radius))
                if min(nh, nv) <= 0:
                    raise ValueError('Zweiachsauflage fehlt; Rampenkräfte so nicht auswertbar.')
                normal = h = v = moment = 0.
                for (kontakt, m, auf_rampe), n in zip(kontakte, (nh, nv), strict=True):
                    if not auf_rampe:
                        continue
                    vert = n / hypot(1, m)
                    horiz = m * vert
                    hoehe = max(0., min(STUFE, STUFE * (kontakt + lauf) / lauf))
                    normal = max(normal, n)
                    h += horiz
                    v += vert
                    # Positive Belastung kippt einen ungesicherten Keil um x=0 am Boden.
                    moment += vert * kontakt + horiz * hoehe
                yield normal, v, h, moment


def vergleich(name, lauf, schritt=.1):
    spalten = zip(*lastfaelle(name, lauf, schritt), strict=True)
    return tuple(max(0., max(spalte)) * 10 * G for spalte in spalten)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--schritt', type=float, default=.1, help='Längsraster in mm')
    args = parser.parse_args()
    if not isfinite(args.schritt) or args.schritt <= 0:
        parser.error('Längsraster als endliche positive Zahl angeben.')
    for lauf in RAMPENLAEUFE:
        for name, h_griff in GRIFF.items():
            n, v, h, m = vergleich(name, lauf, args.schritt)
            print(f'{name} | {lauf} mm | Griff {h_griff} mm | je 10 kg: '
                  f'Normalkraft einer Achse {n:.2f} N; Vertikallast Rampe {v:.2f} N; '
                  f'Schub bergauf {h:.2f} N; Kippmoment um bergseitige Fußkante {m/1000:.3f} Nm')


if __name__ == '__main__':
    main()
