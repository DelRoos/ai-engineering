"""Juge les tests écrits dans test_fines.py.

Ils tournent sur le code juste à deux dates très éloignées, puis sur une version
fausse. La date est choisie par fausse_horloge.py : le résultat est le même tous les jours.
"""

import ast
import os
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from lancer_tests import run_learner_tests

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent / os.environ.get("CHECK_TARGET", "starter")
VERSIONS = HERE / "versions"
TEST_FILE = "test_fines.py"

# Un jour bien avant, et un jour bien après, les dates qu'on choisit d'habitude.
PAST_DAY = "2009-05-14"
FUTURE_DAY = "2071-09-23"

EARLY = "test_early_return_is_free"
LAST_FREE = "test_last_free_day"
EVERY_DAY = "test_every_late_day_counts"
MAXIMUM = "test_fine_has_a_maximum"

# test à écrire : l'erreur que versions/wrong.py fait pendant ce test
WRONG_BEHAVIOURS = {
    EARLY: (
        "rendre un livre en avance coûte de l'argent. Choisis un aujourd'hui placé "
        "avant la date de retour prévue"
    ),
    LAST_FREE: (
        "le dernier jour de tolérance est payant. Compte les jours entre tes deux "
        "dates, et relis le mot « inclus » dans la règle"
    ),
    EVERY_DAY: (
        "les jours de tolérance ne sont plus comptés dans l'amende. Choisis un retard "
        "plus long que la tolérance, mais une amende sous le maximum"
    ),
    MAXIMUM: (
        "l'amende n'a plus de maximum. Choisis un retard assez long pour que le calcul "
        "dépasse nettement ce maximum"
    ),
}

TOO_SLOW = (
    "Tes tests n'ont pas fini à temps. Ferme les autres programmes et relance. "
    "Si le message revient, cherche une boucle sans fin dans tes tests."
)


def run_version(work_dir, version, day):
    """Lance les tests de l'apprenante sur une version de fines.py, un jour choisi."""
    day_file = work_dir / f"{version}-{day}.txt"
    day_file.write_text(day, encoding="utf-8")
    work_dir = work_dir / f"{version}-{day}"
    results, code, output = run_learner_tests(
        work_dir,
        TARGET_DIR,
        [TEST_FILE],
        {
            "fines.py": VERSIONS / f"{version}.py",
            "fausse_horloge.py": HERE / "fausse_horloge.py",
            "jour.txt": day_file,
        },
    )
    states, errors = {}, {}
    for test_id, state in results.items():
        # Un test paramétré compte comme un seul test : un cas en échec suffit.
        name = test_id.split("::")[-1].split("[")[0]
        if states.get(name, "passed") == "passed":
            states[name] = state
    report = work_dir / "report.xml"
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            for problem in [*case.findall("failure"), *case.findall("error")]:
                lines = (problem.get("message") or "").splitlines() or ["erreur"]
                # Le dossier et l'adresse en mémoire changent à chaque lancement :
                # sans eux, deux erreurs identiques ont le même texte.
                text = re.sub(r" from '[^']*'| at 0x[0-9a-fA-F]+", "", lines[0])
                errors.setdefault(case.get("name").split("[")[0], text)
    notes = work_dir / "observations.txt"
    return {
        "states": states,
        "errors": errors,
        "notes": notes.read_text("utf-8").splitlines() if notes.exists() else [],
        "output": output,
        # Le code -1 dit que pytest a été arrêté : le temps permis est dépassé.
        "too_slow": code == -1,
    }


@pytest.fixture(scope="session")
def clock_plugin():
    """Charge fausse_horloge.py dans les pytest lancés ici, même s'il y a un conftest.py."""
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("PYTEST_PLUGINS", "fausse_horloge")
        yield


@pytest.fixture(scope="session")
def right_runs(tmp_path_factory, clock_plugin):
    """Les tests de l'apprenante sur le code juste, à deux dates."""
    work_dir = tmp_path_factory.mktemp("juste")
    with ThreadPoolExecutor(max_workers=2) as pool:
        return list(
            pool.map(
                lambda day: run_version(work_dir, "correct", day),
                [PAST_DAY, FUTURE_DAY],
            )
        )


@pytest.fixture(scope="session")
def wrong_run(tmp_path_factory, clock_plugin, right_runs):
    """Les tests de l'apprenante sur la version fausse, si l'un d'eux est prêt."""
    if all(problem_on_right_code(right_runs, name) for name in WRONG_BEHAVIOURS):
        return None
    return run_version(tmp_path_factory.mktemp("fausse"), "wrong", PAST_DAY)


