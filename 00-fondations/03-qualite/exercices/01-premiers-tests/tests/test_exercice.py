"""Tests de l'exercice « Écrire tes premiers tests ».

Ici, on juge les tests de l'apprenante : ils doivent réussir sur le code juste,
et au moins un doit échouer sur chaque version fausse du dossier versions/.
"""

import ast
import os
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from lancer_tests import run_learner_tests

EXERCISE_DIR = Path(__file__).resolve().parent.parent
TARGET_DIR = EXERCISE_DIR / os.environ.get("CHECK_TARGET", "starter")
VERSIONS_DIR = Path(__file__).resolve().parent / "versions"

CODE_FILE = "tontine.py"
TEST_FILE = "test_tontine.py"
EXPECTED_TESTS = ["test_usual_payout", "test_small_pot", "test_fee_cap"]

# Chaque version fausse, avec le comportement que les tests ne surveillent pas.
WRONG_VERSIONS = {
    "wrong_percent": (
        "le pourcentage gardé sur une cagnotte ordinaire. Prends une cagnotte dont la "
        "retenue reste sous le maximum, et calcule la somme attendue à la main, sans "
        "reprendre les nombres de tontine.py."
    ),
    "small_pot_charged": (
        "la petite cagnotte, remise en entier. Vérifie que ta cagnotte est bien "
        "sous la limite de l'énoncé, et que ton test contient un assert."
    ),
    "cap_too_high": (
        "le maximum de la retenue. Choisis une cagnotte assez grosse pour que "
        "le pourcentage dépasse ce maximum."
    ),
    "fee_added": (
        "le sens de la retenue : elle est enlevée de la cagnotte, pas ajoutée. "
        "Compare la somme exacte avec ==."
    ),
    "member_forgotten": (
        "le nombre de cotisations : tous les membres cotisent, même la personne "
        "dont c'est le tour. Compare la somme exacte avec ==."
    ),
}


def run_on(version, work_dir):
    """Lance les tests de l'apprenante sur une version du code."""
    replacements = {CODE_FILE: VERSIONS_DIR / f"{version}.py"}
    return run_learner_tests(work_dir, TARGET_DIR, [TEST_FILE], replacements)


def failure_reasons(work_dir):
    """Lit dans le rapport la première ligne de chaque échec : {test: raison}."""
    report = work_dir / "report.xml"
    reasons = {}
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            for problem in [*case.findall("failure"), *case.findall("error")]:
                lines = problem.get("message", "").splitlines() or ["erreur"]
                reasons[case.get("name")] = lines[0]
    return reasons


def problem_in_given_code():
    """Renvoie un message si tontine.py a changé (commentaires et espaces à part)."""
    reference = (VERSIONS_DIR / "correct.py").read_text(encoding="utf-8")
    path = TARGET_DIR / CODE_FILE
    try:
        given = ast.dump(ast.parse(path.read_text(encoding="utf-8")))
    except (OSError, SyntaxError, ValueError):
        given = None
    if given == ast.dump(ast.parse(reference)):
        return None
    return (
        f"{CODE_FILE} a été modifié ou déplacé : ce sont les tests qu'on te demande "
        "d'écrire. Remets le fichier comme au départ (étape 5 de l'énoncé)."
    )


def problem_on_correct_code(work_dir):
    """Renvoie un message si les tests manquent ou échouent sur le code juste."""
    if not (TARGET_DIR / TEST_FILE).exists():
        return f"{TEST_FILE} est introuvable dans {TARGET_DIR.name}/. Garde ce nom."
    results, code, output = run_on("correct", work_dir)
    if code == -1:
        return f"Le lancement de tes tests a été {output}"
    reasons = failure_reasons(work_dir)
    if "error" in results.values() or not results:
        # La dernière ligne E du rapport nomme l'erreur (import raté, syntaxe…).
        errors = [line[1:].strip() for line in output.splitlines() if line[:2] == "E "]
        reason = errors[-1] if errors else "aucun test trouvé"
        return (
            f"pytest ne peut pas lancer {TEST_FILE} ({reason}). "
            "Lance python -m pytest dans starter/ et lis la ligne E."
        )
    to_write = [
        name
        for name, reason in reasons.items()
        if reason.startswith("NotImplementedError")
    ]
    if to_write:
        return (
            f"Il te reste {len(to_write)} test(s) à écrire dans {TEST_FILE} : "
            f"{', '.join(to_write)}."
        )
    found = {node_id.split("::")[-1].split("[")[0] for node_id in results}
    missing = [name for name in EXPECTED_TESTS if name not in found]
    if missing:
        return (
            f"pytest ne trouve pas : {', '.join(missing)}. "
            "Garde les trois noms de l'énoncé, chacun une seule fois."
        )
    if reasons:
        name, reason = next(iter(reasons.items()))
        advice = "Refais le calcul à la main avec la règle de l'énoncé."
        if not reason.lower().startswith("assert"):
            advice = "Le test s'arrête avant de comparer : relis cette erreur."
        return f"{name} échoue alors que le code est juste : {reason}. {advice}"
    skipped = [node_id for node_id, status in results.items() if status != "passed"]
    if skipped:
        return f"Ces tests n'ont pas vraiment tourné : {', '.join(skipped)}."
    return None


@pytest.fixture(scope="session")
def first_problem(tmp_path_factory):
    """Ce qui empêche de juger les tests (message), ou None si tout est prêt."""
    return problem_in_given_code() or problem_on_correct_code(
        tmp_path_factory.mktemp("correct")
    )


@pytest.fixture(scope="session")
def wrong_runs(first_problem, tmp_path_factory):
    """Résultats des tests sur chaque version fausse, trois lancements à la fois."""
    if first_problem:
        return {}
    folders = [tmp_path_factory.mktemp(name) for name in WRONG_VERSIONS]
    with ThreadPoolExecutor(max_workers=3) as pool:
        return dict(zip(WRONG_VERSIONS, pool.map(run_on, WRONG_VERSIONS, folders)))


def test_tes_tests_reussissent_sur_le_code_juste(first_problem):
    if first_problem:
        raise AssertionError(first_problem)


@pytest.mark.parametrize("version", WRONG_VERSIONS)
def test_tes_tests_attrapent_la_version_fausse(first_problem, wrong_runs, version):
    if first_problem:
        raise AssertionError(first_problem)
    results, code, output = wrong_runs[version]
    # Les mêmes tests réussissent sur le code juste : « failed » vient donc du
    # résultat faux. Une erreur de chargement donnerait « error », pas « failed ».
    if "failed" not in results.values():
        detail = f" (lancement {output})" if code == -1 else ""
        raise AssertionError(
            "Tous tes tests restent verts sur une version fausse du code"
            f"{detail}. Ils ne surveillent pas {WRONG_VERSIONS[version]}"
        )
