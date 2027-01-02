"""C3-Zuschnittvarianten: ebene Nennspur und Kräftevergleich, keine Freigabe."""

from dataclasses import dataclass
from math import hypot

from Planung.KLT.C3.klt_c3_spur import H_ROHR, X_ROHR, X_SCHACHT, querreaktion
from Planung.KLT.C3.klt_c3_fahrwerk import (C3, INTER_ROLLEN_KONTUREN, LAUF, RAND_Y,
                             Variante, inter_rollen_unterkanten, vergleich)
from Planung.KLT.klt_uebersicht import ABLAGEN, KNOTEN_OBEN, RUECKPFOSTEN_VERSATZ

HOLM, RIEGEL, HOEHE, FUGE = 70, 160, 60, 10  # sichtbarer K378 HT/NT, Nennmaß laut Montageblatt
X_RECHTS = (X_ROHR[1]+X_SCHACHT[0])/2
LINKS = 220
BLOCK_B, BLOCK_T, BLOCK_H = 130, 160, 80
VERBINDER_ABSTAND = 100  # paarweise je Stoß; Prüfannahme, kein Herstellerlayout
K378_B, K378_RASTER, K378_ABSTAND_OBEN = 40, 23, 18.5
K378_RIEGELSCHRAUBE, K378_HOLMSCHRAUBE = 80, 50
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
BLOCK_KOPF_D, BLOCK_KOPF_H = 18, 8  # früherer zylindrischer CAD-Prüfkörper
PLATTE_DICKE = 4  # STEP 510.231
ROLLENSCHRAUBE_D, ROLLENSCHRAUBE_L, ROLLENSCHRAUBE_LG = 6, 50, 45  # ASSY 4 WH 017730650, Prüfteil
ROLLENSCHRAUBE_KOPF_D, ROLLENSCHRAUBE_KOPF_H = 14, 3
OEM_KOPF_HUELLE_D, OEM_KOPF_HUELLE_H = 18.8, 7.7  # Ø16 mit bis 1,4 mm radialer Verschiebung, DIN-Prüfhülle
GETRENNT_B = 200
GETRENNT_X, GETRENNT_Y = 54, 36
GETRENNT_Y_PROBE = 30  # engere Prüfoption, nicht als Änderungsmaß übernommen
GETRENNT_Y_VERGLEICHE = (GETRENNT_Y, GETRENNT_Y_PROBE, 28)  # keine Bohrfreigabe
GETRENNT_KOPF_D, GETRENNT_KOPF_H = 14, 3  # Maßbeispiel ASSY 4 WH 6 × 120, keine Auswahl
ROLLE_Z = 105
# Unterwinkel: Produktmaße (Schenkel zum Holz, Breite quer zum Riegel, Blechdicke).
UNTERWINKEL = (('WHO4060 (WHO4040 im gleichen Schnitt)', 40, 40, 60, 2), ('GH 10522', 40, 40, 60, 2.5),
               ('GH 10514 · kurzer Schenkel unten', 40, 60, 60, 2.5),
               ('GH 10514 · langer Schenkel unten', 60, 40, 60, 2.5),
               ('AC35350', 50, 50, 35, 2), ('ANP254440', 42.5, 42.5, 40, 2.5),
               ('ANP254660 · kurzer Schenkel unten', 42.5, 62.5, 60, 2.5),
               ('ANP254660 · langer Schenkel unten', 62.5, 42.5, 60, 2.5),
               ('AE48 · kurzer Schenkel unten', 48, 90, 48, 3),
               ('AE48 · langer Schenkel unten', 90, 48, 48, 3))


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


def lastvergleich(aufbau, stell_x, f=2500, h=160, *, fuge=FUGE):
    a, b = einrueckung(stell_x)
    ende = HOLM+fuge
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


