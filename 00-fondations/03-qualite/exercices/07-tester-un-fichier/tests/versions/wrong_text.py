"""Version fausse : accents abîmés, bilan vide, messages affichés deux fois."""

import csv
import sys

DAILY_LIMIT = 40


def read_readings(path):
    """Lit le fichier avec un ancien encodage."""
    readings = []
    with open(path, encoding="latin-1", newline="") as file:
        for row in csv.DictReader(file):
            readings.append({"reader": row["reader"], "meter": int(row["meter"])})
    return readings


def write_report(path, readings):
    """Crée le fichier, mais n'écrit rien dedans."""
    with open(path, "w", encoding="utf-8"):
        pass


def show_alert(volume):
    """Affiche le message sur les deux sorties."""
    message = f"Normal : {volume} m3 pompés"
    if volume > DAILY_LIMIT:
        message = f"ALERTE : {volume} m3 pompés, cherche une fuite"
    print(message)
    print(message, file=sys.stderr)
