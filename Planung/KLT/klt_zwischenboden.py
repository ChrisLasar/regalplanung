#!/usr/bin/env python3
"""Biegevergleich der Sperrholzplatte auf den C4-Winkelauflagen."""

from Planung.KLT.klt_uebersicht import REGALE, ZWISCHENBODEN_UNTERKANTE

G = 9.81  # m/s²
ZULADUNG_FESTE_ABLAGE = 30.0  # kg, beide KLTs zusammen
ZULADUNG_ZWISCHENBODEN = 20.0  # kg, beide KLTs zusammen
RHO_PLATTE = 700.0  # kg/m³, Annahme
C4_DICKE = 27  # mm
C4_TIEFE = 616  # mm
C4_E_MODUL = 6000  # N/mm², Annahme


def c4_plattenmasse():
    return 810 * C4_TIEFE * C4_DICKE * RHO_PLATTE / 1e9


def c4_durchbiegung(streifen):
    regal = REGALE[1]
    l = regal.lichte_breite
    q = c4_plattenmasse() * G / l
    i = streifen * C4_DICKE**3 / 12
    return (ZULADUNG_ZWISCHENBODEN * G * l**3 / 48 + 5 * q * l**4 / 384) / (C4_E_MODUL * i)


def main():
    print(f'C4 Sperrholzplatte: {c4_plattenmasse():.2f} kg ohne Beschläge')
    for streifen in (200, 100):
        f = c4_durchbiegung(streifen)
        print(f'  {streifen} mm Ersatzstreifen: {f:.2f} mm Durchbiegung, '
              f'{ZWISCHENBODEN_UNTERKANTE - f:.2f} mm lichte Höhe unten')


if __name__ == '__main__':
    main()
