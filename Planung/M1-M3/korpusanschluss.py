#!/usr/bin/env python3
"""Korpus-Vorprüfung: Auflagerreaktion und Rückwandvergleich für M1 und M3."""

import korpus_m1 as m1
import korpus_m3 as m3
from lastmodell import G

FACHLAST_KG = 30
QUERKRAFT_N = 160  # Vergleichskraft am oberen Korpusrand, keine Bemessungslast
KLOTZ_H, KLOTZ_T, KLOTZ_EINRUECKUNG = 60, 36, 24
SCHRAUBEN_ABSTAND = 32  # vertikaler Abstand im Kräftevergleich, kein Bohrmaß
FACH_VERSATZ = (60, 40, 20)
WINKEL_H, WINKEL_T, WINKEL_B = 45, 30, 30  # Außenmaße, keine Produktfestlegung
WINKEL_DICKE = 4
WINKEL_ENDFUGE = 10  # Abstand Seitenwand-Innenfläche zu Trägerstirn, je Seite
WINKEL_UNTERKANTE = 8  # gesamte Hülle unter dem Träger, inklusive Befestigung
WINKEL_VERSATZ = (8, 5, 2)


def auflager(fachbreite, fachtiefe, lastanteil):
    """Reaktion am linken Trägerende; gesamte Nutzlast auf einem Träger."""
    if not 0 <= lastanteil <= 1:
        raise ValueError('Relative Lage der Nutzlast muss zwischen 0 und 1 liegen.')
    platte = m1.masse(('Fachboden', 1, fachbreite, fachtiefe, m1.WANDE, 'Sperrholz'))
    traeger = m1.masse(('Träger', 1, fachbreite, m1.TRAEGER_H, m1.TRAEGER_T, 'Nadelholz'))
    # Eigenlastansatz wie im jeweiligen Biegemodell.
    return G * (FACHLAST_KG * (1 - lastanteil) + (platte / 2 + traeger) / 2)


def rueckwand(zeilen, korpushoehe):
    band = next(z for z in zeilen if z[0] == 'Rückwandband unten/oben')
    _, _, breite, _, dicke, material = band
    voll = m1.masse(('Rückwand', 1, breite, korpushoehe, dicke, material))
    # Schubfeld mit Zug-/Druckrand, theoretischer Hebel gleich voller Plattenbreite.
    randkraft = QUERKRAFT_N * korpushoehe / breite
    return voll - m1.masse(band), randkraft


def klotzlast(reaktion, hebel):
    """Mittlere Pressung und ideale Schub-/Zuganteile; kein Anschlussnachweis."""
    kontakt = m1.TRAEGER_T * KLOTZ_EINRUECKUNG
    return reaktion / kontakt, reaktion / 2, reaktion * hebel / SCHRAUBEN_ABSTAND


def klotzgeometrie(modul):
    """Neue Fachoberkanten, tiefster Klotz und freie Höhen an Trägern und Klötzen."""
    oberkanten = tuple(h + dh for h, dh in zip(modul.FACHOBERKANTEN, FACH_VERSATZ, strict=True))
    tiefster = oberkanten[0] - m1.WANDE - m1.TRAEGER_H - KLOTZ_H
    bis_traeger = tuple(b - a - m1.WANDE - m1.TRAEGER_H
                        for a, b in zip(oberkanten, oberkanten[1:]))
    bis_klotz = tuple(h - KLOTZ_H for h in bis_traeger)
    return oberkanten, tiefster, bis_traeger, bis_klotz


def winkelgeometrie(modul, fachbreite):
    """Nominalmaße des Vergleichs, ohne Montage- und Fertigungstoleranzen."""
    oberkanten = tuple(h + dh for h, dh in zip(modul.FACHOBERKANTEN, WINKEL_VERSATZ, strict=True))
    tiefster = oberkanten[0] - m1.WANDE - m1.TRAEGER_H - WINKEL_UNTERKANTE
    frei = tuple(b - a - m1.WANDE - m1.TRAEGER_H
                 for a, b in zip(oberkanten, oberkanten[1:]))
    return fachbreite - 2 * WINKEL_ENDFUGE, oberkanten, tiefster, frei


def winkelbelastung(reaktion, dicke=WINKEL_DICKE):
    """Voller Rechteck-Querschnitt am Fuß, Ansatz ab Wandfläche statt Biegeradius."""
    auflage = WINKEL_T - WINKEL_ENDFUGE
    hebel = (WINKEL_ENDFUGE + auflage / 2, WINKEL_T)
    druck = reaktion / (WINKEL_B * auflage)
    spannung = tuple(6 * reaktion * e / (WINKEL_B * dicke**2) for e in hebel)
    zug = tuple(reaktion * e / SCHRAUBEN_ABSTAND for e in hebel)
    return druck, spannung, zug


def fachprofile(modul, fachbreite, *, winkel=False):
    """Freie Höhen mittig / am Auflager (Fächer 1/2), dortige Breite und Höhe oben."""
    if winkel:
        _, oben, _, frei = winkelgeometrie(modul, fachbreite)
        lokal = tuple(h - WINKEL_UNTERKANTE for h in frei)
        vorsatz = WINKEL_T
    else:
        oben, _, frei, lokal = klotzgeometrie(modul)
        vorsatz = KLOTZ_EINRUECKUNG
    deckel = m1.RAHMENHOEHE if modul is m1 else m3.OBERKANTE
    return frei, lokal, fachbreite - 2 * vorsatz, deckel - oben[-1]


