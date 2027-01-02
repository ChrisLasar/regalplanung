"""C3-Alternativvergleich: tiefe Querträger unter den Holmen; kein Bemessungsmodell."""
from dataclasses import dataclass
from math import hypot

from Planung.KLT.C3.klt_c3_fahrwerk import C3, RAND_Y, vergleich
from Planung.KLT.C3.klt_c3_spur import H_ROHR
from Planung.KLT.C3.klt_c3_zuschnitt import HOLM, X_RECHTS, einrueckung
from Planung.KLT.klt_uebersicht import ABLAGEN, GESAMTHOEHE, RUECKPFOSTEN_VERSATZ

QUER_B, QUER_H, HOLM_H = 160, 80, 60
RAD_D, ROLLEN_H, NACHLAUF, RAD_B = 80, 110, 44, 37  # Blickle LK-SPO 80K-FI
PLATTE_X, PLATTE_Y, LOCH_X, LOCH_Y = 100, 85, 80, 60
KANAL = 28
Z_QUER_OBEN = ROLLEN_H+QUER_H
Z_ABLAGE = Z_QUER_OBEN+HOLM_H+18
FZ, FH = 2600, 160  # statischer Nennprüfwert aus Vorgänger + Sensitivität, nicht kombiniert bestätigt


def auflagerstreifen():
    rand, mitte, kanal = QUER_B/2, LOCH_Y/2, KANAL/2
    return ((-rand, -mitte-kanal), (-mitte+kanal, mitte-kanal), (mitte+kanal, rand))


def werte(stell_x):
    ein = einrueckung(stell_x)
    # Radkontur allein für planare Schwenkhülle; Feststeller und Gabel sind nicht enthalten.
    rad_huelle = hypot(NACHLAUF+RAD_D/2, RAD_B/2)
    # Einzelrad für den symmetrischen Balken auf den Mitten der 70-mm-Holme.
    L = C3.breite-HOLM
    a, b = (e-HOLM/2 for e in ein)
    r_min = FZ*min(a-NACHLAUF, b-NACHLAUF)/L
    r_max = FZ-r_min
    biegemoment = max(FZ*p*(L-p)/L for p in (a-NACHLAUF, a+NACHLAUF, b-NACHLAUF, b+NACHLAUF))
    sigma = biegemoment/(QUER_B*QUER_H**2/6)
    # Nur Sensitivität: gesamtes Rollmoment um x an EINEM Holmauflager, orientiert quer zum Riegel.
    m = FZ*NACHLAUF+FH*Z_QUER_OBEN
    exz = m/r_max
    return rad_huelle, r_min, r_max, biegemoment, sigma, exz


@dataclass(frozen=True)
class Rampenkontur:
    durchmesser: int
    bauhoehe: int
    gesamthoehe: int


def d1_vergleich(stell_x, lauf, *, rad=RAD_D, rolle=ROLLEN_H, e=NACHLAUF, quer_h=QUER_H,
                 ablage_zwischen_holmen=False):
    # Durchgehende tiefe Hülle in x; Querträger und Räder liegen jeweils auf gleicher y-Linie.
    abl = rolle+quer_h+18+(0 if ablage_zwischen_holmen else HOLM_H)
    return vergleich(Rampenkontur(rad, rolle, abl+GESAMTHOEHE-ABLAGEN[0]),
                     lauf, .5, einrueckung(stell_x), e)[:2]


def bericht(stell_x):
    rad, lo, hi, m, sigma, exz = werte(stell_x)
    print(f'C3 Querträger unten: Rad allein R {rad:.1f} mm; Auflager {lo:.0f}…{hi:.0f} N; '
          f'Biegung {m/1000:.0f} Nm / {sigma:.2f} MPa; Teilkontakt-Sensitivität e {exz:.1f} mm.')
    for lauf in (250, 200):
        frei, hoch = d1_vergleich(stell_x, lauf)
        print(f'C3 Querträger unten: D1 {lauf} mm Lauf, Holzabstand {frei:.1f} mm, Hüllhöhe {hoch:.1f} mm; Rolle offen.')
    for name, rolle, e, radius in (('Delta', 178, 55, 117.5), ('Kappa', 170, 48, 112.5)):
        for zwischen in (False, True):
            _, h = d1_vergleich(stell_x, 250, rad=125, rolle=rolle, e=e, quer_h=60,
                                ablage_zwischen_holmen=zwischen)
            print(f'C3 {name}, Ablage {"zwischen" if zwischen else "über"} Holmen: D1-Hüllhöhe {h:.1f} mm.')
        frei, h = d1_vergleich(stell_x, 250, rad=125, rolle=rolle-HOLM_H, e=e, quer_h=60)
        from Planung.KLT.C3.klt_c3_zuschnitt import Y_HINDERNIS
        # Bei Querschub zählt das hinterste Teil inklusive tiefem Holm und ausgeschwenkter Rolle.
        hinten = max(C3.tiefe, C3.tiefe-RAND_Y+radius)
        print(f'C3 {name}, Holme unten: D1 Holz/Hüllhöhe {frei:.1f}/{h:.1f} mm; '
              f'Querschub frühestens ab Vorderkante y < {Y_HINDERNIS[0]-hinten:g} mm nominal.')


