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


if __name__ == '__main__':
    main()
