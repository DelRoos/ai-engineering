"""Juge les corrections, avec d'autres fichiers de ventes, et les deux valeurs notées.

Les étapes suivent l'ordre de l'énoncé. Au premier problème, on s'arrête : un seul
message s'affiche, et les étapes suivantes sont mises de côté (« skipped »).
"""

import contextlib
import importlib
import io
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TARGET_DIR = Path(__file__).resolve().parent.parent / os.environ.get(
    "CHECK_TARGET", "starter"
)
HEADER = "heure;statut;adultes;enfants;ville"
TIME_LIMIT = 20

# Le fichier donné au départ, recopié ici : il a pu être modifié dans starter/.
START_SALES = [
    "06:30;payé;2;0;Dakar",
    "07:00;payé;1;0;Mbour",
    "07:15;annulé;1;0;Touba",
    "07:40;payé;3;1;Dakar",
    "08:10;payé;0;12;Tivaouane",
    "08:30;payé;1;2;Mbour",
    "09:00;annulé;4;0;Touba",
    "09:05;annulé;4;0;Touba",
    "09:20;payé;4;0;Touba",
    "10:00;payé;2;1;Tivaouane",
]
# Dakar 6 x 1 500, Mbour 4 x 1 200, Tivaouane 15 x 500, Touba 4 x 2 000
START_TOTAL = 29_300
START_TRAVELLERS = {"Dakar": 6, "Mbour": 4, "Tivaouane": 15, "Touba": 4}


class Problem(Exception):
    """Le premier problème trouvé, avec le message destiné à l'apprenante."""


class Judge:
    """Lance build_report sur des fichiers de ventes et note ce qui dépasse."""

    def __init__(self, folder):
        self.folder = folder
        self.printed = ""
        self.breakpoints = 0

    def load(self, name):
        """Importe un fichier de l'apprenante, ou dit pourquoi c'est impossible."""
        try:
            return importlib.import_module(name)
        except (Exception, SystemExit) as error:  # noqa: BLE001
            raise Problem(
                f"{name}.py ne se charge pas : {describe(error)}. "
                f"Lance « python {name}.py » dans starter/ et lis l'erreur."
            ) from None

    def pause(self, *args, **kwargs):
        """Remplace breakpoint() : on note, sans arrêter la vérification."""
        self.breakpoints += 1

    def run(self, rows, final_newline=True):
        """Renvoie (bilan, erreur) pour ces lignes de ventes."""
        path = self.folder / "autres_ventes.csv"
        text = "\n".join([HEADER, *rows]) + ("\n" if final_newline else "")
        path.write_text(text, encoding="utf-8")
        module = self.load("day_report")
        output = io.StringIO()
        with pytest.MonkeyPatch.context() as patch:
            patch.setattr(sys, "breakpointhook", self.pause)
            patch.chdir(self.folder)
            with contextlib.redirect_stdout(output):
                try:
                    return module.build_report(path), None
                except (Exception, SystemExit) as error:  # noqa: BLE001
                    return None, error
                finally:
                    self.printed = self.printed or output.getvalue().strip()


def describe(error):
    """Renvoie « KeyError: … », sur une seule ligne."""
    text = " ".join(str(error).split()) if str(error) else "sans message"
    return f"{type(error).__name__}: {text[:120]}"


def read_report(report):
    """Renvoie (recette, voyageurs), si le bilan a gardé sa forme."""
    if not isinstance(report, dict) or not {"total", "travellers"} <= set(report):
        raise Problem(
            "build_report doit toujours renvoyer un dictionnaire avec les clés "
            f'"total" et "travellers". Obtenu : {str(report)[:80]}.'
        )
    return report["total"], report["travellers"]


def step_first_crash(judge):
    """Panne 1 : le retour à la ligne reste collé au nom de la ville."""
    rows = [
        "05:50;payé;1;0;Touba",
        "06:20;payé;3;0;Mbour",
        "06:45;annulé;2;0;Dakar",
        "07:10;payé;2;0;Touba",
    ]
    for final_newline in (True, False):
        report, error = judge.run(rows, final_newline)
        if error is not None:
            clue = (
                "Remonte jusqu'à l'endroit où la mauvaise valeur naît."
                if final_newline
                else "Ici, la dernière ligne du fichier ne finit pas par un retour à "
                "la ligne : ta correction doit aussi marcher dans ce cas."
            )
            raise Problem(
                "Panne 1 : avec un autre fichier de ventes, le programme s'arrête : "
                f"{describe(error)}. {clue}"
            )
        total, travellers = read_report(report)
        # Touba 3 x 2 000, Mbour 3 x 1 200
        if total != 9_600:
            raise Problem(
                "Panne 1 : le programme ne plante plus, mais la recette d'un autre "
                f"fichier est fausse. Attendu : 9600, obtenu : {total}. Ne cache pas "
                "l'erreur : corrige la valeur là où elle naît."
            )
        if travellers != {"Touba": 3, "Mbour": 3}:
            raise Problem(
                "Panne 1 : la recette est juste, mais pas les voyageurs par ville. "
                "Attendu : {'Touba': 3, 'Mbour': 3}, "
                f"obtenu : {travellers}. Regarde les noms : la valeur est encore "
                "mauvaise avant l'endroit que tu as réparé. Remonte encore."
            )


