"""C3/#22: Direktverschraubung Kappa/Delta – Vergleich, keine Bau- oder Lastfreigabe."""

import argparse
from dataclasses import dataclass
from math import hypot, pi, sqrt
from pathlib import Path


@dataclass(frozen=True)
class Kandidat:
    name: str
    platte_x: float
    platte_y: float
    dom: float
    bauhoehe: float
    ausladung: float


KANDIDATEN = (
    Kandidat('Kappa', 135, 110, 111, 170, 48),
    Kandidat('Delta', 137, 105, 94, 178, 55),
)

# Öffentliche Plattenmaße: 105 × 80/75 mm Endzentren, Öffnung 11 mm.
X = 105 / 2
Y_INNEN = 75 / 2
Y_AUSSEN = 80 / 2
LOCH_D = 11
LANGLOCH_L = LOCH_D + (2 * Y_AUSSEN - 2 * Y_INNEN)
BOLZEN_D = 10
SPIEL = (LOCH_D - BOLZEN_D) / 2
SCHEIBE_D = 30  # DIN 436, quadratisch; für den Kraftvergleich einbeschriebener Kreis.
SCHEIBE_T = 3
KOPF_H = 6.4  # DIN 933 M10
MUTTER_H = 10  # DIN 985 M10
NUTZBAR_HOLZ_H = 60
ROHR_H = 150

# Projekt-Vergleichsfaktoren, keine bestätigte Bemessungssituation.
RHO_K = 350
FC90_K = 2.5
KMOD = .60
GAMMA_M = 1.30
FU_K = 800

LASTFAELLE = (
    ('Stand 90 kg + H', 1600, 160),
    ('Stand 150 kg, nur V', 2600, 0),
    ('Stand 150 kg + H', 2600, 160),
    ('Leer, statisch + H', 700, 160),
)


def plattenreserven(k):
    """Achsreserve für eine Ø30-Hülle; negative Werte bedeuten Überstand."""
    return {
        'innen_x': k.platte_x / 2 - (X + SCHEIBE_D / 2),
        'innen_y': k.platte_y / 2 - (Y_INNEN + SCHEIBE_D / 2),
        'aussen_x': k.platte_x / 2 - (X + SCHEIBE_D / 2),
        'aussen_y': k.platte_y / 2 - (Y_AUSSEN + SCHEIBE_D / 2),
        'spiel_x': k.platte_x / 2 - (X + SPIEL + SCHEIBE_D / 2),
        'spiel_y': k.platte_y / 2 - (Y_AUSSEN + SPIEL + SCHEIBE_D / 2),
    }


def domprojektion(k):
    """Kleinster radialer Abstand im gesamten nominellen Langloch-/Schaftspiel."""
    r_min = hypot(X - SPIEL, Y_INNEN - SPIEL)
    return r_min, r_min - (k.dom / 2 + SCHEIBE_D / 2)


def lastfall(k, vertikal, horizontal):
    """Vierergruppe wie im bisherigen C3-Vergleich, ohne Druck- oder Reibungsgutschrift."""
    moment = vertikal * k.ausladung + horizontal * k.bauhoehe
    beiwert = hypot(1 / (4 * X), 1 / (4 * Y_INNEN))
    zug = moment * beiwert
    schub = horizontal / 4 + horizontal * k.ausladung / (4 * hypot(X, Y_INNEN))
    return moment, zug, schub


