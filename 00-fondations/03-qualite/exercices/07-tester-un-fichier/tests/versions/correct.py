"""Relevés du compteur d'eau d'un forage (règles fictives)."""

import csv
import sys

DAILY_LIMIT = 40


def read_readings(path):
    """Lit un fichier CSV et renvoie la liste des relevés, dans l'ordre."""
    readings = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            # int() lève une ValueError si le compteur est illisible.
            readings.append({"reader": row["reader"], "meter": int(row["meter"])})
    return readings


def write_report(path, readings):
    """Écrit le bilan dans un fichier. Il faut au moins un relevé."""
    pumped = readings[-1]["meter"] - readings[0]["meter"]
    with open(path, "w", encoding="utf-8") as file:
        file.write(f"Relevés : {len(readings)}\nEau pompée : {pumped} m3\n")


def show_alert(volume):
    """Affiche le volume du jour, ou une alerte s'il dépasse la limite."""
    if volume > DAILY_LIMIT:
        print(f"ALERTE : {volume} m3 pompés, cherche une fuite", file=sys.stderr)
        return
    print(f"Normal : {volume} m3 pompés")
