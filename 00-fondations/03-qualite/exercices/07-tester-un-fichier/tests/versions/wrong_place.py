"""Version fausse : lignes perdues, eau mal comptée, messages au mauvais endroit."""

import csv
import sys

DAILY_LIMIT = 40


def read_readings(path):
    """Oublie le dernier relevé et saute les lignes illisibles sans rien dire."""
    readings = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            try:
                meter = int(row["meter"])
            except ValueError:
                continue
            readings.append({"reader": row["reader"], "meter": meter})
    return readings[:-1]


def write_report(path, readings):
    """Se trompe sur l'eau pompée."""
    pumped = readings[-1]["meter"] - readings[0]["meter"] + 1
    with open(path, "w", encoding="utf-8") as file:
        file.write(f"Relevés : {len(readings)}\nEau pompée : {pumped} m3\n")


def show_alert(volume):
    """Inverse la sortie normale et la sortie d'erreur."""
    if volume > DAILY_LIMIT:
        print(f"ALERTE : {volume} m3 pompés, cherche une fuite")
        return
    print(f"Normal : {volume} m3 pompés", file=sys.stderr)
