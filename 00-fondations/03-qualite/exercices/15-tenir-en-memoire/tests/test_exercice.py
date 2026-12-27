"""Juge le bilan de pluie : le résultat d'abord, puis le pic de mémoire.

Les fichiers de relevés sont fabriqués ici, dans un dossier temporaire. Le pic est mesuré
sur deux tailles : on juge seulement s'il grandit, jamais sa valeur ni une durée.
"""

import ast
import importlib
import os
import traceback
import tracemalloc
from datetime import date, timedelta
from pathlib import Path

import pytest

TARGET_DIR = Path(__file__).resolve().parent.parent / os.environ.get(
    "CHECK_TARGET", "starter"
)
HEADER = "date,station,rain\n"

# Pics du code de départ, en Mo : 1,12 à 1,25 puis 5,54 à 5,66 selon la version de Python.
PEAKS = {
    "PEAK_ONE_YEAR": (1.0, 1.45, "rain_1_year.csv"),
    "PEAK_FIVE_YEARS": (5.0, 6.3, "rain_5_years.csv"),
}

SMALL_DAYS = 3_000
LARGE_DAYS = 15_000
# En octets, entre les deux tailles. La liste la plus légère, un petit nombre par relevé de
# Dori, grandit d'environ 200 000. Une lecture ligne par ligne varie de moins de 1 000.
MAX_GROWTH = 60_000

# Quatre relevés par jour. Dori en a deux, pour que ses relevés gardés pèsent lourd.
PATTERN = [("Dori", "3"), ("Gaoua", "7"), ("Dori", "0"), ("Boromo", "panne")]

CASES = {
    "le fichier est vide": ("", {}, None),
    "le fichier contient seulement l'en-tête": (HEADER, {}, None),
    "il y a un seul relevé": (
        HEADER + "2025-07-02,Dori,14\n",
        {"Dori": 14},
        ("2025-07-02", 14),
    ),
    "la station demandée, Dori, est absente du fichier": (
        HEADER + "2025-07-02,Gaoua,31\n2025-07-03,Gaoua,6\n",
        {"Gaoua": 37},
        None,
    ),
    "les relevés de deux stations sont mélangés": (
        HEADER
        + "2025-07-02,Gaoua,58\n2025-07-02,Dori,9\n2025-07-03,Dori,23\n"
        + "2025-07-03,Gaoua,2\n2025-07-04,Dori,11\n",
        {"Gaoua": 60, "Dori": 43},
        ("2025-07-03", 23),
    ),
    "deux jours sont à égalité (on garde le premier)": (
        HEADER + "2025-08-01,Dori,8\n2025-08-02,Dori,41\n2025-08-03,Dori,41\n",
        {"Dori": 90},
        ("2025-08-02", 41),
    ),
    "des relevés sont à ignorer (panne, case vide, -5)": (
        HEADER
        + "2025-08-01,Dori,panne\n2025-08-02,Dori,12\n2025-08-03,Dori,\n"
        + "2025-08-04,Dori,-5\n2025-08-05,Dori,4\n",
        {"Dori": 16},
        ("2025-08-02", 12),
    ),
    "une station n'a aucun relevé valable": (
        HEADER + "2025-08-01,Dori,panne\n2025-08-01,Gaoua,5\n2025-08-02,Dori,\n",
        {"Gaoua": 5},
        None,
    ),
    "il n'a pas plu du tout": (
        HEADER + "2025-01-10,Dori,panne\n2025-01-11,Dori,0\n2025-01-12,Dori,0\n",
        {"Dori": 0},
        ("2025-01-11", 0),
    ),
}


def fail_if(condition, message):
    """Échoue avec le message seul, sans détail technique."""
    __tracebackhide__ = True
    if condition:
        raise AssertionError(message)


def describe(error):
    """Résume une erreur, avec la ligne du code de l'apprenante si elle est connue."""
    lines = [
        f", ligne {frame.lineno}"
        for frame in traceback.extract_tb(error.__traceback__)
        if Path(frame.filename).name == "rain_report.py"
    ]
    return f"{type(error).__name__} ({error}){lines[-1] if lines else ''}"


def load(name):
    """Renvoie une fonction de rain_report.py, ou échoue avec un message clair."""
    __tracebackhide__ = True
    try:
        module = importlib.import_module("rain_report")
    except Exception as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = describe(error)
    else:
        function = getattr(module, name, None)
        fail_if(
            not callable(function),
            f"La fonction {name} n'existe plus dans rain_report.py. Garde son nom.",
        )
        return function
    raise AssertionError(f"rain_report.py ne peut pas être chargé : {problem}")


def call(function, arguments, situation):
    """Appelle la fonction, ou échoue en disant dans quelle situation elle s'arrête."""
    __tracebackhide__ = True
    try:
        return function(*arguments)
    except Exception as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = describe(error)
    raise AssertionError(
        f"{function.__name__} s'arrête sur une erreur quand {situation} : {problem}."
    )


