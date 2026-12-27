"""Juge l'enquête, puis la correction : le bilan d'abord, la quantité de travail ensuite.

Aucune durée n'est jugée. Le travail se compte : valeurs lues dans les lignes des deux
fichiers, et comparaisons entre deux textes.
"""

import ast
import importlib
import os
import traceback
from pathlib import Path

import pytest

TARGET_DIR = Path(__file__).resolve().parent.parent / os.environ.get(
    "CHECK_TARGET", "starter"
)

SLOW_FUNCTION = "weight_by_section"
NET_WEIGHT_CALLS = 5_243
WAITING = {"build_report", "<module>", "module"}
KNOWN_CALLS = {
    6_000: "6000 est le nombre de pesées du fichier.",
    8_042: "8042 est sur une ligne de csv.py, un fichier de Python.",
    1: "1 est le nombre d'appels d'une autre fonction.",
}

# Pour 1 000 pesées et 1 000 fiches. Le code de départ dépasse un million, et la triche la
# plus légère 500 000. La solution reste sous 20 000.
SIZE = 1_000
MAX_WORK = 100_000

UNKNOWN = "À vérifier"
CARDS = [("M-70", "Colline"), ("M-7", "Lac"), ("M-12", "Lac"), ("M-33", "Pont")]

# Pesée : membre, sorte de sac, sacs, poids brut, humidité, déchets.
# Résultat : pesées par sorte de sac (jute, plastique, vrac), puis poids par section.
CASES = {
    "il n'y a aucune pesée": (CARDS, [], (0, 0, 0), {}),
    "il y a une seule pesée": (
        CARDS,
        [("M-7", "vrac", 0, 100, 8, 2)],
        (0, 0, 1),
        {"Lac": 100},
    ),
    "toutes les règles du poids net servent": (
        CARDS,
        [
            ("M-7", "jute", 3, 203, 9, 3),  # 200 kg, moins 2 % : 196
            ("M-70", "plastique", 5, 301, 8, 5),  # 300 kg, moins 1 % : 297
            ("M-70", "plastique", 6, 301, 12, 6),  # 299 kg, moins 7 % : 278,07
            ("M-12", "vrac", 0, 155, 10, 2),  # 155 kg, moins 2 % : 151,9
            ("M-12", "jute", 1, 101, 7, 0),  # 100 kg
            ("M-33", "vrac", 0, 90, 13, 0),  # refusée
        ],
        (2, 2, 1),
        {"Lac": 447, "Colline": 575},
    ),
    "un membre a deux fiches (la première compte)": (
        [("M-7", "Lac"), ("M-12", "Pont"), ("M-7", "Colline")],
        [
            ("M-7", "vrac", 0, 50, 8, 0),
            ("M-12", "vrac", 0, 70, 8, 0),
            ("M-7", "vrac", 0, 30, 8, 0),
        ],
        (0, 0, 3),
        {"Lac": 80, "Pont": 70},
    ),
    "un code n'a pas de fiche (M-7, alors que M-70 existe)": (
        [("M-70", "Colline"), ("M-12", "Lac")],
        [
            ("M-12", "vrac", 0, 60, 8, 0),
            ("M-7", "vrac", 0, 40, 8, 0),
            ("M-70", "vrac", 0, 90, 8, 0),
            ("M-7", "vrac", 0, 5, 8, 0),
        ],
        (0, 0, 4),
        {"Lac": 60, UNKNOWN: 45, "Colline": 90},
    ),
    "le fichier des membres est vide": (
        [],
        [("M-7", "vrac", 0, 40, 8, 0), ("M-12", "vrac", 0, 20, 8, 0)],
        (0, 0, 2),
        {UNKNOWN: 60},
    ),
    "toutes les pesées sont trop humides": (
        CARDS,
        [("M-7", "vrac", 0, 40, 13, 0), ("M-12", "jute", 1, 61, 14, 0)],
        (0, 0, 0),
        {},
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
        if Path(frame.filename).name == "coop_report.py"
    ]
    return f"{type(error).__name__} ({error}){lines[-1] if lines else ''}"


def load_report():
    """Charge coop_report.py, ou échoue avec un message clair."""
    __tracebackhide__ = True
    try:
        module = importlib.import_module("coop_report")
    except (Exception, SystemExit) as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = describe(error)
    else:
        for name in ("read_rows", "build_report"):
            fail_if(
                not callable(getattr(module, name, None)),
                f"La fonction {name} n'existe plus dans coop_report.py. Garde son nom.",
            )
        return module
    raise AssertionError(f"coop_report.py ne peut pas être chargé : {problem}")


def write_files(folder, cards, weighings):
    """Écrit les deux fichiers et renvoie leurs chemins."""
    weighings_path = folder / "weighings.csv"
    members_path = folder / "members.csv"
    lines = ["ticket,member,bag_type,bags,gross,moisture,waste"]
    for number, values in enumerate(weighings, start=1):
        lines.append(",".join([f"P-{number:05}", *map(str, values)]))
    weighings_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    lines = ["code,section", *(f"{code},{section}" for code, section in cards)]
    members_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return str(weighings_path), str(members_path)


def check_report(module, paths, situation, expected):
    """Compare le bilan à celui qui a été calculé à la main."""
    __tracebackhide__ = True
    try:
        report, problem = module.build_report(*paths), None
    except (Exception, SystemExit) as error:  # noqa: BLE001 - toute erreur est expliquée
        report, problem = None, describe(error)
    fail_if(
        problem,
        f"Le programme s'arrête sur une erreur quand {situation} : {problem}.",
    )
    fail_if(
        not isinstance(report, dict) or not set(expected) <= set(report),
        "build_report doit toujours renvoyer un dictionnaire avec les clés "
        f"{', '.join(expected)}. Obtenu : {str(report)[:80]}.",
    )
    for key, value in expected.items():
        fail_if(
            report[key] != value,
            f"Le bilan a changé quand {situation}. Pour {key!r}, attendu : {value}, "
            f"obtenu : {report[key]}. Un programme rapide mais faux ne sert à rien : "
            "relis les règles du bilan.",
        )


class CountingText(str):
    """Un texte qui compte ses comparaisons avec ==."""

    __slots__ = ("work",)

    def __eq__(self, other):
        self.work["comparisons"] += 1
        return str.__eq__(self, other)

    def __ne__(self, other):
        self.work["comparisons"] += 1
        return str.__ne__(self, other)

    __hash__ = str.__hash__


class CountingRow(dict):
    """Une ligne de fichier qui compte les valeurs lues."""

    def __init__(self, row, work):
        super().__init__(row)
        self.work = work
        for key, value in row.items():
            if isinstance(value, str):
                text = CountingText(value)
                text.work = work
                self[key] = text

    def __getitem__(self, key):
        self.work["reads"] += 1
        return super().__getitem__(key)

    def get(self, key, default=None):
        self.work["reads"] += 1
        return super().get(key, default)


def check_work(module, folder):
    """Compte le travail sur 1 000 pesées de 1 000 membres différents."""
    __tracebackhide__ = True
    sections = ["Lac", "Pont", "Colline", "Gare"]
    cards = [(f"M-{number}", sections[number % 4]) for number in range(SIZE)]
    # 7 et 1 000 n'ont pas de diviseur commun : chaque membre vient une fois.
    weighings = [
        (f"M-{number * 7 % SIZE}", "vrac", 0, 60, 8, 0) for number in range(SIZE)
    ]
    paths = write_files(folder, cards, weighings)
    work = {"rows": 0, "reads": 0, "comparisons": 0}
    read_rows = module.read_rows

    def read_counting_rows(*arguments):
        rows = [CountingRow(row, work) for row in read_rows(*arguments)]
        work["rows"] += len(rows)
        return rows

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(module, "read_rows", read_counting_rows)
        check_report(
            module,
            paths,
            f"il y a {SIZE} pesées et {SIZE} membres",
            {
                "weighings": SIZE,
                "bag_types": {"jute": 0, "plastique": 0, "vrac": SIZE},
                "sections": dict.fromkeys(sections, 15_000),
            },
        )
    fail_if(
        work["rows"] < 2 * SIZE,
        "build_report ne lit plus les deux fichiers avec read_rows : le contrôle ne "
        "peut pas compter le travail. Remets ces deux appels.",
    )
    total = work["reads"] + work["comparisons"]
    fail_if(
        total > MAX_WORK,
        f"Le bilan est juste, mais le programme travaille encore trop : {total} lectures "
        f"et comparaisons pour {SIZE} pesées et {SIZE} fiches, au lieu de {MAX_WORK} au "
        "plus. Dans la fonction lente, qu'est-ce qui recommence à chaque tour ?",
    )


def read_note(name):
    """Lit une note de enquete.py sans exécuter le fichier."""
    __tracebackhide__ = True
    try:
        tree = ast.parse((TARGET_DIR / "enquete.py").read_text("utf-8"))
    except Exception as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = error
    else:
        notes = {
            ast.unparse(target): node.value
            for node in tree.body
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value
            for target in getattr(node, "targets", None) or [node.target]
        }
        note = notes.get(name)
        fail_if(
            note is None or ast.unparse(note) == "None",
            f"{name} n'est pas rempli dans enquete.py. Lance cProfile sur le programme "
            "de départ, et note ce que tu lis avant de corriger.",
        )
        return note
    raise AssertionError(f"enquete.py ne peut pas être lu : {problem}")


def test_fonction_lente():
    note = read_note("SLOW_FUNCTION")
    value = note.value if isinstance(note, ast.Constant) else None
    fail_if(
        not isinstance(value, str),
        "SLOW_FUNCTION doit être un nom de fonction entre guillemets. "
        f"Obtenu : {ast.unparse(note)}.",
    )
    name = value.strip().removesuffix("()")
    fail_if(
        name in WAITING,
        f"{name} a un grand cumtime, mais elle attend les autres. Lis la colonne "
        "tottime : quelle fonction travaille elle-même le plus longtemps ?",
    )
    fail_if(
        name != SLOW_FUNCTION,
        f"SLOW_FUNCTION vaut {value!r} : ce n'est pas la fonction qui a le plus grand "
        "tottime dans le programme de départ. Trie par tottime, lis la première ligne, "
        "et recopie seulement le nom écrit entre parenthèses.",
    )


def test_nombre_d_appels():
    note = read_note("NET_WEIGHT_CALLS")
    value = note.value if isinstance(note, ast.Constant) else None
    fail_if(
        type(value) is not int,
        "NET_WEIGHT_CALLS doit être un nombre entier, sans guillemets, sans virgule et "
        f"sans espace. Obtenu : {ast.unparse(note)}.",
    )
    fail_if(
        value != NET_WEIGHT_CALLS,
        f"NET_WEIGHT_CALLS vaut {value} : ce n'est pas le bon nombre d'appels. "
        f"{KNOWN_CALLS.get(value, 'As-tu bien recréé les données avec make_data.py ?')} "
        "Lis la colonne ncalls, sur la ligne de compute_net_weight.",
    )


def test_correction(tmp_path):
    module = load_report()
    for situation, (cards, weighings, bags, sections) in CASES.items():
        expected = {
            "weighings": len(weighings),
            "bag_types": dict(zip(["jute", "plastique", "vrac"], bags, strict=True)),
            "sections": sections,
        }
        paths = write_files(tmp_path, cards, weighings)
        check_report(module, paths, situation, expected)
    check_work(module, tmp_path)
