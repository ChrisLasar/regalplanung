#!/usr/bin/env python3
"""Zeichnet den rollenden C3-Grundrahmen und prüft die nominale Gitterspur."""

import argparse
from math import hypot, sqrt
from pathlib import Path

from klt_c3_anschluesse import (
    ABSENKUNG, HOLM as SPUR_HOLZ, H_ROHR, KOPF, QUER as QUER_HOLZ, R_CAD,
    ROLLENHOEHE, SOHLE, X_ACHSE, bericht, detailzeichnung, freigang,
)
from klt_c3_fahrwerk import RAND_Y, RAHMEN_H, STELLPLATZ_EINRUECKUNG, STELLPLATZ_VARIANTE
from klt_c3_holzaufnahme import (
    ABSATZ, EINLASS, EINRUECKUNG, HOLM, SCHRAUBEN_X, SCHRAUBEN_Y, STOSS_Y, STOSS_Z,
    auflager, bericht as holzbericht, geometrie,
)
from klt_c3_kaufanschluesse import pruefen as kaufbericht, zeichnung as kaufzeichnung
from klt_c3_zuschnitt import (befestigerzeichnung, pruefen as zuschnittbericht, spurzeichnung,
                              stosszeichnung as zuschnittstosszeichnung, unterwinkelzeichnung,
                              zeichnung as zuschnittzeichnung)
from klt_uebersicht import REGALE, RUECKPFOSTEN_VERSATZ

