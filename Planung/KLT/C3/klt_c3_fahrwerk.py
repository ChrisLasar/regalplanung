#!/usr/bin/env python3
"""Vergleicht die C3-Grundrahmenfreiheit bei gerader Längsfahrt über D1."""

import argparse
from dataclasses import dataclass
from math import ceil, hypot, sqrt
from pathlib import Path

from Planung.KLT.C3.klt_c3_rahmen import BODEN_DICKE
from Planung.KLT.klt_uebersicht import (
    ABLAGEN, FAHRWERK_BAUHOEHE, FAHRWERK_RAD_D, FAHRWERK_RAHMEN_H as RAHMEN_H, GESAMTHOEHE, REGALE,
)

C3 = REGALE[0]
STUFE = 60  # mm, Aufmaß A5
LAUF = 250  # mm, bündiges Rampenprofil als Planungsannahme
RAND_X = 100  # Drehachsen ab den beiden schmalen Enden
RAND_Y = 100  # Drehachsen ab den beiden langen Seiten
SCHWENKRADIUS = 90  # reine Planungshülle, kein Produktmaß
AUSLADUNG = 25  # Abstand Radachse zu Drehachse, Lenkrollen längs ausgerichtet
AUFBAU_OBEN = GESAMTHOEHE - ABLAGEN[0]
RADSTAND = C3.breite - 2 * RAND_X
SPUR = C3.tiefe - 2 * RAND_Y


@dataclass(frozen=True)
class Variante:
    durchmesser: int
    bauhoehe: int

    @property
    def ablage(self):
        return self.bauhoehe + RAHMEN_H + BODEN_DICKE

    @property
    def gesamthoehe(self):
        return self.ablage + AUFBAU_OBEN


@dataclass(frozen=True)
class Lage:
    x: float
    z: float
    c: float
    s: float
    versatz: int

    def punkt(self, u, v):
        return (self.x + u * self.c - v * self.s,
                self.z + u * self.s + v * self.c)


VARIANTEN = (Variante(100, 125), Variante(125, 150))
STELLPLATZ_VARIANTE = Variante(FAHRWERK_RAD_D, FAHRWERK_BAUHOEHE)  # kein Rollenprodukt
STELLPLATZ_EINRUECKUNG = (340, 100)  # ab den schmalen Rahmenenden


def boden(x, lauf):
    return STUFE * max(0, min(1, (x + lauf) / lauf))


def radmitte(x, r, lauf):
    """Höchste berührende Lage des Rads über drei geraden Bodenstücken."""
    hoehen = []
    for a, b, m in ((float('-inf'), -lauf, 0), (-lauf, 0, STUFE / lauf), (0, float('inf'), 0)):
        kontakt = min(b, max(a, x + r * m / hypot(1, m)))
        if abs(kontakt - x) <= r:
            hoehen.append(boden(kontakt, lauf) + sqrt(r * r - (kontakt - x)**2))
    return max(hoehen)


def pose(x, r, lauf, versatz, radstand):
    z = radmitte(x, r, lauf)
    lo, hi = sqrt(radstand**2 - STUFE**2), radstand
    for _ in range(25):
        dx = (lo + hi) / 2
        dz = radmitte(x + dx, r, lauf) - z
        if hypot(dx, dz) < radstand:
            lo = dx
        else:
            hi = dx
    return Lage(x, z, dx / radstand, dz / radstand, versatz)


def abstand(lage, lauf, u0, u1, v):
    x0, z0 = lage.punkt(u0, v)
    x1, z1 = lage.punkt(u1, v)
    for x in (-lauf, 0):
        if x0 < x < x1:
            z = z0 + (z1 - z0) * (x - x0) / (x1 - x0)
            yield z - boden(x, lauf), (x, z)
    yield z0 - boden(x0, lauf), (x0, z0)
    yield z1 - boden(x1, lauf), (x1, z1)


def grenzen(lage, einrueckung=RAND_X):
    links = -einrueckung - lage.versatz
    return links, links + C3.breite


