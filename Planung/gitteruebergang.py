#!/usr/bin/env python3
"""Starres Einzelradmodell für die 510.231 auf einer idealisierten Gitterfläche."""

from math import hypot, sqrt

# Aufmaß G01/G03; für den Randfall gilt höchstens ein Rasterabstand bis zum
# ersten durchgehenden, kantenparallelen Steg. Der Rahmen wird dabei ignoriert.
MASCHENWEITE = 33.0
STEGBREITE = 1.0
FUGE = (2.0, 3.0)

# STEP, Radkörper 1: maximale Mitte und abgerundete Untergrenzen des Profils.
RADIUS = 37.5
KERN_40 = 36.49   # mindestens über ±20 mm des zusammenhängenden Laufprofils
KERN_48 = 35.50   # mindestens über ±24 mm


def absenkung(spalt, kernradius=RADIUS):
    """Radmitte über dem Spalt, bezogen auf die ebene Auflage mit Nennradius."""
    if not 0 <= spalt < 2 * kernradius <= 2 * RADIUS:
        raise ValueError('Spalt muss vom angenommenen Profilquerschnitt überbrückt werden.')
    return RADIUS - sqrt(kernradius**2 - (spalt / 2)**2)


def main():
    print('Starres Rad, ebene und starre Auflagen. Keine Aussage zu Stößen oder Tragfähigkeit.')
    diagonale = hypot(MASCHENWEITE, MASCHENWEITE)
    if diagonale < 48:
        print(f'Mascheninneres: Diagonale {diagonale:.2f} mm; '
              f'Absenkung höchstens {RADIUS - KERN_48:.2f} mm.')
    tiefen = ' / '.join(f'{absenkung(g):.3f}' for g in FUGE)
    print(f'Fuge, mit Rahmenauflage, senkrecht zur Kante: {tiefen} mm bei 2 / 3 mm.')
    randspalt = max(FUGE) + MASCHENWEITE + STEGBREITE
    print(f'Randfall ohne Rahmenauflage: bis {randspalt:g} mm bis zum ersten Steg, '
          f'senkrecht zur Kante bis {absenkung(randspalt):.2f} mm Absenkung.')
    if randspalt <= 40:
        print(f'Mit 40 mm breitem Profilkern, auch schräg: '
              f'Absenkung höchstens {absenkung(randspalt, KERN_40):.2f} mm.')


if __name__ == '__main__':
    main()
