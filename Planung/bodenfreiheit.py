#!/usr/bin/env python3
"""Berechnet den Abstand eines starren Unterbodens über einer idealen kurzen Rampe."""

from argparse import ArgumentParser
from math import ceil, floor, hypot, sqrt

from hoehenpruefung import MODULE, M1_HINTEN, RAMPENLAEUFE, ROLLENEINRUECKUNG, STUFE
from rollencheck import rollenlage

ROLLENDURCHMESSER = (100, 125)
ZIEL_FREIHEIT = 65  # Ebene: kleinster Abstand aller starren Teile zum Boden
SCHRITT = 2  # mm zwischen den simulierten Positionen der hinteren Achse
# Schwenkradius, Kontaktausladung, Raddurchmesser und Bauhöhe der Prüfkandidaten.
KANDIDATEN = {'M1': (101, 17.5, 75, 105), 'M3': (82, 23, 75, 137)}


def boden(x, lauf):
    return STUFE * max(0, min(1, (x + lauf) / lauf))


def radkontakt(x, lauf, radius):
    """Höchste Berührung: Höhe der Radmitte und Tangentensteigung am Kontakt."""
    steigung = STUFE / lauf
    segmente = ((float('-inf'), -lauf, 0), (-lauf, 0, steigung), (0, float('inf'), 0))
    kandidaten = []
    for lo, hi, m in segmente:
        kontakt = max(lo, min(hi, x + radius * m / hypot(1, m)))
        abstand = kontakt - x
        if abs(abstand) < radius:
            vertikal = sqrt(radius ** 2 - abstand ** 2)
            kandidaten.append((boden(kontakt, lauf) + vertikal, abstand / vertikal))
    return max(kandidaten, key=lambda kandidat: kandidat[0])


def radmittenhoehe(x, lauf, radius):
    return radkontakt(x, lauf, radius)[0]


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


def gesampelte_unterboeden(lauf, radius, hinten, vorn, radstand, schritt=SCHRITT):
    start = floor(-lauf - radstand - radius - vorn)
    ende = ceil(radius + hinten + vorn)
    return [(x0, *achsen(x0, lauf, radius, radstand))
            for x0 in (start + i * schritt for i in range(ceil((ende - start) / schritt) + 1))]


def segmentabstand(lage, lauf, anfang, ende, offset):
    """Vertikaler Abstand einer zur Achslinie parallelen Kante zum Boden."""
    x0, z0, c, s = lage
    xa, za = x0 + anfang * c - offset * s, z0 + anfang * s + offset * c
    xe = x0 + ende * c - offset * s
    pruefpunkte = [xa, xe] + [x for x in (-lauf, 0) if xa < x < xe]
    return min(za + (x - xa) * s / c - boden(x, lauf) for x in pruefpunkte)


def kleinster_abstand(unterboeden, lauf, radius, hinten, vorn, radstand, freiheit):
    return min(segmentabstand(lage, lauf, -hinten, radstand + vorn, freiheit - radius)
               for lage in unterboeden)


def rollenkoerper(step_datei):
    """M1: x/z-Grenzen der Bauteilquader relativ zur Radmitte im gelieferten STEP."""
    import gmsh

    gmsh.initialize()
    try:
        gmsh.option.setNumber('General.Terminal', 0)
        gmsh.model.occ.importShapes(step_datei)
        gmsh.model.occ.synchronize()
        x, _, z = gmsh.model.occ.getCenterOfMass(3, 1)
        for dim, tag in gmsh.model.getEntities(3):
            if tag == 1:
                continue  # beabsichtigter Bodenkontakt des Rads
            xa, _, za, xb, _, _ = gmsh.model.getBoundingBox(dim, tag)
            yield tag, xa - x, xb - x, za - z
    finally:
        gmsh.finalize()


def rollenfreiheit(unterboeden, lauf, radstand, fahrtrichtung, koerper):
    """Untergrenze je Quader: seine Unterkante liegt näher am Boden als seine Oberkante."""
    grenzen = []
    for tag, xa, xb, za in koerper:
        if fahrtrichtung == 1:  # bergauf zeigen die nachlaufenden Räder nach -x
            xa, xb = -xb, -xa
        rest = min(segmentabstand(lage, lauf, achse + xa, achse + xb, za)
                   for lage in unterboeden for achse in (0, radstand))
        grenzen.append((rest, tag))
    return min(grenzen)


def kandidaten_geometrie(name, fahrtrichtung):
    schwenk, ausladung, durchmesser, bauhoehe = KANDIDATEN[name]
    vorn, hinten, *_ = rollenlage(name, schwenk, ausladung)
    # Beide Rollenreihen laufen in dieselbe Richtung nach. x zeigt bergauf.
    hinten -= fahrtrichtung * ausladung
    vorn += fahrtrichtung * ausladung
    radstand = MODULE[name][0] - vorn - hinten
    return hinten, vorn, radstand, durchmesser / 2, bauhoehe


def kandidaten(name, lauf, fahrtrichtung, koerper=(), schritt=.5):
    hinten, vorn, radstand, radius, bauhoehe = kandidaten_geometrie(name, fahrtrichtung)
    lagen = gesampelte_unterboeden(lauf, radius, hinten, vorn, radstand, schritt)
    rest = kleinster_abstand(lagen, lauf, radius, hinten, vorn, radstand, ZIEL_FREIHEIT)
    platte = kleinster_abstand(lagen, lauf, radius, hinten, vorn, radstand, bauhoehe)
    rolle = rollenfreiheit(lagen, lauf, radstand, fahrtrichtung, koerper) if koerper else None
    return rest, platte, rolle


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
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--kandidaten', action='store_true', help='beide aktuellen Rollenkandidaten prüfen')
    parser.add_argument('--m1-step', help='STEP der 510.231 für zusätzliche Prüfung fester Rollenteile')
    args = parser.parse_args()
    print('Bodenabstand: geometrische Vorprüfung, keine Baufreigabe.')
    if args.kandidaten or args.m1_step:
        koerper = tuple(rollenkoerper(args.m1_step)) if args.m1_step else ()
        for name in KANDIDATEN:
            for lauf in RAMPENLAEUFE:
                for richtung in (1, -1):
                    rest, platte, rolle = kandidaten(name, lauf, richtung, koerper if name == 'M1' else ())
                    label = 'bergauf' if richtung == 1 else 'bergab'
                    cad = f' | Rollenquader {rolle[0]:.1f} mm (Körper {rolle[1]})' if rolle else ''
                    print(f'{name} | {lauf} mm | {label}: Unterboden bei 65 mm {rest:.1f} mm | '
                          f'Plattenunterseite {platte:.1f} mm{cad}')
    else:
        for name in MODULE:
            for lauf in RAMPENLAEUFE:
                for d in ROLLENDURCHMESSER:
                    minimum, rest = ergebnis(name, lauf, d)
                    print(f'{name} | {lauf} mm Rampenlauf | Ø {d} mm | '
                          f'Minimum {minimum} mm | Rest bei {ZIEL_FREIHEIT} mm: {rest:.1f} mm')
