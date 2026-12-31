#!/usr/bin/env python3
"""Vergleich von Lochbildern und bündigen Auflagen, ohne Verbindungsnachweis."""

from argparse import ArgumentParser
from math import hypot, pi

from lastmodell import G
from rollencheck import einzelradlast

BRUTTOMASSE = {'M1': 120, 'M3': 80}


def anschluss(last, quot, hoehe, hebel, raster_x, raster_y):
    """Vier gleich steife Bolzen, vereinfachte Lastverteilung ohne Hebelwirkung der Platte."""
    querkraft = last * quot
    kippmoment = last * hebel + querkraft * hoehe
    drehmoment = querkraft * hebel
    eckradius = hypot(raster_x, raster_y) / 2
    zug = kippmoment * hypot(1 / raster_x, 1 / raster_y) / 2
    schub = querkraft / 4 + drehmoment / (4 * eckradius)
    return kippmoment, zug, schub


def ringflaeche(aussen, loch):
    return pi / 4 * (aussen ** 2 - loch ** 2)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--modul', choices=BRUTTOMASSE, default='M1')
    parser.add_argument('--lochbild', type=float, nargs=2, default=(60, 50), metavar=('X', 'Y'))
    parser.add_argument('--rollenhoehe', type=float, default=130, help='mm, nur Beispielwert')
    parser.add_argument('--schwenkradius', type=float, default=75, help='mm, voller Radius inklusive Feststeller')
    parser.add_argument('--ausladung', type=float, default=20, help='mm, Lenkachse zur Radaufstandsmitte')
    parser.add_argument('--achsversatz', type=float, default=0,
                        help='Abstand der Lenkachse zur Mitte des Lochbilds in mm')
    parser.add_argument('--kopf', type=float, default=16, help='angenommener Kopfdurchmesser in mm')
    parser.add_argument('--loch', type=float, default=9, help='angenommener Bohrungsdurchmesser in mm')
    parser.add_argument('--senkscheibe', type=float, default=24, help='Außendurchmesser in mm')
    args = parser.parse_args()
    if min(*args.lochbild, args.rollenhoehe, args.loch) <= 0 or args.achsversatz < 0:
        parser.error('Lochabstände, Höhe und Lochdurchmesser müssen positiv sein.')
    if not args.senkscheibe > args.kopf > args.loch:
        parser.error('Der Scheibendurchmesser muss größer als Kopf und Bohrloch sein.')
    if not args.schwenkradius > args.ausladung >= 0:
        parser.error('Der Schwenkradius muss größer als die nichtnegative Ausladung sein.')

    try:
        vertikal = einzelradlast(args.modul, BRUTTOMASSE[args.modul],
                                 args.schwenkradius, args.ausladung) * G
    except ValueError as fehler:
        parser.error(str(fehler))
    hebel = args.ausladung + args.achsversatz
    kopf = ringflaeche(args.kopf, args.loch)
    scheibe = ringflaeche(args.senkscheibe, args.loch)
    print(f'{args.modul}: {vertikal:.0f} N Modell-Radlast, '
          f'Lochbild {args.lochbild[0]:g} × {args.lochbild[1]:g} mm')
    print(f'Projizierte Kontaktflächen: Kopf {kopf:.0f} mm² / Scheibe {scheibe:.0f} mm²')
    for quot in (0, .3, .5):
        moment, zug, schub = anschluss(vertikal, quot, args.rollenhoehe, hebel, *args.lochbild)
        print(f'Querlast {quot:.0%}: {moment/1000:.1f} Nm, '
              f'{zug:.0f} N Bolzenzug, {schub:.0f} N Bolzenschub, '
              f'Flächenvergleich {zug/kopf:.2f} / {zug/scheibe:.2f} N/mm²')
    print('Modellwerte ohne Normnachweis, Pressungsverteilung, Stoß oder Produktfreigabe.')


if __name__ == '__main__':
    main()
