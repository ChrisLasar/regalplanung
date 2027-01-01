#!/usr/bin/env python3
"""M1: Rechteck-Zuschnitte und Vergleichsrechnung der drei erhöhten Fachböden."""

from argparse import ArgumentParser
from csv import writer
from math import prod
from pathlib import Path

from hoehenpruefung import MODULE
from lastmodell import G

BREITE, TIEFE, HOEHE, _ = MODULE['M1']
ROLLENHOEHE = 105
BASIS = 30  # nominal; Korpus nach Ist-Dicke ablängen
WANDE = 18
RUECKPLATTE = 12
STEGBREITE = 70
RAHMENHOEHE = HOEHE - ROLLENHOEHE - BASIS - WANDE
LICHT_B = BREITE - 2 * WANDE
LICHT_T = TIEFE - RUECKPLATTE
LICHT_H_UNTEN = 460
TRAEGER_T, TRAEGER_H = 30, 60
FACHOBERKANTEN = tuple(LICHT_H_UNTEN + TRAEGER_H + WANDE + i * 332 for i in range(3))

# Dichte kg/m³ für den Vergleich. Die Grundplatte verwendet den Flächenwert
# des Plattenkandidaten in Bodenplatte-und-Rollen.md separat.
DICHTE = {'Sperrholz': 650, 'Nadelholz': 480}


def zuschnitte(variante):
    """Position, Menge, Länge, Breite/Höhe und Dicke bzw. Querschnittsmaße in mm."""
    gemeinsam = [
        ('Tragende Bodenplatte', 1, BREITE, TIEFE, BASIS, 'Birke-Multiplex Basis'),
        ('Kopfplatte', 1, BREITE, TIEFE, WANDE, 'Sperrholz'),
        ('Erhöhter Fachboden', len(FACHOBERKANTEN), LICHT_B, LICHT_T, WANDE, 'Sperrholz'),
        ('Längsträger vorn/hinten', 2 * len(FACHOBERKANTEN), LICHT_B, TRAEGER_H, TRAEGER_T, 'Nadelholz'),
        ('Rückwandband unten/oben', 2, LICHT_B, 260, RUECKPLATTE, 'Sperrholz'),
    ]
    if variante == 'A':
        return gemeinsam + [
            ('Seitenstiel vorn/hinten', 4, RAHMENHOEHE, STEGBREITE, WANDE, 'Sperrholz'),
            ('Seitenriegel im Trägerbereich', 6, TIEFE - 2 * STEGBREITE, STEGBREITE, WANDE, 'Sperrholz'),
        ]
    if variante == 'B':
        return gemeinsam + [('Plattenwange links/rechts', 2, RAHMENHOEHE, TIEFE, WANDE, 'Sperrholz')]
    raise ValueError('Unbekannte Korpusvariante')


def masse(zeile):
    _, menge, laenge, breite, dicke, material = zeile
    if material == 'Birke-Multiplex Basis':
        return menge * laenge * breite / 1e6 * 20.4
    return menge * prod((laenge, breite, dicke)) / 1e9 * DICHTE[material]


def balken(l, b, h, punktlast, linienlast, e):
    """Einfach gelagerter Rechteckquerschnitt, Mittellast und Gleichlast gleichzeitig."""
    w, i = b * h**2 / 6, b * h**3 / 12
    m = punktlast * l / 4 + linienlast * l ** 2 / 8
    f = punktlast * l ** 3 / (48 * e * i) + 5 * linienlast * l ** 4 / (384 * e * i)
    return m / w, f


def fachboden():
    """Zwei separate Extremvergleiche; keine behauptete Lastverteilung zwischen ihnen."""
    # 30 kg als mittige Einzellast auf nur einem Holzträger, zusätzlich halbe
    # Platteneigenlast und eigenes Trägergewicht jeweils gleichmäßig verteilt.
    platte = masse(('Fachboden', 1, LICHT_B, LICHT_T, WANDE, 'Sperrholz'))
    traeger = masse(('Träger', 1, LICHT_B, TRAEGER_H, TRAEGER_T, 'Nadelholz'))
    laengs = balken(LICHT_B, TRAEGER_T, TRAEGER_H, 30 * G, (platte / 2 + traeger) * G / LICHT_B, 10_000)
    # Plattenstreifen quer zwischen den Trägerachsen; 100 mm wirksame Breite
    # und E-Modul sind Modellannahmen, keine Aussage zu punktueller Einleitung.
    streifen = 100
    quer = balken(LICHT_T - TRAEGER_T, streifen, WANDE, 30 * G, platte * G * streifen / (LICHT_B * LICHT_T), 6_000)
    return laengs, quer


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, help='Pfad zur Zuschnittliste (Semikolon-getrennt)')
    args = parser.parse_args()
    print(f'M1: lichte Nennmaße unten {LICHT_B} × {LICHT_T} × {LICHT_H_UNTEN} mm')
    for v in ('A', 'B'):
        print(f'{v}: {sum(masse(z) for z in zuschnitte(v)):.2f} kg Holz einschließlich Bodenplatte')
    for name, (stress, durchbiegung) in zip(('Längsträger', 'Plattenstreifen'), fachboden()):
        print(f'{name}: {stress:.2f} N/mm², {durchbiegung:.2f} mm')
    if args.csv:
        with args.csv.open('w', encoding='utf-8', newline='') as datei:
            csv = writer(datei, delimiter=';', lineterminator='\n')
            csv.writerow(('Variante (je 1 Modul M1, Vorentwurf)', 'Bauteil', 'Menge', 'Länge mm',
                          'Breite bzw. Höhe mm', 'Dicke bzw. Tiefe mm', 'Materialansatz', 'Holzmasse kg'))
            for v in ('A', 'B'):
                for z in zuschnitte(v):
                    csv.writerow((v, *z, f'{masse(z):.2f}'.replace('.', ',')))


if __name__ == '__main__':
    main()
