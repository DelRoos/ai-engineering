"""Juge les tests écrits dans test_savings.py, sur une version juste et cinq fausses."""

import ast
import os
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from lancer_tests import run_learner_tests

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent / os.environ.get("CHECK_TARGET", "starter")
VERSIONS = HERE / "versions"
TEST_FILE = "test_savings.py"

TOO_SLOW = (
    "Tes tests n'ont pas fini à temps. Ferme les autres programmes et relance. "
    "Si le message revient, cherche une boucle sans fin dans tes tests."
)

POSITIVE = "test_amount_must_be_positive"
MULTIPLE = "test_amount_must_be_multiple_of_500"
NOT_ENOUGH = "test_not_enough_money"
UNCHANGED = "test_refused_withdrawal_changes_nothing"
TEST_NAMES = [POSITIVE, MULTIPLE, NOT_ENOUGH, UNCHANGED]

WRONG_VERSIONS = [
    "accepts_all",
    "swapped_types",
    "swapped_reasons",
    "balance_changed",
    "withdrawal_recorded",
]

ACCEPTED = (
    "le retrait interdit est accepté sans erreur. "
    "Ton test doit échouer si rien n'est levé : utilises-tu pytest.raises ?"
)
WRONG_TYPE = (
    "le refus arrive avec un autre type d'erreur. "
    "Annonce le type précis donné par le tableau de l'énoncé."
)
WRONG_REASON = (
    "le refus arrive avec le message d'un autre refus. "
    "Vérifie un morceau du message que l'autre refus n'a pas."
)
STATE = "Compare la caisse après le bloc with, à des valeurs écrites à la main."

# (version fausse, test qui doit la repérer, comportement à surveiller)
CASES = [
    ("accepts_all", POSITIVE, ACCEPTED),
    ("accepts_all", MULTIPLE, ACCEPTED),
    ("accepts_all", NOT_ENOUGH, ACCEPTED),
    ("swapped_types", POSITIVE, WRONG_TYPE),
    ("swapped_types", MULTIPLE, WRONG_TYPE),
    ("swapped_types", NOT_ENOUGH, WRONG_TYPE),
    ("swapped_reasons", POSITIVE, WRONG_REASON),
    ("swapped_reasons", MULTIPLE, WRONG_REASON),
    ("balance_changed", UNCHANGED, f"le solde baisse malgré le refus. {STATE}"),
    (
        "withdrawal_recorded",
        UNCHANGED,
        f"le retrait refusé est ajouté à la liste. {STATE}",
    ),
]


def run_version(work_dir, version):
    """Lance les tests de l'apprenante sur une version de savings.py.

    Renvoie l'état de chaque test, et la première ligne de chaque erreur.
    """
    work_dir = work_dir / version
    results, code, output = run_learner_tests(
        work_dir, TARGET_DIR, [TEST_FILE], {"savings.py": VERSIONS / f"{version}.py"}
    )
    states = {}
    for test_id, state in results.items():
        # Un test paramétré compte comme un seul test : un cas en échec suffit.
        name = test_id.split("::")[-1].split("[")[0]
        if states.get(name, "passed") == "passed":
            states[name] = state
    errors = {}
    report = work_dir / "report.xml"
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            problem = case.find("failure")
            if problem is None:
                problem = case.find("error")
            if problem is not None:
                lines = (problem.get("message") or "").splitlines() or [""]
                errors.setdefault(case.get("name").split("[")[0], lines[0])
    # Le code -1 dit que pytest a été arrêté : le temps permis est dépassé.
    return {
        "states": states,
        "errors": errors,
        "output": output,
        "too_slow": code == -1,
    }


@pytest.fixture(scope="session")
def right_run(tmp_path_factory):
    """Les tests de l'apprenante sur la version juste."""
    return run_version(tmp_path_factory.mktemp("juste"), "correct")


@pytest.fixture(scope="session")
def wrong_runs(tmp_path_factory, right_run):
    """Les tests de l'apprenante sur chaque version fausse, lancés par trois."""
    if not any(right_run["states"].get(name) == "passed" for name in TEST_NAMES):
        return {}
    work_dir = tmp_path_factory.mktemp("fausses")
    with ThreadPoolExecutor(max_workers=3) as pool:
        runs = pool.map(lambda version: run_version(work_dir, version), WRONG_VERSIONS)
        return dict(zip(WRONG_VERSIONS, runs))


def code_is_unchanged():
    """Compare le code, sans tenir compte des commentaires ni des espaces."""
    expected = ast.dump(ast.parse((VERSIONS / "correct.py").read_text("utf-8")))
    try:
        return ast.dump(ast.parse((TARGET_DIR / "savings.py").read_text("utf-8"))) == (
            expected
        )
    except (OSError, SyntaxError):
        return False


def main_error(output):
    """Renvoie la dernière ligne E du rapport, ou la dernière ligne affichée."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    errors = [line[1:].strip() for line in lines if line.startswith("E ")]
    return (errors or lines or ["aucun test trouvé"])[-1].split(" (/")[0]


def check(condition, message):
    """Échoue avec le message seul, sans le détail de la comparaison."""
    __tracebackhide__ = True
    if not condition:
        raise AssertionError(message)


@pytest.mark.parametrize("name", TEST_NAMES)
def test_reussit_sur_le_code_juste(right_run, name):
    check(
        code_is_unchanged(),
        "savings.py a changé : ce sont les tests qu'on te demande d'écrire. "
        "Remets ce fichier comme au départ.",
    )
    states, error = right_run["states"], right_run["errors"].get(name, "")
    check(not right_run["too_slow"], TOO_SLOW)
    check(
        any(test in states for test in TEST_NAMES),
        f"pytest ne peut lancer aucun des quatre tests de {TEST_FILE} : "
        f"{main_error(right_run['output'])}. "
        "Va dans starter/, lance « python -m pytest » et lis l'erreur.",
    )
    check(
        name in states,
        f"{name} a disparu de {TEST_FILE}. Remets ce nom exact, une seule fois.",
    )
    check(
        not error.startswith("NotImplementedError"),
        f"{name} n'est pas encore écrit : remplace sa ligne raise NotImplementedError.",
    )
    check(
        states[name] == "passed",
        f"{name} doit réussir, car savings.py est juste. "
        f"Obtenu : {error or states[name]}",
    )


@pytest.mark.parametrize(
    ("version", "name", "behaviour"),
    CASES,
    ids=[f"{version}-{name}" for version, name, _ in CASES],
)
def test_repere_un_code_faux(right_run, wrong_runs, version, name, behaviour):
    if right_run["states"].get(name) != "passed":
        pytest.skip("ce test doit d'abord réussir sur le code juste")
    check(not wrong_runs[version]["too_slow"], TOO_SLOW)
    state = wrong_runs[version]["states"].get(name)
    check(
        state is not None,
        f"{name} n'a pas pu être lancé sur une version fausse de savings.py : "
        f"{main_error(wrong_runs[version]['output'])}. "
        "Importe seulement withdraw et NotEnoughMoneyError, puis relance.",
    )
    check(state == "failed", f"{name} reste vert alors que {behaviour}")
