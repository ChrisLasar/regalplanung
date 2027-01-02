"""C3-Zuschnittvarianten: ebene Nennspur und Kräftevergleich, keine Freigabe."""

from dataclasses import dataclass
from math import hypot

from klt_c3_anschluesse import H_ROHR, X_ROHR, X_SCHACHT, querreaktion
from klt_c3_fahrwerk import (C3, INTER_ROLLEN_KONTUREN, LAUF, RAND_Y,
                             Variante, inter_rollen_unterkanten, vergleich)

HOLM, RIEGEL, HOEHE, FUGE = 70, 160, 60, 12  # offene Fuge angenommen; Produktmaß bestätigen
X_RECHTS = (X_ROHR[1]+X_SCHACHT[0])/2
LINKS = 220
BLOCK_B, BLOCK_T, BLOCK_H = 130, 160, 80
VERBINDER_ABSTAND = 100  # paarweise je Stoß; Prüfannahme, kein Herstellerlayout
Y_HINDERNIS = (920, 1230)  # ab P0, Nutzeraufmaß für beide bodennahen Hindernisse
P1_KANTE, WAND_P4, SEITENBESCHLAG = 540, 1900, 7  # Nennkorridor, keine vermessene Hülle


@dataclass(frozen=True)
class Aufbau:
    name: str
    z: int                 # Unterkante Querriegel
    radius: float          # tief liegende Nennhülle einschließlich Block, soweit bekannt
    e: int                 # Modellhülle für Exzentrizität des Radkontakts
    loch_x: float
    loch_y: float
    platte_x: int
    platte_y: int


DELTA = Aufbau('TENTE Delta direkt', 178, 117.5, 61, 52.5, 40, 137, 105)
# Gedrehte Platte: Außenzentren der 12 × 9 mm Langlöcher laut Anbieter-STEP.
BLOCK = Aufbau('Inter-Rollen + Distanzholz', 105+BLOCK_H, 101, 31, 30, 40, 85, 105)
BLOCK_LANGLOCH_B, BLOCK_LANGLOCH_T = 9, 12
BLOCK_KOPF_D, BLOCK_KOPF_H = 18, 8  # zylindrische CAD-Prüfhülle, kein ausgewählter Befestiger


def einrueckung(stell_x):
    return X_RECHTS-stell_x, LINKS


def spur(aufbau, stell_x):
    links = stell_x+C3.breite-LINKS
    return (X_RECHTS-aufbau.radius-X_ROHR[1], X_SCHACHT[0]-X_RECHTS-aufbau.radius,
            aufbau.z-H_ROHR, links-X_RECHTS, links+aufbau.radius)


def spurablauf(aufbau, stell_y):
    """Bodenprojektion bei geradem Herausziehen; Grenze vor dem Querschub."""
    stirn = (P1_KANTE+SEITENBESCHLAG, WAND_P4-SEITENBESCHLAG-C3.breite)
    hinterkante = stell_y+C3.tiefe
    y_ueber = max(0, min(hinterkante, Y_HINDERNIS[1])-max(stell_y, Y_HINDERNIS[0]))
    # Rechte und linke Lenkrollen sitzen auf derselben hinteren Querachse.
    hintere_huelle = max(C3.tiefe, C3.tiefe-RAND_Y+aufbau.radius)
    querschub = Y_HINDERNIS[0]-hintere_huelle
    return stirn, y_ueber, querschub, max(0, stell_y-querschub)


def lastvergleich(aufbau, stell_x, f=2500, h=160):
    a, b = einrueckung(stell_x)
    ende = HOLM+FUGE
    l = C3.breite-2*ende
    # Das gleiche Randmoment wird getrennt um beide Achsen als Hülle angesetzt.
    m = f*aufbau.e+h*aufbau.z
    reaktionen = [querreaktion(f, s*m, p, l) for p in (a-ende, l-b+ende) for s in (-1, 1)]
    v = max(abs(n) for r in reaktionen for n in r[:2])
    biegung = max(r[2] for r in reaktionen)/(RIEGEL*HOEHE**2/6)
    # Vorzeichen aus dem Radlastmodell: positives V hebt den Riegel relativ zum Holm.
    auf = max(n for r in reaktionen for n in r[:2])/2+m/VERBINDER_ABSTAND
    ab = -min(n for r in reaktionen for n in r[:2])/2+m/VERBINDER_ABSTAND
    return v, m, biegung, auf, ab