def check_result(function, arguments, situation, expected):
    """Compare le résultat à celui qui a été calculé à la main."""
    __tracebackhide__ = True
    result = call(function, arguments, situation)
    fail_if(
        result != expected,
        f"Résultat faux quand {situation}. {function.__name__} doit renvoyer "
        f"{expected!r}, obtenu : {result!r}. Le bilan ne doit pas changer.",
    )


def write_days(path, days):
    """Écrit un gros fichier, avec le jour le plus pluvieux tout à la fin."""
    first = date(1960, 1, 1)
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write(HEADER)
        for number in range(days):
            day = first + timedelta(days=number)
            file.writelines(f"{day},{station},{rain}\n" for station, rain in PATTERN)
        file.write(f"{day},Dori,64\n")
    return str(day)


@pytest.fixture(scope="session")
def big_files(tmp_path_factory):
    """Deux fichiers de tailles différentes : chemin, nombre de jours, dernier jour."""
    folder = tmp_path_factory.mktemp("pluie")
    files = []
    for days in (SMALL_DAYS, LARGE_DAYS):
        path = folder / f"{days}.csv"
        files.append((str(path), days, write_days(path, days)))
    return files


def peak_of(function, arguments, situation, expected):
    """Vérifie le résultat et renvoie le pic, en octets."""
    __tracebackhide__ = True
    with pytest.MonkeyPatch.context() as patch:
        tracemalloc.start()
        # Une mesure laissée dans le code de l'apprenante ne doit pas effacer la nôtre.
        for name in ("start", "stop", "reset_peak", "clear_traces"):
            patch.setattr(tracemalloc, name, lambda *_: None)
        try:
            check_result(function, arguments, situation, expected)
            return tracemalloc.get_traced_memory()[1]
        finally:
            patch.undo()
            tracemalloc.stop()


def check_peak(function, measures):
    """Échoue si le pic grandit avec le fichier."""
    __tracebackhide__ = True
    small, large = (peak_of(function, *measure) for measure in measures)
    fail_if(
        large - small > MAX_GROWTH,
        f"{function.__name__} donne le bon résultat, mais son pic grandit avec le fichier : "
        f"{small / 1_000_000:.2f} Mo, puis {large / 1_000_000:.2f} Mo avec cinq fois plus "
        "de relevés. Cherche ce qui grossit à chaque relevé : une liste, list(…), sorted(…), "
        "read() ou readlines(). Regarde aussi dans les fonctions qu'elle appelle.",
    )


def read_findings():
    """Lit findings.py sans l'exécuter : le nom et le texte de chaque valeur."""
    __tracebackhide__ = True
    try:
        tree = ast.parse((TARGET_DIR / "findings.py").read_text("utf-8"))
    except Exception as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = error
    else:
        return {
            ast.unparse(target): ast.unparse(node.value)
            for node in tree.body
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value
            for target in getattr(node, "targets", None) or [node.target]
        }
    raise AssertionError(f"findings.py ne peut pas être lu : {problem}")


@pytest.mark.parametrize("name", PEAKS)
def test_mesure_avant(name):
    low, high, data_file = PEAKS[name]
    text = read_findings().get(name, "None")
    fail_if(
        text == "None",
        f"{name} n'est pas rempli dans findings.py. Lance measure.py avec le code de "
        f"départ, et note le pic de total_by_station pour {data_file}.",
    )
    try:
        value = float(text)
    except ValueError:
        value = None
    fail_if(
        value is None,
        f"{name} vaut {text} : ce n'est pas un nombre. Écris un point à la place de la "
        "virgule, sans guillemets et sans unité.",
    )
    fail_if(
        not low <= value <= high,
        f"{name} vaut {text} : ce n'est pas le pic du code de départ, en Mo, pour "
        f"{data_file}. As-tu mesuré après ta correction, ou lu l'autre fichier ?",
    )


def test_total_par_station(tmp_path, big_files):
    function = load("total_by_station")
    path = tmp_path / "rain.csv"
    for situation, (text, totals, _) in CASES.items():
        path.write_text(text, encoding="utf-8")
        check_result(function, [str(path)], situation, totals)
    measures = [
        (
            [big_path],
            f"le fichier contient {4 * days + 1} relevés",
            {"Dori": 3 * days + 64, "Gaoua": 7 * days},
        )
        for big_path, days, _ in big_files
    ]
    check_peak(function, measures)


def test_jour_le_plus_pluvieux(tmp_path, big_files):
    function = load("wettest_day")
    path = tmp_path / "rain.csv"
    for situation, (text, _, best) in CASES.items():
        path.write_text(text, encoding="utf-8")
        check_result(function, [str(path), "Dori"], situation, best)
    measures = [
        (
            [big_path, "Dori"],
            f"le fichier contient {4 * days + 1} relevés",
            (last_day, 64),
        )
        for big_path, days, last_day in big_files
    ]
    check_peak(function, measures)