def code_is_unchanged():
    """Compare le code, sans tenir compte des commentaires ni des espaces."""
    expected = ast.dump(ast.parse((VERSIONS / "correct.py").read_text("utf-8")))
    try:
        given = ast.dump(ast.parse((TARGET_DIR / "fines.py").read_text("utf-8")))
    except (OSError, SyntaxError):
        return False
    return given == expected


def main_error(output):
    """Renvoie la dernière ligne E du rapport, ou la dernière ligne affichée."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    errors = [line[1:].strip() for line in lines if line.startswith("E ")]
    return (errors or lines or ["aucun test trouvé"])[-1].split(" (/")[0]


def problem_on_right_code(right_runs, name):
    """Renvoie un message si ce test n'est pas bon sur le code juste, sinon None."""
    if any(run["too_slow"] for run in right_runs):
        return TOO_SLOW
    past, future = right_runs
    if not any(test in past["states"] for test in WRONG_BEHAVIOURS):
        return (
            f"pytest ne peut lancer aucun des quatre tests de {TEST_FILE} : "
            f"{main_error(past['output'])}. "
            "Va dans starter/, lance « python -m pytest » et lis l'erreur."
        )
    if name not in past["states"]:
        return f"{name} a disparu de {TEST_FILE}. Remets ce nom exact, une seule fois."
    error = past["errors"].get(name, "")
    if error.startswith("NotImplementedError"):
        return (
            f"{name} n'est pas encore écrit : remplace sa ligne raise "
            "NotImplementedError."
        )
    notes = past["notes"] + future["notes"]
    if f"pas-remis\t{name}" in notes or "pas-remis\tpartout" in notes:
        return (
            f"{name} change fines.py, et rien ne le remet comme avant. "
            "Fais le remplacement avec monkeypatch.setattr, dans le test : "
            "pytest l'annule à la fin."
        )
    if f"vraie-date\t{name}" in notes:
        return (
            f"{name} lance encore la vraie fonction get_today : son résultat dépend "
            "du jour. Remplace get_today dans fines, avec monkeypatch.setattr, avant "
            "d'appeler compute_fine."
        )
    if (past["states"][name], error) != (
        future["states"].get(name),
        future["errors"].get(name, ""),
    ):
        return (
            f"{name} ne donne pas le même résultat selon le jour où on le lance. "
            "Écris toutes ses dates en entier, comme date(2026, 5, 20), sans lire "
            "la date du PC."
        )
    if "is not callable" in error:
        return (
            f"{name} s'arrête : {error}. Donne à monkeypatch.setattr une fonction "
            "qui renvoie la date, pas la date elle-même."
        )
    if past["states"][name] != "passed":
        return (
            f"{name} doit réussir, car fines.py est juste. "
            f"Obtenu : {error or past['states'][name]}. "
            "Relis tes imports, tes deux dates et ton calcul."
        )
    return None


def check(condition, message):
    """Échoue avec le message seul, sans le détail de la comparaison."""
    __tracebackhide__ = True
    if not condition:
        raise AssertionError(message)


@pytest.mark.parametrize("name", WRONG_BEHAVIOURS)
def test_reussit_quel_que_soit_le_jour(right_runs, name):
    check(
        code_is_unchanged(),
        "fines.py a changé : ce sont les tests qu'on te demande d'écrire. "
        "Remets ce fichier comme au départ.",
    )
    problem = problem_on_right_code(right_runs, name)
    check(problem is None, problem)


@pytest.mark.parametrize("name", WRONG_BEHAVIOURS)
def test_repere_un_code_faux(right_runs, wrong_run, name):
    if problem_on_right_code(right_runs, name):
        pytest.skip("ce test doit d'abord réussir sur le code juste, à deux dates")
    check(not wrong_run["too_slow"], TOO_SLOW)
    check(
        name in wrong_run["states"],
        f"{name} n'a pas pu être lancé sur une version fausse de fines.py : "
        f"{main_error(wrong_run['output'])}. Importe seulement fines et date, puis relance.",
    )
    check(
        wrong_run["states"][name] == "failed",
        f"{name} reste vert alors que {WRONG_BEHAVIOURS[name]}. Vérifie aussi que ton test "
        "contient un assert, et qu'il ne remplace pas compute_fine.",
    )