def holzvergleich():
    fh0 = .082 * (1 - .01 * BOLZEN_D) * RHO_K
    fh90 = fh0 / (1.35 + .015 * BOLZEN_D)
    my = .3 * FU_K * BOLZEN_D ** 2.6
    lateral = {}
    for name, fh in (('parallel', fh0), ('quer', fh90)):
        duenn_a = .4 * fh * NUTZBAR_HOLZ_H * BOLZEN_D
        duenn_b = 1.15 * sqrt(2 * my * fh * BOLZEN_D)
        charakteristisch = min(duenn_a, duenn_b)  # Seileffekt nicht angesetzt.
        lateral[name] = charakteristisch, charakteristisch * KMOD / GAMMA_M
    # Nur die einbeschriebene Kreisfläche der quadratischen 30-mm-Scheibe.
    scheibenflaeche = pi * (SCHEIBE_D ** 2 - LOCH_D ** 2) / 4
    scheibe_rk = 3 * FC90_K * scheibenflaeche
    scheibe_rd = scheibe_rk * KMOD / GAMMA_M
    beiwert = hypot(1 / (4 * X), 1 / (4 * Y_INNEN))
    kontakflache = 2600 / (FC90_K * KMOD / GAMMA_M)
    return fh0, fh90, my, lateral, scheibenflaeche, scheibe_rk, scheibe_rd, scheibe_rd / beiwert, kontakflache


def holzrand():
    """Beanspruchter Rand in y am näheren Querträgerrand über den ganzen Verstellweg."""
    vorhanden = 80 - (Y_AUSSEN + SPIEL)
    erforderlich = max((2 + 2) * BOLZEN_D, 3 * BOLZEN_D)
    return vorhanden, erforderlich, 180 + erforderlich - vorhanden


def montage(k, platten_t=6, bolzen_l=90):
    """Kopf unten, Sicherungsmutter oben; platten_t und bolzen_l sind Rechenannahmen."""
    ueberstand = bolzen_l - (2 * SCHEIBE_T + NUTZBAR_HOLZ_H + platten_t + MUTTER_H)
    unten_z = k.bauhoehe - platten_t - SCHEIBE_T - KOPF_H
    oben_huelle = SCHEIBE_T + MUTTER_H + ueberstand
    return ueberstand, unten_z, oben_huelle, unten_z - ROHR_H


def bericht():
    assert LANGLOCH_L == 16 and SPIEL == .5
    print(f'Langloch aus öffentlichen Endzentren abgeleitet: {LANGLOCH_L:g} × {LOCH_D:g} mm; '
          f'M10-Schaftspiel je Richtung {SPIEL:g} mm.')
    for k in KANDIDATEN:
        r = plattenreserven(k)
        radial, dom = domprojektion(k)
        print(f'{k.name}: Scheibenreserve innen x/y {r["innen_x"]:g}/{r["innen_y"]:g} mm, '
              f'außen {r["aussen_x"]:g}/{r["aussen_y"]:g} mm, '
              f'mit vollem Schaftspiel {r["spiel_x"]:g}/{r["spiel_y"]:g} mm.')
        print(f'  Domprojektion ab R {radial:.2f} mm: Reserve {dom:+.2f} mm; '
              'Höhe der realen Kontur nicht öffentlich bemaßt.')
        for name, v, h in LASTFAELLE:
            m, zug, schub = lastfall(k, v, h)
            print(f'  {name}: M {m/1000:.2f} Nm, Zug je Schraube {zug:.0f} N, '
                  f'Schubhülle {schub:.0f} N.')
        p, unten, oben, rohr = montage(k)
        print(f'  Montagebeispiel t=6/L=90: Gewindeüberstand {p:g} mm, '
              f'Kopf unten z={unten:g} mm, obere Hülle {oben:g} mm, Rohrabstand {rohr:g} mm.')
    vorhanden, erforderlich, tiefe = holzrand()
    print(f'Holzrand am näheren Rand über den Verstellweg: {vorhanden:g} / ≥{erforderlich:g} mm; '
          f'Nötige Tiefe des Querträgers für nominelle Einhaltung {tiefe:g} mm (ganzzahlig aufrunden).')
    print(f'Scheibenrand auf dem Holz: {80 - (Y_AUSSEN + SPIEL) - SCHEIBE_D/2:g} mm innen der Kante; '
          'beanstandet ist der Achsabstand, nicht ein Scheibenüberstand.')
    werte = holzvergleich()
    scheibe_rd, moment_grenze, kontakt = werte[6:9]
    max_zug = max(lastfall(k, 2600, 160)[1] for k in KANDIDATEN)
    print(f'Isolierter Holzscheiben-Vergleich: Rd {scheibe_rd:.0f} N, '
          f'Momentenäquivalent {moment_grenze/1000:.1f} Nm; größter Prüfzug {max_zug:.0f} N.')
    print(f'Erforderliche effektive Kontaktfläche bei 2,6 kN im selben Faktoransatz: {kontakt:.0f} mm²; '
          'Verteilung und Spitzendruck offen.')


