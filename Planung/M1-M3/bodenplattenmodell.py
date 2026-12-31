#!/usr/bin/env python3
"""Vergleicht Multiplexdicken als Bodenplatte mit dem M1-Unterrahmen."""

from hoehenpruefung import M1_HINTEN, MODULE, ROLLENEINRUECKUNG
from lastmodell import G, plattemasse
from unterrahmenmodell import RAHMEN_TEILE, volumen

DICHTE_MULTIPLEX = 650  # kg/m³, Ansatz statt Datenblatt eines konkreten Produkts
E_MULTIPLEX = 7_000  # N/mm², Ansatz in Längsrichtung des Plattenstreifens
DICKEN = (24, 27, 30, 36)
BRUTTO = 120


def platte(name, dicke):
    b, t, _, _ = MODULE[name]
    return plattemasse(DICHTE_MULTIPLEX, b * t * dicke)


def streifen(dicke, wirkbreite, e_modul=E_MULTIPLEX):
    """Mittellast im Feld und separater Vergleich für den hinteren Überhang."""
    b, _, _, _ = MODULE['M1']
    laenge = b - M1_HINTEN - ROLLENEINRUECKUNG
    f = BRUTTO * G
    traegheit = wirkbreite * dicke ** 3 / 12
    moment = max(f * laenge / 4, f * M1_HINTEN)
    spannung = moment * dicke / (2 * traegheit)
    durchbiegung = f * laenge ** 3 / (48 * e_modul * traegheit)
    return spannung, durchbiegung


def rahmenvergleich():
    holz = volumen(RAHMEN_TEILE)
    deck = 984 * 448 * 18
    return (plattemasse(450, holz), plattemasse(550, holz)), (
        plattemasse(450, holz + deck), plattemasse(550, holz + deck))


if __name__ == '__main__':
    for dicke in DICKEN:
        spannung, biege = streifen(dicke, 230)
        print(f'M1, {dicke} mm: {platte("M1", dicke):.2f} kg, '
              f'Biegespannung {spannung:.2f} N/mm², Durchbiegung im Feld {biege:.2f} mm')
    print('30 mm, Plattenmasse je Modul:', ', '.join(f'{m}: {platte(m, 30):.2f} kg' for m in MODULE))
    print('30 mm, vollbreiter Streifen:', streifen(30, 460))
    print('M1-Holzrahmen allein / mit Bodenplatte:', rahmenvergleich())
