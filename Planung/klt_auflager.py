#!/usr/bin/env python3
"""Statischer Vergleich für eine Befestigungsstelle des KLT-Auflagewinkels."""

from math import pi

from klt_zwischenboden import FACHLAST, G, REGALE, holzwerte

SCHEIBE_AUSSEN = 16.0  # mm, Vergleichsgeometrie, kein ausgewähltes Kaufteil
SCHEIBE_INNEN = 4.5  # mm, Vergleichsgeometrie
HEBEL_LAST = (12, 20)  # mm, Mitte und Außenrand des Auflageschenkels
HEBEL_ZUG = (6, 8, 10)  # mm, wirksam zwischen Schraubenzug und Gegenpressung


def reaktion(plattenmasse):
    """Fachlast ganz auf der betrachteten Seite, Eigenlast hälftig."""
    return G * (FACHLAST + plattenmasse / 2)


def zug(schub, lasthebel, zughebel):
    return schub * lasthebel / zughebel


def main():
    ringflaeche = pi * (SCHEIBE_AUSSEN**2 - SCHEIBE_INNEN**2) / 4
    for regal, dicke in zip(REGALE, (36, 27), strict=True):
        masse = holzwerte(regal, dicke)[-1]
        schub = reaktion(masse)
        print(f'{regal.name}: {masse:.2f} kg Platte, {schub:.1f} N vertikale Reaktion')
        for abstand in HEBEL_ZUG:
            werte = [zug(schub, hebel, abstand) for hebel in HEBEL_LAST]
            print(f'  Wirksamer Hebel {abstand} mm: Zug {werte[0]:.0f} / {werte[1]:.0f} N (Mitte / Außenrand)')
        z_max = zug(schub, max(HEBEL_LAST), min(HEBEL_ZUG))
        print(f'  Äußerer Lastangriff bei kleinstem Hebel: mittlere Scheibenpressung {z_max / ringflaeche:.2f} N/mm²')


if __name__ == '__main__':
    main()
