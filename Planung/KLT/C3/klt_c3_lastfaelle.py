#!/usr/bin/env python3
"""Vorrechnung für C3: Masse, Schwerpunkt und vertikale Rollenlast auf Ebene."""

from dataclasses import dataclass
from math import asin, atan, ceil, cos, degrees, hypot, sin

from Planung.KLT.C3.klt_c3_fahrwerk import INTER_AUSLADUNG, INTER_RAD_B, INTER_RAD_D, LAUF, RAND_Y, STUFE
from Planung.KLT.C3.klt_c3_grundrahmen import STELL_X
from Planung.KLT.C3.klt_c3_zuschnitt import (BLOCK, BLOCK_H, BLOCK_T, C3, FUGE, GETRENNT_B, GETRENNT_X,
                                          GETRENNT_Y_PROBE, HOEHE, HOLM, RIEGEL, ROLLE_Z, einrueckung,
                                          schraubengruppe, stoss_vertikal)
from Planung.KLT.klt_uebersicht import ABLAGEN, GESAMTHOEHE, RUECKPFOSTEN_VERSATZ

G = 9.81
B, T = C3.breite, C3.tiefe
XR, EINRUECKUNG_LINKS = einrueckung(STELL_X)
XL, YV, YH = B - EINRUECKUNG_LINKS, RAND_Y, T - RAND_Y
HOLZ, PLATTE = 470, 700  # kg/m³, Vorrechenwerte
HOEHENOFFSET = BLOCK.z + HOEHE + 18 - ABLAGEN[0]  # aktuelle Prüfvariante, nicht die gemeinsame Übersicht
Z_ABLAGEN = tuple(z + HOEHENOFFSET for z in ABLAGEN)
Z_OBEN = GESAMTHOEHE + HOEHENOFFSET
Z_HOLM_OBEN = BLOCK.z + HOEHE
KONTAKTRADIUS = hypot(INTER_AUSLADUNG, INTER_RAD_B / 2)


@dataclass(frozen=True)
class Last:
    m: float
    x: float
    y: float
    z: float

    @property
    def gewicht(self):
        return self.m * G


def bilanz(teile):
    masse = sum(t.m for t in teile)
    return Last(masse, *(sum(t.m * getattr(t, a) for t in teile) / masse for a in 'xyz'))


def holzteil(abmessungen_mm, dichte, x, y, z, n=1):
    l, b, h = abmessungen_mm
    if min(l, b, h, dichte, n) <= 0:
        raise ValueError('Massenbilanz benötigt positive Bauteilmaße, Dichte und Anzahl.')
    return Last(n * l * b * h * dichte / 1e9, x, y, z)


