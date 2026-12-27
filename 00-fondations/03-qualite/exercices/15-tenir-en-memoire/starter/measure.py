"""Affiche le résultat et le pic de mémoire des deux fonctions de rain_report.py."""

import tracemalloc

from rain_report import total_by_station, wettest_day


def measure(function, *arguments):
    """Appelle la fonction, puis affiche son résultat et son pic."""
    tracemalloc.start()
    result = function(*arguments)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"{function.__name__} : pic {peak / 1_000_000:.2f} Mo")
    print("   ", result)


if __name__ == "__main__":
    for path in ["rain_1_year.csv", "rain_5_years.csv"]:
        print(path)
        measure(total_by_station, path)
        measure(wettest_day, path, "Dori")
