"""Geometrischer und statischer Vergleich der Kaufanschlüsse für #4."""

from math import hypot, pi

from Planung.KLT.C3.klt_c3_spur import H_ROHR, X_ROHR
from Planung.KLT.C3.klt_c3_fahrwerk import C3, LAUF, inter_rollen_unterkanten
from Planung.KLT.klt_uebersicht import KNOTEN_OBEN, KNOTEN_UNTEN, PFOSTEN_TIEFE, RUECKPFOSTEN_VERSATZ
from Planung.KLT.Archiv.C3.klt_c3_holzaufnahme import EINRUECKUNG, HOLM, RIEGEL_TIEFE, schnittgroessen

SITZ_Z, UNTERLAPP_Z, ENDE_Z = 205, 145, 175
KOERPER_Z = 235
AUSLAUF = 108  # ab Rahmenaußenkante bis zum Ende der tieferen Stoßkontur
BOLZEN_Y = 50  # je Seite ab Riegelmitte
BOLZEN_D = 8
NASE_B, NASE_L, NASE_T, TASCHE_T = 20, 60, 12, 13  # zentrisch im verdeckten Stoß
FUSS_TIEFE, NP_AB_ENDE, NP_NEU_Z = 80, 50, 25  # einteiliger Prüf-Fuß, seitliches NP-Blech
SCHEIBE = (40, 8.4)
ROHR_AB_AUSSENKANTE = 122.5  # x = 702,5 ab P0, nominale Rahmenkante x = 580
# Simpson NP20/40/120, Mittelpunkte aus Hersteller-IFC, quer und längs der Platte.
NP_LOECHER = [(q, z) for q in (-10, 10) for z in (-50, -10, 30)] + [(0, z) for z in (-30, 10, 50)]
NP_MITTE_Z = 5  # Prüfposition der Platte relativ zum Fußstoß
BAND_TASCHENZ = -1  # Mittelpunkt des Lochpaars relativ zur Holmoberkante
BAND_Y = 135  # ab jeweiligem Holmende, zur Seitenmitte
BAND_AUFSATZ = (82, 185, 30, 35)  # y von/bis, x-Breite, zusätzliche Höhe; integral
BAND_B = 25  # BAN202510, Lochbild S. 3: 20 längs, 10 quer versetzt
CSA_D_EFF = 1.1 * 3.15  # EC5 8.7.1, Schraubenkern aus ETA-04/0013 A2


def ueberblattung(f, h):
    """Zwei vertikale Reaktionslinien; V/M-Hüllen konservativ an einem Stoß."""
    _, v, _, _, _, _, _, m = schnittgroessen(f, h)
    q_max = v/2 + m/(2*BOLZEN_Y)
    # Ein maximaler Momentenanteil liegt auch bei kleinerem positiven V vor.
    # Dies ist keine allgemeine Auftriebslastkombination; Bandlasten separat.
    zug_ohne_bandsystem = m/(2*BOLZEN_Y)
    druck = q_max / (HOLM * RIEGEL_TIEFE/2)
    flaeche = pi*(SCHEIBE[0]**2-SCHEIBE[1]**2)/4
    return q_max, zug_ohne_bandsystem, druck, zug_ohne_bandsystem/flaeche


def np_achsen():
    """Zwei mittige Schraubenachsen im Pfosten und eine im Holm sind geometrisch prüfbar."""
    return sorted(z+NP_MITTE_Z for q, z in NP_LOECHER if q == 0)


def fussvergleich():
    # Anforderungen aus den getrennten Bandfällen, nicht Einwirkungen auf denselben Beschlag.
    laengs = hypot(567 + 160*38/11.25, 160)
    quer = hypot(176 + 160*58/7.5, 160)
    eine = 1490 * .60 / 1.30  # Produktvergleich CSA5.0X25, C24, Platte 2 mm
    return laengs, quer, eine


def formschluss(h):
    """Pressungen je Richtung, jeweils auf nur eine unbeschädigte Nasenflanke."""
    ax, ay = NASE_L*NASE_T, NASE_B*NASE_T
    return h/ax, h/ay, h/(NASE_B*NASE_L)