def eigenlast(zwischenboeden, *, quertraeger_unten=False):
    # Je Bauteilgruppe zählt der Massenschwerpunkt, nicht der Auflagerpunkt.
    tiefe_holz = T - RUECKPFOSTEN_VERSATZ
    if quertraeger_unten:
        from Planung.KLT.C3.klt_c3_quertraeger import (HOLM_H, QUER_B, QUER_H, ROLLEN_H,
                                                       Z_ABLAGE, Z_QUER_OBEN, auflagerstreifen)
        delta = Z_ABLAGE - Z_ABLAGEN[0]
        holm_oben = Z_QUER_OBEN + HOLM_H
        teile = [
            holzteil((tiefe_holz, HOLM, HOLM_H), HOLZ, B/2, tiefe_holz/2, Z_QUER_OBEN+HOLM_H/2, 2),
            holzteil((B, QUER_B, QUER_H), HOLZ, B/2, T/2, ROLLEN_H+QUER_H/2, 2),
            Last(4.4, (XR+XL)/2, T/2, ROLLEN_H/2),  # Stückgewicht LK-SPO 80K-FI 1,1 kg
        ]
        teile += [holzteil((B-2*HOLM, r-l, HOLM_H), HOLZ, B/2, y+(r+l)/2, Z_QUER_OBEN+HOLM_H/2)
                  for y in (YV, YH) for l, r in auflagerstreifen()]
    else:
        delta = 0
        holm_oben = Z_HOLM_OBEN
        teile = [
            holzteil((tiefe_holz, HOLM, HOEHE), HOLZ, B/2, tiefe_holz/2, BLOCK.z+HOEHE/2, 2),
            holzteil((B-2*(HOLM+FUGE), RIEGEL, HOEHE), HOLZ, B/2, T/2, BLOCK.z+HOEHE/2, 2),
            holzteil((GETRENNT_B, BLOCK_T, BLOCK_H), HOLZ, (XR+XL)/2, T/2, ROLLE_Z+BLOCK_H/2, 4),
            Last(10, (XR+XL)/2, T/2, ROLLE_Z/2),  # 4 Rollen à 2,5 kg (Annahme)
        ]
    oben = Z_OBEN + delta
    pfosten_h = oben - holm_oben - 18
    teile += [
        holzteil((pfosten_h, 30, 45), HOLZ, B/2, tiefe_holz/2, holm_oben+pfosten_h/2, 4),
        holzteil((B, T, 18), PLATTE, B/2, T/2, oben-9),
        holzteil((343, 30, 45), HOLZ, B/2, tiefe_holz/2, oben-18-22.5, 2),
        Last(5, B/2, T/2, 1000),  # Beschläge, Bänder, Sicherungen und Restbudget (Annahme)
    ]
    for i, ablagenhoehe in enumerate(Z_ABLAGEN):
        z = ablagenhoehe + delta
        ablage_y = (T if i else C3.lichte_tiefe) - C3.lichte_tiefe / 2
        teile.extend([
            holzteil((C3.lichte_breite, C3.lichte_tiefe, 18), PLATTE, B / 2, ablage_y, z - 9),
            holzteil((343, 30, 45), HOLZ, B / 2, tiefe_holz / 2, z + 204 - 22.5, 2),
        ])
        if i:
            teile.extend([
                holzteil((C3.lichte_breite, 45, 42), HOLZ, B / 2, tiefe_holz / 2, z - 18 - 21, 2),
                holzteil((343, 30, 42), HOLZ, B / 2, tiefe_holz / 2, z - 18 - 21, 2),
            ])
        if zwischenboeden:
            # Bruttorechteck ohne Abzug für die vier Ausklinkungen.
            teile.append(holzteil((1246, 416, 36), PLATTE, B / 2, T - 18 - 416 / 2, z + 240 - 18))
    return bilanz(teile)


def beladen(zwischenboeden, x=B / 2, y=T / 2, nur_oben=False):
    # z an der KLT-Oberkante als Höhenhülle.
    teile = [eigenlast(zwischenboeden)]
    for z in Z_ABLAGEN[-1:] if nur_oben else Z_ABLAGEN:
        teile.append(Last(30, x, y, z + (147 if zwischenboeden else 280)))
        if zwischenboeden:
            teile.append(Last(20, x, y, z + 240 + 147))
    return bilanz(teile)


def rad_max(last, radius=0):
    """Obere Schranke auf Ebene für vertikale Kontakte im Radius um jede Achse."""
    dx = max(XR - last.x, 0, last.x - XL)
    dy = max(YV - last.y, 0, last.y - YH)
    if hypot(dx, dy) > radius:
        return None  # selbst im aufgeweiteten Rechteck kein Gleichgewicht
    # Die gewichtete mittlere Abweichung aller Kontakte beträgt höchstens radius.
    rechts = (XL - last.x + radius) / (XL - XR)
    links = (last.x - XR + radius) / (XL - XR)
    vorne = (YH - last.y + radius) / (YH - YV)
    hinten = (last.y - YV + radius) / (YH - YV)
    return last.gewicht * min(1, max(rechts, links), max(vorne, hinten))


def parkabstand(last):
    """Abstand zur Diagonale ohne vorn rechts; negativ auf der Fehlseite."""
    dx, dy = XL - XR, YH - YV
    return ((last.x - XR) * dy + (last.y - YH) * dx) / hypot(dx, dy)


def park_min_vr(last, radius):
    """Untere Schranke für die vordere rechte Vertikallast im ebenen Modell."""
    tiefe_vr = (YH - YV) * (XL - XR) / hypot(XL - XR, YH - YV)
    return last.gewicht * max(0, -parkabstand(last) - radius) / tiefe_vr


def rangiervergleich(last, radius, querbeschleunigung=0.10):
    q = min(last.y - YV, YH - last.y) - radius
    return q, q - querbeschleunigung * last.z


def d1_vergleich(last):
    # Gerade Längsfahrt: Kontakte am Rampenknick höchstens einen Radradius
    # in x von der Achse entfernt. Für beide Enden nach innen abziehen.
    abstand = XL - XR - 2 * INTER_AUSLADUNG
    winkel = asin(STUFE / abstand)
    l = min(last.x - XR, XL - last.x) - INTER_AUSLADUNG
    reserve = l * cos(winkel) - (last.z - INTER_RAD_D / 2) * sin(winkel) - INTER_RAD_D / 2
    hangkraft = last.gewicht * sin(atan(STUFE / LAUF))
    return reserve, degrees(winkel), hangkraft


