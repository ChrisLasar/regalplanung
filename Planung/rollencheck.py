#!/usr/bin/env python3
"""Schwenkraum, Kontaktreserve und Kurve A für hypothetische gemeinsame Rollen."""

from argparse import ArgumentParser
from math import ceil, sqrt

from hoehenpruefung import LASTVERSATZ, MODULE, STUFE, platzbedarf
from transportmodell import PUFFER, tests, weg

LUFT_ZUR_AUSSENKANTE = 5  # mm, Entwurfszuschlag um die angegebene Schwenkhülle
ZIEL_QUERRESERVE = 20     # mm, nur Filter in der geometrischen Vorprüfung


def abmessungen(name, m2_tiefe):
    b, t, h, z = MODULE[name]
    return b, m2_tiefe if name == 'M2' and m2_tiefe else t, h, z


def rollenlage(name, schwenkradius, ausladung, hinterachse_m1=290, m2_tiefe=None):
    b, t, h, z = abmessungen(name, m2_tiefe)
    inset = ceil(schwenkradius + LUFT_ZUR_AUSSENKANTE)
    hinten = max(inset, hinterachse_m1) if name == 'M1' else inset
    # Die Bodenaufstandspunkte dürfen in jeder Schwenkrichtung um die Ausladung wandern.
    radstand_min = b - hinten - inset - 2 * ausladung
    spur_min = t - 2 * (inset + ausladung)
    if radstand_min <= STUFE or spur_min <= 0:
        raise ValueError('Rolle und Einrückung lassen keine passende Aufstandsfläche.')
    gefaelle = STUFE / sqrt(radstand_min ** 2 - STUFE ** 2)
    quer = spur_min / 2 - LASTVERSATZ
    laengs = b / 2 - max(hinten, inset) - ausladung - LASTVERSATZ - z * gefaelle
    return inset, hinten, quer, laengs, platzbedarf(b, h, gefaelle)


def einzelradlast(name, masse, schwenkradius, ausladung):
    """Statische Obergrenze auf ebener Fläche bei unabhängig verschobenen Kontakten."""
    b, t, _, _ = MODULE[name]
    inset, hinten, _, _, _ = rollenlage(name, schwenkradius, ausladung)
    x_vorn = b - inset + ausladung
    x_hinten = hinten + ausladung
    y_rechts = t - inset + ausladung
    y_links = inset + ausladung
    hinterachse = (x_vorn - (b / 2 - LASTVERSATZ)) / (x_vorn - x_hinten)
    belastete_seite = (y_rechts - (t / 2 - LASTVERSATZ)) / (y_rechts - y_links)
    return masse * min(hinterachse, belastete_seite)


def m1_einzelradlast(masse, schwenkradius, ausladung):
    return einzelradlast('M1', masse, schwenkradius, ausladung)


def kurve_a(name, inset, hinten, ausladung, m2_tiefe=None):
    b, t, _, _ = abmessungen(name, m2_tiefe)
    _, wand, _, ziel = next(tests())
    start = (400 if name == 'M1' else 360, 560, 0)
    x_vorn, x_hinten = b / 2 - inset, -b / 2 + hinten
    y_seite = t / 2 - inset

    def oben(x, _y, winkel):
        c, s = winkel
        # Mindestabstand aller vier Drehachsen zur Stufe minus Radius der Kontaktwanderung.
        return x + min(x_vorn * c, x_hinten * c) - y_seite * abs(s) - ausladung >= PUFFER

    return weg(wand, start, ziel, (b, t), oben)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--rolle', type=float, nargs=2, metavar=('SCHWENKRADIUS', 'AUSLADUNG'),
                        help='beide Maße in mm aus dem Rollen-Datenblatt')
    parser.add_argument('--m2-tiefe', type=int, choices=range(320, 351), metavar='320–350',
                        help='Entwurfsalternative für M2, nicht als Fertigungsmaß freigegeben')
    args = parser.parse_args()
    if args.rolle and not args.rolle[0] > args.rolle[1] >= 0:
        parser.error('Der Schwenkradius muss größer als die nichtnegative Ausladung sein.')
    faelle = [('kompakt', 75, 20), ('mittel', 85, 30), ('groß', 95, 40)]
    if args.rolle:
        faelle = [('eigene Eingabe', *args.rolle)]
    for label, radius, ausladung in faelle:
        print(f'\n{label}: Schwenkhülle Radius {radius:g} mm, Kontaktausladung {ausladung:g} mm')
        print(f'M2-Tiefe: {args.m2_tiefe or MODULE["M2"][1]} mm')
        for modul in MODULE:
            try:
                inset, hinten, quer, laengs, hoehe = rollenlage(modul, radius, ausladung,
                                                                m2_tiefe=args.m2_tiefe)
            except ValueError as fehler:
                print(f'{modul}: {fehler}')
                continue
            weg_a = kurve_a(modul, inset, hinten, ausladung, m2_tiefe=args.m2_tiefe)
            lage = 'Rasterweg gefunden' if weg_a is not None else 'kein Rasterweg gefunden'
            print(f'{modul}: Einrückung {inset}/{hinten} mm, '
                  f'Rest quer {quer:.0f} mm / längs {laengs:.0f} mm, '
                  f'Höhenbedarf {hoehe} mm, {lage}')
        try:
            m2_quer = rollenlage('M2', radius, ausladung, m2_tiefe=args.m2_tiefe)[2]
            print(f'M2-Entwurfsfilter {ZIEL_QUERRESERVE} mm Querreserve:',
                  'erreicht' if m2_quer >= ZIEL_QUERRESERVE else 'nicht erreicht')
        except ValueError:
            print('M2-Entwurfsfilter nicht erreicht.')
        try:
            print(f'M1 bei 120 kg brutto: statische Obergrenze je Rad '
                  f'{m1_einzelradlast(120, radius, ausladung):.1f} kg')
        except ValueError:
            print('M1: keine passende Aufstandsfläche.')