def validieren():
    """Prüft kritische Rechenwerte und geometrische Grenzen."""
    assert LANGLOCH_L == 16 and SPIEL == .5
    assert plattenreserven(KANDIDATEN[0])['spiel_x'] == -.5
    assert plattenreserven(KANDIDATEN[0])['spiel_y'] == -.5
    assert plattenreserven(KANDIDATEN[1])['spiel_y'] == -3
    vorhanden, erforderlich, _ = holzrand()
    assert vorhanden == 39.5 and erforderlich == 40 and vorhanden < erforderlich
    assert 80 - (Y_AUSSEN + SPIEL) - SCHEIBE_D / 2 == 24.5
    scheibe_rd = holzvergleich()[6]
    max_zug = max(lastfall(k, 2600, 160)[1] for k in KANDIDATEN)
    assert abs(max_zug - 1404.8826064690188) < .001
    assert max_zug < scheibe_rd  # Nur der isolierte Vergleich, nicht der Gesamtanschluss.
    p, unten, oben, rohr = montage(KANDIDATEN[0])
    assert (p, oben) == (8, 21)
    assert abs(unten - 154.6) < 1e-9 and abs(rohr - 4.6) < 1e-9


def _text(x, y, text, cls=''):
    return f'<text x="{x}" y="{y}" class="{cls}">{text}</text>'


def _plattenbild(k, cx, cy, s=2.5):
    """Draufsicht mit einer Scheibe in der ungünstigsten äußeren Schaftlage."""
    def rect(mx, my, w, h, cls, rx=0):
        return (f'<rect class="{cls}" x="{cx+s*(mx-w/2):g}" y="{cy-s*(my+h/2):g}" '
                f'width="{s*w:g}" height="{s*h:g}" rx="{s*rx:g}"/>')

    def circle(mx, my, r, cls):
        return f'<circle class="{cls}" cx="{cx+s*mx:g}" cy="{cy-s*my:g}" r="{s*r:g}"/>'

    teile = [rect(0, -10, 200, 180, 'holz'),
             rect(0, 0, k.platte_x, k.platte_y, 'platte', 10),
             circle(0, 0, k.dom / 2, 'dom'),
             f'<path class="achse" d="M{cx-s*75:g},{cy:g}H{cx+s*75:g}M{cx:g},{cy-s*65:g}V{cy+s*65:g}"/>']
    for sx in (-1, 1):
        for sy in (-1, 1):
            teile.append(rect(sx * X, sy * (Y_INNEN + Y_AUSSEN) / 2,
                              LOCH_D, LANGLOCH_L, 'loch', LOCH_D / 2))
    # Nur eine Ecke beschriften; die anderen Ecken sind gespiegelt.
    teile += [rect(X + SPIEL, Y_AUSSEN + SPIEL, SCHEIBE_D, SCHEIBE_D, 'scheibe'),
              circle(X + SPIEL, Y_AUSSEN + SPIEL, 23 / 2, 'werkzeug')]
    r = plattenreserven(k)
    radial, dom = domprojektion(k)
    x0 = cx - 245
    texte = [
        _text(x0, 690, f'{k.name}: Platte {k.platte_x:g} × {k.platte_y:g} · Dom Ø{k.dom:g}', 'kopf'),
        _text(x0, 716, '16×11-Langloch aus 75/80; Scheibe 30×30, Nuss-Hülle Ø23.'),
        _text(x0, 742, f'Reserve innen x/y {r["innen_x"]:g}/{r["innen_y"]:g}; '
                       f'außen {r["aussen_x"]:g}/{r["aussen_y"]:g} mm.'),
        _text(x0, 768, f'Volles Schaftspiel x/y {r["spiel_x"]:g}/{r["spiel_y"]:g} mm '
                       '(negativ = Überstand).'),
        _text(x0, 794, f'Domprojektion {dom:+.2f} mm (R {radial:.2f}); Höhe/Ecken offen.'),
    ]
    return ''.join(teile + texte)