def stoss_vertikal(f, stell_x):
    """Nur Fz am Rad: größte Fugenquerkraft, größter Aufwärtszug an einer K378-Linie.

    In diesem Einfeldmodell liegen Rollenkontakte beim jeweiligen Radius um die
    Drehachse. Biege- und Torsionsanteil am Einzelverbinder folgen aus demselben
    Kontaktversatz; das Maximum des linearen Anteils auf der Kreisscheibe ist
    e mal Norm der beiden Koeffizienten (nicht die Summe beider Maxima).
    """
    ende = HOLM+FUGE
    l = C3.breite-2*ende
    nahe = min(einrueckung(stell_x))-ende
    v = f*(1-(nahe-BLOCK.e)/l)
    q = f*((1-nahe/l)/2+BLOCK.e*hypot(1/(2*l), 1/VERBINDER_ABSTAND))
    return v, q


def schraubengruppe(x, y, z, f=2500, h=160):
    """Symmetrische Vierergruppe: Momentenzug ohne Druckentlastung, Schub ohne Reibung."""
    m_bieg = f*BLOCK.e+h*z
    m_torsion = h*BLOCK.e
    return (m_bieg*hypot(1/(4*x), 1/(4*y)), h/4+m_torsion/(4*hypot(x, y)))


def seitenbandvergleich():
    """BAN-40-Lochpaar als Geometriereferenz, ohne Teile- oder Längenwahl."""
    holmende = C3.tiefe-RUECKPFOSTEN_VERSATZ
    y0, z0 = 95, -33  # Prüfknoten ab dem jeweiligen Holmende und der Holmoberseite
    oberer_knoten = KNOTEN_OBEN-ABLAGEN[0]+18
    dy, dz = holmende-22.5-y0, oberer_knoten-z0
    laenge = hypot(dy, dz)
    # Das Lochpaar steht quer zur Bandachse; vorn/hinten spiegelbildlich.
    versatz_y, versatz_z = 10*dz/laenge, -10*dy/laenge
    vorn = tuple((y0+s*versatz_y, z0+s*versatz_z) for s in (-1, 1))
    hinten = tuple((holmende-y, z) for y, z in vorn)
    stoss_y = [mitte+s*VERBINDER_ABSTAND/2+i*K378_RASTER/2
               for mitte in (RAND_Y, C3.tiefe-RAND_Y) for s in (-1, 1) for i in (-1, 1)]
    luecke_y = min(abs(y-sy) for y, _ in vorn+hinten for sy in stoss_y)-5  # nominelle Ø5-Hüllen
    return vorn, hinten, stoss_y, laenge, 160*laenge/dy, 160*dz/dy, luecke_y


def getrennt_freigang(stell_x, schritt=.25):
    """Gerade D1-Längsfahrt; konservative Quader über beide Kopfpaare in x."""
    kopf_x = GETRENNT_X+GETRENNT_KOPF_D/2
    oem_x = BLOCK.loch_x+OEM_KOPF_HUELLE_D/2
    return inter_rollen_unterkanten(LAUF, schritt, einrueckung=einrueckung(stell_x), konturen={
        'Block': (-GETRENNT_B/2, GETRENNT_B/2, ROLLE_Z),
        'Holzköpfe': (-kopf_x, kopf_x, ROLLE_Z-GETRENNT_KOPF_H),
        'Plattenköpfe mit Scheiben': (-oem_x, oem_x, ROLLE_Z-OEM_KOPF_HUELLE_H),
    })


def stossschrauben(stell_x, fuge=FUGE):
    """u ab Riegelstirn zur Rolle; y quer zum Riegel ab Achse; z ab Riegelunterkante."""
    rollen = tuple(einr - HOLM - fuge for einr in einrueckung(stell_x))
    y = tuple(sorted(s*VERBINDER_ABSTAND/2+i*K378_RASTER/2 for s in (-1, 1) for i in (-1, 1)))
    z = HOEHE-K378_ABSTAND_OBEN-K378_RASTER, HOEHE-K378_ABSTAND_OBEN
    return rollen, y, z


def unterwinkelwerte(stell_x, waagerecht, senkrecht, dicke):
    """Nur Blechhülle: stehender Schenkel zwischen Holm und Riegel, liegender unter Riegel."""
    reichweite = HOLM+waagerecht
    return (BLOCK.z-dicke-H_ROHR, HOEHE-senkrecht,
            X_ROHR[0]-(stell_x+reichweite), LINKS-GETRENNT_B/2-reichweite)


