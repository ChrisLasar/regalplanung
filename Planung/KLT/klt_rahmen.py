#!/usr/bin/env python3
"""Statischer Vergleich der Zugkreuze der offenen KLT-Rahmen."""

from math import ceil, floor, hypot

from klt_uebersicht import (
    ABLAGEN,
    KNOTEN_OBEN,
    KNOTEN_UNTEN,
    PFOSTEN_BREITE,
    REGALE,
    RUECKKNOTEN_VERSATZ,
    ZWISCHENBODEN_UNTERKANTE,
    bandzonen,
)

HORIZONTALLAST = 160.0  # N, Vergleichsgröße aus Vorentwurf.md


def kreuzwerte(abstand, hoehe, horizontal=HORIZONTALLAST):
    """Zug im aktiven Band und zugehörige vertikale Knotenkomponente."""
    diagonal = hypot(abstand, hoehe)
    zug = horizontal * diagonal / abstand
    vertikal = horizontal * hoehe / abstand
    return diagonal, zug, vertikal


def freier_hoehenabstand(seite_nach_oben, rueckseite_nach_unten):
    """Vertikale Lücke der Befestigerhüllen, ohne Zuschlag für Toleranzen."""
    return RUECKKNOTEN_VERSATZ - seite_nach_oben - rueckseite_nach_unten


def schnitte_mit_klt(regal, ablage, klt_hoehe):
    """Schnitt der Rückbandachsen mit den KLT-Nennrechtecken in Rückansicht."""
    pfostenachse = PFOSTEN_BREITE / 2
    spannweite = regal.breite - PFOSTEN_BREITE
    unten = KNOTEN_UNTEN + RUECKKNOTEN_VERSATZ
    oben = KNOTEN_OBEN + RUECKKNOTEN_VERSATZ
    fuge = (regal.lichte_breite - 2 * regal.klt_breite) / 3
    for fach in range(2):
        links = PFOSTEN_BREITE + fuge + fach * (regal.klt_breite + fuge)
        rechts = links + regal.klt_breite
        start = (links - pfostenachse) / spannweite * (oben - unten)
        ende = (rechts - pfostenachse) / spannweite * (oben - unten)
        schnitte = []
        for tief, hoch in ((unten + start, unten + ende), (oben - ende, oben - start)):
            von, bis = max(tief, ablage), min(hoch, ablage + klt_hoehe)
            if von < bis:
                schnitte.append((von - ablage, bis - ablage))
        yield schnitte


def main():
    hoehe = KNOTEN_OBEN - KNOTEN_UNTEN
    print(f'Vergleichskraft: {HORIZONTALLAST:.0f} N; Knotenabstand vertikal: {hoehe} mm')
    print(f'Seitenknoten: {KNOTEN_UNTEN} / {KNOTEN_OBEN} mm; '
          f'Rückknoten: {KNOTEN_UNTEN + RUECKKNOTEN_VERSATZ} / '
          f'{KNOTEN_OBEN + RUECKKNOTEN_VERSATZ} mm')
    print(f'Beispiel für die Befestigerhüllen: 7 mm + 8 mm; '
          f'Lücke {freier_hoehenabstand(7, 8)} mm ohne Toleranzabzug')
    for regal in REGALE:
        ebenen = (
            ('Rückseite', regal.breite - PFOSTEN_BREITE),
            ('je Seitenebene', regal.seitenachsabstand),
        )
        for ebene, abstand in ebenen:
            laenge, zug, vertikal = kreuzwerte(abstand, hoehe)
            print(f'{regal.name}, {ebene}: Achsabstand {abstand} mm, '
                  f'Diagonale {laenge:.0f} mm, Zug {zug:.0f} N, vertikal {vertikal:.0f} N')
        for ablage in ABLAGEN:
            zwischen = ablage + ZWISCHENBODEN_UNTERKANTE + regal.zwischenboden
            for boden, klt in ((ablage, 280), (ablage, 147), (zwischen, 147)):
                treffer = tuple(bool(s) for s in schnitte_mit_klt(regal, boden, klt))
                print(f'{regal.stellplatz}: Boden {boden} mm, KLT {klt} mm: '
                      f'{sum(treffer)}/2 Nennrechtecke schneiden mindestens eine Rückbandachse')
    for ablage in ABLAGEN:
        zonen = sorted(bandzonen(REGALE[0], ablage))
        print(f'C3, Ablage {ablage} mm: ' +
              ', '.join(f'{floor(a)} bis {ceil(b)} mm' for a, b in zonen) +
              ' ab Hinterkante')


if __name__ == '__main__':
    main()
