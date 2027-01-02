#!/usr/bin/env python3
"""Vorrechnung für C3: Masse, Schwerpunkt und vertikale Rollenlast auf Ebene."""

from dataclasses import dataclass
from math import asin, atan, ceil, cos, degrees, hypot, sin

from Planung.KLT.C3.klt_c3_fahrwerk import INTER_AUSLADUNG, INTER_RAD_B, INTER_RAD_D, LAUF, STELLPLATZ_VARIANTE, STUFE
from Planung.KLT.C3.klt_c3_grundrahmen import C3, STELL_X, STELL_Y, X_L, X_R, Y_H, Y_V, QUER_HOLZ, SPUR_HOLZ
from Planung.KLT.klt_uebersicht import ABLAGEN, GESAMTHOEHE, RUECKPFOSTEN_VERSATZ

G = 9.81
B, T = C3.breite, C3.tiefe
XR, XL = X_R - STELL_X, X_L - STELL_X
YV, YH = Y_V - STELL_Y, Y_H - STELL_Y
HOLZ, PLATTE = 470, 700  # kg/m³, Vorrechenwerte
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
    return Last(n * l * b * h * dichte / 1e9, x, y, z)


def eigenlast(zwischenboeden):
    # Je Bauteilgruppe zählt der Massenschwerpunkt, nicht der Auflagerpunkt.
    h = STELLPLATZ_VARIANTE.bauhoehe
    grundrahmen_h = ABLAGEN[0] - h - 18
    pfosten_h = GESAMTHOEHE - h - grundrahmen_h - 18
    tiefe_holz = T - RUECKPFOSTEN_VERSATZ
    teile = [
        holzteil((tiefe_holz, SPUR_HOLZ, grundrahmen_h), HOLZ, B / 2, tiefe_holz / 2, h + grundrahmen_h / 2, 2),
        holzteil((B - 2 * SPUR_HOLZ, QUER_HOLZ, grundrahmen_h), HOLZ, B / 2, T / 2, h + grundrahmen_h / 2, 2),
        holzteil((pfosten_h, 30, 45), HOLZ, B / 2, tiefe_holz / 2, h + grundrahmen_h + pfosten_h / 2, 4),
        holzteil((B, T, 18), PLATTE, B / 2, T / 2, GESAMTHOEHE - 9),
        holzteil((343, 30, 45), HOLZ, B / 2, tiefe_holz / 2, GESAMTHOEHE - 18 - 22.5, 2),
        Last(10, (XR + XL) / 2, T / 2, h / 2),  # 4 Rollen à 2,5 kg
        Last(5, B / 2, T / 2, 1000),  # Beschläge, Bänder, Sicherungen und Restbudget
    ]
    for i, z in enumerate(ABLAGEN):
        teile.extend([
            holzteil((C3.lichte_breite, C3.lichte_tiefe, 18), PLATTE, B / 2, T - C3.lichte_tiefe / 2, z - 9),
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
    for z in ABLAGEN[-1:] if nur_oben else ABLAGEN:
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


def main():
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
    for radius in (INTER_AUSLADUNG, KONTAKTRADIUS):
        statisch, quer = rangiervergleich(leer, radius)
        print(f'Rangieren R {radius:.2f} mm: {statisch:.1f} mm statisch; {quer:.1f} mm bei 0,10 g quer')
    laengs, winkel, hangkraft = d1_vergleich(leer)
    print(f'D1 längs: horizontale Reserve rund {laengs:.1f} mm bei maximal {winkel:.2f}° Rahmenneigung; '
          f'{hangkraft:.1f} N Hangabtrieb auf {STUFE / LAUF:.0%} Referenzneigung')


if __name__ == '__main__':
    main()
