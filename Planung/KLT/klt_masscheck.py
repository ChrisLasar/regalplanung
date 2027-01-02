#!/usr/bin/env python3
"""Gleicht die Maßtabellen des KLT-Vorentwurfs mit dem Zeichenmodell ab."""

from pathlib import Path
import re
import sys

from Planung.KLT.klt_uebersicht import FESTER_AUFBAU, KOPFPLATTE, MOBILE_ABLAGEN, MOBILE_GESAMTHOEHE, REGALE

VORENTWURF = Path(__file__).with_name('KLT-Regal.md')


def zellen(zeile):
    zeile = zeile.strip()
    if not (zeile.startswith('|') and zeile.endswith('|')):
        return []
    return [zelle.strip() for zelle in zeile[1:-1].split('|')]


def tabelle(zeilen, schluessel, spalten):
    for index, zeile in enumerate(zeilen):
        kopf = zellen(zeile)
        if kopf and kopf[0] == schluessel:
            break
    else:
        raise ValueError(f'Maßtabelle „{schluessel}“ fehlt.')
    if not all(spalte in kopf for spalte in spalten):
        raise ValueError(f'Maßtabelle „{schluessel}“: erwartete Spalten: {", ".join(spalten)}.')
    trenner = zellen(zeilen[index + 1]) if index + 1 < len(zeilen) else []
    if len(trenner) != len(kopf) or not all(re.fullmatch(r':?-{3,}:?', zelle) for zelle in trenner):
        raise ValueError(f'Maßtabelle „{schluessel}“: Tabellen-Trennzeile fehlt oder ist ungültig.')

    werte = {}
    for zeile in zeilen[index + 2:]:
        felder = zellen(zeile)
        if not felder:
            break
        name = felder[0]
        if len(felder) != len(kopf) or not name or name in werte:
            raise ValueError(f'Maßtabelle „{schluessel}“: ungültige oder doppelte Zeile „{name}“.')
        werte[name] = {spalte: felder[kopf.index(spalte)] for spalte in spalten}
    return werte


def mm_werte(text, anzahl):
    muster = r'[0-9]+(?:\s*×\s*[0-9]+){' + str(anzahl - 1) + r'}\s+mm'
    if not re.fullmatch(muster, text):
        raise ValueError(f'Ungültiges Maß „{text}“; erwartet: {anzahl} ganze Werte in mm.')
    return tuple(int(wert) for wert in re.findall(r'[0-9]+', text))


def rahmenmasse():
    return {
        regal.stellplatz: {
            'Vergleich B × T × H auf Rollen': (regal.breite, regal.tiefe, MOBILE_GESAMTHOEHE),
            'KLT je Platz B × T': (regal.klt_breite, regal.klt_tiefe),
            'Lichtes Nennmaß B × T': (regal.lichte_breite, regal.lichte_tiefe),
        }
        for regal in REGALE
    }


def fachmasse():
    decken = [ablage - FESTER_AUFBAU for ablage in MOBILE_ABLAGEN[1:]]
    decken.append(MOBILE_GESAMTHOEHE - KOPFPLATTE)
    return {
        str(index): {'Ablageoberkante über Boden': (ablage,), 'Lichte Fachhöhe': (decke - ablage,)}
        for index, (ablage, decke) in enumerate(zip(MOBILE_ABLAGEN, decken, strict=True), start=1)
    }


def gleiche_ab(zeilen, schluessel, modell):
    spalten = next(iter(modell.values()))
    entwurf = tabelle(zeilen, schluessel, spalten)
    fehler = [f'{schluessel} {name}: Zeile fehlt.' for name in sorted(modell.keys() - entwurf.keys())]
    fehler.extend(f'{schluessel} {name}: kein Eintrag im Zeichenmodell.' for name in sorted(entwurf.keys() - modell.keys()))
    for name, modellzeile in modell.items():
        if name not in entwurf:
            continue
        for spalte, soll in modellzeile.items():
            ort = f'{schluessel} {name}, {spalte}'
            maß = entwurf[name][spalte]
            try:
                ist = mm_werte(maß, len(soll))
            except ValueError as exc:
                fehler.append(f'{ort}: {exc}')
                continue
            if ist != soll:
                erwartet = ' × '.join(map(str, soll))
                fehler.append(f'{ort}: Vorentwurf {maß}, Zeichenmodell {erwartet} mm.')
    return fehler


def main():
    try:
        zeilen = VORENTWURF.read_text(encoding='utf-8').splitlines()
        fehler = gleiche_ab(zeilen, 'Stellplatz', rahmenmasse())
        fehler += gleiche_ab(zeilen, 'Ebene von unten', fachmasse())
    except (OSError, ValueError) as exc:
        fehler = [str(exc)]
    for meldung in fehler:
        print(f'KLT-Regal.md: {meldung}', file=sys.stderr)
    if not fehler:
        print('KLT-Maßtabellen entsprechen dem Zeichenmodell (Rahmen, KLT-Grundmaße und Fächer).')
    return int(bool(fehler))


if __name__ == '__main__':
    sys.exit(main())
