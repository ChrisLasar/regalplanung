#!/usr/bin/env python3
"""Horizontale Hülle von Produkt-CAD messen (STEP in mm, z-Achse senkrecht)."""

from argparse import ArgumentParser
from math import cos, hypot, isfinite, radians, sin

import gmsh


def huelle(datei, platte):
    gmsh.initialize()
    try:
        gmsh.option.setNumber('General.Terminal', 0)
        gmsh.model.add('rolle')
        gmsh.model.occ.importShapes(datei)
        gmsh.model.occ.synchronize()
        koerper = gmsh.model.getEntities(3)
        if (3, platte) not in koerper:
            raise ValueError('Befestigungsplatte ist kein Körper in dieser Datei.')
        # Voraussetzung: Die Lenkachse liegt in der Mitte der symmetrischen Platte.
        x0, y0, _ = gmsh.model.occ.getCenterOfMass(3, platte)
        untergrenze = obergrenze = 0.0
        for dim, tag in koerper:
            if tag == platte:
                continue
            xa, ya, _, xb, yb, _ = gmsh.model.getBoundingBox(dim, tag)
            obergrenze = max(obergrenze, hypot(max(abs(xa-x0), abs(xb-x0)),
                                             max(abs(ya-y0), abs(yb-y0))))
            for _, punkt in gmsh.model.getBoundary([(dim, tag)], oriented=False, recursive=True):
                x, y, _ = gmsh.model.getValue(0, punkt, [])
                untergrenze = max(untergrenze, hypot(x-x0, y-y0))
        return (x0, y0), untergrenze, obergrenze
    finally:
        gmsh.finalize()


def radradius_im_querschnitt(datei, rad, halbbreite):
    """Tastet die Rotationsflächen eines Rads mit Achse in y-Richtung ab."""
    gmsh.initialize()
    try:
        gmsh.option.setNumber('General.Terminal', 0)
        gmsh.model.add('rollenprofil')
        gmsh.model.occ.importShapes(datei)
        gmsh.model.occ.synchronize()
        xc, yc, zc = gmsh.model.occ.getCenterOfMass(3, rad)
        werte = {}
        for abstand in (0, -halbbreite, halbbreite):
            radien = []
            for _, f in gmsh.model.getBoundary([(3, rad)], oriented=False):
                if gmsh.model.getType(2, f) not in ('Cylinder', 'Cone', 'Torus', 'Surface of Revolution'):
                    continue
                lo, hi = gmsh.model.getParametrizationBounds(2, f)
                for i in (0, 1):
                    def punkt(u):
                        q = [(l + h) / 2 for l, h in zip(lo, hi)]
                        q[i] = u
                        return gmsh.model.getValue(2, f, q)

                    for j in range(32):
                        a = lo[i] + (hi[i] - lo[i]) * j / 32
                        b = lo[i] + (hi[i] - lo[i]) * (j + 1) / 32
                        ya, yb = punkt(a)[1] - yc - abstand, punkt(b)[1] - yc - abstand
                        if ya * yb > 0:
                            continue
                        for _ in range(28):
                            m = (a + b) / 2
                            ym = punkt(m)[1] - yc - abstand
                            if ya * ym <= 0:
                                b = m
                            else:
                                a, ya = m, ym
                        x, _, z = punkt((a + b) / 2)
                        radien.append(hypot(x - xc, z - zc))
            if not radien:
                raise ValueError('Kein Rotationsprofil für den angegebenen Abstand gefunden.')
            werte[abstand] = max(radien)
        return werte
    finally:
        gmsh.finalize()


