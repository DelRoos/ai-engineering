"""Bilan de la pluie, station par station."""

import csv


def read_readings(path):
    """Renvoie les relevés valables du fichier. La pluie devient un nombre."""
    with open(path, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    readings = []
    for row in rows:
        if row["rain"].isdigit():
            row["rain"] = int(row["rain"])
            readings.append(row)
    return readings


def total_by_station(path):
    """Renvoie la pluie totale de chaque station, en mm, dans un dictionnaire."""
    amounts = {}
    for reading in read_readings(path):
        amounts.setdefault(reading["station"], []).append(reading["rain"])
    totals = {}
    for station, values in amounts.items():
        totals[station] = sum(values)
    return totals


def wettest_day(path, station):
    """Renvoie (date, pluie) pour le jour le plus pluvieux de la station, ou None."""
    days = []
    for reading in read_readings(path):
        if reading["station"] == station:
            days.append((reading["date"], reading["rain"]))
    best = None
    for day in days:
        if best is None or day[1] > best[1]:
            best = day
    return best
