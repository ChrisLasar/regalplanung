#!/usr/bin/env python3
"""Quasistatische Rampenkräfte und Achsreaktionen, bezogen auf das Bruttogewicht."""

from argparse import ArgumentParser
from math import hypot

from bodenfreiheit import kandidaten_geometrie, radkontakt, gesampelte_unterboeden
from hoehenpruefung import LASTVERSATZ, MODULE, RAMPENLAEUFE
from lastmodell import G

GRIFFHOEHEN = (900, 1400)  # Vergleichshöhen in mm in der Ebene
WAND_D1 = 930  # A1 in Messpunkte/Messpunkte.md
OEFFNUNG_D1 = 820  # Modellweite wie in transportmodell.py


def reaktionen(lage, radstand, steigung_hint, steigung_vorn, cg, griff):
    """Kraft nach bergauf und Normalreaktionen hinten/vorn, je geteilt durch Gewicht.

    Alle Koordinaten relativ zur hinteren Radmitte. Radreaktionen verlaufen
    durch die Radmitten; die äußere Bedienkraft wirkt waagerecht.
    """
    _, _, c, s = lage
    ax, az = radstand * c, radstand * s
    x_cg = cg[0] * c - cg[1] * s
    z_griff = griff[0] * s + griff[1] * c
    # Momentengleichgewicht um die hintere Radmitte nach Elimination der Griffkraft.
    nenner = ax + az * steigung_vorn - z_griff * (steigung_vorn - steigung_hint)
    if nenner <= 0:
        raise ValueError('Kein auswertbares Gleichgewicht für diese Kraftgeometrie.')
    vertikal_vorn = (x_cg + z_griff * steigung_hint) / nenner
    vertikal_hint = 1 - vertikal_vorn
    kraft = steigung_hint * vertikal_hint + steigung_vorn * vertikal_vorn
    return (kraft, vertikal_hint * hypot(1, steigung_hint), vertikal_vorn * hypot(1, steigung_vorn))


def stirnlagen(name, richtung, achse_im_flur=0):
    """Stirnpositionen relativ zur oberen Rampenkante bei waagerechtem Modul."""
    hinten, _, _, _, _ = kandidaten_geometrie(name, richtung)
    tal = achse_im_flur - hinten
    return tal, tal + MODULE[name][0]


def flurrest(name, richtung, achse_im_flur=0):
    return WAND_D1 - stirnlagen(name, richtung, achse_im_flur)[1]


def vergleich(name, lauf, schritt=.5, griffhoehen=GRIFFHOEHEN, *, bergseitig=False):
    laenge, _, _, schwerpunkt = MODULE[name]
    max_kraft, max_achse, min_achse = 0, 0, float('inf')
    for richtung in (1, -1):
        hinten, vorn, radstand, radius, _ = kandidaten_geometrie(name, richtung)
        lagen = gesampelte_unterboeden(lauf, radius, hinten, vorn, radstand, schritt)
        for lage in lagen:
            x, _, c, _ = lage
            mh = radkontakt(x, lauf, radius)[1]
            mv = radkontakt(x + c * radstand, lauf, radius)[1]
            for versatz in (-LASTVERSATZ, LASTVERSATZ):
                cg = (laenge / 2 - hinten + versatz, schwerpunkt - radius)
                griff_x = radstand + vorn if bergseitig else -hinten
                for h in griffhoehen:
                    kraft, achse_hint, achse_vorn = reaktionen(lage, radstand, mh, mv, cg, (griff_x, h - radius))
                    max_kraft = max(max_kraft, kraft)
                    max_achse = max(max_achse, achse_hint, achse_vorn)
                    min_achse = min(min_achse, achse_hint, achse_vorn)
    return max_kraft, max_achse, min_achse


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--schritt', type=float, default=.5, help='Längsraster in mm')
    parser.add_argument('--griffhoehe', type=float, nargs='+', default=GRIFFHOEHEN,
                        help='Höhe(n) der Kraftangriffspunkte in der Ebene, mm')
    parser.add_argument('--kraftseite', choices=('Tal', 'Berg', 'beide'), default='Tal',
                        help='Kraftangriff am jeweiligen Stirnende, Richtung stets waagerecht bergauf')
    parser.add_argument('--bedienraum-d1', action='store_true', help='Ergänzt geometrische Restmaße zu Wand und Öffnung')
    args = parser.parse_args()
    if args.schritt <= 0 or not all(0 < h <= min(m[2] for m in MODULE.values()) for h in args.griffhoehe):
        parser.error('Rasterschritt und Griffhöhen müssen positiv sein; Griffhöhen höchstens 1700 mm.')
    print('Je 10 kg brutto, ohne Rollwiderstand, Stöße oder Beschleunigung.')
    seiten = ('Tal', 'Berg') if args.kraftseite == 'beide' else (args.kraftseite,)
    for name in MODULE:
        if args.bedienraum_d1:
            freiraum = (OEFFNUNG_D1 - MODULE[name][1]) / 2
            print(f'{name} | D1 gerade: {freiraum:g} mm je Seite in der Öffnung; '
                  f'{flurrest(name, 1):g} mm bergauf / {flurrest(name, -1):g} mm bergab zur Flurwand '
                  'bei unterer Radachse genau an der oberen Rampenkante. Keine Personenfreigabe.')
            print(f'{name} | Talseitige Stirn bei derselben Stellung: '
                  f'{-stirnlagen(name, 1)[0]:g} mm bergauf / {-stirnlagen(name, -1)[0]:g} mm bergab '
                  'talseits der oberen Kante.')
        for lauf in RAMPENLAEUFE:
            for h in args.griffhoehe:
                for seite in seiten:
                    kraft, achse, min_achse = vergleich(name, lauf, args.schritt, (h,), bergseitig=seite == 'Berg')
                    label = f'{name} | {lauf} mm | Kraftangriff {seite} {h:g} mm'
                    if min_achse <= 0:
                        print(f'{label}: Zweiachsauflage nicht möglich, keine gültige Haltekraft für den ganzen Übergang.')
                    else:
                        print(f'{label}: Haltekraft bis {kraft * 10 * G:.1f} N, '
                              f'Achsreaktion bis {achse * 10 * G:.1f} N, '
                              f'kleinste Achsreaktion {min_achse * 10 * G:.1f} N')


if __name__ == '__main__':
    main()
