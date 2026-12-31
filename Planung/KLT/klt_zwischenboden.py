#!/usr/bin/env python3
"""Vergleichsrechnung für den KLT-Zwischenboden, kein Tragfähigkeitsnachweis."""

from dataclasses import dataclass
from math import ceil

G = 9.81  # N/kg
FACHLAST = 30.0  # kg, beide KLTs zusammen
E_STAHL = 210_000.0  # N/mm²
E_PLATTE = 6_000.0  # N/mm², Annahme
RHO_STAHL = 7_850.0  # kg/m³
RHO_PLATTE = 700.0  # kg/m³, Annahme
ROHR_TIEFE = 80
ROHR_HOEHE = 20
ROHR_WAND = 2
PLATTE = 8
AUFLAGER = 2
UNTERKANTE = 201  # unbelastet, ab unterer Auflage
FACH_HOEHE = 430
MIN_LICHT = 197
STREIFEN_BREITE = 100  # mm, nicht bestätigte wirksame Breite


@dataclass(frozen=True)
class Regal:
    name: str
    breite: int
    tiefe: int
    traeger: int


REGALE = (
    Regal('Breit und flach', 1218, 428, 3),
    Regal('Schmal und tief', 818, 628, 4),
)


def traegerwerte(regal):
    b, h, t = ROHR_TIEFE, ROHR_HOEHE, ROHR_WAND
    innen_b, innen_h = b - 2 * t, h - 2 * t
    flaeche = b * h - innen_b * innen_h
    i = (b * h**3 - innen_b * innen_h**3) / 12
    w = i / (h / 2)
    laenge = regal.breite
    rohrmasse = flaeche * laenge * RHO_STAHL / 1e9
    plattenmasse = regal.tiefe * laenge * PLATTE * RHO_PLATTE / 1e9
    # Als Reserve die ganze Plattenmasse auf demselben Träger ansetzen.
    q = (rohrmasse + plattenmasse) * G / laenge
    kraft = FACHLAST * G
    moment = kraft * laenge / 4 + q * laenge**2 / 8
    durchbiegung = (kraft * laenge**3 / 48 + 5 * q * laenge**4 / 384) / (E_STAHL * i)
    return moment / w, durchbiegung, regal.traeger * rohrmasse + plattenmasse


def plattenwerte(regal):
    # Erste und letzte Auflage bis zur Vorder- bzw. Hinterkante der Platte.
    freie_spannweite = (regal.tiefe - ROHR_TIEFE) / (regal.traeger - 1) - ROHR_TIEFE
    spannweite = ceil(freie_spannweite)
    i = STREIFEN_BREITE * PLATTE**3 / 12
    w = i / (PLATTE / 2)
    kraft = FACHLAST * G
    sigma = kraft * spannweite / (4 * w)
    durchbiegung = kraft * spannweite**3 / (48 * E_PLATTE * i)
    return spannweite, sigma, durchbiegung


def holzwerte(regal, dicke):
    # Annahme für die Mitwirkung der Platte quer zur Spannrichtung.
    # Die komplette Eigenmasse und Fachlast gehen auf diesen Ersatzstreifen.
    streifen = 200  # mm, als Sensitivität zusätzlich mit 100 mm prüfen
    l = regal.breite
    masse = l * regal.tiefe * dicke * RHO_PLATTE / 1e9
    q = masse * G / l
    kraft = FACHLAST * G
    moment = kraft * l / 4 + q * l**2 / 8
    i = streifen * dicke**3 / 12
    sigma = moment / (i / (dicke / 2))
    f = (kraft * l**3 / 48 + 5 * q * l**4 / 384) / (E_PLATTE * i)
    # Im selben Modell verdoppelt eine halbierte wirksame Breite die Durchbiegung.
    return sigma, f, 2 * f, masse


def holzvergleich():
    print('Sperrholzplatten auf Seitenauflagen, ohne Stahlquerträger:')
    for regal, dicke in zip(REGALE, (36, 27), strict=True):
        unten_nominal = 202
        aufbau = dicke + 4  # Befestigungen unter der Platte eingeschlossen
        oben = 440 - unten_nominal - aufbau
        sigma, f, f_halb, masse = holzwerte(regal, dicke)
        print(f'{regal.name}: {dicke} mm Platte, {aufbau} mm Aufbau, {masse:.2f} kg ohne Beschläge')
        print(f'  200 mm Ersatzstreifen: {sigma:.2f} N/mm², {f:.2f} mm Durchbiegung')
        print(f'  Lichte Höhen: unten unter Last {unten_nominal - f:.2f} mm, oben unbelastet {oben} mm')
        print(f'  Mit 100 mm Ersatzstreifen: unten unter Last {unten_nominal - f_halb:.2f} mm')


def main():
    holzvergleich()
    print('\nVergleich mit Querträgern aus Stahlrohren im 430-mm-Fach:')
    aufbau = ROHR_HOEHE + PLATTE + AUFLAGER
    oben = FACH_HOEHE - UNTERKANTE - aufbau
    print(f'Aufbau: {aufbau} mm, oben unbelastet: {oben} mm, Mindesthöhe: {MIN_LICHT} mm')
    for regal in REGALE:
        sigma, f, masse = traegerwerte(regal)
        spannweite, sigma_platte, f_platte = plattenwerte(regal)
        # Beide Maxima addieren, obwohl sie an verschiedenen Lastorten auftreten.
        unten = UNTERKANTE - f - f_platte
        print(regal.name)
        print(f'  Träger: {sigma:.2f} N/mm², {f:.2f} mm Durchbiegung')
        print(f'  Platte: {spannweite} mm freie Spannweite, {sigma_platte:.2f} N/mm², {f_platte:.2f} mm Durchbiegung')
        print(f'  Unten unter Last: {unten:.2f} mm rechnerisch; Rohmasse Zwischenboden: {masse:.2f} kg')


if __name__ == '__main__':
    main()