def fussrandabstaende():
    """Neue Prüflage: zwei Achsen bei +55 und zwei bei −25, getrennt von Bandlöchern."""
    seite, _, _ = fussvergleich()
    cos_holm = 160/seite
    cos_pfosten = (1-cos_holm**2)**.5
    ecken = [NP_AB_ENDE+q for q, z in NP_LOECHER if z == 30 and q]
    assert sorted(ecken) == [40, 60]
    # Beide Vorzeichen der horizontalen Sensitivität, Stahllasche nach außen.
    return (
        ('Pfosten Rand', min(ecken[0], FUSS_TIEFE-ecken[-1]), (5+2*cos_holm)*CSA_D_EFF),
        ('Pfosten Ende', 30+NP_NEU_Z, (10+5*cos_pfosten)*CSA_D_EFF),
        ('Holm Rand', min(50-NP_NEU_Z, KOERPER_Z-ENDE_Z-50+NP_NEU_Z), (5+2*cos_pfosten)*CSA_D_EFF),
        ('Holm Ende', ecken[0], (10+5*cos_holm)*CSA_D_EFF),
        ('Holm Schraubenabstand', ecken[-1]-ecken[0], .7*(5+5*cos_holm)*CSA_D_EFF),
        ('Pfosten Schraubenabstand', ecken[-1]-ecken[0], .7*5*CSA_D_EFF),
    )


def bandanschluss(h=160):
    """Direkter Seitenbandanschluss am Holm; vorne und hinten spiegelgleich."""
    lauf = C3.tiefe - RUECKPFOSTEN_VERSATZ - PFOSTEN_TIEFE/2 - BAND_Y
    hub = KNOTEN_OBEN - KNOTEN_UNTEN + 38 - BAND_TASCHENZ
    laenge = hypot(lauf, hub)
    vert = h*hub/lauf
    cos, sin = lauf/laenge, hub/laenge
    dy, dz = (20*cos+10*sin)/2, (20*sin-10*cos)/2
    loecher = [(BAND_Y-dy, BAND_TASCHENZ-dz), (BAND_Y+dy, BAND_TASCHENZ+dz)]
    a4t, a4c = (5+2*sin)*CSA_D_EFF, 5*CSA_D_EFF
    a3t = (10+5*cos)*CSA_D_EFF
    y0, y1, _, hoehe = BAND_AUFSATZ
    abstaende = (
        ('oben, belastet', hoehe-loecher[1][1], a4t),
        ('unten, unbelastet', loecher[0][1]+KOERPER_Z-SITZ_Z, a4c),
        ('Reihenabstand quer zur Faser', 2*dz, .7*5*CSA_D_EFF),
        ('Stufenende y, beidseitig konservativ', min(loecher[0][0]-y0, y1-loecher[1][0]), a3t),
    )
    # 25-mm-Band: kleinste mögliche z-Projektion zweier aufeinanderfolgender Löcher.
    dz_25 = 20*sin - 10*cos
    return laenge, vert, hypot(h, vert), loecher, abstaende, (a4t+a4c+dz_25, a4t+a4c+20*cos)


