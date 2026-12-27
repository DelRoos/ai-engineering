"""Version fausse : compteur laissé en texte, relevés mal comptés, mauvais volume."""

import csv
import sys

DAILY_LIMIT = 40


def read_readings(path):
    """Oublie de changer le compteur en nombre."""
    with open(path, encoding="utf-8", newline="") as file:
        return [dict(row) for row in csv.DictReader(file)]


def write_report(path, readings):
    """Se trompe sur le nombre de relevés."""
    pumped = readings[-1]["meter"] - readings[0]["meter"]
    with open(path, "w", encoding="utf-8") as file:
        file.write(f"Relevés : {len(readings) + 1}\nEau pompée : {pumped} m3\n")


def show_alert(volume):
    """Affiche un autre volume que celui du jour."""
    if volume > DAILY_LIMIT:
        print(f"ALERTE : {volume + 1} m3 pompés, cherche une fuite", file=sys.stderr)
        return
    print(f"Normal : {volume + 1} m3 pompés")
