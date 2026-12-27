"""Crée deux fichiers de relevés de pluie inventés : un an, puis cinq ans."""

import random
from datetime import date, timedelta

STATIONS = [
    "Banfora",
    "Bobo-Dioulasso",
    "Boromo",
    "Dori",
    "Dédougou",
    "Gaoua",
    "Koudougou",
    "Ouagadougou",
    "Ouahigouya",
    "Tenkodogo",
]


def draw_rain(month):
    """Tire au hasard la pluie d'un jour, en mm, ou un pluviomètre en panne."""
    if random.randrange(50) == 0:
        return "panne"
    # Il pleut surtout de juin à septembre.
    chance = 45 if 6 <= month <= 9 else 5
    if random.randrange(100) < chance:
        return random.randrange(1, 60)
    return 0


def write_file(path, days):
    """Écrit un relevé par jour et par station, à partir du 1er janvier 2021."""
    random.seed(15)
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write("date,station,rain\n")
        for number in range(days):
            day = date(2021, 1, 1) + timedelta(days=number)
            for station in STATIONS:
                rain = draw_rain(day.month)
                file.write(f"{day},{station},{rain}\n")


if __name__ == "__main__":
    write_file("rain_1_year.csv", 365)
    write_file("rain_5_years.csv", 5 * 365)
