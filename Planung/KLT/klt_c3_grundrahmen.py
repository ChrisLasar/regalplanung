#!/usr/bin/env python3
"""Zeichnet den rollenden C3-Grundrahmen und prüft die nominale Gitterspur."""

import argparse
from math import hypot, sqrt
from pathlib import Path

from klt_c3_fahrwerk import RAND_Y, RAHMEN_H, SCHWENKRADIUS, STELLPLATZ_EINRUECKUNG, STELLPLATZ_VARIANTE
from klt_uebersicht import REGALE, RUECKPFOSTEN_VERSATZ

C3 = REGALE[0]
STELL_X, STELL_Y = 580, 750  # rechte Vorderkante ab P0
SPUR_HOLZ = 60  # Seitenholmbreite, quer zu seiner Länge
QUER_HOLZ = 80  # Querriegelbreite in Einschubrichtung
GITTER = (1500, 1000)  # G04/R05: Breite und Tiefe
OEFFNUNGEN = ((390, 540), (270, 370))  # x-Bänder P1 und P2
SPALTE = (5, 33, 33 * sqrt(2))  # C3-Fugenmaximum, G01, idealisierte Maschendiagonale
X_R = STELL_X + STELLPLATZ_EINRUECKUNG[0]
X_L = STELL_X + C3.breite - STELLPLATZ_EINRUECKUNG[1]
Y_V, Y_H = STELL_Y + RAND_Y, STELL_Y + C3.tiefe - RAND_Y


def parkvergleich():
    """Vergleich mit mittiger Last, Radaufstände idealisiert in den Drehachsen."""
    x_mitte = STELL_X + C3.breite / 2
    rechts_anteil = (X_L - x_mitte) / (X_L - X_R)
    # Aufstandsdreieck bei Ausfall vorne rechts: Diagonale hinten rechts/vorne links.
    x_diagonale = (X_L + X_R) / 2
    ausserhalb = (x_diagonale - x_mitte) * (Y_H - Y_V) / hypot(X_L - X_R, Y_H - Y_V)
    return rechts_anteil, x_diagonale - x_mitte, ausserhalb


def spaltabsenkung(spalt, durchmesser):
    r = durchmesser / 2
    return r - sqrt(r**2 - (spalt / 2)**2)