def zeichnung():
    loecher = []
    for q, z in NP_LOECHER:
        farbe = 'auswahl' if q == 0 else 'loch'
        loecher.append(f'<circle cx="{118+2*q}" cy="{573-2*(z+NP_MITTE_Z)}" r="5" class="{farbe}"/>')
    muster = '\n  '.join(loecher)
    bandl, _, _, bandloecher, _, _ = bandanschluss()
    dy = (C3.tiefe-RUECKPFOSTEN_VERSATZ-PFOSTEN_TIEFE/2-BAND_Y)/bandl
    dz = (1-dy**2)**.5
    bandumriss = ' '.join(f'{36+2*(BAND_Y+s*dy+q*dz):.1f},{1300-2*(BAND_TASCHENZ+s*dz-q*dy):.1f}'
                          for s, q in ((-20, -BAND_B/2), (80, -BAND_B/2), (80, BAND_B/2), (-20, BAND_B/2)))
    band_svg = '\n  '.join(f'<circle cx="{36+2*y:.1f}" cy="{1300-2*z:.1f}" r="5" class="auswahl"/>'
                            for y, z in bandloecher)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="1450" viewBox="0 0 1060 1450" role="img" aria-labelledby="t">
  <title id="t">C3: Überblattung und gekaufte Pfostenlaschen</title>
  <style>
    text {{font:15px system-ui,sans-serif;fill:#17212b}} .titel {{font:bold 26px system-ui,sans-serif}}
    .kopf {{font:bold 18px system-ui,sans-serif}} .holm {{fill:#edc796;stroke:#815728}}
    .quer {{fill:#f8dfb6;stroke:#815728}} .stahl {{fill:#c5d8e4;stroke:#426779}}
    .loch {{fill:white;stroke:#426779}} .auswahl {{fill:#fff4c6;stroke:#8c5f16}}
    .linie {{fill:none;stroke:#526777;stroke-dasharray:4 3}}
  </style>
  <rect width="1060" height="1450" fill="white"/>
  <text x="29" y="40" class="titel">C3 · Kaufteile am Querriegelstoß und Pfostenfuß</text>
  <text x="29" y="67">Nicht weiterverfolgt · erfordert mehr als geradlinigen Zuschnitt · Maße in mm</text>
  <text x="29" y="114" class="kopf">B · Querschnitt am rechten Holm, ab Außenkante nach innen</text>
  <path d="M70 175H210V235H70Z" class="holm"/>
  <path d="M70 235H210V175H375V295H{70+2*AUSLAUF}L210 355H70Z" class="quer"/>
  <rect x="132" y="198" width="16" height="134" class="stahl"/>
  <rect x="{140-SCHEIBE[0]}" y="202" width="{2*SCHEIBE[0]}" height="6" class="stahl"/>
  <rect x="{140-SCHEIBE[0]}" y="323" width="{2*SCHEIBE[0]}" height="6" class="stahl"/>
  <path d="M315 165V365" class="linie"/>
  <text x="416" y="173">Holzoberkante und Ablageauflage: z = {KOERPER_Z}</text>
  <text x="416" y="204">Überblattung {HOLM} breit × {RIEGEL_TIEFE} tief; Druckfläche bei z = {SITZ_Z}</text>
  <text x="416" y="235">2 × M8 vertikal, mittig in der Holm-Breite, y = ±{BOLZEN_Y} ab Riegelachse</text>
  <text x="416" y="266">Sondertiefe bis z = {UNTERLAPP_Z}; rechts nur bis x = {AUSLAUF} ab Rahmenaußenkante</text>
  <text x="416" y="297">Rohrband beginnt bei x = {ROHR_AB_AUSSENKANTE:g}; dort kein Stoßteil unter z = {ENDE_Z}</text>
  <text x="416" y="328">M8 nur als Zughalter prüfen; seitlichen Formschluss siehe D</text>
  <text x="29" y="407" class="kopf">C · Fuß: seitliches NP-Lochbild und 35-mm-Platte an der Stirnseite</text>
  <rect x="73" y="425" width="90" height="148" class="holm"/>
  <rect x="47" y="573" width="142" height="123" class="holm"/>
  <rect x="78" y="443" width="80" height="240" class="stahl"/>
  {muster}
  <path d="M47 573H189" class="linie"/>
  <rect x="252" y="425" width="60" height="148" class="holm"/>
  <rect x="252" y="573" width="142" height="123" class="holm"/>
  <rect x="242" y="483" width="70" height="192" class="stahl"/>
  <path d="M242 573H394" class="linie"/>
  <text x="445" y="462">NP20/40/120: Ø5 gemäß Hersteller-IFC; mittige Achsen markiert</text>
  <text x="445" y="493">Prüflage: Plattenmitte +5 zum Fuß, mittige Löcher bei −25/+15/+55</text>
  <text x="445" y="524">Seitenband bei +38 liegt im Beschlagbereich: neu abstimmen</text>
  <text x="445" y="555">Stirnplatte: 35 breit auf 30-mm-Pfosten, 5 nach außen versetzt</text>
  <text x="445" y="586">Kein Überstand zur KLT-Seite; Bewegungsraum und Lochbild am Muster</text>
  <text x="445" y="617">Ohne bestätigte Schraubengruppen keine Tragwirkung ansetzen</text>
  <text x="29" y="728" class="kopf">D · Prüfvarianten für formschlüssigen Stoß und einteilig verbreiterten Seitenfuß</text>
  <rect x="40" y="765" width="140" height="300" class="quer"/>
  <rect x="{110-NASE_B}" y="{915-NASE_L}" width="{2*NASE_B}" height="{2*NASE_L}" class="holm"/>
  <circle cx="110" cy="{915-2*BOLZEN_Y}" r="{BOLZEN_D}" class="loch"/>
  <circle cx="110" cy="{915+2*BOLZEN_Y}" r="{BOLZEN_D}" class="loch"/>
  <text x="202" y="818">Draufsicht in der Druckfuge</text>
  <text x="202" y="849">Holmnase: {NASE_B} × {NASE_L} × {NASE_T}</text>
  <text x="202" y="880">beide Achsen ±{BOLZEN_Y}, außerhalb der Tasche</text>
  <text x="202" y="911">Nase in x und y formschlüssig;</text>
  <text x="202" y="942">{TASCHE_T} tief; Taschenboden nicht als Auflage ansetzen</text>
  <rect x="524" y="765" width="{FUSS_TIEFE*2}" height="180" class="holm"/>
  <rect x="524" y="945" width="246" height="120" class="holm"/>
  <rect x="{524+2*NP_AB_ENDE-40}" y="{945-2*(NP_NEU_Z+60)}" width="80" height="240" class="stahl"/>
  <path d="M524 945H770" class="linie"/>
  <circle cx="604" cy="835" r="5" class="auswahl"/><circle cx="644" cy="835" r="5" class="auswahl"/>
  <circle cx="604" cy="995" r="5" class="auswahl"/><circle cx="644" cy="995" r="5" class="auswahl"/>
  <text x="757" y="813">Seitenfuß: {FUSS_TIEFE} mm tief, x unverändert</text>
  <text x="757" y="844">ab Holmende 40 / 60, am Fuß +55 / −25</text>
  <text x="757" y="875">Nur betrachtete Lochachsen gezeigt</text>
  <text x="757" y="906">Band und Queranschluss offen</text>
  <text x="29" y="1125" class="kopf">E · Seitenband direkt am Holm; vom vorderen Holmende gesehen</text>
  <path d="M36 1300H{36+2*BAND_AUFSATZ[0]}V{1300-2*BAND_AUFSATZ[3]}H{36+2*BAND_AUFSATZ[1]}V1300H455V1360H36Z" class="holm"/>
  <path d="M36 1300V1150H196V1300Z" class="holm"/>
  <rect x="96" y="1130" width="80" height="240" class="stahl"/>
  <path d="M36 1300H455" class="linie"/>
  <polygon points="{bandumriss}" class="stahl"/>
  {band_svg}
  <text x="486" y="1181">Alt: NP-Lasche bei y = 30…70; nur als separater Fußanschluss</text>
  <text x="486" y="1212">Neu: BAN202510, Lochpaar-Mitte y = {BAND_Y}, z = {BAND_TASCHENZ} ab Holmoberkante</text>
  <text x="486" y="1243">Holmaufkantung y = {BAND_AUFSATZ[0]}…{BAND_AUFSATZ[1]}; {BAND_AUFSATZ[2]} breit, +{BAND_AUFSATZ[3]} hoch</text>
  <text x="486" y="1274">Band symbolisch abgeschnitten; kein Bohr- oder Zuschnittplan</text>
  <text x="486" y="1305">Oberen Anschluss, Bandkreuzung und KLT-Hülle neu prüfen</text>
</svg>
'''


def pruefen(stell_x):
    frei = X_ROHR[0]  # nicht die Kante zur rechten Rollenspur, sondern zur äußeren Stoßzone
    abstand = frei - stell_x - AUSLAUF
    assert frei - stell_x == ROHR_AB_AUSSENKANTE
    assert abstand > 0 and ENDE_Z - H_ROHR == 25
    assert HOLM / 2 + SCHEIBE[0] / 2 < HOLM
    assert BOLZEN_Y + SCHEIBE[0] / 2 < RIEGEL_TIEFE / 2
    print(f'Überblattungsoption: tieferer Stoß endet rechts bei x={stell_x+AUSLAUF} mm, '
          f'{abstand:g} mm vor dem Rohrband.')
    for h in (0, 160):
        d, z, p, s = ueberblattung(2500, h)
        print(f'Stoß H={h} N: Drucklinie bis {d:.0f} N, Zug aus Torsion bis {z:.0f} N, '
              f'Holzpressung gemittelt {p:.2f} N/mm², Ø40-Scheibe im Zugvergleich {s:.2f} N/mm².')
    d1 = inter_rollen_unterkanten(LAUF, konturen={
        f'Stoß {achse}': (-achse, AUSLAUF-achse, UNTERLAPP_Z) for achse in EINRUECKUNG
    }, einrueckung=EINRUECKUNG)
    # Jede der beiden Konturen an beiden Achsen geprüft: konservative Oberhülle.
    assert min(d1.values()) > 0
    print(f'Überblattung D1: mindestens {min(d1.values()):.1f} mm für beide konservativen Stoßquader.')
    laengs, quer, eine = fussvergleich()
    print(f'Fuß Anforderungen: Seite {laengs:.0f} N, quer {quer:.0f} N. '
          f'CSA5.0X25 Einzelvergleich {eine:.0f} N; mittige NP-Achsen z={np_achsen()} ab Fuß.')
    assert np_achsen() == [-25, 15, 55]
    # EC5 Tabelle 8.2: Rand und Hirnholzende, nicht der reduzierte Loch-zu-Loch-Abstand.
    a4c, a3c = 5*CSA_D_EFF, 10*CSA_D_EFF
    print(f'CSA ungebohrt in C24: selbst unbelastet Rand ≥ {a4c:.1f} mm, '
          f'Hirnholzende ≥ {a3c:.1f} mm. NP-Außenreihen (12,5 mm) und +15-Loch scheiden aus.')
    assert 45/2-10 < a4c < 45/2 and 30/2 < a4c
    assert 15 < a3c < 55
    a3_bolzen = max(7*BOLZEN_D, 80)
    assert HOLM/2 < a3_bolzen
    assert BOLZEN_Y - NASE_L/2 > BOLZEN_D/2
    assert SITZ_Z - UNTERLAPP_Z - TASCHE_T == 47
    assert TASCHE_T > NASE_T
    print(f'M8 im Lastwechsel längs des Riegels: {HOLM/2:g} mm statt {a3_bolzen:g} mm zum beanspruchten Ende.')
    px, py, wurzel = formschluss(160)
    auflage_min = HOLM*RIEGEL_TIEFE/2 - NASE_B*NASE_L/2
    p_auflage = ueberblattung(2500, 160)[0]/auflage_min
    print(f'Holznase H=160 N: Pressung x/y {px:.2f}/{py:.2f}, '
          f'Wurzelschub gemittelt {wurzel:.2f}, Restauflage {p_auflage:.2f} N/mm².')
    for name, ist, soll in fussrandabstaende():
        print(f'80-mm-Seitenfuß – {name}: {ist:g} / ≥{soll:.1f} mm.')
        assert ist >= soll
    l_band, v_band, t_band, bandloecher, bandr, tiefen = bandanschluss()
    assert SITZ_Z-ENDE_Z < min(tiefen)
    assert abs(bandloecher[1][0]-bandloecher[0][0]) > 10
    assert min(y for y, _ in bandloecher) > NP_AB_ENDE+20
    assert eine < t_band < 2*eine
    print(f'Direktes Seitenband: Länge {l_band:.0f} mm, vertikal {v_band:.0f} N, Zug {t_band:.0f} N. '
          f'Minimale Holzhöhe mit 25-/40-mm-Band {tiefen[0]:.1f}/{tiefen[1]:.1f} mm; verfügbar im Stoß 30 mm.')
    for y, z in bandloecher:
        print(f'  BAN-Loch: y={y:.1f}, z={z:.1f} mm ab Holmende/-oberkante.')
    for name, ist, soll in bandr:
        print(f'  {name}: {ist:.1f} / ≥{soll:.1f} mm.')
        assert ist > soll
    assert eine < laengs < 2*eine  # eine Schraube allein reicht rechnerisch nicht
    assert quer > 2*eine  # keine Produkttragfähigkeit, nur Vergleichsmaßstab
