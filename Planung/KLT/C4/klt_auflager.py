#!/usr/bin/env python3
"""Statischer Vergleich für eine Befestigungsstelle des C4-Auflagewinkels."""

from Planung.KLT.klt_zwischenboden import G, ZULADUNG_ZWISCHENBODEN, c4_plattenmasse


def main():
    schub = G * (ZULADUNG_ZWISCHENBODEN + c4_plattenmasse() / 2)
    print(f'C4: {schub:.1f} N vertikale Reaktion an einer Seite')
    for zughebel in (6, 8, 10):
        zuege = [schub * lasthebel / zughebel for lasthebel in (12, 20)]
        print(f'  Wirksamer Hebel {zughebel} mm: Zug {zuege[0]:.0f} / {zuege[1]:.0f} N (Mitte / Außenrand)')


if __name__ == '__main__':
    main()
