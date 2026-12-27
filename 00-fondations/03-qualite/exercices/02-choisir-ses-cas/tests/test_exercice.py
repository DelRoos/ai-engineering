"""Tests de l'exercice « Choisir ses cas » : ils jugent les tests de l'apprenante.

Ses tests sont lancés sur la version juste du code, puis sur des versions fausses.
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
TEST_FILE = "test_luggage.py"

NORMAL_TESTS = [
    "test_light_luggage_is_free",
    "test_medium_luggage_pays_the_standard_fee",
    "test_large_luggage_pays_the_heavy_fee",
]
EDGE_TESTS = [
    "test_last_free_weight",
    "test_first_weight_with_the_standard_fee",
    "test_last_weight_with_the_standard_fee",
    "test_first_weight_with_the_heavy_fee",
]
# Version fausse -> ce qu'elle fait de travers. Chacune se trompe pour un seul poids.
WRONG_EDGES = {
    "last_free_is_charged": "fait payer le dernier poids gratuit",
    "first_standard_is_free": "laisse passer gratuitement le premier poids payant",
    "last_standard_is_heavy": "applique le tarif lourd un kilo trop tôt",
    "first_heavy_is_standard": "applique le tarif lourd un kilo trop tard",
}


def same_code(path, reference):
    """Compare deux fichiers Python sans tenir compte des espaces ni des commentaires."""
    try:
        code = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError):
        return False
    return ast.dump(code) == ast.dump(ast.parse(reference.read_text(encoding="utf-8")))


def run_version(work_dir, version):
    """Lance ses tests sur une version ; renvoie {nom du test: résultat} et le texte affiché."""
    results, _, output = run_learner_tests(
        work_dir, TARGET_DIR, [TEST_FILE], {"luggage.py": VERSIONS / f"{version}.py"}
    )
    statuses = {}
    for test_id, status in results.items():
        # Un test paramétré donne plusieurs cas : un seul échec suffit à le dire échoué.
        name = test_id.split("::")[-1].split("[")[0]
        if statuses.get(name, "passed") == "passed":
            statuses[name] = status
    return statuses, output


def failure_reasons(work_dir):
    """Lit dans le rapport la première ligne de chaque échec : {test: raison}."""
    report = work_dir / "report.xml"
    reasons = {}
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            for problem in [*case.findall("failure"), *case.findall("error")]:
                lines = problem.get("message", "").splitlines() or ["erreur"]
                reasons[case.get("name").split("[")[0]] = lines[0]
    return reasons


def find_problem(work_dir):
    """Renvoie ce qui empêche de juger les tests sur les versions fausses, ou None."""
    if not same_code(TARGET_DIR / "luggage.py", VERSIONS / "reference.py"):
        return (
            "luggage.py a changé : ce sont les tests qu'on te demande d'écrire. "
            "As-tu abîmé le code pour essayer tes tests ? Remets la ligne d'origine et enregistre."
        )
    if not (TARGET_DIR / TEST_FILE).exists():
        return f"{TEST_FILE} est introuvable dans {TARGET_DIR.name}/. Garde ce nom."
    statuses, output = run_version(work_dir, "reference")
    reasons = failure_reasons(work_dir)
    todo = [name for name, reason in reasons.items() if "NotImplementedError" in reason]
    if todo:
        return f"Il te reste {len(todo)} test(s) à écrire dans {TEST_FILE} : {', '.join(todo)}."
    if not statuses or "error" in statuses.values():
        errors = [
            line[1:].strip() for line in output.splitlines() if line.startswith("E  ")
        ]
        return (
            f"pytest ne peut pas lancer {TEST_FILE} : {(errors or [output[-200:]])[-1]}. "
            "Lance « python -m pytest » dans starter/ et lis la ligne E."
        )
    missing = [name for name in NORMAL_TESTS + EDGE_TESTS if name not in statuses]
    if missing:
        return (
            f"pytest ne trouve pas : {', '.join(missing)}. "
            "Garde les noms du fichier de départ, chacun une seule fois."
        )
    if reasons:
        name, reason = next(iter(reasons.items()))
        return (
            f"{name} échoue alors que le code est juste : {reason}. "
            "Relis la règle : ce poids est-il dans la bonne tranche, et le prix est-il le bon ?"
        )
    skipped = [name for name, status in statuses.items() if status != "passed"]
    if skipped:
        return f"Ces tests n'ont pas vraiment tourné : {', '.join(skipped)}."
    return None


@pytest.fixture(scope="session")
def first_problem(tmp_path_factory):
    """Ce qui empêche de juger les tests (message), ou None si tout est prêt."""
    return find_problem(tmp_path_factory.mktemp("reference"))


@pytest.fixture(scope="session")
def wrong_runs(first_problem, tmp_path_factory):
    """Résultats de ses tests sur chaque version fausse, trois lancements à la fois."""
    if first_problem:
        return {}
    names = [*WRONG_EDGES, "all_fees_wrong"]
    folders = [tmp_path_factory.mktemp(name) for name in names]
    with ThreadPoolExecutor(max_workers=3) as pool:
        runs = dict(zip(names, pool.map(run_version, folders, names), strict=True))
    for name, (statuses, output) in runs.items():
        if not statuses:
            raise AssertionError(
                f"Lancement impossible sur la version {name} : {output[-300:]}"
            )
    return {name: statuses for name, (statuses, _) in runs.items()}


def test_tes_tests_reussissent_sur_le_code_juste(first_problem):
    if first_problem:
        raise AssertionError(first_problem)


@pytest.mark.parametrize("version", WRONG_EDGES)
def test_chaque_bord_est_surveille(first_problem, wrong_runs, version):
    if first_problem:
        raise AssertionError(first_problem)
    # Les mêmes tests réussissent sur le code juste : « failed » vient donc du prix faux.
    if "failed" not in wrong_runs[version].values():
        raise AssertionError(
            f"Un code qui {WRONG_EDGES[version]} passe tous tes tests. "
            "Relis la règle : quels sont les deux poids voisins de ce bord ?"
        )


@pytest.mark.parametrize("name", NORMAL_TESTS + EDGE_TESTS)
def test_chaque_test_verifie_un_prix(first_problem, wrong_runs, name):
    if first_problem:
        raise AssertionError(first_problem)
    if wrong_runs["all_fees_wrong"].get(name) != "failed":
        raise AssertionError(
            f"{name} reste vert quand tous les prix sont faux : il ne vérifie pas le prix. "
            "As-tu écrit « assert », puis comparé avec == à un nombre calculé par toi ?"
        )


@pytest.mark.parametrize("name", NORMAL_TESTS)
def test_cas_normal_loin_des_bords(first_problem, wrong_runs, name):
    if first_problem:
        raise AssertionError(first_problem)
    if any(wrong_runs[version].get(name) != "passed" for version in WRONG_EDGES):
        raise AssertionError(
            f"{name} doit être un cas normal, mais son poids touche un bord. "
            "Choisis un poids vers le milieu de la tranche, et garde le bord pour un cas limite."
        )
