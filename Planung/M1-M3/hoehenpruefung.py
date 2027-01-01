#!/usr/bin/env python3
"""Vorprüfung von vertikalem Platzbedarf und Kippreserve auf gerader Rampe."""

from math import ceil, hypot, sqrt
from pathlib import Path
import sys

# Das Rastermodell liegt für beide Entwürfe im gemeinsamen Planungsordner.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from transportmodell import PUFFER, tests, weg

# Breite, Tiefe, Gesamthöhe einschließlich Rollen, angenommene Schwerpunkthöhe.
MODULE = {'M1': (1020, 460, 1700, 900), 'M3': (650, 550, 1700, 900)}
STUFE = 60
RAMPENLAEUFE = (200, 250)
HOEHENZUGABE = 30  # gewählte Planungsreserve, kein vorgegebener Mindestwert
ROLLENEINRUECKUNG = 60  # Abstand der modellierten Radaufstandspunkte zur Kante
M1_HINTEN = 260  # modellierte Alternative für gerades Auffahren an D1
LASTVERSATZ = 40  # angenommener Schwerpunktversatz in der Grundfläche


def platzbedarf(laenge_in_neigerichtung, hoehe, max_gefaelle):
    """Größte vertikale Ausdehnung im betrachteten Neigebereich."""
    s = min(max_gefaelle, laenge_in_neigerichtung / hoehe)
    huelle = (hoehe + s * laenge_in_neigerichtung) / sqrt(1 + s ** 2)
    # Konservativ ab dem tieferen Boden vergleichen.
    return ceil(huelle + STUFE + HOEHENZUGABE)


def gerade_auf_rampe(name, hinten):
    """Längsfahrt, beide Radachsen bestimmen die Neigung des starren Rahmens."""
    b, t, h, z = MODULE[name]
    vorn = ROLLENEINRUECKUNG
    radstand = b - vorn - hinten
    # Die Achsen können maximal 60 mm Niveauunterschied überbrücken.
    horizontale_achsweite = sqrt(radstand ** 2 - STUFE ** 2)
    gefaelle = STUFE / horizontale_achsweite
    kipp_laengs = b / 2 - max(vorn, hinten) - LASTVERSATZ - z * gefaelle
    kipp_quer = t / 2 - ROLLENEINRUECKUNG - LASTVERSATZ
    return radstand, platzbedarf(b, h, gefaelle), min(kipp_laengs, kipp_quer)


def obere_drehung(name, hinten):
    """Nach gerader Rampenfahrt in A bleiben die Radkontakte oben (x >= PUFFER)."""
    b, t, _, _ = MODULE[name]
    _, wand, _, ziel = next(tests())
    start = (400 if name == 'M1' else 360, 560, 0)
    kontakte_laengs = (-b / 2 + hinten, b / 2 - ROLLENEINRUECKUNG)
    seite = t / 2 - ROLLENEINRUECKUNG

    def alle_raeder_oben(x, y, winkel):
        c, s = winkel
        return x + min(k * c for k in kontakte_laengs) - seite * abs(s) >= PUFFER

    return weg(wand, start, ziel, (b, t), alle_raeder_oben)


def main():
    print('Anforderungen im Modell, keine Freigabe für Bau oder Transport.')
    for lauf in RAMPENLAEUFE:
        print(f'Rampenlauf {lauf} mm: {100 * STUFE / lauf:.0f} % Steigung')
    print('\nUngünstiger Vergleich: Modul mit voller Neigung der Rampenfläche.')
    for name, (b, t, h, _) in MODULE.items():
        werte = [platzbedarf(hypot(b, t), h, STUFE / lauf) for lauf in RAMPENLAEUFE]
        print(f'{name}: {werte[0]} mm (200 mm Lauf) / {werte[1]} mm (250 mm Lauf)')
    print('\nGerade Rampenfahrt: Radstand, Höhenbedarf, statische Kippreserve, Drehweg nach D2.')
    for name, hinten in [('M1', 60), ('M1', M1_HINTEN), ('M3', 60)]:
        radstand, hoehe, reserve = gerade_auf_rampe(name, hinten)
        schritte = obere_drehung(name, hinten)
        ergebnis = f'Weg in {schritte} Schritten' if schritte is not None else 'kein Rasterweg'
        print(f'{name}, hinten {hinten} mm: {radstand} mm, {hoehe} mm, {reserve:.1f} mm, {ergebnis}')
    print('Höhenbedarf jeweils mit 60 mm Niveauzuschlag und 30 mm Reserve.')


if __name__ == '__main__':
    main()