def check_note(judge, name, expected, known_errors, where):
    """Vérifie un nombre noté dans enquete.py."""
    value = getattr(judge.load("enquete"), name, None)
    if value is None:
        raise Problem(
            f"{name} manque dans enquete.py. {where} Lis-le avant de corriger."
        )
    if isinstance(value, bool) or not isinstance(value, int):
        raise Problem(
            f"{name} doit être un nombre entier, sans guillemets. Obtenu : {value!r}."
        )
    if value != expected:
        clue = known_errors.get(value, where)
        raise Problem(f"{name} vaut {value} : ce n'est pas la valeur lue. {clue}")


def step_children_note(judge):
    check_note(
        judge,
        "CHILDREN_AT_CRASH",
        12,
        {
            0: "Tu as peut-être lu le nombre de billets ou d'adultes. "
            "On demande les enfants de la même vente.",
            1: "Regarde la vente en cours au moment du plantage, pas une autre.",
            2: "Regarde la vente en cours au moment du plantage, pas une autre.",
        },
        "C'est le nombre d'enfants de la vente en cours, quand la panne 2 arrive.",
    )


def step_second_crash(judge):
    """Panne 2 : les enfants ne sont pas comptés dans les billets."""
    rows = [
        "06:10;payé;2;3;Dakar",
        "06:40;payé;0;7;Mbour",
        "07:20;payé;1;0;Touba",
        "07:50;payé;0;2;Dakar",
    ]
    report, error = judge.run(rows)
    if error is not None:
        raise Problem(
            "Panne 2 : avec un autre fichier de ventes, le programme s'arrête : "
            f"{describe(error)}. Qui a donné cette valeur à la fonction ?"
        )
    total, travellers = read_report(report)
    # Dakar 7 x 1 500, Mbour 7 x 1 200, Touba 1 x 2 000
    if total != 20_900:
        raise Problem(
            "Panne 2 : le programme ne plante plus, mais la recette d'un autre fichier "
            f"est fausse. Attendu : 20900, obtenu : {total}. Relis la règle : qui paie "
            "sa place ? Ne traite pas seulement la vente qui plantait."
        )
    if travellers != {"Dakar": 7, "Mbour": 7, "Touba": 1}:
        raise Problem(
            "Panne 2 : la recette est juste, mais pas les voyageurs par ville. "
            "Attendu : {'Dakar': 7, 'Mbour': 7, 'Touba': 1}, "
            f"obtenu : {travellers}."
        )
    report, error = judge.run(["06:10;payé;0;0;Dakar"])
    if not isinstance(error, ValueError):
        got = describe(error) if error else f"le bilan {report}"
        raise Problem(
            "Une vente payée de 0 billet doit toujours arrêter le programme avec une "
            f"ValueError. Obtenu : {got}. Remets le contrôle du départ : il était juste."
        )
    report, error = judge.run(["06:10;payé;1;0;Kaolack"])
    if error is None:
        raise Problem(
            "Une ville sans tarif doit toujours arrêter le programme. Obtenu : le "
            f"bilan {report}. N'invente pas de prix : l'erreur doit rester visible."
        )


def step_count_note(judge):
    check_note(
        judge,
        "PAID_COUNT",
        8,
        {
            7: "7 est le nombre juste, celui d'après la correction. Annule ta "
            "correction de la panne 3, lis la valeur fausse, puis corrige.",
            10: "10 est le nombre de lignes du fichier. Lis paid juste après l'appel "
            "à remove_cancelled.",
        },
        "C'est le nombre de ventes dans paid, juste après l'appel à remove_cancelled, "
        "quand la recette est encore fausse.",
    )