def pruefen(stell_x, stell_y):
    for aufbau in (DELTA, BLOCK):
        rohr, schacht, oben, radstand, _ = spur(aufbau, stell_x)
        v, m, sigma, auf, ab = lastvergleich(aufbau, stell_x)
        print(f'Zuschnitt · {aufbau.name}: Rohr/Schacht seitlich {rohr:g}/{schacht:g} mm, '
              f'Rohr vertikal {oben:g} mm, Radstand {radstand:g} mm. '
              f'Stoß |V| {v:.0f} N, |T| {m/1000:.1f} Nm, Biegung brutto {sigma:.2f} N/mm², '
              f'Anschlussreihe auf/ab {auf:.0f}/{ab:.0f} N.')
        assert rohr == schacht > 0 and oben > 0
        (x_min, x_max), y_ueber, grenze, auszug = spurablauf(aufbau, stell_y)
        assert x_min <= stell_x <= x_max
        assert x_max < X_ROHR[0] and x_min+C3.breite > X_SCHACHT[1]
        print(f'  Stellplatz: Rahmenüberdeckung in y {y_ueber:g} mm. '
              f'Querschub-Grenze y={grenze:g} (Kontaktlinie), Auszug {auszug:g} mm bis zur Grenze.')
        assert LINKS-HOLM-FUGE-aufbau.loch_x > 0
    assert (BLOCK_B-BLOCK.platte_x)/2 > 0 and (BLOCK_T-BLOCK.platte_y)/2 > 0
    assert max(abs(BLOCK_B/2), BLOCK.platte_x/2) < BLOCK.radius
    kopfradius = BLOCK_KOPF_D/2
    assert kopfradius < min(BLOCK.platte_x/2-BLOCK.loch_x, BLOCK.platte_y/2-BLOCK.loch_y)
    assert kopfradius > BLOCK_LANGLOCH_T-BLOCK_LANGLOCH_B/2  # bis zum inneren Langlochende
    print(f'Zuschnitt · CAD-Prüfhülle Kopf Ø{BLOCK_KOPF_D} × {BLOCK_KOPF_H} mm '
          f'auf Lochradius {hypot(BLOCK.loch_x, BLOCK.loch_y):g} mm.')
    hebel = hypot(1/(4*BLOCK.loch_x), 1/(4*BLOCK.loch_y))
    print(f'Zuschnitt · Block-Befestigerzug unten/oben: {(2500*BLOCK.e+160*105)*hebel:.0f}/'
          f'{(2500*BLOCK.e+160*BLOCK.z)*hebel:.0f} N je Schraube im Gruppenvergleich.')
    r2, r3 = (rk*.60/1.30 for rk in (4000, 5400))  # F3,k mit zwei Sperrbügeln
    assert lastvergleich(DELTA, stell_x)[3] > r3
    assert lastvergleich(BLOCK, stell_x)[3] < r3 and lastvergleich(BLOCK, stell_x)[4] < r2
    a, b = einrueckung(stell_x)
    radstand, spurweite = C3.breite-a-b, C3.tiefe-2*RAND_Y
    ausserhalb = (a-b)/2*spurweite/hypot(radstand, spurweite)
    print(f'Zuschnitt · Fehlt die rechte Vorderauflage, liegt die mittige Last {ausserhalb:.1f} mm außerhalb der Diagonale.')
    for lauf in (LAUF, 200):
        frei, oben, *_ = vergleich(Variante(125, DELTA.z), lauf, .5, einrueckung(stell_x), 55)
        print(f'Zuschnitt · D1 {lauf} mm Delta: Holz {frei:.1f} mm, Hülle oben {oben:.1f} mm; Gabel/Pedal offen.')
    frei = inter_rollen_unterkanten(LAUF, konturen={**INTER_ROLLEN_KONTUREN,
                                                 'Block': (-BLOCK_B/2, BLOCK_B/2, 105)},
                                  einrueckung=einrueckung(stell_x))
    print(f'Zuschnitt · D1 Inter-Rollen: Block {frei["Block"]:.1f} mm, Gabel {frei["Gabel"]:.1f} mm; '
          'Befestiger und zweites Pedalbild offen.')