def _montagebild():
    """Kappa-Beispiel mit Kopf unten; Delta liegt in allen z-Maßen 8 mm höher."""
    k = KANDIDATEN[0]
    t, bolzen_l = 6, 90
    p, unten, oben, rohr = montage(k, t, bolzen_l)
    boden, s = 1410, 1.55

    def z(wert):
        return boden - s * wert

    def rect(z0, z1, x0, x1, cls, rx=0):
        return (f'<rect class="{cls}" x="{x0}" y="{z(z1):g}" width="{x1-x0}" '
                f'height="{s*(z1-z0):g}" rx="{rx}"/>')

    h = k.bauhoehe
    oben_z = h + NUTZBAR_HOLZ_H + oben
    teile = [
        rect(0, ROHR_H, 235, 495, 'rohr', 8),
        rect(h, h + NUTZBAR_HOLZ_H, 170, 560, 'holz'),
        rect(h - t, h, 265, 465, 'platte'),
        rect(h - t - SCHEIBE_T, h - t, 315, 415, 'stahl'),
        rect(unten, h - t - SCHEIBE_T, 325, 405, 'stahl'),
        rect(h + NUTZBAR_HOLZ_H, h + NUTZBAR_HOLZ_H + SCHEIBE_T, 315, 415, 'stahl'),
        rect(h + NUTZBAR_HOLZ_H + SCHEIBE_T,
             h + NUTZBAR_HOLZ_H + SCHEIBE_T + MUTTER_H, 325, 405, 'stahl'),
        rect(h + NUTZBAR_HOLZ_H + SCHEIBE_T + MUTTER_H, oben_z, 353, 377, 'gewinde'),
        rect(h - t - SCHEIBE_T, oben_z, 357, 373, 'gewinde'),
        f'<path class="achse" d="M365,{z(oben_z+115):g}V{z(unten-115):g}"/>',
        # Werkzeugprüfhüllen: belegte Nuss, angenommener Antrieb.
        rect(unten - 60, unten, 347, 383, 'werkzeug'),
        rect(unten - 110, unten - 60, 337, 393, 'antrieb'),
        rect(oben_z, oben_z + 60, 347, 383, 'werkzeug'),
        rect(oben_z + 60, oben_z + 110, 337, 393, 'antrieb'),
        f'<path class="ablage" d="M170,{z(h+NUTZBAR_HOLZ_H):g}H560"/>',
        f'<path class="linie" d="M235,{z(ROHR_H):g}H495"/>',
    ]
    texte = [
        _text(30, 830, 'Schnitt Kappa · Kopf unten, DIN-985-Mutter oben · Rechenbeispiel t = 6 mm, M10 × 90', 'kopf'),
        _text(600, 856, 't = 6 mm ist Annahme, kein Herstellermaß; Delta: z-Werte +8 mm.'),
        _text(600, z(h + 30), 'Querträger 60 mm hoch'),
        _text(600, z(h + 5), 'Rollenplatte direkt am Holz; t öffentlich offen'),
        _text(600, z(unten + 5), f'Kopf + Scheibe: tiefster Punkt z = {unten:g} mm'),
        _text(600, z(ROHR_H - 12), f'Rohroberkante 150 mm · nominell {rohr:g} mm Reserve'),
        _text(600, z(oben_z - 5), f'Oben Mutter + Scheibe + Überstand: {oben:g} mm'),
        _text(600, z(oben_z + 35), 'SW17-Nuss HAZET 880LG-17: Ø23 × 60 mm'),
        _text(600, z(oben_z + 82), 'Antrieb Ø36 weiter bis 110 mm: Montageannahme'),
        _text(600, z(unten - 35), 'Unten gleiche Nuss-Hülle; Gegenhalten oben'),
        _text(600, z(unten - 82), 'Reale Gabel-, Dom- und Pedalkontur nicht enthalten'),
        _text(30, 1440, 'Die direkte Ablage auf der Querträgeroberseite ist mit der oberen Hülle nicht vereinbar.'),
        _text(30, 1464, 'Kein Bohrplan: Plattendicke, Toleranzen, Gewindelänge, Werkzeug und Freigang bleiben zu bestätigen.'),
    ]
    return ''.join(teile + texte)