def step_silent_bug(judge):
    """Panne 3 : retirer dans la liste parcourue saute la vente suivante."""
    kept = ["09:00;payé;2;1;Mbour", "09:30;payé;1;0;Tivaouane"]
    cancelled = [f"08:{minute};annulé;1;1;Dakar" for minute in range(10, 15)]
    # Mbour 3 x 1 200, Tivaouane 1 x 500
    expected = (4_100, {"Mbour": 3, "Tivaouane": 1})
    cases = [
        ("cinq annulations de suite", cancelled + kept, expected),
        ("des annulations à la fin", kept + cancelled[:3], expected),
        ("aucune annulation", kept, expected),
        ("seulement des annulations", cancelled, (0, {})),
        ("aucune vente", [], (0, {})),
    ]
    for name, rows, (total, travellers) in cases:
        report, error = judge.run(rows)
        if error is not None:
            raise Problem(
                f"Panne 3 : avec {name}, le programme s'arrête : {describe(error)}."
            )
        got = read_report(report)
        if got != (total, travellers):
            raise Problem(
                f"Panne 3 : avec {name}, le bilan est faux. Attendu : {total} FCFA et "
                f"{travellers}, obtenu : {got[0]} FCFA et {got[1]}. Contrôle les ventes "
                "qui restent, une frontière à la fois."
            )


def step_clean_program(judge):
    """Le programme donné affiche le bon bilan, et rien de plus."""
    if judge.breakpoints:
        raise Problem(
            "Un breakpoint() est resté dans ton code. Retire-le : le programme "
            "s'arrêterait au guichet."
        )
    if judge.printed:
        raise Problem(
            "Un print de contrôle est resté dans une fonction. Il affiche : "
            f"{judge.printed.splitlines()[0][:80]}. Efface-le."
        )
    work_dir = judge.folder / "programme"
    shutil.copytree(
        TARGET_DIR, work_dir, ignore=shutil.ignore_patterns("__pycache__", ".*")
    )
    text = "\n".join([HEADER, *START_SALES]) + "\n"
    (work_dir / "sales.csv").write_text(text, encoding="utf-8")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    try:
        done = subprocess.run(
            [sys.executable, "day_report.py"],
            cwd=work_dir,
            env=env,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIME_LIMIT,
            check=False,
        )
    except subprocess.TimeoutExpired:
        raise Problem(
            f"day_report.py n'a pas fini en {TIME_LIMIT} secondes. Ton PC est trop "
            "chargé (ferme les autres programmes), ou une boucle ne finit pas."
        ) from None
    lines = done.stdout.splitlines()
    numbers = {START_TOTAL, *START_TRAVELLERS.values()}
    shown = [int(n) for line in lines for n in re.findall(r"\d+", line)]
    towns_ok = all(
        any(town in line and re.search(rf"\b{count}\b", line) for line in lines)
        for town, count in START_TRAVELLERS.items()
    )
    if done.returncode or not towns_ok or START_TOTAL not in shown:
        last = (done.stderr.strip() or done.stdout.strip() or "rien").splitlines()[-1]
        raise Problem(
            "« python day_report.py » ne donne pas le bilan de l'énoncé, avec le "
            f"fichier de départ. Dernière ligne affichée : {last[:120]}. "
            "Garde le bloc if __name__ comme au départ."
        )
    if len(lines) != 1 + len(START_TRAVELLERS) or set(shown) != numbers:
        raise Problem(
            "« python day_report.py » affiche autre chose que le bilan. Efface tes "
            "print de contrôle, et garde les cinq lignes de l'énoncé."
        )


STEPS = {
    "panne-1": step_first_crash,
    "panne-2-valeur-lue": step_children_note,
    "panne-2": step_second_crash,
    "panne-3-valeur-lue": step_count_note,
    "panne-3": step_silent_bug,
    "programme-propre": step_clean_program,
}


@pytest.fixture(scope="session")
def first_problem(tmp_path_factory):
    """Suit les étapes et s'arrête au premier problème : (numéro, message)."""
    judge = Judge(tmp_path_factory.mktemp("ventes"))
    for number, step in enumerate(STEPS.values()):
        try:
            step(judge)
        except Problem as problem:
            return number, str(problem)
    return len(STEPS), ""


@pytest.mark.parametrize("name", STEPS)
def test_enquete(first_problem, name):
    __tracebackhide__ = True
    number, message = first_problem
    mine = list(STEPS).index(name)
    if number < mine:
        pytest.skip("règle d'abord le problème précédent")
    if number == mine:
        raise AssertionError(message)
