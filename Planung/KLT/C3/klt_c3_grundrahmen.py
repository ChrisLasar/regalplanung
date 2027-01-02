#!/usr/bin/env python3
"""Zeichnet die aktuelle C3-Zuschnittvariante und prüft die nominale Gitterspur."""

import argparse
from math import hypot, sqrt
from pathlib import Path

from Planung.KLT.C3.klt_c3_fahrwerk import RAND_Y, STELLPLATZ_EINRUECKUNG
from Planung.KLT.C3.klt_c3_quertraeger import (bericht as quertraegerbericht, hoehenzeichnung,
                                              seitenholmezeichnung, zeichnung as quertraegerzeichnung)
from Planung.KLT.C3.klt_c3_rollenbefestigung import (bericht as rollenbefestigungbericht,
                                                    zeichnung as rollenbefestigungzeichnung)
from Planung.KLT.C3.klt_c3_zuschnitt import (bandzeichnung, befestigerzeichnung, pruefen as zuschnittbericht, spurzeichnung,
                              stosszeichnung as zuschnittstosszeichnung, unterwinkelzeichnung,
                              zeichnung as zuschnittzeichnung)
from Planung.KLT.klt_uebersicht import REGALE

C3 = REGALE[0]
STELL_X, STELL_Y = 580, 750  # rechte Vorderkante ab P0
GITTER = (1500, 1000)  # G04/R05: Breite und Tiefe
OEFFNUNGEN = ((390, 540), (270, 370))  # x-Bänder P1 und P2
SPALTE = (5, 33, 33 * sqrt(2))  # C3-Fugenmaximum, G01, idealisierte Maschendiagonale
X_R = STELL_X + STELLPLATZ_EINRUECKUNG[0]
X_L = STELL_X + C3.breite - STELLPLATZ_EINRUECKUNG[1]
Y_V, Y_H = STELL_Y + RAND_Y, STELL_Y + C3.tiefe - RAND_Y
# Querschnitte des Bezugsaufbaus aus Issue #3 für die Massenbilanz, keine aktuellen Zuschnittmaße.
SPUR_HOLZ, QUER_HOLZ = 60, 80


def parkvergleich():
    """Vergleich mit mittiger Last, Radaufstände idealisiert in den Drehachsen."""
    x_mitte = STELL_X + C3.breite / 2
    rechts_anteil = (X_L - x_mitte) / (X_L - X_R)
    # Aufstandsdreieck bei Ausfall vorne rechts: Diagonale hinten rechts/vorne links.
    x_diagonale = (X_L + X_R) / 2
    ausserhalb = (x_diagonale - x_mitte) * (Y_H - Y_V) / hypot(X_L - X_R, Y_H - Y_V)
    return rechts_anteil, x_diagonale - x_mitte, ausserhalb


def spaltabsenkung(spalt, durchmesser):
    r = durchmesser / 2
    return r - sqrt(r**2 - (spalt / 2)**2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Prüft, ob die Zeichnungen aktuell sind.')
    args = parser.parse_args()
    if not args.check:
        print('Absenkung am starren Vergleichsrad Ø 125 mm: ' + ' / '.join(
            f'{spaltabsenkung(s, 125):.2f}' for s in SPALTE) + ' mm.')
        zuschnittbericht(STELL_X, STELL_Y)
        quertraegerbericht(STELL_X)
        rollenbefestigungbericht()
    for name, svg in (('Zuschnitt-Prinzip', zuschnittzeichnung(STELL_X)),
                      ('Zuschnitt-Spur', spurzeichnung(STELL_X, STELL_Y)),
                      ('Zuschnitt-Rollenbefestigung', befestigerzeichnung()),
                      ('Zuschnitt-Stoss', zuschnittstosszeichnung(STELL_X)),
                      ('Zuschnitt-Unterwinkel', unterwinkelzeichnung(STELL_X)),
                      ('Zuschnitt-Seitenband', bandzeichnung()),
                      ('Quertraeger-unter-Holmen', quertraegerzeichnung(STELL_X)),
                      ('Quertraeger-Ablagehoehen', hoehenzeichnung()),
                      ('Quertraeger-Seitenholme-unten', seitenholmezeichnung(STELL_X)),
                      ('Rollenbefestigung', rollenbefestigungzeichnung())):
        ziel = Path(__file__).with_name(f'KLT-C3-{name}.svg')
        if args.check:
            if not ziel.is_file() or ziel.read_text(encoding='utf-8') != svg:
                parser.exit(1, f'{ziel.name} neu erzeugen.\n')
        else:
            ziel.write_text(svg, encoding='utf-8')


if __name__ == '__main__':
    main()