def seitenholme_unten(stell_x):
    # Volle Pfostenauflage: Querträger 180 mm tief, letzter bei y = 260…440.
    # Schraubbild der Rolle bleibt auf der Achse y = 100/340; nicht mit Trägermitte verwechseln.
    from Planung.KLT.C3.klt_c3_spur import X_ROHR
    holmabstand = X_ROHR[0]-(stell_x+HOLM)
    return holmabstand, 170-H_ROHR, d1_vergleich(stell_x, 250, rad=125, rolle=170-HOLM_H, e=48, quer_h=60)


def seitenholmezeichnung(stell_x):
    from Planung.KLT.C3.klt_c3_spur import X_ROHR, X_SCHACHT
    s, x0, z0 = .54, 814, 370
    def rect(x, z, b, h, fuell):
        return f'<rect x="{x0-s*(x+b):g}" y="{z0-s*(z+h):g}" width="{s*b:g}" height="{s*h:g}" fill="{fuell}" stroke="#475563"/>'
    teile = [rect(0, 170-HOLM_H, HOLM, HOLM_H, '#d3a462'),
             rect(C3.breite-HOLM, 170-HOLM_H, HOLM, HOLM_H, '#d3a462'),
             rect(0, 170, C3.breite, 60, '#efd6ab'),
             rect(30, 230, C3.breite-60, 18, '#cbe1c9'),
             rect(X_ROHR[0]-stell_x, 0, X_ROHR[1]-X_ROHR[0], H_ROHR, '#cf9989'),
             rect(X_SCHACHT[0]-stell_x, 0, X_SCHACHT[1]-X_SCHACHT[0], 40, '#c9c0cb')]
    teile += [rect(x-40, 0, 80, 170, '#b6d2db') for x in (X_RECHTS-stell_x, C3.breite-220)]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="910" height="480" viewBox="0 0 910 480" role="img" aria-labelledby="title">
 <title id="title">C3 · Querträger oben und Längsholme außen unten</title>
 <style>text {{font:16px system-ui,sans-serif;fill:#182630}} .h {{font:bold 25px system-ui,sans-serif}}</style>
 <rect width="910" height="480" fill="white"/>
 <text class="h" x="30" y="39">C3 · Außen liegende Holme unter dem Querträger</text>
 <text x="30" y="68">Blick vom Gang · Prüfkandidat Kappa, Räder symbolisch · Rohr und Kabelschacht projiziert</text>
 <text x="30" y="108">Querträger stützt Pfostenfüße und Ablage. Tiefe Holme liegen seitlich neben dem Rohr.</text>
 <text x="30" y="137">Keine Tragfähigkeits-, Freigang- oder Montagefreigabe.</text>
 {''.join(teile)}
 <path d="M95,370h733" stroke="#51606a"/>
 <text x="30" y="406">Kleinster Abstand im Nennquerschnitt: Rohr oben 20 mm zum Querträger.</text>
 <text x="30" y="434">Tiefer rechter Holm: seitlich rund 53 mm zum Rohr. Gabel und Pedal separat prüfen.</text>
 <text x="30" y="462">Ablage oben 248 mm bei 170 mm Rolle + 60 mm Querträger + 18 mm Platte.</text>
</svg>
'''


def hoehenzeichnung():
    rolle, quer_h, ablage = 178, 60, 18  # Delta-Vergleich
    skizzen = []
    for x0, holm, zwischen in ((35, 70, False), (475, 30, True)):
        s, sz, z0 = .3, .59, 350
        def rect(x, z, b, h, farbe):
            return f'<rect x="{x0+x*s:g}" y="{z0-(z+h)*sz:g}" width="{b*s:g}" height="{h*sz:g}" fill="{farbe}" stroke="#51606a"/>'
        oben = rolle+quer_h+(0 if zwischen else HOLM_H)+ablage
        skizzen += [rect(0, rolle, C3.breite, quer_h, '#efd6ab'),
                    rect(30, oben-ablage, C3.breite-60, ablage, '#cbe1c9')]
        skizzen += [rect(x, rolle+quer_h, holm, HOLM_H, '#d3a462') for x in (0, C3.breite-holm)]
        skizzen += [rect(x-38, 0, 76, rolle, '#b6d2db') for x in (342.5, 1058)]
        titel = 'Ablage zwischen schmalen Holmen' if zwischen else 'Ablage auf breiten Holmen'
        skizzen.append(f'<text x="{x0}" y="113">{titel}</text>')
        skizzen.append(f'<text x="{x0+92}" y="{z0-oben*sz-10:g}">Ablage oben {oben} mm</text>')
        skizzen.append(f'<path d="M{x0-6},{z0}h396" stroke="#51606a"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="910" height="454" viewBox="0 0 910 454" role="img" aria-labelledby="title">
 <title id="title">C3 · Zwei Ablagehöhen bei direkter Rollenmontage</title>
 <style>text {{font:16px system-ui,sans-serif;fill:#182630}} .h {{font:bold 25px system-ui,sans-serif}}</style>
 <rect width="910" height="454" fill="white"/>
 <text class="h" x="30" y="37">C3 · Hohe Rolle, zwei mögliche Ablagehöhen</text>
 <text x="30" y="66">Blick vom Gang · Vergleich mit TENTE Delta (178 mm) und durchlaufendem Querträger (60 mm)</text>
 {''.join(skizzen)}
 <text x="35" y="383">70-mm-Holme: Ablage darüber, freie Breite 1218 mm.</text>
 <text x="475" y="383">30-mm-Holme: 1218 mm lichte Breite an der Ablage.</text>
 <text x="35" y="409">Querauflagen und Befestigung noch offen.</text>
 <text x="475" y="409">Keine seitliche Holzauflage für die Ablage.</text>
 <text x="35" y="436">Höhen ab ebenem Radaufstand. Vergleich ohne Festigkeits-, Freigang- oder Montagefreigabe.</text>
</svg>
'''


def zeichnung(stell_x):
    s, x, y = .57, 78, 310
    rails = [(0, HOLM), (C3.breite-HOLM, C3.breite)]
    achsen = (X_RECHTS-stell_x, C3.breite-einrueckung(stell_x)[1])
    def plan(x0, y0, b, t, typ):
        return f'<rect class="{typ}" x="{x+s*x0:g}" y="{y+s*(C3.tiefe-y0-t):g}" width="{s*b:g}" height="{s*t:g}"/>'
    teile = []
    for a in (RAND_Y, C3.tiefe-RAND_Y):
        teile.append(plan(0, a-QUER_B/2, C3.breite, QUER_B, 'quer'))
        for l, r in auflagerstreifen():
            teile.append(plan(HOLM, a+l, C3.breite-2*HOLM, r-l, 'auflage'))
        teile.extend(plan(b-PLATTE_X/2, a-PLATTE_Y/2, PLATTE_X, PLATTE_Y, 'platte') for b in achsen)
    teile += [plan(a, 0, b-a, C3.tiefe-RUECKPFOSTEN_VERSATZ, 'holm') for a, b in rails]
    z0, sz = 655, .63
    def front(a, z, b, h, typ):
        return f'<rect class="{typ}" x="{x+s*a:g}" y="{z0-sz*(z+h):g}" width="{s*b:g}" height="{sz*h:g}"/>'
    frontteile = [front(0, ROLLEN_H, C3.breite, QUER_H, 'quer')]
    frontteile += [front(a, Z_QUER_OBEN, b-a, HOLM_H, 'holm') for a, b in rails]
    frontteile.append(front(30, Z_ABLAGE-18, C3.breite-60, 18, 'auflage'))
    frontteile += [front(a-40, 0, 80, ROLLEN_H, 'platte') for a in achsen]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="910" height="724" viewBox="0 0 910 724" role="img" aria-labelledby="title">
 <title id="title">C3 · Durchlaufende Querträger unter den Längsholmen</title>
 <style>text {{font:16px system-ui,sans-serif;fill:#182630}} .h {{font:bold 25px system-ui,sans-serif}} .quer {{fill:#efd6ab;stroke:#694b2d}} .holm {{fill:#d3a462;stroke:#694b2d}} .auflage {{fill:#cbe1c9;stroke:#487757}} .platte {{fill:#91bcc64c;stroke:#28586c;stroke-dasharray:5 3}}</style>
 <rect width="910" height="724" fill="white"/>
 <text class="h" x="30" y="35">C3 · Querträger unter den Längsholmen</text>
 <text x="30" y="62">Draufsicht: Bedienfront unten, ab rechter Rahmenkante in +x nach links wie am Stellplatz.</text>
 <g transform="translate(884 0) scale(-1 1)">{''.join(teile)}</g>
 <text x="30" y="339">Grün: drei Auflagerstreifen je Querträger. Zwei 28-mm-Kanäle für Durchgangsbolzen als Vergleich.</text>
 <text x="30" y="366">Blau: Plattenlage und Rollenhöhe, keine vollständige Schwenk- oder Pedalhülle.</text>
 <text x="30" y="393">Die seitlichen Auflagerstreifen auf den Holmen bleiben. Die Querauflage ändert sich gegenüber #5.</text>
 <text x="30" y="453">Vorderansicht vom Gang · 60 mm hohe Holme liegen auf den 80 mm hohen Querträgern.</text>
 <g transform="translate(884 0) scale(-1 1)">{''.join(frontteile)}</g>
 <path d="M58,655h768" stroke="#506273"/>
 <text x="30" y="690">Querträger unten {ROLLEN_H} mm · Holm unten {Z_QUER_OBEN} mm · Ablage oben {Z_ABLAGE} mm jeweils ab ebenem Boden.</text>
 <text x="30" y="713">Prüfentwurf für C3, keine Änderung für C4 und kein Bohr-, Park- oder Fahrnachweis.</text>
</svg>
'''