def blockrastervergleich(stell_x, y):
    """Minimale Projektionslücken der Block- und K378-Schraubenhüllen am linken Stoß."""
    (_, links), sto_y, _ = stossschrauben(stell_x)
    u_luecke = links-GETRENNT_X-3-K378_RIEGELSCHRAUBE  # Ø6-Hülle zum vollen 80-mm-Weg ab Stirn
    y_luecke = min(abs(yy-y) for yy in sto_y)-3-2.5
    achsabstand = hypot(GETRENNT_X-BLOCK.loch_x, BLOCK.loch_y-y)
    zug, _ = schraubengruppe(GETRENNT_X, y, BLOCK.z)
    return u_luecke, y_luecke, achsabstand, zug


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
    radialspiel = (BLOCK_LANGLOCH_B-ROLLENSCHRAUBE_D)/2
    deckung = ROLLENSCHRAUBE_KOPF_D/2-BLOCK_LANGLOCH_B/2
    holzweg = ROLLENSCHRAUBE_L-PLATTE_DICKE
    print(f'Zuschnitt · Plattenschraube: Holzweg {holzweg} mm inkl. Spitze, '
          f'Gewinde höchstens {min(holzweg, ROLLENSCHRAUBE_LG)} mm nominal; '
          f'Querüberdeckung mittig / bei Spiel {deckung:g}/{deckung-radialspiel:g} mm (nur Kopfumriss).')
    (rechts, links), sto_y, sto_z = stossschrauben(stell_x)
    assert links < rechts and min(sto_z) == HOEHE-max(sto_z) == RIEGEL/2-max(sto_y)
    assert RIEGEL/2-(VERBINDER_ABSTAND+K378_B)/2 == (HOEHE-K378_B)/2 == 10
    for x, y, durchmesser, name in ((GETRENNT_X, GETRENNT_Y, 6, 'getrennt'),
                                    (BLOCK.loch_x, BLOCK.loch_y, 8, 'durchgehend Ø8')):
        achse = links-x
        reserve = achse-durchmesser/2-K378_RIEGELSCHRAUBE
        quer = min(abs(yy-y) for yy in sto_y)
        assert reserve > 0
        print(f'Zuschnitt · K378 {name}: linke Rollen-Schraubenachse {achse:g} mm ab Stirn, '
              f'Achsabstand zur nächsten K378-Reihe in y {quer:g} mm; konservative Lücke in u {reserve:g} mm.')
    for y in GETRENNT_Y_VERGLEICHE:
        u_luecke, y_luecke, abstand, zug = blockrastervergleich(stell_x, y)
        print(f'Zuschnitt · Blockraster ±{GETRENNT_X}/±{y}: Lücke zu K378 in u/y '
              f'{u_luecke:g}/{y_luecke:g} mm, Achsabstand zur Rollenschraube {abstand:.1f} mm, '
              f'Momentenzug {zug:.0f} N je Schraube (Nennvergleich).')
    assert GETRENNT_X-GETRENNT_KOPF_D/2 > BLOCK.platte_x/2
    assert GETRENNT_B/2 < BLOCK.radius and BLOCK_T/2 < BLOCK.radius
    for name, (x, y, z) in (
        ('Platte–Block (beide)', (BLOCK.loch_x, BLOCK.loch_y, ROLLE_Z)),
        ('Block–Riegel (durchgehend)', (BLOCK.loch_x, BLOCK.loch_y, BLOCK.z)),
        ('Block–Riegel (getrennt)', (GETRENNT_X, GETRENNT_Y, BLOCK.z)),
    ):
        zug, schub = schraubengruppe(x, y, z)
        print(f'Zuschnitt · {name}: {zug:.0f} N Momentenzug / {schub:.0f} N Schubhülle je Schraube.')
    for name, waagerecht, senkrecht, _, dicke in UNTERWINKEL:
        rohr_z, oben, rohr_x, block_x = unterwinkelwerte(stell_x, waagerecht, senkrecht, dicke)
        print(f'Zuschnitt · Unterwinkel {name}: Rohrabstand z {rohr_z:g}, Luft zur Auflage {oben:g}, '
              f'Rohrabstand in x {rohr_x:g}, Abstand zum linken Block in x {block_x:g} mm (Nennhülle).')
    # F1-Holzwert aus ETA-13/0900, B.32: Standard-Pfettenanschluss, kein C3-Nachweis.
    pfette_gh10522 = 3860*.60/1.30
    v_unter, _, _, auf_unter, _ = lastvergleich(BLOCK, stell_x, fuge=2.5)
    print(f'Zuschnitt · Unterwinkel: C3-Vergleich {v_unter:.0f} N Stoßquerkraft / '
          f'{auf_unter:.0f} N aufwärts je Linie bei 2,5-mm-Modellfuge; '
          f'GH 10522: {pfette_gh10522:.0f} N Holz-Vergleichswiderstand im ETA-Referenzaufbau (Paar).')
    vorn, _, _, bandl, bandzug, band_vert, bandluecke = seitenbandvergleich()
    print(f'Zuschnitt · Seitenband-Referenz: Knotenabstand {bandl:.0f} mm, '
          f'Bandzug/vertikal {bandzug:.0f}/{band_vert:.0f} N; '
          f'Achsabstand zum oberen/unteren Rand {min(-z for _, z in vorn):.1f}/'
          f'{min(HOEHE+z for _, z in vorn):.1f} mm; y-Lücke K378 {bandluecke:.1f} mm.')
    getrennt = getrennt_freigang(stell_x)
    print(f'Zuschnitt · D1 getrennt: Holz {getrennt["Block"]:.1f} mm, '
          f'zusätzliche Holzköpfe {getrennt["Holzköpfe"]:.1f} mm, '
          f'Plattenköpfe mit Scheiben {getrennt["Plattenköpfe mit Scheiben"]:.1f} mm; kein Fahrnachweis.')
    # Nur historischer Katalogvergleich bei 2,50 kN; kein ETA-Nachweis für ein Paar.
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