def griffanschluss(auflageranteil, kraft=QUERKRAFT_N):
    """Griff-Endkräfte bei horizontaler Punktlast zwischen den Stirnanschlüssen."""
    if not 0 <= auflageranteil <= 1:
        raise ValueError('Lastpunkt muss zwischen den Anschlüssen liegen.')
    return kraft * (1 - auflageranteil), kraft * auflageranteil


def griffversatz(staerke, einrueckung=8):
    """Überlappung in Fahrtrichtung und Versatz der Innenflächen (Griff/Wange)."""
    hinterkante = einrueckung + m3.GRIFF_T
    return max(0, min(staerke, hinterkante) - einrueckung), hinterkante - staerke


def seitenrandkraft(tiefe, randstreifen, hoehe, kraft=QUERKRAFT_N):
    """Kräftepaar an den Randachsen einer Seitenebene (einseitige Krafteinleitung)."""
    return kraft * hoehe / (tiefe - randstreifen)


def main():
    klotzmasse = m1.masse(('Auflagerklotz', 12, KLOTZ_H, KLOTZ_T, KLOTZ_EINRUECKUNG, 'Nadelholz'))
    print(f'Auflagerklötze: {klotzmasse:.2f} kg Holz zusätzlich je Modul.')
    for name, modul in [('M1', m1), ('M3', m3)]:
        hoehen, tiefster, traegerfrei, klotzfrei = klotzgeometrie(modul)
        print(f'{name}: Fachoberkanten {hoehen}, Unterkante tiefster Klotz {tiefster} mm, '
              f'lichte Höhe bis zum nächsten Träger {traegerfrei}, am Klotz {klotzfrei} mm.')
    for name, m, b in [('M1 A/B', m1, m1.LICHT_B), ('M3 A', m3, m3.fachbreite('A')),
                       ('M3 B', m3, m3.fachbreite('B'))]:
        zusatz, randkraft = rueckwand(m.zuschnitte(name[-1]), m.RAHMENHOEHE)
        print(f'{name}: Auflager mittig / 10 % vom Ende / Grenzfall am Ende: '
              f'{auflager(b, m.LICHT_T, .5):.1f} / {auflager(b, m.LICHT_T, .1):.1f} / '
              f'{auflager(b, m.LICHT_T, 0):.1f} N. '
              f'Rückwand: +{zusatz:.2f} kg, idealisierte Randkraft {randkraft:.0f} N bei {QUERKRAFT_N} N quer oben.')
        reaktion = auflager(b, m.LICHT_T, 0)
        p, v, n = klotzlast(reaktion, KLOTZ_EINRUECKUNG / 2)
        _, _, n_kante = klotzlast(reaktion, KLOTZ_EINRUECKUNG)
        print(f'  Klotz: mittlere Pressung {p:.2f} N/mm², Schubanteil {v:.0f} N je Schraube, '
              f'Zuganteil oben {n:.0f} N mittig / {n_kante:.0f} N am Außenrand.')
        laenge, hoehen, tiefster, frei = winkelgeometrie(m, b)
        druck, spannung, zug = winkelbelastung(reaktion)
        _, spannung_duenn, _ = winkelbelastung(reaktion, 3)
        print(f'  Winkel: Träger {laenge} mm, Fachoberkanten {hoehen}, tiefster Beschlag {tiefster} mm, '
              f'freie Höhe unter Träger {frei} / am Beschlag {tuple(h-WINKEL_UNTERKANTE for h in frei)} mm.')
        print(f'  Winkel: Holzpressung {druck:.2f} N/mm²; mittig / am Rand: '
              f'Stahlspannung {spannung[0]:.0f} / {spannung[1]:.0f} N/mm² '
              f'(bei 3 mm: {spannung_duenn[0]:.0f} / {spannung_duenn[1]:.0f} N/mm²), '
              f'Zuganteil oben {zug[0]:.0f} / {zug[1]:.0f} N.')
        for winkel in (False, True):
            frei, lokal, breite, oben = fachprofile(m, b, winkel=winkel)
            print(f'  Fachprofil {"Winkel" if winkel else "Klotz"}: '
                  f'{frei} unter Träger, {lokal} örtlich, dort {breite} mm mittlere Breite, oben {oben} mm.')
    for name, breite in [('M3 A', m3.PFOSTEN), ('M3 B', m3.WANDE)]:
        ueberlappung, versatz = griffversatz(breite)
        print(f'{name}: Griff und Stütze überlappen {ueberlappung} mm, Innenflächenversatz {versatz} mm.')
    for name, t, rand, h in [('M1 A/B', m1.TIEFE, m1.STEGBREITE, m1.RAHMENHOEHE),
                             ('M3 A', m3.TIEFE, m3.PFOSTEN, m3.GRIFF_MITTE - m3.UNTERKANTE),
                             ('M3 B', m3.TIEFE, m3.WANGENSTREIFEN, m3.GRIFF_MITTE - m3.UNTERKANTE)]:
        print(f'{name}: Seitenrandkraft {seitenrandkraft(t, rand, h):.0f} N bei 160 N in einer Seitenebene.')


if __name__ == '__main__':
    main()