C3 = REGALE[0]
STELL_X, STELL_Y = 580, 750  # rechte Vorderkante ab P0
GITTER = (1500, 1000)  # G04/R05: Breite und Tiefe
OEFFNUNGEN = ((390, 540), (270, 370))  # x-Bänder P1 und P2
SPALTE = (5, 33, 33 * sqrt(2))  # C3-Fugenmaximum, G01, idealisierte Maschendiagonale
X_R = STELL_X + STELLPLATZ_EINRUECKUNG[0]
X_L = STELL_X + C3.breite - STELLPLATZ_EINRUECKUNG[1]
Y_V, Y_H = STELL_Y + RAND_Y, STELL_Y + C3.tiefe - RAND_Y
assert (X_R, X_L) == X_ACHSE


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
            elemente.append(rechteck(u - SOHLE[0]/2, v - SOHLE[1]/2, *SOHLE[:2], 'aufnahme'))
            u0 = u + KOPF[0] if u < C3.breite/2 else u - KOPF[1]
            elemente.append(rechteck(u0, v - KOPF[2]/2, KOPF[1]-KOPF[0], KOPF[2], 'kopfplatte'))
            elemente.append(f'<circle cx="{x(u):.2f}" cy="{y(v):.2f}" r="{s*R_CAD:.2f}" class="schwenk"/>')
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
    .aufnahme {{fill:#c5d8e4;stroke:#426779}} .kopfplatte {{fill:none;stroke:#426779;stroke-dasharray:2 2}}
  </style>
  <rect width="1020" height="660" fill="white"/>
  <text x="28" y="39" class="titel">C3 · Grundrahmen auf vier Rollen</text>
  <text x="28" y="66" class="note">Verworfener Stahlvergleich · nicht bauen · aktuelle Holzvariante in eigener Skizze</text>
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
  <text x="29" y="453" class="note">Braun: Holz · blau: Ablagekontur und Stahlaufnahme · grün: R {R_CAD} (eine CAD-Pedalstellung)</text>
  <text x="29" y="489" class="kopf">Höhen am Rohr · schematischer Ausschnitt</text>
  <rect x="45" y="528" width="470" height="24" class="quer"/>
  <rect x="45" y="517" width="470" height="11" fill="#dceaf1" stroke="#426779"/>
  <path d="M45 630H515" class="linie"/>
  <circle cx="377" cy="615" r="15" fill="#e3eef4" stroke="#426779"/>
  <rect x="369" y="552" width="16" height="27" class="aufnahme"/>
  <rect x="353" y="579" width="48" height="4" class="aufnahme"/>
  <path d="M370 583H384L383 615H373Z" fill="#91beba" stroke="#235d5c"/>
  <rect x="188" y="563" width="48" height="67" rx="7" fill="#fac299" stroke="#a24715"/>
  <path d="M239 552H264V563H239" class="linie"/>
  <text x="274" y="565" class="note">{freigang()[0]:g} nominal</text>
  <text x="541" y="526">253 · Ablageoberkante als Vergleich</text>
  <text x="541" y="552">175 · Holzunterkante als Ziel / {H_ROHR} · Rohrhöhe</text>
  <text x="541" y="578">{ROLLENHOEHE} · Montagefläche lokal um {ABSENKUNG} abgesenkt</text>
  <text x="541" y="604" class="note">Stahlaufnahme seitlich neben dem Rohr; Details im Anschlussblatt.</text>
</svg>
'''


def holz_zeichnung():
    """Plan und Schnitte der Holzvariante; Bohrbilder sind Prüfgeometrie."""
    laenge, tiefe, _ = ABSATZ
    rechts, links = EINRUECKUNG
    achsen = (rechts, C3.breite - links)
    x0, y0, s = 75, 204, .65
    x = lambda u: x0 + s*u
    y = lambda v: y0 + s*v
    teile = []
    schrauben = []

    def rechteck(u, v, breite, tief, klasse):
        return f'<rect x="{x(u)}" y="{y(v)}" width="{s*breite}" height="{s*tief}" class="{klasse}"/>'

    for u in (0, C3.breite-HOLM):
        teile.append(rechteck(u, 0, HOLM, C3.tiefe-RUECKPFOSTEN_VERSATZ, 'holm'))
    for v0, v1 in auflager():
        teile.append(rechteck(HOLM, v0, C3.breite-2*HOLM, v1-v0, 'holm'))
        for u in (HOLM-EINLASS, C3.breite-HOLM):
            schrauben.append(rechteck(u, v0, EINLASS, v1-v0, 'rahmen'))
        for v in (v0+tiefe/2-STOSS_Y, v0+tiefe/2, v0+tiefe/2+STOSS_Y):
            schrauben.append(f'<path d="M{x(0)} {y(v)}H{x(160)} M{x(C3.breite)} {y(v)}H{x(C3.breite-160)}" class="stoss"/>')
    for u in achsen:
        for v in (RAND_Y, C3.tiefe - RAND_Y):
            teile.append(f'<rect x="{x(u-laenge/2)}" y="{y(v-tiefe/2)}" width="{s*laenge}" height="{s*tiefe}" class="holz"/>')
            teile.append(f'<rect x="{x(u-42.5)}" y="{y(v-52.5)}" width="{s*85}" height="{s*105}" class="stahl"/>')
            for du in (-SCHRAUBEN_X, SCHRAUBEN_X):
                for dv in (-SCHRAUBEN_Y, SCHRAUBEN_Y):
                    teile.append(f'<circle cx="{x(u+du)}" cy="{y(v+dv)}" r="3" fill="white" stroke="#426779"/>')
    rohr, schacht, frei = geometrie(STELL_X)
    plan = '\n  '.join(teile + schrauben)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="990" height="895" viewBox="0 0 990 895" role="img" aria-labelledby="t">
  <title id="t">C3: Holzabsätze und Kaufrollen als Prüfoption</title>
  <style>
    text {{font:15px system-ui,sans-serif;fill:#17212b}} .titel {{font:bold 26px system-ui,sans-serif}}
    .kopf {{font:bold 18px system-ui,sans-serif}} .holz {{fill:#f5d9a8;stroke:#815728}}
    .stahl {{fill:#c5d8e4;stroke:#426779}} .rahmen {{fill:none;stroke:#526777;stroke-dasharray:5 4}}
    .holm {{fill:#f9ecd4;stroke:#815728}} .stoss {{fill:none;stroke:#6e4f84;stroke-dasharray:3 2}}
  </style>
  <rect width="990" height="895" fill="white"/>
  <text x="32" y="43" class="titel">C3 · Rollenaufnahme aus Holz und Kaufteilen</text>
  <text x="32" y="70">Nicht weiterverfolgt · ausgearbeitete Holzabsätze widersprechen der Zuschnittvorgabe · Maße in mm</text>
  <text x="32" y="124" class="kopf">Draufsicht · Grundrahmen, Montageplatten und Stoßschrauben</text>
  <text x="75" y="182">Rechte Rahmenkante</text>
  <text x="439" y="182">Bedienfront</text>
  <text x="777" y="182">Linke Rahmenkante</text>
  <rect x="{x0}" y="{y0}" width="{s*C3.breite}" height="{s*C3.tiefe}" class="rahmen"/>
  {plan}
  <text x="75" y="522">Rollenachsen: {achsen[0]} ab rechts / {links} ab links; je 100 ab Vorder- bzw. Hinterkante.</text>
  <text x="75" y="547">Holzabsatz: {laenge} quer × {tiefe} tief; Kaufplatte: 85 quer × 105 tief; 4 × M8, Achsen ±30 / ±38,5.</text>
  <text x="32" y="593" class="kopf">Schnitt über dem Rohr, schematisch · rechte Radspur</text>
  <path d="M75 616H416V668H328V640H75Z" class="holz"/>
  <rect x="343" y="668" width="58" height="5" class="stahl"/>
  <rect x="210" y="650" width="44" height="60" rx="7" fill="#fac299" stroke="#a24715"/>
  <path d="M365 673H379L378 695H366Z" class="stahl"/>
  <circle cx="372" cy="695" r="15" class="stahl"/>
  <path d="M75 710H440" stroke="#526777"/>
  <text x="470" y="624">z = 175 Holz im Rohrband · z = 150 Rohrkrone · {frei:g} nominal</text>
  <text x="470" y="654">z = 105 Rollenanlage · Höhe des örtlichen Absatzes: 70</text>
  <text x="470" y="684">Seitlich am rechten Absatz: {rohr:g} zum Rohr / {schacht:g} zum Schacht</text>
  <text x="32" y="763" class="kopf">Anschlussbezüge · Erläuterungen und offene Nachweise im Fachblatt</text>
  <text x="32" y="793">Rolle: M8 × 130 von unten; oben Unterlegscheibe Ø40 und Mutter in Holztasche Ø44, 20 tief.</text>
  <text x="32" y="820">Nicht übernommener Stoßvergleich: {EINLASS} tiefe Tasche, Zunge 30 hoch; y = ±{STOSS_Y}/0, z = {STOSS_Z}.</text>
  <text x="32" y="847">Weiterplanung von Stoß und Fuß auf separater Zeichnung „Kaufanschlüsse“.</text>
</svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Prüft, ob die Zeichnung aktuell ist.')
    args = parser.parse_args()
    print('Verworfener Stahlvergleich (nicht auf die Holzoption übertragen):')
    gitter_links = X_R + R_CAD
    gitter_rechts = X_R - R_CAD
    assert gitter_rechts > max(b for _, b in OEFFNUNGEN)
    assert gitter_links < GITTER[0] < X_L - R_CAD
    # In Parkstellung schneidet der R101-Schwenkkreis hinten rechts
    # die Kante y=1000; Radkontakt und Schwenkhülle getrennt betrachten.
    anteil, delta, abstand = parkvergleich()
    print(f'Gitterspur x={gitter_rechts} bis {gitter_links} mm; Parkrollen y={Y_V}/{Y_H} mm.')
    print(f'Mittige Last: rechts {anteil:.1%}; ohne vorn rechts: {delta:.0f} mm in x '
          f'bzw. {abstand:.1f} mm senkrecht außerhalb des Aufstandsdreiecks.')
    print('Absenkung Ø 125 mm: ' + ' / '.join(f'{spaltabsenkung(s, STELLPLATZ_VARIANTE.durchmesser):.2f}'
                                           for s in SPALTE) + ' mm.')
    print(f'Holm {C3.tiefe - RUECKPFOSTEN_VERSATZ} × {SPUR_HOLZ} × {RAHMEN_H}; '
          f'Querriegel {C3.breite - 2 * SPUR_HOLZ} × {QUER_HOLZ} × {RAHMEN_H} mm.')
    bericht()
    holzbericht(STELL_X)
    kaufbericht(STELL_X)
    zuschnittbericht(STELL_X, STELL_Y)
    for name, svg in (('Grundrahmen', zeichnung()), ('Grundrahmen-Anschluesse', detailzeichnung()),
                      ('Holzaufnahme-Prinzip', holz_zeichnung()), ('Kaufanschluesse-Prinzip', kaufzeichnung()),
                      ('Zuschnitt-Prinzip', zuschnittzeichnung(STELL_X)),
                      ('Zuschnitt-Spur', spurzeichnung(STELL_X, STELL_Y)),
                      ('Zuschnitt-Rollenbefestigung', befestigerzeichnung()),
                      ('Zuschnitt-Stoss', zuschnittstosszeichnung(STELL_X)),
                      ('Zuschnitt-Unterwinkel', unterwinkelzeichnung(STELL_X))):
        ziel = Path(__file__).with_name(f'KLT-C3-{name}.svg')
        if args.check:
            if not ziel.is_file() or ziel.read_text(encoding='utf-8') != svg:
                parser.exit(1, f'{ziel.name} neu erzeugen.\n')
        else:
            ziel.write_text(svg, encoding='utf-8')


if __name__ == '__main__':
    main()