def spurzeichnung(stell_x, stell_y):
    """Grundriss mit Parkprüfung und Herausziehgrenze; kein Querschubweg festgelegt."""
    _, ueber, querschub, auszug = spurablauf(BLOCK, stell_y)
    s, x0, y0 = .53, 32, 112
    def px(x):
        return x0+s*(WAND_P4-x)
    def py(y):
        return y0+s*(1260-y)
    def rect(a, b, c, d, klasse):
        return (f'<rect x="{px(a+c):.2f}" y="{py(b+d):.2f}" width="{s*c:.2f}" '
                f'height="{s*d:.2f}" class="{klasse}"/>')
    def text(x, y, inhalt):
        return f'<text x="{x}" y="{y}">{inhalt}</text>'
    h = Y_HINDERNIS[1]-Y_HINDERNIS[0]
    teile = [rect(a, Y_HINDERNIS[0], b-a, h, klasse)
             for (a, b), klasse in ((X_ROHR, 'rohr'), (X_SCHACHT, 'schacht'))]
    teile += [rect(stell_x, stell_y, C3.breite, C3.tiefe, 'park'),
              rect(stell_x, querschub, C3.breite, C3.tiefe, 'auszug')]
    for start in (stell_y, querschub):
        for x in (X_RECHTS, stell_x+C3.breite-LINKS):
            for einr in (RAND_Y, C3.tiefe-RAND_Y):
                teile.append(f'<circle cx="{px(x):.2f}" cy="{py(start+einr):.2f}" '
                             f'r="{s*BLOCK.radius:.2f}" class="rolle"/>')
    teile.append(f'<path d="M{px(P1_KANTE)} {py(420)}V{py(1250)} '
                 f'M{px(WAND_P4)} {py(420)}V{py(1250)}" class="grenze"/>')
    mx = px(470)+20
    teile += [text(mx, 157, 'Rückwand oben · Gang unten'), text(mx, 190, '+x nach links · +y nach oben'),
              text(mx, 227, f'Park-Prüfposition y={stell_y:g} mm'), text(mx, 257, f'Überdeckung in y: {ueber:g} mm'),
              text(mx, 303, 'Orange: bodennahes Rohr'), text(mx, 333, 'Grün: Kabelschacht'),
              text(mx, 363, 'Kreise: bekannte Inter-Rollen-Hülle'),
              text(mx, 423, f'Auszug bis Grenzlage: {auszug:g} mm'), text(mx, 453, f'Vorderkante y={querschub:g} mm'),
              text(mx, 483, 'Ohne Abstandszuschlag'), text(mx, 513, 'Keine Drehung des Regals')]
    inhalt = '\n  '.join(teile)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1110" height="600" viewBox="0 0 1110 600" role="img" aria-labelledby="t">
  <title id="t">C3 · Prüfspur zwischen Parkpunkt und Querschub</title>
  <style>
    text {{font:16px system-ui,sans-serif;fill:#18242e}} .h {{font:bold 27px system-ui,sans-serif}}
    .park {{fill:#6088a8;fill-opacity:.14;stroke:#255979;stroke-width:2}}
    .auszug {{fill:none;stroke:#255979;stroke-width:2;stroke-dasharray:6 4}}
    .rolle {{fill:none;stroke:#466d42;stroke-dasharray:5 4}}
    .rohr {{fill:#f6c099;fill-opacity:.67;stroke:#924617}}
    .schacht {{fill:#b8ead9;fill-opacity:.67;stroke:#247b68}}
    .grenze {{fill:none;stroke:#777;stroke-dasharray:5 5}}
  </style>
  <rect width="1110" height="600" fill="white"/>
  <text x="32" y="41" class="h">C3 · Prüfspur zwischen Parkpunkt und Querschub</text>
  <text x="32" y="73">Draufsicht · mm ab P0 · gestrichelt: rechnerische Grenzlage ohne Freigang</text>
  {inhalt}
  <text x="32" y="576">Die seitlichen Linien beziehen sich nur auf P1 und die Wand bei P4; kein bemaßter Korridorverlauf.</text>
</svg>
'''


def zeichnung(stell_x):
    # Draufsicht, x von rechter Rahmenkante nach links; y ab Bedienfront.
    hx, hy, s = 40, 130, .63
    rechte, linke = einrueckung(stell_x)
    bereich = (RAND_Y, C3.tiefe-RAND_Y)
    teile = []
    def px(x):
        return hx+s*(C3.breite-x)
    def py(y):
        return hy+s*(C3.tiefe-y)
    def rect(x, y, b, t, klasse):
        teile.append(f'<rect x="{px(x+b):.2f}" y="{py(y+t):.2f}" width="{s*b:.2f}" height="{s*t:.2f}" class="{klasse}"/>')
    for x in (0, C3.breite-HOLM):
        rect(x, 0, HOLM, C3.tiefe-7, 'holm')
    for y in bereich:
        rect(HOLM+FUGE, y-RIEGEL/2, C3.breite-2*(HOLM+FUGE), RIEGEL, 'holz')
        for x in (rechte, C3.breite-linke):
            for r, k in ((DELTA.radius, 'delta'), (BLOCK.radius, 'block')):
                teile.append(f'<circle cx="{px(x):.2f}" cy="{py(y):.2f}" r="{s*r:.2f}" class="{k}"/>')
            rect(x-DELTA.platte_x/2, y-DELTA.platte_y/2, DELTA.platte_x, DELTA.platte_y, 'platte')
            rect(x-BLOCK_B/2, y-BLOCK_T/2, BLOCK_B, BLOCK_T, 'block')
            for dx in (-BLOCK.loch_x, BLOCK.loch_x):
                for dy in (-BLOCK.loch_y, BLOCK.loch_y):
                    teile.append(f'<circle cx="{px(x+dx):.2f}" cy="{py(y+dy):.2f}" '
                                 f'r="{s*BLOCK_KOPF_D/2:.2f}" class="kopf"/>')
        for x in (HOLM, C3.breite-HOLM-FUGE):
            for yy in (y-VERBINDER_ABSTAND/2, y+VERBINDER_ABSTAND/2):
                rect(x, yy-20, FUGE, 40, 'abgelehnt')
    for band, klasse in ((X_ROHR, 'rohr'), (X_SCHACHT, 'schacht')):
        rect(band[0]-stell_x, 0, band[1]-band[0], C3.tiefe, klasse)
    inhalt = '\n  '.join(teile)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="970" height="656" viewBox="0 0 970 656" role="img" aria-labelledby="t">
  <title id="t">C3 · Grundrahmen aus geraden Zuschnitten</title>
  <style>
    text {{font:16px system-ui,sans-serif;fill:#18242e}} .h {{font:bold 27px system-ui,sans-serif}}
    .holm {{fill:#edc796;stroke:#815728}} .holz {{fill:#f8dfb6;stroke:#815728}}
    .delta {{fill:none;stroke:#176380;stroke-width:2}} .block {{fill:none;stroke:#466d42;stroke-dasharray:6 4;stroke-width:2}}
    .platte {{fill:#acd5e9;fill-opacity:.5;stroke:#176380}}
    .kopf {{fill:none;stroke:#466d42;stroke-width:1.5}}
    .rohr {{fill:#f6c099;fill-opacity:.57;stroke:#924617}}
    .schacht {{fill:#b8ead9;fill-opacity:.57;stroke:#247b68}}
    .abgelehnt {{fill:#fbddd1;stroke:#a8343d}}
  </style>
  <rect width="970" height="656" fill="white"/>
  <text x="29" y="40" class="h">C3 · Grundrahmen aus geraden Zuschnitten</text>
  <text x="29" y="70">Draufsicht, mm · Prüfvarianten überlagert · keine Bohr- oder Zuschnittzeichnung</text>
  <text x="40" y="109">Rückwandseite · +x nach links · +y nach oben</text>
  {inhalt}
  <text x="40" y="433">Bedienfront / Gang</text>
  <text x="40" y="467">Rechts orange: Rohr. Daneben grün: Kabelschacht. Achseinrückungen rechts {rechte:g}, links {LINKS}.</text>
  <text x="40" y="499">Blau: Delta direkt · Unterkante Holz z={DELTA.z}. Grün gestrichelt: Inter-Rollen mit {BLOCK_H}-mm-Distanzholz · z={BLOCK.z}.</text>
  <text x="40" y="531">Holme {HOLM} × {HOEHE}, Querriegel {RIEGEL} × {HOEHE}. Unterste Ablage im Modell 18 dick, nicht eingezeichnet.</text>
  <text x="40" y="563">Stoßfuge {FUGE} angenommen. RICON-Paare rot: bei Delta zu schwach, bei Distanzholz weiter zu prüfen.</text>
  <text x="40" y="595">Kleine grüne Kreise: Kopf-Prüfhülle Ø{BLOCK_KOPF_D} × {BLOCK_KOPF_H} bei ±{BLOCK.loch_x:g}/±{BLOCK.loch_y:g} zur Lenkachse; keine Bohrvorgabe.</text>
  <text x="40" y="627">Gerade Spur auf ebener Fläche. Endgültige Befestiger, Parkauflage und Pfostenfuß offen.</text>
</svg>
'''
