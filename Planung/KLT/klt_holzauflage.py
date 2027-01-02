#!/usr/bin/env python3
"""Prüft eine beispielhafte Einschubbewegung für die direkte Holzauflage in C3."""

from math import cos, radians, sin

from Planung.KLT.klt_uebersicht import (
    C3_HOLZAUFLAGE, C3_HOLZAUFLAGE_BREITE, C3_HOLZAUFLAGE_DICKE, C3_RIEGEL_HOEHE,
    PFOSTEN_BREITE, PFOSTEN_TIEFE, PLATTENABSTAND_TIEFE, REGALE,
    RUECKPFOSTEN_VERSATZ, ZWISCHENBODEN_HINTEN,
)

REGAL = REGALE[0]
LICHT = REGAL.lichte_breite
DICKE = C3_HOLZAUFLAGE_DICKE
FACHHOEHE = 440
AUFLAGE = C3_HOLZAUFLAGE
BREIT = LICHT + 2 * C3_HOLZAUFLAGE_BREITE
SCHMAL = 1176
E_PLATTE_MIN = 9000  # N/mm² in Spannrichtung, Vorgabe an Plattenauswahl
HINTEN = ZWISCHENBODEN_HINTEN
VORN = REGAL.tiefe - PLATTENABSTAND_TIEFE
FLUEGEL_HINTEN = RUECKPFOSTEN_VERSATZ + PFOSTEN_TIEFE + 4
FLUEGEL_VORN = REGAL.tiefe - PFOSTEN_TIEFE - 4


def querschnitt(breite, winkel, mitte, unterkante):
    s, c = sin(radians(winkel)), cos(radians(winkel))
    return [(mitte + (u - BREIT / 2) * c - v * s, unterkante + u * s + v * c)
            for u, v in (((BREIT - breite) / 2, 0), ((BREIT + breite) / 2, 0),
                         ((BREIT + breite) / 2, DICKE), ((BREIT - breite) / 2, DICKE))]


def mitte_ab_links(winkel):
    """Die linke Kante bleibt beim Aufrichten 2,9 mm innerhalb der Öffnung."""
    return 2.9 + BREIT / 2 * cos(radians(winkel)) + DICKE * sin(radians(winkel))


def ausserhalb(polygon, kante, links):
    """Ecken und Schnittpunkte jenseits der Innenkante des betreffenden Riegels."""
    for (x, z), (x2, z2) in zip(polygon, polygon[1:] + polygon[:1]):
        if (x < kante if links else x > kante):
            yield z
        if min(x, x2) < kante < max(x, x2):
            yield z + (kante - x) * (z2 - z) / (x2 - x)


def main():
    # (seitlicher Kippwinkel, Lage der Mitte an der Plattenunterseite, tiefste Ecke)
    start = (15.5, mitte_ab_links(15.5), 58)
    oben = (7, mitte_ab_links(7), AUFLAGE + 2)
    mittig = (7, LICHT / 2, AUFLAGE + 2)
    flach = (0, LICHT / 2, AUFLAGE + 2)
    aufgelegt = (0, LICHT / 2, AUFLAGE)
    breite = querschnitt(BREIT, *start)
    frontspiel = min(min(x for x, _ in breite), LICHT - max(x for x, _ in breite))
    assert frontspiel > 0
    assert (HINTEN < RUECKPFOSTEN_VERSATZ + PFOSTEN_TIEFE < FLUEGEL_HINTEN
            < FLUEGEL_VORN < REGAL.tiefe - PFOSTEN_TIEFE < VORN)
    luft_oben = luft_aussen = luft_pfosten = float('inf')
    # Stichproben in festgelegten Bewegungsabschnitten, kein stetiger Kollisionsnachweis.
    for a, b in zip((start, oben, mittig, flach), (oben, mittig, flach, aufgelegt)):
        for n in range(101):
            lage = [u + (v - u) * n / 100 for u, v in zip(a, b)]
            plattenkontur = querschnitt(BREIT, *lage)
            ecken = querschnitt(SCHMAL, *lage)
            luft_oben = min(luft_oben, FACHHOEHE - max(z for _, z in plattenkontur))
            luft_aussen = min(luft_aussen, *(min(x + PFOSTEN_BREITE, LICHT + PFOSTEN_BREITE - x)
                                            for x, _ in plattenkontur))
            luft_pfosten = min(luft_pfosten, *(min(x, LICHT - x) for x, _ in ecken))
            for kante, links in ((0, True), (LICHT, False)):
                assert all(z >= AUFLAGE - 1e-8 for z in ausserhalb(plattenkontur, kante, links))
    assert min(luft_oben, luft_aussen, luft_pfosten) > 0
    print(f'C3 Plattenkontur: {BREIT} × {VORN - HINTEN} × {DICKE} mm; Enden {SCHMAL} mm breit')
    print(f'Seitliche Auflageflügel: {FLUEGEL_HINTEN} bis {FLUEGEL_VORN} mm ab hinterer Rahmenkante')
    print(f'Kleinste Nennabstände: Front {frontspiel:.1f} mm; oben {luft_oben:.1f} mm; '
          f'zu Seitenebenen {luft_aussen:.1f} mm; Enden zu Pfosten {luft_pfosten:.1f} mm')
    print(f'Lichte Höhen unbelastet im Modell ohne vorstehende Sicherung: {AUFLAGE} / '
          f'{FACHHOEHE - AUFLAGE - DICKE} mm')
    from Planung.KLT.klt_zwischenboden import G, RHO_PLATTE, ZULADUNG_ZWISCHENBODEN

    l = LICHT + C3_HOLZAUFLAGE_BREITE  # Auflagerresultierende in Streifenmitte
    masse = BREIT * (VORN - HINTEN) * DICKE * RHO_PLATTE / 1e9  # volles Rechteck
    i = 100 * DICKE**3 / 12  # wirksamer Ersatzstreifen als Annahme
    f = (ZULADUNG_ZWISCHENBODEN * G * l**3 / 48 + 5 * masse * G * l**3 / 384) / (E_PLATTE_MIN * i)
    # Einfach gelagerter Riegel mit mittiger Einzellast, ohne Fugenspiel.
    l_riegel = REGAL.tiefe - RUECKPFOSTEN_VERSATZ - 2 * PFOSTEN_TIEFE
    i_riegel = PFOSTEN_BREITE * C3_RIEGEL_HOEHE**3 / 12
    reaktion = G * (ZULADUNG_ZWISCHENBODEN + masse / 2)
    f_riegel = reaktion * l_riegel**3 / (48 * 9000 * i_riegel)
    print(f'Einseitiger Lastansatz: {reaktion:.1f} N vertikale Auflagerreaktion')
    print(f'Biegevergleich: {f:.2f} mm Platte + {f_riegel:.2f} mm Riegel; '
          f'untere lichte Höhe {AUFLAGE - f - f_riegel:.2f} mm (ohne Fugenspiel)')


if __name__ == '__main__':
    main()