def vergleich(variante, lauf=LAUF, schritt=1, einrueckung=(RAND_X, RAND_X), ausladung=AUSLADUNG):
    r = variante.durchmesser / 2
    radstand = C3.breite - sum(einrueckung)
    start = -lauf - radstand - max(einrueckung) - ausladung - r
    ende = max(einrueckung) + ausladung + r
    min_unten, max_oben = float('inf'), 0
    for tal in sorted(set(einrueckung)):
        for versatz in (-ausladung, ausladung):
            for i in range(ceil((ende - start) / schritt) + 1):
                lage = pose(start + i * schritt, r, lauf, versatz, radstand)
                u0, u1 = grenzen(lage, tal)
                frei, punkt = min(abstand(lage, lauf, u0, u1, variante.bauhoehe - r))
                if frei < min_unten:
                    min_unten, engste_lage, engster_punkt = frei, lage, punkt
                max_oben = max(max_oben, lage.punkt(u1, variante.gesamthoehe - r)[1] - STUFE)
    return min_unten, max_oben, engste_lage, engster_punkt


# Anbieter-CAD 510.231, siehe KLT-C3-Rollenvergleich.md.
INTER_RAD_D = 75
INTER_RAD_B = 50
INTER_AUSLADUNG = 17.5

# Umschließende CAD-Quader für 510.231, auf ganze mm nach außen gerundet.
# (x_min, x_max, z_min) ab Lenkachse und Radaufstand auf ebener Fläche.
# Nur eine Pedalstellung; Zuordnung der STEP-Körper im Rollenvergleich.
INTER_ROLLEN_KONTUREN = {
    'Gabel': (-44, 51, 21),
    'Achsbefestigung': (-2, 37, 18),
    'Bremsmechanik': (6, 75, 26),
    'Pedal': (48, 97, 53),
    'Platte/Drehkranz': (-53, 53, 83),
}


def inter_rollen_unterkanten(lauf, schritt=.25, *, konturen=INTER_ROLLEN_KONTUREN,
                             einrueckung=STELLPLATZ_EINRUECKUNG):
    """Untere Abstandsschranken der Quader für gerade Fahrt in beiden Richtungen."""
    r, ausladung = INTER_RAD_D / 2, INTER_AUSLADUNG
    radstand = C3.breite - sum(einrueckung)
    rand = max(abs(u) for u0, u1, _ in konturen.values() for u in (u0, u1))
    puffer = max(150, rand + INTER_AUSLADUNG + r)
    start, ende = -lauf - radstand - puffer, puffer
    minimum = dict.fromkeys(konturen, float('inf'))
    for i in range(ceil((ende - start) / schritt) + 1):
        lage = pose(start + i * schritt, r, lauf, 0, radstand)
        for name, (u0, u1, z) in konturen.items():
            for a, b in ((u0 - ausladung, u1 - ausladung), (ausladung - u1, ausladung - u0)):
                for offset in (0, radstand):
                    frei, _ = min(abstand(lage, lauf, offset + a, offset + b, z - r))
                    minimum[name] = min(minimum[name], frei)
    return minimum


