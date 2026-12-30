#!/usr/bin/env python3
"""M1: CAD-Vergleich für geteilte Anschlusshülle, Muttersitz und Werkzeug."""

from argparse import ArgumentParser
from math import cos, hypot, radians, sin, sqrt

import gmsh

PLATTE = 13
SCHLITZ_INNEN, SCHLITZ_AUSSEN = 38.5, 40.0
SCHLITZ_Y, SCHLITZ_R = 30, 4.5
MUTTER_R, MUTTER_H = 7.55, 8.0  # SW13, umschließender idealer Sechskant aufgerundet
BOLZEN_R, BOLZEN_H = 4.0, 13.4
POSITIONSSPIEL = .5  # nominell Ø8 in 9-mm-Schlitz; keine Fertigungstoleranz


def schnittlaenge(x, radius, lo, hi):
    """Vertikale Länge eines Kreises, die außerhalb des Schlitzintervalls liegt."""
    e = sqrt(max(0, radius**2 - x**2))
    return 2 * e - max(0, min(e, hi) - max(-e, lo))


def muttersitz(x, y, schritte=20_000):
    """Ebene Mindestauflage laut DIN-985-Datenblatt, abzüglich des Langlochs."""
    aussen, innen = 11.6 / 2, 8.75 / 2
    dx = 2 * aussen / schritte
    flaeche = 0.
    for i in range(schritte):
        u = -aussen + (i + .5) * dx
        schlitz_h = sqrt(max(0, SCHLITZ_R**2 - max(SCHLITZ_INNEN - (u+x), (u+x) - SCHLITZ_AUSSEN, 0)**2))
        lo, hi = -schlitz_h - y, schlitz_h - y
        flaeche += (schnittlaenge(u, aussen, lo, hi) - schnittlaenge(u, innen, lo, hi)) * dx
    return flaeche


class AnschlussCAD:
    def __init__(self, datei):
        self.occ = gmsh.model.occ
        self.occ.importShapes(datei)
        self.occ.synchronize()
        self.koerper = [(d, t) for d, t in gmsh.model.getEntities(3) if t != PLATTE]
        self.x, self.y, _ = self.occ.getCenterOfMass(3, PLATTE)
        # Unterseite der beiden äußeren Auflagefelder (Flächen 189/190),
        # nicht der tiefer reichende zentrale Bereich von Körper 13.
        z_links = self.occ.getCenterOfMass(2, 189)[2]
        z_rechts = self.occ.getCenterOfMass(2, 190)[2]
        if abs(z_links - z_rechts) > .001 or abs(z_links - 47.6482) > .001:
            raise ValueError('Auflageebene passt nicht zur erwarteten M1-STEP-Geometrie.')
        self.z = (z_links + z_rechts) / 2
        self.grenzen = {k: gmsh.model.getBoundingBox(*k) for k in self.koerper}

    def zylinder(self, x, y, oben, unten, r):
        return (3, self.occ.addCylinder(self.x+x, self.y+y, self.z-unten, 0, 0, unten-oben, r))

    def ring(self, min_r, max_r, oben, unten):
        aussen = self.zylinder(0, 0, oben, unten, max_r)
        innen = self.zylinder(0, 0, oben-1, unten+1, min_r)
        ring, _ = self.occ.cut([aussen], [innen])
        return ring[0]

    def pruefen(self, form):
        a = self.occ.getBoundingBox(*form)
        treffer = []
        for k, b in self.grenzen.items():
            if any(a[i] > b[i+3] or b[i] > a[i+3] for i in range(3)):
                continue
            schnitt, _ = self.occ.intersect([form], [k], removeObject=False, removeTool=False)
            if any(d == 3 and self.occ.getMass(d, t) > 1e-6 for d, t in schnitt):
                treffer.append(k[1])
            if schnitt:
                self.occ.remove(schnitt, recursive=True)
        self.occ.remove([form], recursive=True)
        return treffer

    def schwenken(self, x_von, x_bis, spiel=POSITIONSSPIEL, zugabe=0.):
        lo = hypot(x_von, SCHLITZ_Y) - spiel
        hi = hypot(x_bis, SCHLITZ_Y) + spiel
        for name, oben, unten, radius in (('Mutter', 0, MUTTER_H, MUTTER_R),
                                          ('Bolzenende', MUTTER_H, BOLZEN_H, BOLZEN_R)):
            ring = self.ring(lo-radius-zugabe, hi+radius+zugabe, oben, unten+zugabe)
            yield name, self.pruefen(ring)

    def werkzeug(self, winkel, werkzeug_r=9, ende=115):
        """Axialer Ansetzweg von unten bei fester Rolle und zylindrischer Werkzeughülle."""
        c, s = cos(radians(winkel)), sin(radians(winkel))
        for xp in (-SCHLITZ_AUSSEN, SCHLITZ_AUSSEN):
            for yp in (-SCHLITZ_Y, SCHLITZ_Y):
                x, y = c*xp - s*yp, s*xp + c*yp
                # Die Nuss muss auf dem ganzen Weg von unten passieren.
                yield (xp, yp), self.pruefen(self.zylinder(x, y, 0, ende, werkzeug_r))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('step_datei')
    args = parser.parse_args()
    gmsh.initialize()
    try:
        gmsh.option.setNumber('General.Terminal', 0)
        gmsh.model.add('anschluss-m1')
        cad = AnschlussCAD(args.step_datei)
        for titel, x0, x1, spiel, zugabe in (
            ('Gesamter Schlitz, 0,5 mm Positionsspiel', SCHLITZ_INNEN, SCHLITZ_AUSSEN, POSITIONSSPIEL, 0),
            ('Gesamter Schlitz, Positionsspiel und zusätzlich 0,5 mm Hüllzugabe',
             SCHLITZ_INNEN, SCHLITZ_AUSSEN, POSITIONSSPIEL, .5),
            ('Inneres Ende exakt', SCHLITZ_INNEN, SCHLITZ_INNEN, 0, 0),
            ('Äußeres Ende exakt', SCHLITZ_AUSSEN, SCHLITZ_AUSSEN, 0, 0),
            ('Äußeres Ende ±0,5 mm radial', SCHLITZ_AUSSEN, SCHLITZ_AUSSEN, .5, 0),
            ('Äußeres Ende ±0,5 mm radial, zusätzlich 0,5 mm Hüllzugabe',
             SCHLITZ_AUSSEN, SCHLITZ_AUSSEN, .5, .5),
        ):
            print(f'{titel}:', dict(cad.schwenken(x0, x1, spiel=spiel, zugabe=zugabe)))
        for winkel in (0, 180):
            for radius in (9, 9 + POSITIONSSPIEL):
                print(f'Werkzeug-Prüfhülle Ø{2*radius:g}, Rolle bei {winkel}°:',
                      dict(cad.werkzeug(winkel, werkzeug_r=radius)))
        for x, y in ((38.5, 0), (39.25, 0), (40, 0), (39.25, .5)):
            print(f'Mutterauflage bei x={x}, Querversatz={y}: {muttersitz(x, y):.2f} mm²')
    finally:
        gmsh.finalize()


if __name__ == '__main__':
    main()