def anschlusskollision(datei, platte, z_unterseite, lochabstand, radius, hoehe):
    """Prüft den 360°-Schwenkraum gegen die zylindrische Hülle einer Mutter."""
    gmsh.initialize()
    try:
        gmsh.option.setNumber('General.Terminal', 0)
        gmsh.model.add('anschluss')
        occ = gmsh.model.occ
        occ.importShapes(datei)
        occ.synchronize()
        koerper = gmsh.model.getEntities(3)
        x, y, _ = occ.getCenterOfMass(3, platte)
        # Im mitdrehenden System überstreicht die Schraubenhülle einen Ringspalt.
        z = z_unterseite - hoehe
        aussen = occ.addCylinder(x, y, z, 0, 0, hoehe, lochabstand + radius)
        innen = occ.addCylinder(x, y, z - 1, 0, 0, hoehe + 2, lochabstand - radius)
        ring, _ = occ.cut([(3, aussen)], [(3, innen)])
        treffer = []
        for dim, tag in koerper:
            if tag == platte:
                continue
            schnitt, _ = occ.intersect(ring, [(dim, tag)], removeObject=False, removeTool=False)
            volumen = sum(occ.getMass(d, t) for d, t in schnitt if d == 3)
            if volumen > 1e-6:
                treffer.append(tag)
            # OCC kann einen vollständig enthaltenen Eingabekörper als Schnitt zurückgeben.
            neu = [k for k in schnitt if k not in koerper and k not in ring]
            if neu:
                occ.remove(neu, recursive=True)
        return treffer
    finally:
        gmsh.finalize()


