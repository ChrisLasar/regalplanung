#!/usr/bin/env python3
"""Rastermodell für die KLT-Regale C3 und C4. Keine Prüfung des realen Fahrwegs."""

from functools import lru_cache
from heapq import heappop, heappush
from math import cos, hypot, radians, sin

RASTER = 20  # mm
WINKEL = 5  # Grad
PUFFER = 15  # mm je Seite, im Modell auch für den Weg zwischen Rasterpositionen
AUSLAUF = 1200  # modellierte, gerade Strecke hinter der Tür


def flur(breite, tiefe, eingang, ausgang, eingang_links):
    """Wandsegmente: Rechteck mit zwei Öffnungen und geraden Türausläufen."""
    a, b = eingang
    c, d = ausgang
    if eingang_links:
        return [
            (0, 0, breite, 0), (breite, 0, breite, tiefe),
            (0, 0, 0, a), (0, b, 0, tiefe),
            (0, tiefe, c, tiefe), (d, tiefe, breite, tiefe),
            (-AUSLAUF, a, 0, a), (-AUSLAUF, b, 0, b),
            (c, tiefe, c, tiefe + AUSLAUF), (d, tiefe, d, tiefe + AUSLAUF),
        ]
    return [
        (0, 0, a, 0), (b, 0, breite, 0), (0, 0, 0, tiefe),
        (0, tiefe, breite, tiefe), (breite, 0, breite, c), (breite, d, breite, tiefe),
        (a, -AUSLAUF, a, 0), (b, -AUSLAUF, b, 0),
        (breite, c, breite + AUSLAUF, c), (breite, d, breite + AUSLAUF, d),
    ]


def schneidet(segment, x, y, winkel, halbe_breite, halbe_tiefe):
    """Wand ins lokale Koordinatensystem des Moduls drehen und dort prüfen."""
    c, s = winkel
    ax, ay, bx, by = segment
    anfang = ((ax - x) * c + (ay - y) * s, -(ax - x) * s + (ay - y) * c)
    delta = ((bx - ax) * c + (by - ay) * s, -(bx - ax) * s + (by - ay) * c)
    unten, oben = 0.0, 1.0
    for p, d, grenze in zip(anfang, delta, (halbe_breite, halbe_tiefe)):
        if abs(d) < 1e-9:
            if abs(p) > grenze:
                return False
        else:
            t1, t2 = (-grenze - p) / d, (grenze - p) / d
            unten = max(unten, min(t1, t2))
            oben = min(oben, max(t1, t2))
            if unten > oben:
                return False
    return True


def auf_raster(x):
    return round(x / RASTER) * RASTER


def weg(wand, start, ziel, modul, zusatzbedingung=None):
    """Suche einen Weg durch Verschieben und Drehen in kleinen Schritten."""
    halb = tuple(n / 2 + PUFFER for n in modul)
    radius = hypot(*halb)
    periode = 360 if zusatzbedingung else 180
    richtungen = {i / 2: (cos(radians(i / 2)), sin(radians(i / 2))) for i in range(0, 2 * periode, WINKEL)}
    min_x, max_x = min(min(w[0], w[2]) for w in wand), max(max(w[0], w[2]) for w in wand)
    min_y, max_y = min(min(w[1], w[3]) for w in wand), max(max(w[1], w[3]) for w in wand)

    @lru_cache(maxsize=None)
    def frei(x, y, a):
        if not (min_x + radius * .5 < x < max_x - radius * .5 and
                min_y + radius * .5 < y < max_y - radius * .5):
            return False
        richtung = richtungen[a % periode]
        if zusatzbedingung and not zusatzbedingung(x, y, richtung):
            return False
        return not any(
            schneidet(w, x, y, richtung, *halb) for w in wand
            if min(w[0], w[2]) - radius <= x <= max(w[0], w[2]) + radius
            and min(w[1], w[3]) - radius <= y <= max(w[1], w[3]) + radius
        )

    def dist(zustand):
        x, y, a = zustand
        da = abs(a - ziel[2])
        return (abs(x - ziel[0]) + abs(y - ziel[1])) // RASTER + min(da, periode - da) // WINKEL

    if not (frei(*start) and frei(*ziel)):
        return None
    todo = [(dist(start), 0, start)]
    kosten = {start: 0}
    bewegungen = [(RASTER, 0, 0), (-RASTER, 0, 0), (0, RASTER, 0), (0, -RASTER, 0),
                   (0, 0, WINKEL), (0, 0, -WINKEL)]
    while todo:
        _, g, alt = heappop(todo)
        if g != kosten[alt]:
            continue
        if alt == ziel:
            return g
        x, y, a = alt
        for dx, dy, da in bewegungen:
            neu = (x + dx, y + dy, (a + da) % periode)
            if g + 1 >= kosten.get(neu, float('inf')) or not frei(*neu):
                continue
            if not frei(x + dx / 2, y + dy / 2, a + da / 2):
                continue
            kosten[neu] = g + 1
            heappush(todo, (g + 1 + dist(neu), g + 1, neu))
    return None


def tests():
    # Türbreite 820 mm als Modellwert. Details A und B bestimmen die Lage der Öffnungen.
    yield 'A', flur(930, 1085, (160, 980), (80, 900), True), (-660, 560, 0), (480, 1760, 90)
    # B3 legt die Öffnung ab der linken Ecke fest, nicht den Abstand zur rechten Wand.
    for rest in (0, 150, 400):
        breite = 1100 + 820 + rest
        yield (f'B, angenommener Abstand D2 zur rechten Wand {rest} mm',
               flur(breite, 1000, (1100, 1920), (150, 970), False),
               (1500, -660, 90), (auf_raster(breite + 660), 560, 0))


if __name__ == '__main__':
    for name, wand, start, ziel in tests():
        print(name, flush=True)
        # Vorläufige Grundrisse einschließlich Beschlagüberstand, siehe KLT-Regal.md.
        for regal, grundriss in (('C3', (1292, 440)), ('C4', (892, 640))):
            schritte = weg(wand, start, ziel, grundriss)
            ergebnis = 'kein Rasterweg gefunden' if schritte is None else f'Rasterweg gefunden ({schritte} Schritte)'
            print(f'  {regal}, {grundriss[0]} × {grundriss[1]} mm: {ergebnis}', flush=True)
