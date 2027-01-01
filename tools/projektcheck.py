#!/usr/bin/env python3
"""Prüft lokale Markdown-Verweise, KLT-Maße und die KLT-Übersichtszeichnung."""

from collections import Counter
from functools import cache
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ZIEL = r'(?:<([^>]+)>|([^\s)]+))'
LINK = re.compile(r'\]\(\s*' + ZIEL)
REFERENZ = re.compile(r'^ {0,3}\[[^\]]+\]:\s*' + ZIEL)
ZAUN = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
KOPF = re.compile(r'^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$')
CODE = re.compile(r'(`+)(.+?)\1')


def markdown_dateien():
    result = subprocess.run(
        ['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard', '--', '*.md'],
        cwd=ROOT, check=True, capture_output=True,
    )
    return sorted({ROOT / name for name in result.stdout.decode('utf-8').split('\0') if name})


@cache
def textzeilen(datei):
    zeilen = []
    offen = None
    for nummer, zeile in enumerate(datei.read_text(encoding='utf-8').splitlines(), 1):
        zaun = ZAUN.match(zeile)
        if offen:
            if zaun and zaun[1].startswith(offen) and not zaun[2].strip():
                offen = None
        elif zaun:
            offen = zaun[1]
        else:
            zeilen.append((nummer, zeile))
    return zeilen


@cache
def anker(datei):
    verwendet = set()
    nummern = Counter()
    for _, zeile in textzeilen(datei):
        if kopf := KOPF.match(zeile):
            titel = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', kopf[1])
            basis = re.sub(r'[^\w -]', '', titel.lower()).replace(' ', '-')
            name = basis
            while name in verwendet:
                nummern[basis] += 1
                name = f'{basis}-{nummern[basis]}'
            verwendet.add(name)
    return verwendet


def verweise(datei):
    for nummer, zeile in textzeilen(datei):
        zeile = CODE.sub(lambda treffer: ' ' * len(treffer[0]), zeile)
        if referenz := REFERENZ.match(zeile):
            yield nummer, referenz[1] or referenz[2]
        for link in LINK.finditer(zeile):
            yield nummer, link[1] or link[2]


def pruefe_links():
    anzahl = 0
    fehler = []
    for quelle in markdown_dateien():
        if not quelle.is_file():
            # Beim lokalen Löschen einer Datei verbleibt ihr Name bis zum Staging im Index.
            continue
        for zeile, link in verweise(quelle):
            teile = urlsplit(link)
            if teile.scheme or teile.netloc:
                continue
            anzahl += 1
            pfad = unquote(teile.path)
            fragment = unquote(teile.fragment)
            if not pfad:
                ziel = quelle
            elif pfad.startswith('/'):
                ziel = ROOT / pfad.lstrip('/')
            else:
                ziel = quelle.parent / pfad
            position = f'{quelle.relative_to(ROOT)}:{zeile}'
            if not ziel.exists():
                fehler.append(f'{position}: Ziel fehlt: {link}')
            elif fragment and ziel.suffix.lower() == '.md' and fragment not in anker(ziel.resolve()):
                fehler.append(f'{position}: Markdown-Anker fehlt: {link}')
    return anzahl, fehler


def main():
    anzahl, fehler = pruefe_links()
    for meldung in fehler:
        print(meldung, file=sys.stderr)
    print(f'{anzahl} lokale Markdown-Verweise geprüft, {len(fehler)} Fehler.', flush=True)
    masse = subprocess.run([sys.executable, '-B', 'Planung/KLT/klt_masscheck.py'], cwd=ROOT)
    svg = subprocess.run([sys.executable, '-B', 'Planung/KLT/klt_uebersicht.py', '--check'], cwd=ROOT)
    if svg.returncode == 0:
        print('KLT-Übersichtszeichnung entspricht dem Zeichenmodell.')
    c3 = subprocess.run([sys.executable, '-B', 'Planung/KLT/klt_c3_rahmen.py', '--check'], cwd=ROOT)
    if c3.returncode == 0:
        print('C3-Rahmenzeichnung entspricht dem Zeichenmodell.')
    fahrwerk = subprocess.run([sys.executable, '-B', 'Planung/KLT/klt_c3_fahrwerk.py', '--check'], cwd=ROOT)
    if fahrwerk.returncode == 0:
        print('C3-Fahrwerkszeichnung entspricht dem Zeichenmodell.')
    grundrahmen = subprocess.run([sys.executable, '-B', 'Planung/KLT/klt_c3_grundrahmen.py', '--check'], cwd=ROOT)
    if grundrahmen.returncode == 0:
        print('C3-Grundrahmenzeichnungen einschließlich Holzvariante entsprechen dem Zeichenmodell.')
    return int(bool(fehler or masse.returncode or svg.returncode or c3.returncode
                    or fahrwerk.returncode or grundrahmen.returncode))


if __name__ == '__main__':
    sys.exit(main())
