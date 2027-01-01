#!/usr/bin/env python3
"""Prüfgeometrie und statische Vergleichsrechnungen für den mobilen C3-Unterbau."""

from math import hypot

from klt_c3_fahrwerk import (
    C3, LAUF, STELLPLATZ_EINRUECKUNG, STELLPLATZ_VARIANTE, inter_rollen_unterkanten,
)

HOLM, QUER = 60, 80
ROLLENHOEHE, ABSENKUNG = 105, 70
SOHLE = (120, 100, 12)
KOPF = (-35, 103, 80, 20)  # u ab Lenkachse positiv zur Rahmenmitte, Breite in y, Dicke
PROFIL = (50, 30, 4)
HOLZLOECHER = (40, 88), (-20, 20)
ROLLENLOECHER = (-38.5, 38.5), (-30, 30)
KOPFUEBERSTAND_UNTEN = 20  # Hülle für Mutter, Scheibe und Gewinde unter Kopfplatte
# Konstruktive Maximalhüllen, noch am Muster nachzuweisen:
ROLLENKOPF = 10  # ab Unterseite der Rollenplatte nach unten
H_ROHR, X_ROHR = 150, (702.5, 797.5)
H_SCHACHT, X_SCHACHT = 40, (1047.5, 1132.5)
X_ACHSE = (920, 1758)  # Aufmaßkoordinate ab P0
R_CAD = 101
STOSS_U, STOSS_Y, STOSS_Z = 60, 60, (15, 45)
FUSS_SEITE = (36, -48, 32, (-38, -14, 10, 26))
FUSS_QUER = (26, -54, 36, (-46, -22, 18, 30))


def querreaktion(f, m, a, l):
    """Ein Querriegel als Einfeldträger; N, Nmm, mm. Vorzeichen von m frei."""
    rechts = (f * a + m) / l
    links = f - rechts
    # Moment links und rechts unmittelbar am Kraft- und Momentenangriff.
    return links, rechts, max(abs(links * a), abs(links * a + m))


def vorrechnung(f, h=0):
    e = 31  # aufgerundete CAD-Kontaktzone, nicht realer Gitterkontakt
    m_platte = f * e + h * ROLLENHOEHE
    m_holz = f * e + h * STELLPLATZ_VARIANTE.bauhoehe
    m_torsion = h * e
    l = C3.breite - 2 * HOLM
    a = (STELLPLATZ_EINRUECKUNG[0] - HOLM, l - STELLPLATZ_EINRUECKUNG[1] + HOLM)
    faelle = [querreaktion(f, s * m_holz, u, l) for u in a for s in (-1, 1)]
    q_stoss = max(abs(q) for r in faelle for q in r[:2])
    m_quer = max(r[2] for r in faelle)
    bx, by, t = PROFIL
    flaeche = bx * by - (bx - 2*t) * (by - 2*t)
    wx = (bx * by**3 - (bx - 2*t) * (by - 2*t)**3) / (6 * by)
    # Größtes Moment unabhängig von der Richtung auf der schwachen Profilachse.
    profil = f / flaeche + m_holz / wx
    # Elastische, symmetrische Stahl-Schraubengruppe; Druckkontakt nicht angerechnet.
    x, y = ROLLENLOECHER[0][1], ROLLENLOECHER[1][1]
    zug = m_platte * hypot(1/(4*x), 1/(4*y))
    schub = h/4 + m_torsion/(4*hypot(x, y))
    return m_platte, m_holz, q_stoss, m_quer, profil, zug, schub


def freigang():
    """Nennreserven für die gerade Spur auf Ebene; keine Abzüge für Toleranzen."""
    x = X_ACHSE[0]
    # Rechts wächst u in +x. Maßgebend sind alle Teile unterhalb der Holzunterkante.
    min_x = x + min(KOPF[0], -SOHLE[0]/2, -R_CAD)
    max_x = x + max(KOPF[1], SOHLE[0]/2, R_CAD)
    return STELLPLATZ_VARIANTE.bauhoehe - H_ROHR, min_x - X_ROHR[1], X_SCHACHT[0] - max_x


