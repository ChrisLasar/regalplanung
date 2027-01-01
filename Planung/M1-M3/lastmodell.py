#!/usr/bin/env python3
"""Vergleicht Materialansätze und statische Lastfälle für M1."""

from math import hypot

from hoehenpruefung import M1_HINTEN, MODULE, RAMPENLAEUFE, ROLLENEINRUECKUNG, STUFE

G = 9.81
MASSEN = (80, 120)  # kg brutto, Vergleichsfälle und keine Freigabe
VERSATZ = 40       # mm zulässige Abweichung im untersuchten Lastmodell


def plattemasse(dichte, volumen_mm3):
    return dichte * volumen_mm3 / 1e9


def material():
    voll = 2 * 1570 * 460 * 18 + 4 * 984 * 448 * 18
    offen = 2 * (1570 * 460 - 3 * 360 * 300) * 18
    boeden = 984 * 448 * (18 + 3 * 15)
    return {
        'Referenz mit Vollwangen': (plattemasse(650, voll) + 8,) * 2,
        'Leichtbauansatz M1': (plattemasse(450, offen + boeden) + 9,
                             plattemasse(550, offen + boeden) + 13),
    }


def radlasten(masse):
    b, t, _, _ = MODULE['M1']
    radstand = b - M1_HINTEN - ROLLENEINRUECKUNG
    spur = t - 2 * ROLLENEINRUECKUNG
    hebel_vorn = b / 2 - M1_HINTEN - VERSATZ
    hinterachse = masse * (1 - hebel_vorn / radstand)
    belastete_seite = masse * (0.5 + VERSATZ / spur)
    # In der Rechteckabstützung kann ein einzelnes Rad bis zur kleineren
    # der beiden Summenreaktionen auf seiner Achse und seiner Seite tragen.
    einzeln = min(hinterachse, belastete_seite)
    return hinterachse, einzeln


def hangkraft(masse, lauf):
    return masse * G * STUFE / hypot(lauf, STUFE)


if __name__ == '__main__':
    for name, (lo, hi) in material().items():
        print(f'{name}: Eigengewicht {lo:.1f} bis {hi:.1f} kg')
        for brutto in MASSEN:
            print(f'  Bei {brutto} kg brutto rechnerisch {brutto-hi:.1f} bis {brutto-lo:.1f} kg Inhalt')
    for brutto in MASSEN:
        achse, rad = radlasten(brutto)
        print(f'{brutto} kg: Hinterachse {achse:.1f} kg, Einzelrad {rad:.1f} kg '
              f'({rad * G:.0f} N), statisch in der Ebene')
        for lauf in RAMPENLAEUFE:
            print(f'  Gesamte Last auf der Neigung, {lauf} mm Rampenlauf: {hangkraft(brutto, lauf):.0f} N')
