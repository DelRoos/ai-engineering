"""Prend la place de readings.py et note quel test emploie quel chemin."""

import os
from pathlib import Path

import real_readings
from real_readings import *

PATHS = Path(__file__).with_name("paths.txt")


def note(path):
    """Ajoute à paths.txt le test en cours, le chemin donné et le chemin complet."""
    # pytest range ici le test en cours : « test_readings.py::test_alert (call) ».
    test_id = os.environ.get("PYTEST_CURRENT_TEST", "").rsplit(" (", 1)[0]
    with PATHS.open("a", encoding="utf-8") as file:
        file.write(f"{test_id}\t{path}\t{os.path.realpath(path)}\n")


def read_readings(path):
    """Note le chemin, puis laisse real_readings.py répondre."""
    note(path)
    return real_readings.read_readings(path)


def write_report(path, readings):
    """Note le chemin, puis laisse real_readings.py répondre."""
    note(path)
    return real_readings.write_report(path, readings)