def unterwinkelzeichnung(stell_x):
    """Vergleich ohne Maßfestlegung der Holzfuge; je ein Schenkelpaar sichtbar."""
    kacheln = []
    for i, (name, waagerecht, senkrecht, _, dicke) in enumerate(UNTERWINKEL):
        x0, z0 = 30+495*(i%2), 300+275*(i//2)
        s = 2
        h = x0+HOLM*s
        u = x0+(LINKS-GETRENNT_B/2)*s
        oben = z0-HOEHE*s
        kacheln.append(f'''<g>
      <text x="{x0}" y="{z0-197}" class="kopftitel">{name}</text>
      <rect class="holz" x="{x0}" y="{oben}" width="{HOLM*s}" height="{HOEHE*s}"/>
      <rect class="holz" x="{h+dicke*s}" y="{oben}" width="{(184-HOLM-dicke)*s}" height="{HOEHE*s}"/>
      <rect class="block" x="{u}" y="{z0}" width="{64*s}" height="40"/>
      <path class="winkel" d="M{h},{z0+dicke*s}v-{(senkrecht+dicke)*s}h{dicke*s}v{senkrecht*s}h{(waagerecht-dicke)*s}v{dicke*s}Z"/>
      <path class="auflage" d="M{x0},{oben}h368"/>
      <text x="{x0+8}" y="{z0-16}">Holm</text><text x="{u+13}" y="{z0-16}">Riegel</text>
      <text x="{u+12}" y="{z0+25}">Distanzholz</text>
      <text x="{x0}" y="{z0+62}">Schenkel unten/stehend: {waagerecht:g}/{senkrecht:g} · Abstand zum Block: {unterwinkelwerte(stell_x, waagerecht, senkrecht, dicke)[3]:g}</text>
    </g>''')
    hoehe = 425+275*((len(UNTERWINKEL)+1)//2-1)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1010" height="{hoehe}" viewBox="0 0 1010 {hoehe}" role="img" aria-labelledby="t">
  <title id="t">C3 · Unterwinkel am linken Querriegelstoß</title>
  <style>
    text {{font:16px system-ui,sans-serif;fill:#18242e}} .h {{font:bold 25px system-ui,sans-serif}}
    .kopftitel {{font:bold 17px system-ui,sans-serif}} .holz {{fill:#f8dfb6;stroke:#815728}}
    .block {{fill:#edc796;stroke:#815728}} .winkel {{fill:#acd5e9;stroke:#176380}}
    .auflage {{stroke:#a8343d;stroke-dasharray:5 4}}
  </style>
  <rect width="1010" height="{hoehe}" fill="white"/>
  <text class="h" x="30" y="42">C3 · Kaufwinkel unter dem Querriegel</text>
  <text x="30" y="72">Linker Stoß · Maße in mm · Blechhüllen ohne Schrauben oder Rippen · keine Montagezeichnung</text>
  {''.join(kacheln)}
  <text x="30" y="{hoehe-25}">Gestrichelt: Ablageauflage. Gezeichnet ist nur der Abstand durch das Blech, keine festgelegte Stoßfuge.</text>
</svg>
'''


def stosszeichnung(stell_x):
    """Linker Stoß, Schrauben als konservative Durchmesserhüllen ohne Spitzen."""
    (_, links), reihen, hohen = stossschrauben(stell_x)
    achsen = (links-GETRENNT_X, links+GETRENNT_X)
    s, hu, hy, sz = 2.6, 240, 330, 594

    def rect(u, v, b, h, null, klasse):
        return (f'<rect x="{hu+s*u:g}" y="{null-s*(v+h):g}" width="{s*b:g}" '
                f'height="{s*h:g}" class="{klasse}"/>')

    plan = [rect(-FUGE-HOLM, -80, HOLM, 160, hy, 'holm'), rect(0, -80, 198, 160, hy, 'riegel')]
    seite = [rect(-FUGE-HOLM, 0, HOLM, HOEHE, sz, 'holm'), rect(0, 0, 198, HOEHE, sz, 'riegel'),
             rect(links-GETRENNT_B/2, -22, GETRENNT_B/2+198-links, 22, sz, 'block')]
    for mitte in (-VERBINDER_ABSTAND/2, VERBINDER_ABSTAND/2):
        plan.append(rect(-FUGE, mitte-K378_B/2, FUGE, K378_B, hy, 'beschlag'))
    for y in reihen:
        plan += [rect(0, y-2.5, K378_RIEGELSCHRAUBE, 5, hy, 'ricon'),
                 rect(-FUGE-K378_HOLMSCHRAUBE, y-2.5, K378_HOLMSCHRAUBE, 5, hy, 'ricon')]
    for z in hohen:
        seite += [rect(0, z-2.5, K378_RIEGELSCHRAUBE, 5, sz, 'ricon'),
                  rect(-FUGE-K378_HOLMSCHRAUBE, z-2.5, K378_HOLMSCHRAUBE, 5, sz, 'ricon')]
    for u in achsen:
        for y in (-GETRENNT_Y, GETRENNT_Y):
            plan.append(f'<circle cx="{hu+s*u:g}" cy="{hy-s*y:g}" r="{s*3:g}" class="holzschr"/>')
        for y in (-GETRENNT_Y_PROBE, GETRENNT_Y_PROBE):
            plan.append(f'<circle cx="{hu+s*u:g}" cy="{hy-s*y:g}" r="{s*3:g}" class="proberaster"/>')
        seite.append(rect(u-3, -22, 6, 62, sz, 'holzschr'))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="740" viewBox="0 0 1000 740" role="img" aria-labelledby="t">
  <title id="t">C3 · Schraubenwege am linken Querriegelstoß</title>
  <style>
    text {{font:16px system-ui,sans-serif;fill:#18242e}} .h {{font:bold 25px system-ui,sans-serif}}
    .holm {{fill:#edc796;stroke:#815728}} .riegel,.block {{fill:#f8dfb6;stroke:#815728}}
    .ricon,.beschlag {{fill:#acd5e9;stroke:#176380}} .holzschr {{fill:#f2deeb;stroke:#8c3765}}
    .proberaster {{fill:none;stroke:#8c3765;stroke-width:1.5;stroke-dasharray:3 2}}
    .hinweis {{font:bold 17px system-ui,sans-serif}}
  </style>
  <rect width="1000" height="740" fill="white"/>
  <text class="h" x="28" y="42">C3 · Schraubenwege am linken Querriegelstoß</text>
  <text x="28" y="72">Getrennte Rollenbefestigung · Nenngeometrie · Maße in mm, keine Bohrvorgabe</text>
  <text x="32" y="105">Draufsicht · links Holm, rechts Querriegel zur Rahmenmitte</text>
  {''.join(plan)}
  <text x="770" y="160" class="hinweis">Blau: K378</text>
  <text x="770" y="188">{K378_HOLMSCHRAUBE} in den Holm ab Fuge</text><text x="770" y="215">{K378_RIEGELSCHRAUBE} in den Riegel ab u = 0</text>
  <text x="770" y="260" class="hinweis">Violett: Block → Riegel</text>
  <text x="770" y="288">Nächste Achse u = {achsen[0]:g}</text><text x="770" y="316">Ø6 beginnt bei u = {achsen[0]-3:g}</text>
  <text x="770" y="351">Gestrichelt: Prüfoption ±{GETRENNT_Y_PROBE} in y</text>
  <text x="770" y="377">Stoßfuge {FUGE} laut Montageblatt</text>
  <text x="32" y="403">Seitenprojektion · Schraubenreihen überlagert · Distanzholz unten abgeschnitten</text>
  {''.join(seite)}
  <text x="770" y="460">K378-Achsen z = {hohen[0]:g} / {hohen[1]:g}</text>
  <text x="770" y="491">Blockschraube bis z = 40</text>
  <text x="770" y="536" class="hinweis">Mind. {achsen[0]-3-K378_RIEGELSCHRAUBE:g} mm in u</text>
  <text x="770" y="564">zwischen den Nennhüllen</text>
  <text x="32" y="666">Reihen quer zur Riegelmitte: K378 bei ±{max(reihen):g} / ±{min(abs(y) for y in reihen):g}, Blockschrauben bei ±{GETRENNT_Y}.</text>
  <text x="32" y="702">Gezeigt: Ausgangsraster ±{GETRENNT_X}/±{GETRENNT_Y}. Rastervergleich mit engeren Reihen siehe Fachblatt. Keine Bohrtoleranz abgeleitet.</text>
</svg>
'''


def bandzeichnung():
    vorn, hinten, stoss_y, _, _, _, _ = seitenbandvergleich()
    holmende = C3.tiefe-RUECKPFOSTEN_VERSATZ
    s, x0, z0 = 1.6, 72, 225
    band = []
    for loecher, richtung in ((vorn, 1), (hinten, -1)):
        y, z = (sum(p[i] for p in loecher)/2 for i in (0, 1))
        x, yy = x0+s*y, z0-s*z
        band.append(f'<path class="band" d="M{x+richtung*4},{yy+18}L{x+richtung*36},{yy-125}"/>')
        band += [f'<circle class="loch" cx="{x0+s*y}" cy="{z0-s*z}" r="4"/>' for y, z in loecher]
    stoss = [f'<path class="stoss" d="M{x0+s*y},254v38"/>' for y in stoss_y]
    pfosten = [f'<rect class="holz" x="{x0+s*y}" y="151" width="{45*s}" height="74"/>'
               for y in (0, holmende-45)]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="850" height="436" viewBox="0 0 850 436" role="img" aria-labelledby="t">
  <title id="t">C3 · Seitenband am geraden Längsholm – Lochbildvergleich</title>
  <style>
    text {{font:16px system-ui,sans-serif;fill:#18242e}} .h {{font:bold 25px system-ui,sans-serif}}
    .holz {{fill:#f5dfc1;stroke:#6c5142}} .band {{stroke:#aec4d8;stroke-width:63}}
    .loch {{fill:#136b4d}} .stoss {{stroke:#555;stroke-width:4;stroke-dasharray:4 4}}
  </style>
  <rect width="850" height="436" fill="white"/>
  <text class="h" x="30" y="42">C3 · Untere Seitenbandknoten am Längsholm</text>
  <text x="30" y="72">Blick auf die linke Außenseite, Bedienfront links · Lochbildreferenz, kein Band ausgewählt</text>
  <rect class="holz" x="{x0}" y="{z0}" width="{holmende*s:g}" height="{HOEHE*s:g}"/>
  {''.join(pfosten)}
  {''.join(stoss)}
  {''.join(band)}
  <text x="30" y="356">Grün: Lochpaare, Mitte 95 mm ab Holmende, 33 mm unter Holmoberseite.</text>
  <text x="30" y="384">Grau gestrichelt: Lage der K378-Schrauben von der gegenüberliegenden Holmseite.</text>
  <text x="30" y="412">Andere Bandenden und Pfostenfüße offen. Keine Bohr- oder Einbauvorgabe.</text>
</svg>
'''


def befestigerzeichnung():
    """Maßskizze der getrennten Lösung; im Schnitt Schraubenreihen projiziert."""
    cx, cy, s = 214, 270, 1.5
    sx, sz = 633, 329                 # Blockunterseite im Schnitt
    kreise, schnitt, langloecher = [], [], []
    for i in (-1, 1):
        for j in (-1, 1):
            xa = cx+i*BLOCK.loch_x*s
            aussen = cy+j*BLOCK.loch_y*s
            innen = aussen-j*(BLOCK_LANGLOCH_T-BLOCK_LANGLOCH_B)*s
            langloecher.append(f'<path class="langloch" d="M{xa},{innen}V{aussen}"/>')
    for x, y, d, klasse in ((BLOCK.loch_x, BLOCK.loch_y, ROLLENSCHRAUBE_KOPF_D, 'rolle'),
                             (GETRENNT_X, GETRENNT_Y, GETRENNT_KOPF_D, 'holzschr')):
        for i in (-1, 1):
            xx = cx+i*x*s
            for j in (-1, 1):
                kreise.append(f'<circle class="{klasse}" cx="{xx}" cy="{cy+j*y*s}" r="{s*d/2}"/>')
            pos = sx+i*x*s
            start, laenge, h = ((sz+PLATTE_DICKE*s, ROLLENSCHRAUBE_L, ROLLENSCHRAUBE_KOPF_H)
                                if klasse == 'rolle' else (sz, 120, GETRENNT_KOPF_H))
            schnitt.append(f'<path class="{klasse}" d="M{pos},{start}v{-laenge*s}"/>'
                           f'<rect class="{klasse}" x="{pos-s*d/2}" y="{start}" width="{s*d}" height="{s*h}"/>')
    # Draufsicht von unten: Richtung der Radmitte und gegenüberliegendes Werkzeugpaar.
    werkzeug = []
    for x, richtung, beschriftung in ((112, -1, 'A · Rad zum oberen Plattenende'),
                                     (510, 1, 'B · Rad zum unteren Plattenende')):
        y = 628
        for i in (-1, 1):
            werkzeug.append(f'<circle class="zugang" cx="{x+i*21}" cy="{y-richtung*28}" r="6"/>')
        werkzeug.insert(0, f'<rect class="platte" x="{x-30}" y="{y-37}" width="60" height="74" rx="6"/>')
        werkzeug.append(f'<path class="richtung" d="M{x},{y}v{richtung*33}'
                        f'm-5,{-richtung*6}l5,{richtung*6}l5,{-richtung*6}"/>')
        werkzeug.append(f'<text x="{x+45}" y="{y-5}">{beschriftung}</text>'
                        f'<text x="{x+45}" y="{y+19}">Grün: Werkzeug am Lochpaar</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="866" height="720" viewBox="0 0 866 720" role="img" aria-labelledby="t">
  <title id="t">C3 · Getrennte Verschraubung der Rollenaufnahme</title>
  <style>
    text {{font:16px system-ui,sans-serif;fill:#18242e}} .h {{font:bold 26px system-ui,sans-serif}}
    .block {{fill:#f8dfb6;stroke:#815728}} .riegel {{fill:#edc796;stroke:#815728}}
    .platte {{fill:#acd5e9;stroke:#176380}} .rolle {{fill:#d9eef8;stroke:#176380;stroke-width:2}}
    .holzschr {{fill:#f2deeb;stroke:#8c3765;stroke-width:2}}
    .achse {{stroke:#576069;stroke-dasharray:5 5}}
    .langloch {{stroke:white;stroke-width:{BLOCK_LANGLOCH_B*s:g};stroke-linecap:round}}
    .richtung {{fill:none;stroke:#273643;stroke-width:2}} .zugang {{fill:#237c56}}
  </style>
  <rect width="866" height="720" fill="white"/>
  <text class="h" x="28" y="42">C3 · Getrennte Verschraubung der Rollenaufnahme</text>
  <text x="28" y="72">Geometrievergleich in mm · keine Bohr- oder Teilevorgabe</text>
  <text x="64" y="124">Ansicht auf Schraubenköpfe</text>
  <text x="470" y="97">Schnitt entlang Querriegel</text>
  <text x="470" y="112">Schraubenreihen aus zwei Ebenen projiziert</text>
  <rect class="block" x="{cx-GETRENNT_B*s/2}" y="{cy-BLOCK_T*s/2}" width="{GETRENNT_B*s}" height="{BLOCK_T*s}"/>
  <rect class="platte" x="{cx-BLOCK.platte_x*s/2}" y="{cy-BLOCK.platte_y*s/2}" width="{BLOCK.platte_x*s}" height="{BLOCK.platte_y*s}" rx="13.5"/>
  <path class="achse" d="M{cx-30},{cy}h60m-30,-30v60"/>
  {''.join(langloecher)}
  {''.join(kreise)}
  <rect class="riegel" x="462" y="{sz-(BLOCK_H+HOEHE)*s}" width="342" height="{HOEHE*s}"/>
  <rect class="block" x="{sx-GETRENNT_B*s/2}" y="{sz-BLOCK_H*s}" width="{GETRENNT_B*s}" height="{BLOCK_H*s}"/>
  <rect class="platte" x="{sx-BLOCK.platte_x*s/2}" y="{sz}" width="{BLOCK.platte_x*s}" height="{PLATTE_DICKE*s}"/>
  {''.join(schnitt)}
  <text x="472" y="154">Querriegel 60</text>
  <text x="493" y="237">Block 80</text>
  <text x="64" y="418">Distanzholz {GETRENNT_B} × {BLOCK_T} × {BLOCK_H}; Rollenplatte {BLOCK.platte_x} × {BLOCK.platte_y} × 4. Faserrichtung jeweils waagerecht.</text>
  <text x="64" y="449">Blau: 6 × 50 als Prüfteil, Kopf Ø{ROLLENSCHRAUBE_KOPF_D} × {ROLLENSCHRAUBE_KOPF_H}, Achsen an den Langloch-Außenzentren ±{BLOCK.loch_x:g}/±{BLOCK.loch_y:g}.</text>
  <text x="64" y="476">Platte: Langlöcher {BLOCK_LANGLOCH_T} × {BLOCK_LANGLOCH_B}; Blockrand ab Achse 70 längs zur Faser / 40 quer.</text>
  <text x="64" y="506">Violett: Block an Riegel, ±{GETRENNT_X}/±{GETRENNT_Y}, Kopf Ø{GETRENNT_KOPF_D} × {GETRENNT_KOPF_H}, Maßbeispiel 6 × 120.</text>
  <text x="64" y="533">Engere Block-Prüfoption ±{GETRENNT_X}/±{GETRENNT_Y_PROBE} nicht eingezeichnet. Tragende Kopfauflage offen.</text>
  <text x="64" y="570">Werkzeugtest im CAD · zwei Radstellungen für die schlanke Prüfhülle · siehe Fachblatt</text>
  {''.join(werkzeug)}
  <text x="64" y="696">Zubehörsatz Ø8: gleiche Achsen im Vergleich, Kopf und Scheibe nicht gezeichnet (siehe Fachblatt).</text>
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
  <text x="40" y="563">Stoßfuge {FUGE} nominal nach K378-Montageblatt. RICON-Paare rot: bei Delta zu schwach, bei Distanzholz weiter zu prüfen.</text>
  <text x="40" y="595">Kleine grüne Kreise: Kopf-Prüfhülle Ø{BLOCK_KOPF_D} × {BLOCK_KOPF_H} bei ±{BLOCK.loch_x:g}/±{BLOCK.loch_y:g} zur Lenkachse; keine Bohrvorgabe.</text>
  <text x="40" y="627">Gerade Spur auf ebener Fläche. Endgültige Befestiger, Parkauflage und Pfostenfuß offen.</text>
</svg>
'''