def zeichnung(ergebnis):
    variante = VARIANTEN[0]
    frei, _, lage, (px, pz) = ergebnis
    r = variante.durchmesser / 2
    u0, u1 = grenzen(lage)
    s = .46
    ax, az = 280, 565

    def punkt(x, z):
        return f'{ax + s*x:.2f},{az - s*z:.2f}'

    tief = variante.bauhoehe - r
    umriss = ' '.join(punkt(*lage.punkt(u, v)) for u, v in
                      ((u0, tief), (u1, tief), (u1, tief + RAHMEN_H + BODEN_DICKE),
                       (u0, tief + RAHMEN_H + BODEN_DICKE)))
    rad = []
    for u in (0, RADSTAND):
        cx, cy = punkt(*lage.punkt(u, 0)).split(',')
        rad.append(f'<circle cx="{cx}" cy="{cy}" r="{r*s}" class="rad"/>')
    axen = []
    for x in (RAND_X, C3.breite - RAND_X):
        for y in (RAND_Y, C3.tiefe - RAND_Y):
            cx, cy = 94 + x*s, 132 + y*s
            axen.append(f'<circle cx="{cx}" cy="{cy}" r="{SCHWENKRADIUS*s}" class="huelle"/>')
            axen.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="#3d5a72"/>')
    rad_svg, axen_svg = '\n  '.join(rad), '\n  '.join(axen)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="665" viewBox="0 0 1000 665" role="img" aria-labelledby="t d">
  <title id="t">C3 · Rollenanordnung und D1-Übergang</title>
  <desc id="d">Draufsicht mit vier geometrischen Rollen-Schwenkhüllen und Längsansicht am kritischen Übergang der D1-Rampe. Kein Rollenprodukt ausgewählt.</desc>
  <style>
    text {{font:15px sans-serif;fill:#17212b}} .title {{font:bold 24px sans-serif}}
    .head {{font:bold 17px sans-serif}} .note {{font:14px sans-serif;fill:#42505d}}
    .huelle {{fill:#e4eff6;stroke:#3d5a72;stroke-dasharray:5 3}}
    .rad {{fill:#dce5eb;stroke:#3d5a72;stroke-width:1.3}}
    .holz {{fill:#f2d2a2;stroke:#815728;stroke-width:1.3}}
    .linie {{fill:none;stroke:#536578;stroke-width:1.3}}
    .frei {{stroke:#9a4a00;stroke-width:2.5}}
  </style>
  <rect width="1000" height="665" fill="white"/>
  <text x="30" y="38" class="title">C3 · Rollenanordnung und D1-Übergang</text>
  <text x="30" y="65" class="note">Geometrischer Vergleich · Maße in mm · kein Rollenprodukt ausgewählt</text>
  <text x="30" y="104" class="head">Draufsicht · Fahrt mit dem schmalen Ende voraus</text>
  <rect x="94" y="132" width="{C3.breite*s:.2f}" height="{C3.tiefe*s:.2f}" class="holz"/>
  {axen_svg}
  <path d="M {94 + RAND_X*s:.2f} 230 H {94 + (C3.breite-RAND_X)*s:.2f}" class="linie"/>
  <text x="388" y="220" text-anchor="middle">{RADSTAND} zwischen den Lenkachsen längs</text>
  <text x="710" y="155">{C3.breite} × {C3.tiefe} Grundriss</text>
  <text x="710" y="182">{SPUR} zwischen den Lenkachsen quer</text>
  <text x="710" y="209">Drehachsen je {RAND_X} vom Rand</text>
  <text x="710" y="236">Schwenkhülle: Radius {SCHWENKRADIUS}</text>
  <text x="710" y="263" class="note">Kreismitte: Drehachse der Rolle.</text>
  <text x="710" y="290" class="note">Lochbilder und Radspuren sind offen.</text>
  <text x="30" y="378" class="head">Seitenansicht · kleinster Rahmenabstand am oberen Rampenknick</text>
  <polyline points="{punkt(-500, 0)} {punkt(-LAUF, 0)} {punkt(0, STUFE)} {punkt(1480, STUFE)}" class="linie"/>
  {rad_svg}
  <polygon points="{umriss}" class="holz"/>
  <line x1="{ax+s*px:.2f}" y1="{az-s*pz:.2f}" x2="{ax+s*px:.2f}" y2="{az-s*boden(px, LAUF):.2f}" class="frei"/>
  <text x="300" y="509">{frei:.0f} Freiraum zum Grundrahmen</text>
  <text x="300" y="530" class="note">Gabel und Bremse nicht geprüft</text>
  <text x="52" y="592" class="note">Waschküche</text>
  <text x="303" y="592" text-anchor="middle" class="note">{LAUF} waagerecht · {STUFE} Höhenwechsel</text>
  <text x="800" y="565" class="note">Flur</text>
  <text x="30" y="634" class="note">Gezeigt: Rad Ø {variante.durchmesser} · {variante.bauhoehe} Rollenbauhöhe · {RAHMEN_H} Grundrahmen + {BODEN_DICKE} Ablageplatte · Maßstab wie Draufsicht.</text>
</svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    ausgabe = parser.add_mutually_exclusive_group()
    ausgabe.add_argument('--delta', action='store_true', help='Rechnet den TENTE-Vergleich ohne Gabel und Bremse.')
    ausgabe.add_argument('--inter-rollen', action='store_true',
                         help='Rechnet die Inter-Rollen 510.231 mit abgesenkter Aufnahme.')
    ausgabe.add_argument('--svg', action='store_true', help='Erzeugt die Zeichnung.')
    ausgabe.add_argument('--check', action='store_true', help='Prüft, ob die Zeichnung aktuell ist.')
    args = parser.parse_args()
    if args.delta:
        # TENTE 3642ITP125P63 f.d-lock, Datenblatt im C3-Rollenvergleich.
        v = Variante(125, 178)
        for lauf in (LAUF, 200):
            frei, oben, *_ = vergleich(v, lauf=lauf, schritt=.25,
                                       einrueckung=STELLPLATZ_EINRUECKUNG, ausladung=55)
            print(f'Lauf {lauf} mm: Rahmenfreiheit {frei:.1f} mm; '
                  f'Hüllhöhe über oberem Boden {oben:.1f} mm')
        return
    if args.inter_rollen:
        # 105 mm Produktbauhöhe plus 70 mm Absenkung der Montagefläche.
        for lauf in (LAUF, 200):
            frei, oben, *_ = vergleich(Variante(75, 175), lauf=lauf, schritt=.25,
                                       einrueckung=STELLPLATZ_EINRUECKUNG, ausladung=17.5)
            # Konservative Unterkante über die ganze Rahmenlänge auf Höhe der Rollenplatte.
            aufnahme, *_ = vergleich(Variante(75, 105), lauf=lauf, schritt=.25,
                                     einrueckung=STELLPLATZ_EINRUECKUNG, ausladung=17.5)
            print(f'Lauf {lauf} mm: Rahmenfreiheit {frei:.1f} mm; '
                  f'Vergleichsebene Aufnahme {aufnahme:.1f} mm; '
                  f'Hüllhöhe über oberem Boden {oben:.1f} mm')
            for name, frei in inter_rollen_unterkanten(lauf).items():
                print(f'  CAD-Quader {name}: {frei:.1f} mm')
        return
    for i, v in enumerate(VARIANTEN):
        nominal = vergleich(v)
        kuerzer = vergleich(v, lauf=200)
        print(f'Ø {v.durchmesser} / Bauhöhe {v.bauhoehe}: Ablage {v.ablage}, '
              f'Regal {v.gesamthoehe}, Rahmenfreiheit {nominal[0]:.1f} / {kuerzer[0]:.1f} '
              f'(Lauf 250 / 200), Hüllhöhe über oberem Boden {nominal[1]:.1f} / {kuerzer[1]:.1f} mm')
        if i == 0 and (args.svg or args.check):
            ziel = Path(__file__).with_name('KLT-C3-Fahrwerk.svg')
            svg = zeichnung(nominal)
            if args.svg:
                ziel.write_text(svg, encoding='utf-8')
            elif not ziel.is_file() or ziel.read_text(encoding='utf-8') != svg:
                parser.exit(1, f'{ziel.name} neu erzeugen (--svg).\n')
    v = STELLPLATZ_VARIANTE
    a = vergleich(v, einrueckung=STELLPLATZ_EINRUECKUNG)
    b = vergleich(v, lauf=200, einrueckung=STELLPLATZ_EINRUECKUNG)
    print(f'Stellplatzvergleich Ø {v.durchmesser} / Bauhöhe {v.bauhoehe}: Ablage {v.ablage}, '
          f'Regal {v.gesamthoehe}, Rahmenfreiheit {a[0]:.1f} / {b[0]:.1f} '
          f'(Lauf 250 / 200), Hüllhöhe über oberem Boden {a[1]:.1f} / {b[1]:.1f} mm')


if __name__ == '__main__':
    main()