def zeichnung():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1480" viewBox="0 0 1200 1480" role="img" aria-labelledby="titel beschreibung">
 <title id="titel">C3 #22 · Rollen-Direktverschraubung Kappa und Delta</title>
 <desc id="beschreibung">Draufsichten mit Langlöchern, 30-mm-Scheiben in ungünstigster Schaftlage und Domprojektion sowie ein Schnitt mit Werkzeugprüfhüllen. Negative Reserven und alle Annahmen sind beschriftet. Keine Bohr- oder Baufreigabe.</desc>
 <style>
  text {{font:15px system-ui,sans-serif;fill:#182630}} .titel {{font:bold 26px system-ui,sans-serif}}
  .kopf {{font:bold 17px system-ui,sans-serif}} .warn {{fill:#9b332a;font-weight:bold}}
  .holz {{fill:#efd6ab;stroke:#694b2d;stroke-width:1.5}} .platte {{fill:#dce8ee;stroke:#28586c;stroke-width:1.5}}
  .loch {{fill:white;stroke:#28586c;stroke-width:1.2}} .dom {{fill:none;stroke:#65758a;stroke-width:1.5;stroke-dasharray:6 4}}
  .achse {{fill:none;stroke:#65758a;stroke-width:1;stroke-dasharray:8 4}} .scheibe {{fill:#e5885b55;stroke:#a43b27;stroke-width:2}}
  .werkzeug {{fill:#f3d49855;stroke:#9a6a16;stroke-width:1.5;stroke-dasharray:5 3}}
  .antrieb {{fill:none;stroke:#9a6a16;stroke-width:1.5;stroke-dasharray:3 3}}
  .stahl {{fill:#c5d8e4;stroke:#426779;stroke-width:1.2}} .gewinde {{fill:#8ba8b8;stroke:#426779}}
  .rohr {{fill:#fac299;stroke:#a24715;stroke-width:1.5}} .ablage {{fill:none;stroke:#9b332a;stroke-width:2;stroke-dasharray:7 4}}
  .linie {{fill:none;stroke:#a24715;stroke-width:1.2}}
 </style>
 <rect width="1200" height="1480" fill="white"/>
 {_text(30, 40, 'C3 · Direktverschraubung am durchlaufenden Querträger', 'titel')}
 {_text(30, 70, 'Issue #22 · öffentliche Nennmaße und ausdrückliche Rechenannahmen · alle Maße in mm')}
 {_text(30, 100, 'Kein abnahmefähiger Anschluss: volle Scheibenauflage, Toleranzen und Einbauraum sind offen.', 'warn')}
 {_text(30, 140, 'A · Platten, Langlöcher und eine 30-mm-Scheibe in äußerster Schaftlage', 'kopf')}
 {_text(30, 166, 'Querträger lokal 180 tief · Rollenachse 80 mm vom näheren Rand · Draufsicht, +y nach oben')}
 {_plattenbild(KANDIDATEN[0], 310, 410)}
 {_plattenbild(KANDIDATEN[1], 890, 410)}
 {_montagebild()}
</svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Prüft die SVG, ohne sie zu verändern.')
    args = parser.parse_args()
    validieren()
    if not args.check:
        bericht()
    ziel = Path(__file__).with_name('KLT-C3-Rollenbefestigung.svg')
    svg = zeichnung()
    if args.check:
        if not ziel.is_file() or ziel.read_text(encoding='utf-8') != svg:
            parser.exit(1, f'{ziel.name} neu erzeugen.\n')
    else:
        ziel.write_text(svg, encoding='utf-8')


if __name__ == '__main__':
    main()
