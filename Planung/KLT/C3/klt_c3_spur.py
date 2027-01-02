"""Geometrie der C3-Hindernisse und Reaktion am Querriegel."""

# Aufmaßkoordinaten für Rohr und Kabelschacht, in Millimetern.
H_ROHR, X_ROHR = 150, (702.5, 797.5)
H_SCHACHT, X_SCHACHT = 40, (1047.5, 1132.5)


def querreaktion(f, m, a, l):
    """Ein Querriegel als Einfeldträger; N, Nmm, mm. Vorzeichen von m frei."""
    rechts = (f * a + m) / l
    links = f - rechts
    # Moment links und rechts unmittelbar am Kraft- und Momentenangriff.
    return links, rechts, max(abs(links * a), abs(links * a + m))
