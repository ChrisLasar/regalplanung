"""Geometrie und Vergleichsrechnungen für C3 mit Holzabsätzen und Kaufteilen."""

from math import hypot, pi

from Planung.KLT.Archiv.C3.klt_c3_anschluesse import R_CAD, ROLLENHOEHE
from Planung.KLT.C3.klt_c3_spur import H_ROHR, X_ROHR, X_SCHACHT, querreaktion
from Planung.KLT.C3.klt_c3_fahrwerk import (
    C3, INTER_ROLLEN_KONTUREN, LAUF, RAND_Y, STELLPLATZ_EINRUECKUNG, STELLPLATZ_VARIANTE,
    inter_rollen_unterkanten,
)

ABSATZ = (220, 150, 70)  # Holz, quer zur Spur × in Einschubrichtung × Tiefe unter Rahmen
EINRUECKUNG = (STELLPLATZ_EINRUECKUNG[0], 180)
RIEGEL_TIEFE = ABSATZ[1]
HOLM, HOEHE = 70, 60
EINLASS = 40  # 30 mm hohe mittlere Zunge je Riegelende, Tasche im Holm 40 mm tief
SCHRAUBEN_X, SCHRAUBEN_Y = 30, 38.5  # Rollenplatte gedreht; Mitten in den Langlöchern
STOSS_Y, STOSS_Z = 50, 30
FUSS_ZUGHEBEL = (11.25, 7.5)  # Seite / Rückseite, für den Prüfvergleich


def geometrie(stell_x):
    """Abstände rechts; bei der Unterkante die Rollebene nicht mit dem Holz verwechseln."""
    halb = max(R_CAD, ABSATZ[0] / 2)
    x = stell_x + EINRUECKUNG[0]
    return (x - halb - X_ROHR[1], X_SCHACHT[0] - x - halb,
            STELLPLATZ_VARIANTE.bauhoehe - H_ROHR)


def schnittgroessen(f, h):
    # Maxima aus zwei möglichen Einzelradpositionen und entgegengesetztem Momentenvorzeichen.
    e = 31
    m_rolle = e*f + ROLLENHOEHE*h
    m_holz = e*f + STELLPLATZ_VARIANTE.bauhoehe*h
    l = C3.breite - 2*HOLM
    a = (EINRUECKUNG[0] - HOLM, l - EINRUECKUNG[1] + HOLM)
    faelle = [querreaktion(f, s*m_holz, u, l) for s in (-1, 1) for u in a]
    m = max(r[2] for r in faelle)
    v = max(abs(q) for r in faelle for q in r[:2])
    w = RIEGEL_TIEFE * HOEHE**2 / 6
    zug = m_rolle*hypot(1/(4*SCHRAUBEN_X), 1/(4*SCHRAUBEN_Y))
    lochschub = h/4 + e*h/(4*hypot(SCHRAUBEN_X, SCHRAUBEN_Y))
    druck_scheibe = zug / (pi*(40**2-8.4**2)/4)
    return m, v, m/w, 1.5*v/(RIEGEL_TIEFE*HOEHE), zug, lochschub, druck_scheibe, m_holz


def auflager():
    return tuple((v - RIEGEL_TIEFE//2, v + RIEGEL_TIEFE//2) for v in (RAND_Y, C3.tiefe - RAND_Y))


def bericht(stell_x):
    rohr, schacht, oben = geometrie(stell_x)
    assert min(rohr, schacht, oben) > 0
    assert min(EINRUECKUNG) - ABSATZ[0]/2 >= HOLM
    assert min(EINRUECKUNG) - HOLM - SCHRAUBEN_X >= 80
    print(f'Holzoption Nennspur: seitlich Rohr/Schacht {rohr:g}/{schacht:g} mm; vertikal Rohr {oben:g} mm.')
    radstand = C3.breite - sum(EINRUECKUNG)
    spur = C3.tiefe - 2*RAND_Y
    diagonal_versatz = (EINRUECKUNG[0] - EINRUECKUNG[1])/2 * spur/hypot(radstand, spur)
    print(f'Ohne vorn rechts: zentrische Last {diagonal_versatz:.1f} mm außerhalb der Diagonale '
          f'(Aufstände in Achsen); linker Holzabsatz ab x={stell_x+C3.breite-EINRUECKUNG[1]-ABSATZ[0]/2:g} mm.')
    delta = (2*((C3.breite-2*HOLM)*RIEGEL_TIEFE - (C3.breite-120)*80)*HOEHE
             + 2*(C3.tiefe-7)*(HOLM-60)*HOEHE + 4*ABSATZ[0]*ABSATZ[1]*ABSATZ[2])*470e-9
    # Gleich große Holzvolumina für Zungen und Taschen heben sich auf.
    print(f'Holz-Zusatzmasse gegenüber #3: {delta:.1f} kg brutto.')
    for f, h in ((600, 0), (1500, 0), (2500, 0), (2500, 160)):
        m, v, b, s, zug, schub, pres, mh = schnittgroessen(f, h)
        print(f'Rad {f}/{h} N: M={m/1000:.1f} Nm; V={v:.0f} N; σ/τ={b:.2f}/{s:.2f} N/mm²; '
              f'Rollenbolzen Zug/Schub {zug:.0f}/{schub:.0f} N; Scheibe {pres:.2f} N/mm²; '
              f'Taschenpressung {v/(EINLASS*RIEGEL_TIEFE) + 6*mh/(EINLASS*RIEGEL_TIEFE**2):.2f} N/mm².')
    seite, rueck = FUSS_ZUGHEBEL
    print(f'Fuß Zugvergleich Seite/Rückseite {567+160*38/seite:.0f}/{176+160*58/rueck:.0f} N.')
    radius = ABSATZ[0]/2
    konturen = dict(INTER_ROLLEN_KONTUREN, Absatz=(-radius, radius, ROLLENHOEHE),
                    Rollenschrauben=(-50, 50, 93))
    d1 = inter_rollen_unterkanten(LAUF, konturen=konturen, einrueckung=EINRUECKUNG)
    print('Holzoption D1 (gerade, beide Richtungen): ' + '; '.join(f'{k} {v:.1f} mm' for k, v in d1.items()))
    assert min(d1.values()) > 0
    (v0, v1), (h0, h1) = auflager()
    print(f'Ablage: y={v0}–{v1} und {h0}–{h1} mm; Feld {C3.breite-2*HOLM}×{h0-v1} mm; '
          f'Randüberstände {v0}/{C3.lichte_tiefe-h1} mm.')
