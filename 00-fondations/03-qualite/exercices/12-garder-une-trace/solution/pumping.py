"""Eau à pomper pour remplir les réservoirs d'un quartier (règles fictives)."""

import csv
import logging

logger = logging.getLogger(__name__)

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
    """Renvoie l'eau à pomper, en m3, sans les relevés illisibles."""
    total = 0
    for reading in readings:
        tank = reading["tank"]
        # Seulement le réservoir et son niveau : ni le téléphone, ni le code.
        logger.debug("%s : relevé reçu, niveau %s", tank, reading["level"])
        try:
            level = int(reading["level"])
            total += volume_to_pump(level)
        except ValueError:
            logger.exception("%s : relevé non traité", tank)
            continue
        if level < LOW_LEVEL:
            logger.warning("%s : réservoir presque vide, %s %%", tank, level)
    return total