def detailzeichnung():
    teile = []

    def box(x, y, w, h, k):
        teile.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="{k}"/>')

    def loch(x, y, d=8):
        teile.append(f'<circle cx="{x}" cy="{y}" r="{d/2}" class="loch"/>')

    def text(x, y, s, k=''):
        teile.append(f'<text x="{x}" y="{y}" class="{k}">{s}</text>')

    text(28, 42, 'C3 · Anschlüsse des rollenden Grundrahmens', 'titel')
    text(28, 68, 'Verworfener Stahlvergleich · wegen Sonderanfertigung nicht für C3 verwenden')
    text(28, 113, 'A · Rollenaufnahme: Draufsicht (Holz ausgeblendet)', 'kopf')
    x, y = 170, 195
    bx, by, bd = SOHLE
    u0, u1, kb, kd = KOPF
    box(x-bx/2, y-by/2, bx, by, 'stahl')
    box(x+u0, y-kb/2, u1-u0, kb, 'kontur')
    box(x-PROFIL[0]/2, y-PROFIL[1]/2, *PROFIL[:2], 'stahl')
    for u in HOLZLOECHER[0]:
        for v in HOLZLOECHER[1]:
            loch(x+u, y+v, 9)
    for u in ROLLENLOECHER[0]:
        for v in ROLLENLOECHER[1]:
            loch(x+u, y+v)
    loch(x, y, 4)
    text(300, 157, f'Sohle {bx} × {by} × {bd}, 4 × M8 bei u = ±38,5 / y = ±30')
    text(300, 183, f'Kopf {u1-u0} × {kb} × {kd}, u = {u0} bis +{u1}, 4 × Ø9 bei u = 40/88 / y = ±20')
    text(300, 209, 'u = 0: Lenkachse · +u zur Rahmenmitte; links und rechts spiegeln')
    text(300, 235, 'Kopf gestrichelt, Profil mittig; Rolle unter der Sohle')
    text(28, 285, 'A · Schnitt durch die Lenkachse, Blick in Richtung y', 'kopf')
    x, z = 170, 388
    box(68, z-60, 225, 60, 'holz')
    box(x+u0, z, u1-u0, kd, 'stahl')
    box(x-PROFIL[0]/2, z+kd, PROFIL[0], ABSENKUNG-kd-bd, 'stahl')
    box(x-bx/2, z+ABSENKUNG-bd, bx, bd, 'stahl')
    box(x-52.5, z+ABSENKUNG, 105, 4, 'rolle')
    for u in HOLZLOECHER[0]:
        box(x+u-4, z-55, 8, 55+kd+KOPFUEBERSTAND_UNTEN, 'loch')
    for u in ROLLENLOECHER[0]:
        box(x+u-4, z+ABSENKUNG-10, 8, 10+ROLLENKOPF, 'loch')
    text(315, 337, 'z = 235 · Unterseite der Ablage / Holzoberkante, Schraubensitze bündig')
    text(315, 382, 'z = 175 · Holzunterkante, kein Unterzug im Rohrband')
    text(315, 418, 'Kopf und Sohle am Profil: umlaufende Nähte, a = 3 als Prüfmaß')
    text(315, 452, 'z = 105 · Rollenanlage; Schraubenhülle nach unten bis z = 95')
    text(28, 523, 'B · Querriegelstoß: Draufsicht, rechte Seite dargestellt', 'kopf')
    x, y = 145, 642
    box(x-HOLM, y-93, HOLM, 187, 'holz')
    box(x, y-QUER/2, 165, QUER, 'holz')
    for sign in (-1, 1):
        box(x, y-46 if sign == -1 else y+40, 75, 6, 'stahl')
        box(x, y-72 if sign == -1 else y+40, 6, 32, 'stahl')
        box(x-44, y+sign*STOSS_Y-3, 50, 6, 'loch')
    box(x+STOSS_U-4, y-51, 8, 102, 'loch')
    text(340, 571, 'Zwei Winkel 75 × 32 × 60 hoch, t = 6; am Stoß gespiegelt')
    text(340, 597, 'Durch Querholz: 1 × M8, Achse 60 ab Stoß und 30 über Unterkante')
    text(340, 623, 'In Holm: je Winkel 2 × Ø6 × 50, y = ±60 ab Achse des Riegels')
    text(340, 649, 'Schraubenhöhen: 15/45 über Unterkante (Holzrand 15)')
    text(340, 675, 'Holm-Endabstand: mindestens 33 hinten / 40 vorn')
    text(340, 701, 'Alle Beschläge einschließlich Köpfen auf oder über z = 175')
    text(28, 783, 'C · Pfostenfuß: Seitenfläche und senkrechte Stirnfläche', 'kopf')
    for x, p, holz, k in ((102, FUSS_SEITE, 45, 'Seite'), (233, FUSS_QUER, 30, 'Quer')):
        b, unten, oben, bohrungen = p
        z = 907  # Stoß = Holzoberkante
        box(x-30, z, 60, 60, 'holz')
        box(x-holz/2, z-100, holz, 100, 'holz')
        box(x-b/2, z-oben, b, oben-unten, 'stahl')
        for a in bohrungen:
            loch(x, z-a, 5)
        text(x-20, 993, k)
    text(340, 825, 'Zwei eingelassene Bleche, t = 4; Stoß bei z = 235')
    text(340, 851, 'Seite: 36 × 80, Achsen bei −38 / −14 / +10 / +26 zum Stoß')
    text(340, 877, 'Quer: 26 × 90, Achsen bei −46 / −22 / +18 / +30 zum Stoß')
    text(340, 903, 'Je Blech 4 × Senkkopf-Holzschraube Ø5 × 25 als Hüllmaß')
    text(340, 929, 'Rand der Pfostenflächen zur Schraubenachse: 22,5 / 15')
    text(340, 955, 'Bandachsen hinten: Seite +38, Rückseite +58; keine Bohrpunkte')
    body = '\n  '.join(teile)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1030" height="1020" viewBox="0 0 1030 1020" role="img" aria-labelledby="t">
  <title id="t">C3: Prüfzeichnung für Rollenaufnahme, Querriegelstoß und Pfostenfuß</title>
  <style>
    text {{font:15px system-ui,sans-serif;fill:#17212b}} .titel {{font:bold 26px system-ui,sans-serif}}
    .kopf {{font:bold 18px system-ui,sans-serif}} .holz {{fill:#f5d9a8;stroke:#815728}}
    .stahl {{fill:#c5d8e4;stroke:#426779}} .kontur {{fill:none;stroke:#426779;stroke-dasharray:5 3}}
    .rolle {{fill:#91beba;stroke:#235d5c}} .loch {{fill:#fff;stroke:#17212b}}
  </style>
  <rect width="1030" height="1020" fill="white"/>
  {body}
</svg>
'''


def bericht():
    assert ROLLENHOEHE + ABSENKUNG == STELLPLATZ_VARIANTE.bauhoehe
    assert STELLPLATZ_EINRUECKUNG[1] - HOLM + KOPF[0] >= 0
    assert STOSS_U < STELLPLATZ_EINRUECKUNG[1] - HOLM + HOLZLOECHER[0][0]
    vert, rohr, schacht = freigang()
    assert min(vert, rohr, schacht) > 0
    print(f'Anschlusshülle gerade Spur: vertikal Rohr {vert:g}; seitlich Rohr {rohr:g}, Schacht {schacht:g} mm.')
    a, b, t = PROFIL
    profil_flaeche = a*b - (a-2*t)*(b-2*t)
    profil_hoehe = ABSENKUNG - SOHLE[2] - KOPF[3]
    kassetten = 4 * (SOHLE[0]*SOHLE[1]*SOHLE[2] + (KOPF[1]-KOPF[0])*KOPF[2]*KOPF[3]
                     + profil_flaeche*profil_hoehe)
    winkel = 8 * (75+32-6)*6*60
    laschen = 4 * 4 * sum(b*(oben-unten) for b, unten, oben, _ in (FUSS_SEITE, FUSS_QUER))
    print(f'Stahl-Zusatzmasse brutto (ohne Befestiger): {(kassetten+winkel+laschen)*7.85e-6:.1f} kg.')
    for f, h in ((500, 0), (1400, 0), (2400, 0), (2500, 0), (2500, 160)):
        mp, mh, q, m, sig, ft, fv = vorrechnung(f, h)
        print(f'Fz={f}, H={h} N: M Platte/Holz {mp/1000:.1f}/{mh/1000:.1f} Nm; '
              f'Stoß |V| {q:.0f} N; Querholz |M| {m/1000:.1f} Nm; '
              f'Profil σ {sig:.1f} N/mm²; Rollenbolzen Z/S {ft:.0f}/{fv:.0f} N.')
    h = STELLPLATZ_VARIANTE.bauhoehe
    konturen = {
        'Sohle samt Rollenschrauben': (-SOHLE[0]/2, SOHLE[0]/2, ROLLENHOEHE - ROLLENKOPF),
        'Kopf samt Holzbolzen': (KOPF[0], KOPF[1], h - KOPF[3] - KOPFUEBERSTAND_UNTEN),
    }
    rampe = inter_rollen_unterkanten(LAUF, konturen=konturen)
    print('D1, Nennrampe: ' + '; '.join(f'{name} {frei:.1f} mm' for name, frei in rampe.items()))
    assert min(rampe.values()) > 0
    # Unabhängige Referenz: mittige Einzellast ohne eingeleitetes Moment.
    assert querreaktion(1000, 0, 500, 1000) == (500, 500, 250000)
    assert vorrechnung(2400, 0)[2] < vorrechnung(2400, 160)[2]
