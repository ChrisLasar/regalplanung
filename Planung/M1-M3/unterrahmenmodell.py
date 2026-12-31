#!/usr/bin/env python3
"""Vereinfachte Balkenrechnung und Mengenansatz für den Unterrahmen von M1."""

from hoehenpruefung import M1_HINTEN, MODULE, ROLLENEINRUECKUNG
from lastmodell import G, plattemasse

HOLZ_E = 10_000  # N/mm², Rechenannahme, kein Nachweis einer Holzsortierung
BRUTTO = 120
LAENGS = (2, 1020, 45, 90)
WANGEN = (8, 180, 24, 90)  # seitliche Aufdopplungen am Rollenanschluss
BINDER_ACHSEN = (2, 247, 45, 90)
BINDER_MITTE = (2, 295, 45, 90)
FACHRIPPEN = (2, 984, 30, 45)
RAHMEN_TEILE = (LAENGS, WANGEN, BINDER_ACHSEN, BINDER_MITTE)


def volumen(stuecke):
    return sum(anzahl * laenge * breite * hoehe for anzahl, laenge, breite, hoehe in stuecke)


def balken(l, b, h, kraft, ueberhang=0):
    """Mittige Einzellast auf Einfeldträger; zusätzlich lokales Randmoment."""
    i = b * h ** 3 / 12
    moment_feld = kraft * l / 4
    moment_rand = kraft * ueberhang
    spannung = max(moment_feld, moment_rand) * (h / 2) / i
    schub = 1.5 * kraft / (b * h)
    durchbiegung = kraft * l ** 3 / (48 * HOLZ_E * i)
    return spannung, schub, durchbiegung


def massenansatz():
    # Volumenansatz für offene Plattenwangen und Böden aus Fahrwerk.md.
    platten = 2 * (1570 * 460 - 3 * 360 * 300) * 18 + 984 * 448 * (18 + 3 * 15)
    holz = platten + volumen(RAHMEN_TEILE) + volumen((FACHRIPPEN,))
    # Pro Rolle 1,25–1,8 kg. Dazu 2–3,5 kg für Beschläge und Aussteifung.
    return plattemasse(450, holz) + 4 * 1.25 + 2, plattemasse(550, holz) + 4 * 1.8 + 3.5


if __name__ == '__main__':
    radstand = MODULE['M1'][0] - M1_HINTEN - ROLLENEINRUECKUNG
    print(f'Unterrahmen: {volumen(RAHMEN_TEILE) / 1e6:.2f} l Holz')
    for faktor in (1, 1.5):
        kraft = BRUTTO * G * faktor
        sigma, tau, delta = balken(radstand, *LAENGS[2:], kraft, M1_HINTEN)
        print(f'Hauptträger; Prüfkraft {kraft:.0f} N: '
              f'Biegung {sigma:.2f} N/mm², Schub {tau:.2f} N/mm², '
              f'Durchbiegung im Feld {delta:.2f} mm')
    sigma, _, delta = balken(FACHRIPPEN[1], *FACHRIPPEN[2:], 30 * G)
    print(f'Eine Fachrippe bei 30 kg Mittellast: {sigma:.2f} N/mm² und {delta:.2f} mm')
    lo, hi = massenansatz()
    print(f'M1: {lo:.1f} bis {hi:.1f} kg Eigengewicht, '
          f'{120 - hi:.1f} bis {120 - lo:.1f} kg rechnerische Zuladung bei 120 kg brutto')
