"""Bilan de la pluie, station par station, sans garder les relevés."""

import csv


def read_readings(path):
    """Donne les relevés valables un par un. La pluie devient un nombre."""
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if row["rain"].isdigit():
                row["rain"] = int(row["rain"])
                yield row


def total_by_station(path):
    """Renvoie la pluie totale de chaque station, en mm, dans un dictionnaire."""
    # Un seul nombre par station : sa taille ne dépend pas du nombre de relevés.
    totals = {}
    for reading in read_readings(path):
        station = reading["station"]
        totals[station] = totals.get(station, 0) + reading["rain"]
    return totals


def wettest_day(path, station):
    """Renvoie (date, pluie) pour le jour le plus pluvieux de la station, ou None."""
    # Seul le meilleur jour vu jusqu'ici est gardé.
    best = None
    for reading in read_readings(path):
        if reading["station"] != station:
            continue
        if best is None or reading["rain"] > best[1]:
            best = (reading["date"], reading["rain"])
    return best