def quertraegervergleich():
    from Planung.KLT.C3.klt_c3_quertraeger import NACHLAUF, RAD_B
    leer = eigenlast(False, quertraeger_unten=True)
    mit_boeden = eigenlast(True, quertraeger_unten=True)
    radius = hypot(NACHLAUF, RAD_B/2)
    lasten = prueflast(Last(leer.m+90, leer.x, leer.y, leer.z)), prueflast(
        Last(mit_boeden.m+150, mit_boeden.x, mit_boeden.y, mit_boeden.z)), prueflast(leer)
    return leer, mit_boeden, radius, rangiervergleich(leer, radius)[1], lasten


def prueflast(last):
    """Gesamtgewicht auf eine Radstelle, auf nächste 100 N aufgerundet."""
    return 100 * ceil(last.gewicht / 100)


def main():
    print(f'Getrennter Zuschnittaufbau: Radachsen x = {XR:g}/{XL:g}, y = {YV:g}/{YH:g} mm; '
          f'Ablagen {Z_ABLAGEN}, Oberkante {Z_OBEN} mm (Modell).')
    faelle = (
        ('Leer ohne Zwischenböden', eigenlast(False)),
        ('Leer mit Zwischenböden', eigenlast(True)),
        ('Stand 90 kg mittig', beladen(False)),
        ('Stand 90 kg vorn rechts', beladen(False, 336, 206)),
        ('Stand 150 kg mittig', beladen(True)),
        ('Stand 150 kg vorn rechts', beladen(True, 336, 206)),
        ('Nur oberstes Fach 50 kg vorn rechts', beladen(True, 336, 206, nur_oben=True)),
        ('Stand 150 kg an der vorderen rechten KLT-Ecke', beladen(True, 36, 6)),
    )
    for name, last in faelle:
        rad = rad_max(last)
        rad_text = 'kein Gleichgewicht' if rad is None else f'{rad:.0f} N'
        inter = rad_max(last, KONTAKTRADIUS)
        inter_text = 'kein Gleichgewicht' if inter is None else f'≤ {ceil(inter)} N'
        print(f'{name}: {last.m:.1f} kg; S ({last.x:.0f}, {last.y:.0f}, {last.z:.0f}) mm; '
              f'Rad max. nominal {rad_text}; 510.231 {inter_text}; '
              f'ohne VR {parkabstand(last):+.1f} mm; Gesamtgewicht {last.gewicht:.0f} N')
        if inter is not None:
            print(f'  VR Mindestreaktion (Radmitte / Kontaktbereich): '
                  f'{park_min_vr(last, INTER_AUSLADUNG):.1f} / {park_min_vr(last, KONTAKTRADIUS):.1f} N')
    leer = faelle[0][1]
    for last in (faelle[2][1], faelle[4][1], leer):
        f = prueflast(last)
        unten, _ = schraubengruppe(BLOCK.loch_x, BLOCK.loch_y, ROLLE_Z, f=f, h=0)
        oben, _ = schraubengruppe(GETRENNT_X, GETRENNT_Y_PROBE, BLOCK.z, f=f, h=0)
        v_stoss, q_verbinder = stoss_vertikal(f, STELL_X)
        print(f'Prüfwert {f} N je Radstelle: Nur Fz, Moment {f*BLOCK.e/1000:.1f} Nm, '
              f'Platte/Block Momentenzug {unten:.0f}/{oben:.0f} N je Schraube; '
              f'Stoß max. {v_stoss:.0f} N, K378 einzeln aufwärts {q_verbinder:.0f} N; '
              f'Holm-Torsionsanteil bei b/2 {v_stoss*HOLM/2000:.1f} Nm.')
    for radius in (INTER_AUSLADUNG, KONTAKTRADIUS):
        statisch, quer = rangiervergleich(leer, radius)
        print(f'Rangieren R {radius:.2f} mm: {statisch:.1f} mm statisch; {quer:.1f} mm bei 0,10 g quer')
    laengs, winkel, hangkraft = d1_vergleich(leer)
    print(f'D1 längs: horizontale Reserve rund {laengs:.1f} mm bei maximal {winkel:.2f}° Rahmenneigung; '
          f'{hangkraft:.1f} N Hangabtrieb auf {STUFE / LAUF:.0%} Referenzneigung')


if __name__ == '__main__':
    main()
