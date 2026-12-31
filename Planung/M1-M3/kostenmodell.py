#!/usr/bin/env python3
"""Materialbedarf für M1 + M3, beide in A oder beide in B. Euro inkl. MwSt."""

from collections import defaultdict
from math import prod

import korpus_m1
import korpus_m3

FUGE, RAND = 3, 10  # mm, Randbeschnitt je Seite bzw. Stabende
ROHPLATTE = (2500, 1250)
ROHSTAB = 2500
# Rechenansätze, keine Händlerangebote. Siehe Kostenvergleich.md.
PLATTEN_EURO_M2 = {30: (75, 115), 18: (45, 75), 12: (30, 55)}
STAB_EURO_M = {(30, 60): (3, 6), (44, 44): (3, 6), (44, 60): (4, 8), (44, 70): (5, 9)}
ROLLEN = 117.80
BESCHLAEGE = (60, 120)
ZUSCHNITT_BUDGET = (20, 60)  # Zuschlag nur im Einzelzuschnitt-Szenario


def bedarf(variante):
    platten, staebe = defaultdict(list), defaultdict(list)
    for modul in (korpus_m1, korpus_m3):
        for name, n, l, b, d, material in modul.zuschnitte(variante):
            if material == 'Nadelholz':
                staebe[tuple(sorted((b, d)))].extend([l] * n)
            else:
                # Die erste Koordinate liegt längs der Deckfaser. Die erhöhten
                # Fachböden sollen über die Tiefe zwischen den Trägern spannen.
                platten[d].extend([(b, l) if name == 'Erhöhter Fachboden' else (l, b)] * n)
    return platten, staebe


def reihen(rechtecke):
    """Guillotine-Zuschnitt: erst Streifen, danach Teile quer aus dem Streifen."""
    l, b = (mass - 2 * RAND for mass in ROHPLATTE)
    streifen = []
    for x, y in sorted(rechtecke, key=lambda r: (r[1], r[0]), reverse=True):
        if x > l or y > b:
            raise ValueError(f'Kein Rechteckplatz für {x} × {y} mm')
        for hoehe, teile in streifen:
            if hoehe >= y and sum(a for a, _ in teile) + x + FUGE * len(teile) <= l:
                teile.append((x, y))
                break
        else:
            streifen.append((y, [(x, y)]))
    tafeln = []
    for s in streifen:
        for tafel in tafeln:
            if sum(h for h, _ in tafel) + s[0] + FUGE * len(tafel) <= b:
                tafel.append(s)
                break
        else:
            tafeln.append([s])
    return tafeln


def staebe_packen(laengen):
    packung = []
    for l in sorted(laengen, reverse=True):
        if l > ROHSTAB - 2 * RAND:
            raise ValueError(f'Kein Stabplatz für {l} mm')
        for stab in packung:
            if sum(stab) + l + FUGE * len(stab) <= ROHSTAB - 2 * RAND:
                stab.append(l)
                break
        else:
            packung.append([l])
    return packung


def vergleich(variante):
    platten, staebe = bedarf(variante)
    zuschnitt, roh = [0., 0.], [0., 0.]
    for d, teile in sorted(platten.items(), reverse=True):
        flaeche = sum(prod(t) for t in teile) / 1e6
        tafeln = reihen(teile)
        for i, preis in enumerate(PLATTEN_EURO_M2[d]):
            zuschnitt[i] += flaeche * preis
            roh[i] += len(tafeln) * prod(ROHPLATTE) / 1e6 * preis
        print(f'  {d:2d} mm: {len(teile):2d} Teile, {flaeche:.4f} m² netto, {len(tafeln)} Rohplatte(n)')
    for querschnitt, teile in sorted(staebe.items()):
        staebe_roh = len(staebe_packen(teile))
        for i, preis in enumerate(STAB_EURO_M[querschnitt]):
            kosten = staebe_roh * ROHSTAB / 1000 * preis
            zuschnitt[i] += kosten
            roh[i] += kosten
        print(f'  {querschnitt[0]} × {querschnitt[1]} mm: {sum(teile)/1000:.3f} m netto, {staebe_roh} Rohstäbe')
    return zuschnitt, roh


def main():
    for variante in 'AB':
        print(f'Variante {variante}, ein M1 und ein M3:')
        z, r = vergleich(variante)
        for name, holz, zuschlag in (('Einzelzuschnitte', z, ZUSCHNITT_BUDGET), ('Ganze Platten', r, (0, 0))):
            summe = [h + ROLLEN + b + s for h, b, s in zip(holz, BESCHLAEGE, zuschlag)]
            print(f'  {name}: Holz {holz[0]:.2f} bis {holz[1]:.2f} €, '
                  f'Gesamt {summe[0]:.2f} bis {summe[1]:.2f} € vor Versand')


if __name__ == '__main__':
    main()
