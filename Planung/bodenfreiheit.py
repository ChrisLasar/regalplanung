#!/usr/bin/env python3
"""Berechnet den Abstand eines starren Unterbodens über einer idealen kurzen Rampe."""

from math import ceil, floor, hypot, sqrt

from hoehenpruefung import MODULE, M1_HINTEN, RAMPENLAEUFE, ROLLENEINRUECKUNG, STUFE

ROLLENDURCHMESSER = (100, 125)
ZIEL_FREIHEIT = 65  # Ebene: kleinster Abstand aller starren Teile zum Boden
SCHRITT = 2  # mm zwischen den simulierten Positionen der hinteren Achse


def boden(x, lauf):
    return STUFE * max(0, min(1, (x + lauf) / lauf))


def radmittenhoehe(x, lauf, radius):
    """Höchste Berührung einer Kreisscheibe mit einer der drei Bodenflächen."""
    steigung = STUFE / lauf
    segmente = ((float('-inf'), -lauf, 0), (-lauf, 0, steigung), (0, float('inf'), 0))
    kandidaten = []
    for lo, hi, m in segmente:
        kontakt = max(lo, min(hi, x + radius * m / hypot(1, m)))
        abstand = kontakt - x
        if abs(abstand) <= radius:
            kandidaten.append(boden(kontakt, lauf) + sqrt(radius ** 2 - abstand ** 2))
    return max(kandidaten)


def achsen(x0, lauf, radius, radstand):
    """Hintere Achse vorgeben, vordere im festen Rahmenabstand suchen."""
    z0 = radmittenhoehe(x0, lauf, radius)
    lo, hi = x0 + sqrt(radstand ** 2 - STUFE ** 2), x0 + radstand
    for _ in range(18):
        x1 = (lo + hi) / 2
        z1 = radmittenhoehe(x1, lauf, radius)
        if hypot(x1 - x0, z1 - z0) < radstand:
            lo = x1
        else:
            hi = x1
    x1 = (lo + hi) / 2
    return z0, (x1 - x0) / radstand, (radmittenhoehe(x1, lauf, radius) - z0) / radstand


def gesampelte_unterboeden(lauf, radius, hinten, vorn, radstand):
    start = floor(-lauf - radstand - radius - vorn)
    ende = ceil(radius + hinten + vorn)
    return [(x0, *achsen(x0, lauf, radius, radstand))
            for x0 in range(start, ende + SCHRITT, SCHRITT)]


def kleinster_abstand(unterboeden, lauf, radius, hinten, vorn, radstand, freiheit):
    # Unterboden liegt in der Ebene um 'freiheit - radius' über der Achslinie.
    offset = freiheit - radius
    abstand = float('inf')
    for x0, z0, c, s in unterboeden:
        xa, za = x0 - hinten * c - offset * s, z0 - hinten * s + offset * c
        xe = x0 + (radstand + vorn) * c - offset * s
        # Boden und Unterseite sind stückweise gerade: die Enden und Knicke genügen.
        pruefpunkte = [xa, xe] + [x for x in (-lauf, 0) if xa < x < xe]
        abstand = min(abstand, *(za + (x - xa) * s / c - boden(x, lauf) for x in pruefpunkte))
    return abstand


def ergebnis(name, lauf, durchmesser):
    laenge = MODULE[name][0]
    hinten = M1_HINTEN if name == 'M1' else ROLLENEINRUECKUNG
    vorn = ROLLENEINRUECKUNG
    radstand = laenge - hinten - vorn
    radius = durchmesser / 2
    unterboeden = gesampelte_unterboeden(lauf, radius, hinten, vorn, radstand)

    def abstand(h):
        return kleinster_abstand(unterboeden, lauf, radius, hinten, vorn, radstand, h)

    minimum = next(h for h in range(101) if abstand(h) >= 0)
    return minimum, abstand(ZIEL_FREIHEIT)


if __name__ == '__main__':
    print('Bodenabstand: geometrische Vorprüfung, keine Baufreigabe.')
    for name in MODULE:
        for lauf in RAMPENLAEUFE:
            for d in ROLLENDURCHMESSER:
                minimum, rest = ergebnis(name, lauf, d)
                print(f'{name} | {lauf} mm Rampenlauf | Ø {d} mm | '
                      f'Minimum {minimum} mm | Rest bei {ZIEL_FREIHEIT} mm: {rest:.1f} mm')
