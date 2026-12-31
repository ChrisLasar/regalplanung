#!/usr/bin/env python3
"""M3: Bedingter Längenvergleich für den bündigen M6-Rollenanschluss."""

from argparse import ArgumentParser
from math import isfinite, sqrt

from rollenanschlussmodell import ringflaeche

HOLZ = (28.1, 29.9)  # tatsächliche Dicken laut Metsä-Datenblatt
LAENGEN = (35, 40, 45)
LAENGENTOLERANZ = .5  # Böllhoff ISO 10642, Nennlängen 35/40/45 mm
MUTTER_H = 6.0  # Böllhoff DIN 985 M6, SW10, max.
MUTTER_D = (8.9, 6.75)  # Mindestauflagekreisdurchmesser, maximaler Freistich
GEWINDEZIEL = 2.0  # geometrischer Überstand von zwei M6-Steigungen, mm
SCHEIBE = (1.4, 1.8)  # Prüfannahme, keine Produktfestlegung
ABSTAND_AUSSENRAND = (60 - 43) / 2  # mittiges Lochbild auf quadratischer Platte angenommen


def schraubenfenster(laenge, holz=HOLZ, platte=(3.0, 3.0), scheibe=(0., 0.)):
    """Überstand ab Rollenplatte und ab äußerem Ende der Mutter, je Min/Max in mm."""
    p_min = laenge - LAENGENTOLERANZ - holz[1] - platte[1]
    p_max = laenge + LAENGENTOLERANZ - holz[0] - platte[0]
    # Maximale Mutternhöhe ist hier bewusst für beide Grenzwerte fest angesetzt.
    return (p_min, p_max), p_min - MUTTER_H - scheibe[1]


def grenzen_plattendicke(laenge, holz=HOLZ, scheibe=(0., 0.), bolzen_freiraum=None):
    """Erforderliches Dickenfenster, falls der axiale Freiraum gegeben ist."""
    t_max = laenge - LAENGENTOLERANZ - holz[1] - MUTTER_H - scheibe[1] - GEWINDEZIEL
    t_min = None if bolzen_freiraum is None else max(0., laenge + LAENGENTOLERANZ - holz[0] - bolzen_freiraum)
    return t_min, t_max


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--platte', nargs=2, type=float, metavar=('MIN', 'MAX'),
                        help='Ist-Bereich der Rollenplattendicke in mm; ohne Angabe nur 3-mm-Rechenbeispiel')
    parser.add_argument('--holz', nargs=2, type=float, default=HOLZ, metavar=('MIN', 'MAX'),
                        help='Ist-Bereich der Multiplexdicke in mm')
    parser.add_argument('--bolzen-freiraum', type=float, metavar='MM',
                        help='Axialer Freiraum für die Bolzenspitze, nach Abzug der Reserve; prüft keine Mutter oder Nuss')
    args = parser.parse_args()
    if any(not all(isfinite(x) for x in r) or not 0 < r[0] <= r[1]
           for r in (args.holz, args.platte or (3., 3.))):
        parser.error('Holz- und Plattendicke als positive, aufsteigende Intervalle angeben.')
    if args.bolzen_freiraum is not None and not (isfinite(args.bolzen_freiraum) and args.bolzen_freiraum > 0):
        parser.error('Den axialen Freiraum als positive Zahl angeben.')
    platte = args.platte or (3., 3.)
    if not args.platte:
        print('Beispiel: 3 mm Rollenplattendicke angenommen, nicht am Produkt bestätigt.')
    print(f'Rollenplatte {platte[0]:g} bis {platte[1]:g} mm, Multiplex {args.holz[0]:g} bis {args.holz[1]:g} mm.')
    for laenge in LAENGEN:
        ueberstand, direkt = schraubenfenster(laenge, args.holz, platte)
        _, mit_scheibe = schraubenfenster(laenge, args.holz, platte, SCHEIBE)
        untergrenze, max_direkt = grenzen_plattendicke(laenge, args.holz, bolzen_freiraum=args.bolzen_freiraum)
        _, max_scheibe = grenzen_plattendicke(laenge, args.holz, SCHEIBE, args.bolzen_freiraum)
        print(f'M6 × {laenge}: unter Rollenplatte {ueberstand[0]:.1f} bis {ueberstand[1]:.1f} mm; '
              f'hinter Mutter mindestens {direkt:.1f} mm ohne / {mit_scheibe:.1f} mm mit Prüfscheibe.')
        grenze = lambda t: f'{t:.1f} mm' if t > 0 else 'keine positive Dicke'
        print(f'  Für ≥{GEWINDEZIEL:g} mm hinter Mutter: Plattendicke höchstens {grenze(max_direkt)} ohne / '
              f'{grenze(max_scheibe)} mit Prüfscheibe.')
        if untergrenze is not None:
            print(f'  Für Bolzenfreiraum: Plattendicke mindestens {untergrenze:.1f} mm.')
            for name, t_max in (('Ohne Scheibe', max_direkt), ('Mit Prüfscheibe', max_scheibe)):
                if t_max <= 0 or t_max < untergrenze:
                    status = 'kein Dickenfenster für beide Bedingungen'
                elif platte[0] >= untergrenze and platte[1] <= t_max:
                    status = 'beide axialen Bedingungen im Eingabebereich erfüllt'
                else:
                    status = 'beide Bedingungen nicht im gesamten Eingabebereich erfüllt'
                print(f'    {name}: {status}.')
    print(f'Ungestörter Vergleichsring der Mutter: {ringflaeche(*MUTTER_D):.1f} mm²; '
          'Langlochanteil nicht abgezogen, keine Produktauflage.')
    for name, r in [('Mutter', 10/sqrt(3)), ('Prüfscheibe Ø12', 6), ('Nuss-Prüfumriss Ø14', 7)]:
        print(f'{name}: {ABSTAND_AUSSENRAND-r:.1f} mm zum äußeren Plattenrand am nominalen Rasterpunkt; '
              'keine Prüfung der Schlitzendlagen.')
    print('Kein Nachweis für die dreidimensionale Schwenkhülle, Vorspannung oder Gewindesicherung.')


if __name__ == '__main__':
    main()