def werkzeugzugang(datei, platte, z_unterseite, dx, dy, freilaenge, schaft_d,
                   futter_d, tiefe, winkel, winkelreserve):
    """Senkrechter Einlauf: Schraubenraster relativ zur festen Platte in STEP-Achsen.

    Positive Winkel drehen das Rad um +z. Für die Schnittprüfung drehen die
    Werkzeugachsen stattdessen negativ im feststehenden STEP. Die aufgeweitete
    Hülle ist konservativ für alle Winkel innerhalb der Prüfreserve.
    """
    gmsh.initialize()
    try:
        gmsh.option.setNumber('General.Terminal', 0)
        gmsh.model.add('werkzeug')
        occ = gmsh.model.occ
        occ.importShapes(datei)
        occ.synchronize()
        koerper = {k: gmsh.model.getBoundingBox(*k) for k in gmsh.model.getEntities(3)}
        fest = {(3, platte): koerper[3, platte]}
        beweglich = {k: bb for k, bb in koerper.items() if k not in fest}
        x0, y0, _ = occ.getCenterOfMass(3, platte)
        aufweitung = 2*hypot(dx, dy)*sin(radians(winkelreserve)/2)
        segmente = ((0, freilaenge, schaft_d/2), (freilaenge, tiefe, futter_d/2))
        ergebnis = {}
        for grad in winkel:
            c, s = cos(radians(grad)), sin(radians(grad))
            ergebnis[grad] = {}
            for dxs, dys in ((dx, dy), (dx, -dy), (-dx, dy), (-dx, -dy)):
                x, y = x0+c*dxs+s*dys, y0-s*dxs+c*dys
                treffer = set()
                # Die Platte selbst bleibt fest: keine Drehung relativ zum Werkzeugraster.
                for xx, yy, plus, bauteile in ((x, y, aufweitung, beweglich),
                                               (x0+dxs, y0+dys, 0, fest)):
                    for start, ende, radius in segmente:
                        r = radius+plus
                        z0, z1 = z_unterseite-ende, z_unterseite-start
                        h = (xx-r, yy-r, z0, xx+r, yy+r, z1)
                        kandidaten = [k for k, bb in bauteile.items() if
                                      all(h[i+3] >= bb[i] and bb[i+3] >= h[i] for i in range(3))]
                        if not kandidaten:
                            continue
                        zylinder = (3, occ.addCylinder(xx, yy, z0, 0, 0, z1-z0, r))
                        for k in kandidaten:
                            schnitt, _ = occ.intersect([zylinder], [k], removeObject=False, removeTool=False)
                            if sum(occ.getMass(d, t) for d, t in schnitt if d == 3) > 1e-6:
                                treffer.add(k[1])
                            neu = [teil for teil in schnitt if teil not in koerper and teil != zylinder]
                            if neu:
                                occ.remove(neu, recursive=True)
                        occ.remove([zylinder], recursive=True)
                ergebnis[grad][dxs, dys] = sorted(treffer)
        return ergebnis
    finally:
        gmsh.finalize()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('step_datei')
    parser.add_argument('--platte', type=int, required=True, help='Tag der festen, symmetrischen Montageplatte')
    parser.add_argument('--rad', type=int, help='Tag des rotationssymmetrischen Rads für die Profilprüfung')
    parser.add_argument('--halbbreite', type=float, default=24, help='Abstand zur Radmitte in mm für die Profilprüfung')
    parser.add_argument('--anschluss', type=float, nargs=4,
                        metavar=('Z_UNTERSEITE', 'LOCHABSTAND', 'RADIUS', 'HOEHE'),
                        help='Freiraumprüfung in mm: Abstand des Lochs zur Lenkachse und Maße der Schraubenhülle')
    parser.add_argument('--werkzeug', type=float, nargs=7,
                        metavar=('Z_UNTERSEITE', 'DX', 'DY', 'FREILÄNGE', 'SCHAFT_Ø', 'FUTTER_Ø', 'TIEFE'),
                        help='Senkrechter Werkzeugeinlauf in mm; Tiefen ab Plattenunterseite')
    parser.add_argument('--schwenkwinkel', type=float, nargs='+', default=(0, 90, 180, 270),
                        help='Zu prüfende Drehstellungen des Rads in Grad um +z (STEP-Bezug)')
    parser.add_argument('--winkelreserve', type=float, default=0,
                        help='Symmetrischer Winkelbereich je Prüfstellung, konservativ radial aufgeweitet')
    args = parser.parse_args()
    if args.werkzeug:
        _, dx, dy, frei, schaft, futter, tiefe = args.werkzeug
        if not (all(isfinite(w) for w in (*args.werkzeug, *args.schwenkwinkel)) and
                dx > 0 and dy > 0 and 0 < frei < tiefe and 0 < schaft <= futter and
                0 <= args.winkelreserve <= 180):
            parser.error('Positive Lochachsenabstände und Werkzeugmaße nötig; '
                         'Freilänge < Tiefe, Schaft-Ø ≤ Futter-Ø und Winkelreserve zwischen 0° und 180°.')
    if args.anschluss:
        _, lochabstand, radius, hoehe = args.anschluss
        if not (lochabstand > radius > 0 and hoehe > 0):
            parser.error('Abstand zur Lenkachse muss größer als der positive Hüllradius sein; Höhe muss positiv sein.')
    if args.halbbreite <= 0:
        parser.error('Die halbe Prüfbreite muss positiv sein.')
    achse, unten, oben = huelle(args.step_datei, args.platte)
    print(f'Lenkachse x={achse[0]:.3f} mm, y={achse[1]:.3f} mm')
    print(f'Horizontaler Schwenkradius im CAD-Zustand: mindestens {unten:.2f} mm, höchstens {oben:.2f} mm.')
    print('Untere Grenze: tatsächliche Modellpunkte; obere Grenze: umschließende Quader je Körper.')
    if args.rad is not None:
        werte = radradius_im_querschnitt(args.step_datei, args.rad, args.halbbreite)
        print(f'CAD-Radius mittig: {werte[0]:.2f} mm. Bei ±{args.halbbreite:g} mm: '
              f'{werte[-args.halbbreite]:.2f} / {werte[args.halbbreite]:.2f} mm.')
        print(f'Maximale Absenkung im idealisierten Querschnitt: {werte[0] - min(werte.values()):.2f} mm.')
    if args.anschluss:
        treffer = anschlusskollision(args.step_datei, args.platte, *args.anschluss)
        print(f'Schnitt mit der 360°-Anschlusshülle: Körper {treffer}' if treffer else
              'Kein Volumenschnitt mit der 360°-Anschlusshülle im CAD.')
    if args.werkzeug:
        lagen = werkzeugzugang(args.step_datei, args.platte, *args.werkzeug,
                               args.schwenkwinkel, args.winkelreserve)
        for grad, loecher in lagen.items():
            zeilen = ', '.join(f'({x:+g},{y:+g}): {treffer or "frei"}' for (x, y), treffer in loecher.items())
            print(f'Werkzeug bei {grad:g}° ± {args.winkelreserve:g}°: {zeilen}')
