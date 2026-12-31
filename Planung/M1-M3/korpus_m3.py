#!/usr/bin/env python3
"""M3: Rechteck-Zuschnitte, Holzmasse und Vergleichsrechnung der Fachböden."""

from argparse import ArgumentParser
from csv import writer
from pathlib import Path

from bodenfreiheit import KANDIDATEN
from hoehenpruefung import MODULE
from korpus_m1 import BASIS, RUECKPLATTE, TRAEGER_H, TRAEGER_T, WANDE, balken, masse
from lastmodell import G

BREITE, TIEFE, HOEHE, _ = MODULE['M3']
ROLLENHOEHE = KANDIDATEN['M3'][3]
UNTERKANTE = ROLLENHOEHE + BASIS
OBERKANTE = HOEHE - WANDE
RAHMENHOEHE = OBERKANTE - UNTERKANTE
PFOSTEN, WANGENSTREIFEN = 44, 90
GRIFF_MITTE, GRIFF_H, GRIFF_T = 500, 70, 44
HAND_VON, HAND_BIS = 405, 595
FACHOBERKANTEN = (690, 1005, 1320)  # ab ebenem Boden
LICHT_T = TIEFE - RUECKPLATTE


def fachbreite(variante):
    return BREITE - 2 * {'A': PFOSTEN, 'B': WANDE}[variante]


def zuschnitte(variante):
    b = fachbreite(variante)
    rand = WANGENSTREIFEN if variante == 'B' else PFOSTEN
    gemeinsam = [
        ('Tragende Bodenplatte', 1, BREITE, TIEFE, BASIS, 'Birke-Multiplex Basis'),
        ('Kopfplatte', 1, BREITE, TIEFE, WANDE, 'Sperrholz'),
        ('Erhöhter Fachboden', len(FACHOBERKANTEN), b, LICHT_T, WANDE, 'Sperrholz'),
        ('Längsträger vorn/hinten', 2 * len(FACHOBERKANTEN), b, TRAEGER_H, TRAEGER_T, 'Nadelholz'),
        ('Rückwandband unten/oben', 2, b, 220, RUECKPLATTE, 'Sperrholz'),
        ('Griffholz links/rechts', 2, TIEFE - 2 * rand, GRIFF_H, GRIFF_T, 'Nadelholz'),
    ]
    if variante == 'A':
        return gemeinsam + [
            ('Eckpfosten', 4, RAHMENHOEHE, PFOSTEN, PFOSTEN, 'Nadelholz'),
            ('Seitlicher Riegel unten/oben', 4, TIEFE - 2 * PFOSTEN, TRAEGER_H, PFOSTEN, 'Nadelholz'),
        ]
    return gemeinsam + [
        ('Durchlaufender Wangenstreifen', 4, RAHMENHOEHE, WANGENSTREIFEN, WANDE, 'Sperrholz'),
        ('Wangenfüllfeld unten', 2, HAND_VON - UNTERKANTE, TIEFE - 2 * rand, WANDE, 'Sperrholz'),
        ('Wangenfüllfeld oben', 2, OBERKANTE - HAND_BIS, TIEFE - 2 * rand, WANDE, 'Sperrholz'),
    ]


def fachboden(variante):
    b = fachbreite(variante)
    platte = masse(('Fachboden', 1, b, LICHT_T, WANDE, 'Sperrholz'))
    traeger = masse(('Träger', 1, b, TRAEGER_H, TRAEGER_T, 'Nadelholz'))
    # Zwei separate Extremvergleiche wie bei M1, keine gemeinsame Lastverteilung.
    laengs = balken(b, TRAEGER_T, TRAEGER_H, 30 * G, (platte / 2 + traeger) * G / b, 10_000)
    quer = balken(LICHT_T - TRAEGER_T, 100, WANDE, 30 * G, platte * G * 100 / (b * LICHT_T), 6_000)
    return laengs, quer


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, help='Pfad zur Zuschnittliste (Semikolon-getrennt)')
    args = parser.parse_args()
    for v in ('A', 'B'):
        print(f'{v}: {sum(masse(z) for z in zuschnitte(v)):.2f} kg Holz einschließlich Bodenplatte')
        for name, (stress, durchbiegung) in zip(('Längsträger', 'Plattenstreifen'), fachboden(v)):
            print(f'  {name}: {stress:.2f} N/mm², {durchbiegung:.2f} mm')
    if args.csv:
        with args.csv.open('w', encoding='utf-8', newline='') as datei:
            csv = writer(datei, delimiter=';', lineterminator='\n')
            csv.writerow(('Variante (je 1 Modul M3, Vorentwurf)', 'Bauteil', 'Menge', 'Länge mm',
                          'Breite bzw. Höhe mm', 'Dicke bzw. Tiefe mm', 'Materialansatz', 'Holzmasse kg'))
            for v in ('A', 'B'):
                for z in zuschnitte(v):
                    csv.writerow((v, *z, f'{masse(z):.2f}'.replace('.', ',')))


if __name__ == '__main__':
    main()
