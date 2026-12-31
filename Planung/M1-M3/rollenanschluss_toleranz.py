#!/usr/bin/env python3
"""Axiale Grenzmaßrechnung für bündige Durchgangsschrauben an M1 und M3."""

from rollenanschluss_m3 import HOLZ, LAENGENTOLERANZ


def vorstand(nennlaenge, holz, platte, kopflage=(0., 0.), t=LAENGENTOLERANZ):
    """Min/Max unter Rollenplatte. Positive Kopflage heißt unterhalb der Holzoberseite."""
    return (nennlaenge - t - holz[1] - platte[1] + kopflage[0],
            nennlaenge + t - holz[0] - platte[0] + kopflage[1])


def nennfenster(p_min, p_max, holz, platte, kopflage=(0., 0.), t=LAENGENTOLERANZ):
    """Nennlängenintervall, das alle Grenzmaße erfüllt; Untergrenze > Obergrenze heißt leer."""
    return (p_min + t + holz[1] + platte[1] - kopflage[0],
            p_max - t + holz[0] + platte[0] - kopflage[1])


def benoetigter_freiraum(p_min, holz, platte, kopflage=(0., 0.), t=LAENGENTOLERANZ):
    """Kleinste obere Grenze bei frei wählbarer Nennlänge vor einer zusätzlichen Reserve."""
    return p_min + 2*t + sum(r[1] - r[0] for r in (holz, platte, kopflage))


def main():
    for name, platte, mutter, ziel, deckel, laengen in (
        ('M1', (4., 4.), 8., 2.5, 13.4, (45, 50)),
        ('M3', (3., 3.), 6., 2., None, (35, 40, 45)),
    ):
        print(f'{name}: Rollenplattendicke {platte[0]:g} mm konstant angesetzt; Kopffläche ideal bündig.')
        for scheibe in (0., 1.8):
            p_min = mutter + ziel + scheibe
            print(f'  Untere Scheibe max. {scheibe:g} mm: Soll-Mindestvorstand {p_min:.1f} mm, '
                  f'mindestens erforderliche obere Grenze {benoetigter_freiraum(p_min, HOLZ, platte):.1f} mm.')
            if deckel is not None:
                lo, hi = nennfenster(p_min, deckel, HOLZ, platte)
                print(f'  Nennlängengrenzen {lo:.1f} / {hi:.1f} mm' + (' (kein Fenster).' if lo > hi else '.'))
            for l in laengen:
                a, b = vorstand(l, HOLZ, platte)
                print(f'  Länge {l} mm: Vorstand {a:.1f} bis {b:.1f} mm, '
                      f'Mindestvorstand um {a-p_min:+.1f} mm über/unter Soll.')
    print('Nur axiale Geometrie, kein Nachweis für bündigen Sitz, Schwenkraum, Montage oder Festigkeit.')


if __name__ == '__main__':
    main()
