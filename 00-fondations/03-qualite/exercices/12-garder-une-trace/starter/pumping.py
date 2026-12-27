"""Eau à pomper pour remplir les réservoirs d'un quartier (règles fictives)."""

import csv

LOW_LEVEL = 20
M3_PER_PERCENT = 2


def read_readings(path):
    """Lit un fichier CSV et renvoie la liste des relevés. Tout y est du texte."""
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def volume_to_pump(level):
    """Renvoie l'eau à pomper, en m3, pour un réservoir rempli à level %."""
    if level < 0 or level > 100:
        raise ValueError(f"niveau impossible : {level} %")
    return (100 - level) * M3_PER_PERCENT


def plan_pumping(readings):
    """Renvoie l'eau à pomper, en m3."""
    total = 0
    for reading in readings:
        print("reçu :", reading)
        level = int(reading["level"])
        total += volume_to_pump(level)
        if level < LOW_LEVEL:
            print("attention !")
    return total
