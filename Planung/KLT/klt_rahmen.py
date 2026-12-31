#!/usr/bin/env python3
"""Statischer Vergleich der Zugkreuze der offenen KLT-Rahmen."""

from math import ceil, floor, hypot

from klt_uebersicht import (
    ABLAGEN,
    KNOTEN_OBEN,
    KNOTEN_UNTEN,
    PFOSTEN_BREITE,
    PFOSTEN_TIEFE,
    REGALE,
    bandzonen,
)

HORIZONTALLAST = 160.0  # N, Vergleichsgröße aus Vorentwurf.md


def kreuzwerte(abstand, hoehe, horizontal=HORIZONTALLAST):
    """Zug im aktiven Band und zugehörige vertikale Knotenkomponente."""
    diagonal = hypot(abstand, hoehe)
    zug = horizontal * diagonal / abstand
    vertikal = horizontal * hoehe / abstand
    return diagonal, zug, vertikal


def main():
    hoehe = KNOTEN_OBEN - KNOTEN_UNTEN
    print(f'Vergleichskraft: {HORIZONTALLAST:.0f} N; Knotenabstand vertikal: {hoehe} mm')
    for regal in REGALE:
        ebenen = (
            ('Rückseite', regal.breite - PFOSTEN_BREITE),
            ('je Seitenebene', regal.tiefe - PFOSTEN_TIEFE),
        )
        for ebene, abstand in ebenen:
            laenge, zug, vertikal = kreuzwerte(abstand, hoehe)
            print(f'{regal.name}, {ebene}: Achsabstand {abstand} mm, '
                  f'Diagonale {laenge:.0f} mm, Zug {zug:.0f} N, vertikal {vertikal:.0f} N')
    for ablage in ABLAGEN:
        zonen = sorted(bandzonen(REGALE[0].tiefe, ablage))
        print(f'C3, Ablage {ablage} mm: ' +
              ', '.join(f'{floor(a)} bis {ceil(b)} mm' for a, b in zonen) +
              ' ab Hinterkante')


if __name__ == '__main__':
    main()