def zeichnung():
    s = .60
    x0, y0 = 860, 142

    def x(u):
        return x0 - s * u  # +x wie im Aufmaß nach links

    def y(v):
        return y0 + s * v  # +v als Planmaß nach vorn, unabhängig vom globalen y

    def rechteck(u, v, b, t, klasse):
        return f'<rect x="{x(u+b):.2f}" y="{y(v):.2f}" width="{s*b:.2f}" height="{s*t:.2f}" class="{klasse}"/>'

    elemente = []
    for u in (0, C3.breite - SPUR_HOLZ):
        elemente.append(rechteck(u, RUECKPFOSTEN_VERSATZ, SPUR_HOLZ,
                                 C3.tiefe - RUECKPFOSTEN_VERSATZ, 'holm'))
    for v in (RAND_Y, C3.tiefe - RAND_Y):
        elemente.append(rechteck(SPUR_HOLZ, v - QUER_HOLZ / 2,
                                 C3.breite - 2 * SPUR_HOLZ, QUER_HOLZ, 'quer'))
    for u in (STELLPLATZ_EINRUECKUNG[0], C3.breite - STELLPLATZ_EINRUECKUNG[1]):
        for v in (RAND_Y, C3.tiefe - RAND_Y):
            elemente.append(f'<circle cx="{x(u):.2f}" cy="{y(v):.2f}" r="{s*SCHWENKRADIUS:.2f}" class="schwenk"/>')
            elemente.append(f'<path d="M{x(u)-6:.2f} {y(v):.2f}h12m-6 -6v12" class="achse"/>')
    for u in (0, C3.breite - 30):
        for v in (RUECKPFOSTEN_VERSATZ, C3.tiefe - 45):
            elemente.append(rechteck(u, v, 30, 45, 'pfosten'))
    elemente.append(rechteck(30, 12, C3.lichte_breite, C3.lichte_tiefe, 'platte'))
    plan = '\n  '.join(elemente)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="660" viewBox="0 0 1020 660" role="img" aria-labelledby="t d">
  <title id="t">C3: rollender Grundrahmen</title>
  <desc id="d">Draufsicht mit zwei seitlichen Längsholmen, zwei Querriegeln unter den Rollen und den vier Pfosten. Die rechte Vorderrolle ist als kritische Parkauflage markiert. Darunter ein schematischer Schnitt über dem bodennahen Rohr.</desc>
  <style>
    text {{font:15px system-ui,sans-serif;fill:#17212b}} .titel {{font:bold 26px system-ui,sans-serif}}
    .kopf {{font:bold 18px system-ui,sans-serif}} .note {{font:14px system-ui,sans-serif;fill:#42505d}}
    .holm {{fill:#ecc693;stroke:#815728}} .quer {{fill:#f5d9a8;stroke:#815728}}
    .pfosten {{fill:#c29059;stroke:#69462b}} .platte {{fill:none;stroke:#426779;stroke-dasharray:5 4}}
    .schwenk {{fill:none;stroke:#268382;stroke-dasharray:4 3}} .achse {{stroke:#17555d;stroke-width:1.5}}
    .linie {{fill:none;stroke:#526777}}
  </style>
  <rect width="1020" height="660" fill="white"/>
  <text x="28" y="39" class="titel">C3 · Grundrahmen auf vier Rollen</text>
  <text x="28" y="66" class="note">Prüfentwurf · Nennmaße in mm · keine Bohrpunkte, keine Tragfähigkeitsfreigabe</text>
  <text x="28" y="110" class="kopf">Draufsicht · 1278 × 440 Außenhülle</text>
  {plan}
  <text x="470" y="135" text-anchor="middle" class="note">hinten</text>
  <text x="470" y="429" text-anchor="middle" class="note">Bedienfront</text>
  <text x="96" y="222" class="note">links: 100 bis Rollenachse</text>
  <text x="652" y="222" class="note">rechts: 340 bis Rollenachse</text>
  <text x="447" y="284" text-anchor="middle">838 zwischen Rollenachsen</text>
  <path d="M153 292H656" class="linie"/>
  <path d="M{x(STELLPLATZ_EINRUECKUNG[0]):.2f} {y(C3.tiefe - RAND_Y)+7:.2f}v21h46" class="linie"/>
  <text x="709" y="380" class="note">Vorn rechts: kritische Parkauflage</text>
  <text x="873" y="205" class="note">100 ab hinten</text>
  <text x="873" y="277" class="note">240 Achsabstand</text>
  <text x="873" y="349" class="note">100 ab vorn</text>
  <text x="29" y="453" class="note">Braun: Pfosten und Längsholme · hell: Querriegel · gestrichelt blau: Ablagekontur · grün: Schwenkhülle</text>
  <text x="29" y="489" class="kopf">Höhen am Rohr · schematischer Ausschnitt</text>
  <rect x="45" y="528" width="470" height="24" class="quer"/>
  <rect x="45" y="517" width="470" height="11" fill="#dceaf1" stroke="#426779"/>
  <path d="M45 630H515" class="linie"/>
  <circle cx="377" cy="591" r="39" fill="#e3eef4" stroke="#426779"/>
  <path d="M366 552H388V561H366Z" class="holm"/>
  <rect x="188" y="563" width="48" height="67" rx="7" fill="#fac299" stroke="#a24715"/>
  <path d="M239 552H264V563H239" class="linie"/>
  <text x="274" y="565" class="note">25 nominal</text>
  <text x="541" y="526">253 · Ablageoberkante als Vergleich</text>
  <text x="541" y="552">175 · Unterkante Grundrahmen als Ziel</text>
  <text x="541" y="578">150 · gemessene Rohrhöhe</text>
  <text x="541" y="604" class="note">Keine vorstehenden Verbinder im Rohrbereich.</text>
</svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Prüft, ob die Zeichnung aktuell ist.')
    args = parser.parse_args()
    gitter_links = X_R + SCHWENKRADIUS
    gitter_rechts = X_R - SCHWENKRADIUS
    assert gitter_rechts > max(b for _, b in OEFFNUNGEN)
    assert gitter_links < GITTER[0] < X_L - SCHWENKRADIUS
    assert Y_V + SCHWENKRADIUS < GITTER[1] <= Y_H - SCHWENKRADIUS
    anteil, delta, abstand = parkvergleich()
    print(f'Gitterspur x={gitter_rechts} bis {gitter_links} mm; Parkrollen y={Y_V}/{Y_H} mm.')
    print(f'Mittige Last: rechts {anteil:.1%}; ohne vorn rechts: {delta:.0f} mm in x '
          f'bzw. {abstand:.1f} mm senkrecht außerhalb des Aufstandsdreiecks.')
    print('Absenkung Ø 125 mm: ' + ' / '.join(f'{spaltabsenkung(s, STELLPLATZ_VARIANTE.durchmesser):.2f}'
                                           for s in SPALTE) + ' mm.')
    print(f'Holm {C3.tiefe - RUECKPFOSTEN_VERSATZ} × {SPUR_HOLZ} × {RAHMEN_H}; '
          f'Querriegel {C3.breite - 2 * SPUR_HOLZ} × {QUER_HOLZ} × {RAHMEN_H} mm.')
    ziel = Path(__file__).with_name('KLT-C3-Grundrahmen.svg')
    svg = zeichnung()
    if args.check:
        if not ziel.is_file() or ziel.read_text(encoding='utf-8') != svg:
            parser.exit(1, f'{ziel.name} neu erzeugen.\n')
    else:
        ziel.write_text(svg, encoding='utf-8')


if __name__ == '__main__':
    main()
