"""Tests de l'exercice « Trouver les oublis ».

Ici, on juge les tests de l'apprenante : ils réussissent sur le code juste, puis chaque test
demandé doit échouer sur la version fausse qui correspond à son oubli.
"""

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
CODE_FILE = "cocoa.py"
TEST_FILE = "test_cocoa.py"

GIVEN_TESTS = ["test_first_grade_sack", "test_second_grade_sack"]
WRONG_VERSIONS = ["wet_accepted", "wrong_cut", "bonus_for_all"]

GIVEN_ADVICE = (
    "les prix sont faux. Ce test était déjà écrit : remets son assert de départ, "
    "avec la somme calculée à la main."
)
WET_ADVICE = (
    "le sac trop humide est payé au lieu d'être refusé. Appelle la fonction dans "
    "un bloc pytest.raises, avec le type d'erreur précis."
)
MOIST_ADVICE = (
    "la retenue des sacs humides est fausse. Prends un sac qui a cette retenue, et "
    "compare avec == à une somme calculée à la main, sans les constantes de cocoa.py."
)
LIGHT_ADVICE = (
    "tous les sacs reçoivent la prime. Prends un sac trop léger pour l'avoir, et "
    "compare avec == à une somme calculée à la main."
)
# Test à juger : (version fausse qu'il doit repérer, ce qui y est faux et une piste).
CASES = {
    "test_too_wet_sack": ("wet_accepted", WET_ADVICE),
    "test_moist_sack": ("wrong_cut", MOIST_ADVICE),
    "test_light_sack": ("bonus_for_all", LIGHT_ADVICE),
    "test_first_grade_sack": ("wet_accepted", GIVEN_ADVICE),
    "test_second_grade_sack": ("wet_accepted", GIVEN_ADVICE),
}


def run_on(version, work_dir):
    """Lance ses tests sur une version : ({test: état}, {test: raison}, code, texte)."""
    results, code, output = run_learner_tests(
        work_dir, TARGET_DIR, [TEST_FILE], {CODE_FILE: VERSIONS / f"{version}.py"}
    )
    states, reasons = {}, {}
    for node_id, state in results.items():
        # Un test paramétré compte comme un seul test : un cas en échec suffit.
        name = node_id.split("::")[-1].split("[")[0]
        if states.get(name, "passed") == "passed":
            states[name] = state
    report = work_dir / "report.xml"
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            for problem in [*case.findall("failure"), *case.findall("error")]:
                lines = problem.get("message", "").splitlines() or ["erreur"]
                reasons.setdefault(case.get("name").split("[")[0], lines[0])
    return states, reasons, code, output


def problem_in_files():
    """Renvoie un message si un fichier manque ou si cocoa.py a changé."""
    if not (TARGET_DIR / TEST_FILE).is_file():
        return f"{TEST_FILE} est introuvable dans {TARGET_DIR.name}/. Garde ce nom."
    reference = ast.dump(ast.parse((VERSIONS / "correct.py").read_text("utf-8")))
    try:
        given = ast.dump(ast.parse((TARGET_DIR / CODE_FILE).read_text("utf-8")))
    except (OSError, SyntaxError, ValueError):
        given = None
    if given == reference:
        return None
    return (
        f"{CODE_FILE} a été modifié ou déplacé : ce sont les tests qu'on te demande "
        "d'écrire. Remets-le comme au départ (étape 5 de l'énoncé)."
    )


def problem_on_correct_code(work_dir):
    """Renvoie un message si ses tests manquent ou échouent sur le code juste."""
    states, reasons, code, output = run_on("correct", work_dir)
    if code == -1:
        return f"Le lancement de tes tests a été {output}"
    if not states or "error" in states.values():
        # La dernière ligne E du rapport nomme l'erreur (import raté, syntaxe…).
        errors = [line[1:].strip() for line in output.splitlines() if line[:2] == "E "]
        reason = errors[-1].split(" (/")[0] if errors else "aucun test trouvé"
        return (
            f"pytest ne peut pas lancer {TEST_FILE} : {reason}. "
            "Lance python -m pytest dans starter/ et lis la ligne E."
        )
    lost = [name for name in GIVEN_TESTS if name not in states]
    if lost:
        return (
            f"{', '.join(lost)} a disparu de {TEST_FILE}. Garde les deux tests donnés, "
            "avec leur nom."
        )
    if reasons:
        name, reason = next(iter(reasons.items()))
        advice = "Refais le calcul à la main avec la règle de l'énoncé."
        if reason.startswith("NameError"):
            advice = "Vérifie les imports en haut du fichier et l'orthographe."
        elif reason.startswith(("ValueError", "Failed: DID NOT RAISE")):
            advice = "Relis la règle : ce sac est-il accepté ou refusé ?"
        elif not reason.startswith("assert"):
            advice = "Le test s'arrête avant de comparer : relis cette erreur."
        return f"{name} échoue alors que {CODE_FILE} est juste : {reason}. {advice}"
    missing = [name for name in CASES if name not in states]
    if missing:
        return (
            f"Il manque {len(missing)} test(s) dans {TEST_FILE} : {', '.join(missing)}. "
            "Écris-les avec ces noms exacts."
        )
    skipped = [name for name, state in states.items() if state != "passed"]
    if skipped:
        return f"Ces tests n'ont pas vraiment tourné : {', '.join(skipped)}."
    return None


@pytest.fixture(scope="session")
def first_problem(tmp_path_factory):
    """Ce qui empêche de juger ses tests (message), ou None si tout est prêt."""
    return problem_in_files() or problem_on_correct_code(
        tmp_path_factory.mktemp("correct")
    )


@pytest.fixture(scope="session")
def wrong_runs(first_problem, tmp_path_factory):
    """Résultats de ses tests sur les trois versions fausses, lancées ensemble."""
    if first_problem:
        return {}
    folders = [tmp_path_factory.mktemp(name) for name in WRONG_VERSIONS]
    with ThreadPoolExecutor(max_workers=3) as pool:
        return dict(zip(WRONG_VERSIONS, pool.map(run_on, WRONG_VERSIONS, folders)))


# « raise AssertionError » au lieu de « assert » : check.py affiche alors le message seul.


def test_tes_tests_reussissent_sur_le_code_juste(first_problem):
    if first_problem:
        raise AssertionError(first_problem)


@pytest.mark.parametrize("name", CASES)
def test_chaque_test_repere_son_oubli(first_problem, wrong_runs, name):
    if first_problem:
        raise AssertionError(first_problem)
    version, advice = CASES[name]
    states, _, code, output = wrong_runs[version]
    if code == -1:
        raise AssertionError(f"Le lancement de tes tests a été {output}")
    # Le même test réussit sur le code juste : « failed » vient donc du résultat faux.
    if states.get(name) != "failed":
        raise AssertionError(
            f"{name} reste vert avec une version fausse de {CODE_FILE}, où {advice}"
        )
