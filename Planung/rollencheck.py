#!/usr/bin/env python3
"""Schwenkraum, Kontaktreserve und Kurve A für hypothetische gemeinsame Rollen."""

from math import ceil, sqrt

from hoehenpruefung import LASTVERSATZ, MODULE, STUFE, platzbedarf
from transportmodell import PUFFER, tests, weg

LUFT_ZUR_AUSSENKANTE = 5  # mm, Entwurfszuschlag um die angegebene Schwenkhülle
ZIEL_QUERRESERVE = 20     # mm, nur Filter in der geometrischen Vorprüfung


def rollenlage(name, schwenkradius, ausladung, hinterachse_m1=290):
    b, t, h, z = MODULE[name]
    inset = ceil(schwenkradius + LUFT_ZUR_AUSSENKANTE)
    hinten = max(inset, hinterachse_m1) if name == 'M1' else inset
    # Die Bodenaufstandspunkte dürfen in jeder Schwenkrichtung um die Ausladung wandern.
    radstand_min = b - hinten - inset - 2 * ausladung
    spur_min = t - 2 * (inset + ausladung)
    if radstand_min <= STUFE or spur_min <= 0:
        raise ValueError('Rolle und Einrückung lassen keine passende Aufstandsfläche.')
    gefaelle = STUFE / sqrt(radstand_min ** 2 - STUFE ** 2)
    quer = spur_min / 2 - LASTVERSATZ
    laengs = b / 2 - max(hinten, inset) - ausladung - LASTVERSATZ - z * gefaelle
    return inset, hinten, quer, laengs, platzbedarf(b, h, gefaelle)


def m1_einzelradlast(masse, schwenkradius, ausladung):
    """Statische Obergrenze bei unabhängig angesetzten Kontaktkoordinaten."""
    b, t, _, _ = MODULE['M1']
    inset, hinten, _, _, _ = rollenlage('M1', schwenkradius, ausladung)
    x_vorn = b - inset + ausladung
    x_hinten = hinten + ausladung
    y_rechts = t - inset + ausladung
    y_links = inset + ausladung
    hinterachse = (x_vorn - (b / 2 - LASTVERSATZ)) / (x_vorn - x_hinten)
    belastete_seite = (y_rechts - (t / 2 - LASTVERSATZ)) / (y_rechts - y_links)
    return masse * min(hinterachse, belastete_seite)


def kurve_a(name, inset, hinten, ausladung):
    b, t, _, _ = MODULE[name]
    _, wand, _, ziel = next(tests())
    start = (400 if name == 'M1' else 360, 560, 0)
    x_vorn, x_hinten = b / 2 - inset, -b / 2 + hinten
    y_seite = t / 2 - inset

    def oben(x, _y, winkel):
        c, s = winkel
        # Mindestabstand aller vier Drehachsen zur Stufe minus Radius der Kontaktwanderung.
        return x + min(x_vorn * c, x_hinten * c) - y_seite * abs(s) - ausladung >= PUFFER

    return weg(wand, start, ziel, (b, t), oben)


if __name__ == '__main__':
    for label, radius, ausladung in [('kompakt', 75, 20), ('mittel', 85, 30), ('groß', 95, 40)]:
        print(f'\n{label}: Schwenkhülle Radius {radius} mm, Kontaktausladung {ausladung} mm')
        for modul in MODULE:
            inset, hinten, quer, laengs, hoehe = rollenlage(modul, radius, ausladung)
            weg_a = kurve_a(modul, inset, hinten, ausladung)
            lage = 'Rasterweg gefunden' if weg_a is not None else 'kein Rasterweg gefunden'
            print(f'{modul}: Einrückung {inset}/{hinten} mm, '
                  f'Rest quer {quer:.0f} mm / längs {laengs:.0f} mm, '
                  f'Höhenbedarf {hoehe} mm, {lage}')
        m2_quer = rollenlage('M2', radius, ausladung)[2]
        print(f'M2-Entwurfsfilter {ZIEL_QUERRESERVE} mm Querreserve:',
              'erreicht' if m2_quer >= ZIEL_QUERRESERVE else 'nicht erreicht')
        print(f'M1 bei 120 kg brutto: statische Obergrenze je Rad '
              f'{m1_einzelradlast(120, radius, ausladung):.1f} kg')
