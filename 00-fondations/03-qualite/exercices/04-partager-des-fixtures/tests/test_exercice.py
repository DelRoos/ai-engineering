"""Tests de l'exercice « Partager des fixtures ».

Ici, on juge la fixture et les tests de l'apprenante. On les lance dans une copie :
sur le code juste, dans plusieurs ordres, puis sur des versions fausses du code.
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

TEST_FILES = ["test_remove.py", "test_total.py"]
PROBE_FILE = "test_zz_probe.py"
EXPECTED_TESTS = [
    "test_remove.py::test_remove_some_boxes",
    "test_remove.py::test_remove_last_boxes",
    "test_total.py::test_total_in_the_morning",
    "test_total.py::test_total_after_a_sale",
]
SHARED_DATA = (
    "Tes tests partagent le même stock : ce qu'un test retire manque au suivant. "
    "La fixture doit fabriquer un nouveau stock à chaque exécution."
)
# Remplace les résultats quand un lancement a dépassé le temps permis.
TOO_SLOW = {"trop long": "timeout"}

# Chaque version fausse, avec le comportement que les tests ne surveillent pas.
WRONG_VERSIONS = {
    "one_box_only": (
        "la quantité retirée. Vends plusieurs boîtes, et compare avec le nombre exact."
    ),
    "last_boxes_refused": (
        "la vente des dernières boîtes. Vends exactement ce qui reste d'un article."
    ),
    "other_items_touched": (
        "les autres articles : une vente ne doit pas les changer. "
        "Le total après une vente, comparé au nombre exact, le montre."
    ),
    "last_item_forgotten": (
        "un article que le total oublie. Compare le total au nombre exact de boîtes."
    ),
}


def run(work_dir, test_ids=TEST_FILES, version="correct", extra=None):
    """Lance des tests dans une copie. Renvoie {test: résultat} et le texte affiché."""
    replacements = {"stock.py": VERSIONS / f"{version}.py", **(extra or {})}
    results, code, output = run_learner_tests(
        work_dir, TARGET_DIR, test_ids, replacements
    )
    statuses = {}
    for test_id, status in results.items():
        # Un test paramétré donne plusieurs cas : un seul échec suffit.
        name = test_id.split("[")[0]
        if statuses.get(name, "passed") == "passed":
            statuses[name] = status
    return (TOO_SLOW if code == -1 else statuses), output


def failure_reasons(work_dir):
    """Lit dans le rapport la première ligne de chaque échec : {test: raison}."""
    report = work_dir / "report.xml"
    reasons = {}
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            for problem in [*case.findall("failure"), *case.findall("error")]:
                lines = problem.get("message", "").splitlines() or ["erreur"]
                reasons[f"{case.get('file')}::{case.get('name')}"] = lines[0]
    return reasons


def short(test_id):
    """Le nom du test, sans celui du fichier."""
    return test_id.split("::")[-1]


def problem_in_files():
    """Renvoie un message si stock.py a changé ou si un fichier manque."""
    reference = (VERSIONS / "correct.py").read_text(encoding="utf-8")
    try:
        given = (TARGET_DIR / "stock.py").read_text(encoding="utf-8")
        same = ast.dump(ast.parse(given)) == ast.dump(ast.parse(reference))
    except (OSError, SyntaxError, ValueError):
        same = False
    if not same:
        return (
            "stock.py a été modifié ou déplacé : ce sont les tests qu'on te demande "
            "d'écrire. Remets le fichier comme au départ (fin de l'énoncé)."
        )
    for name in ["conftest.py", *TEST_FILES]:
        if not (TARGET_DIR / name).is_file():
            return (
                f"{name} est introuvable dans {TARGET_DIR.name}/. Garde ce nom exact."
            )
    return None


def problem_on_correct_code(work_dir):
    """Renvoie un message si les tests manquent ou échouent sur le code juste."""
    statuses, output = run(work_dir)
    if statuses is TOO_SLOW:
        return f"Le lancement de tes tests a été {output}"
    reasons = failure_reasons(work_dir)
    to_write = [
        short(name) for name, text in reasons.items() if "NotImplementedError" in text
    ]
    if to_write:
        return (
            f"Il reste du code à écrire. À revoir : {', '.join(to_write)}. "
            "Commence par la fixture, dans conftest.py."
        )
    if "fixture 'pharmacy_stock' not found" in output:
        return (
            "pytest ne trouve pas la fixture pharmacy_stock. Dans conftest.py, "
            "vérifie son nom et la ligne placée juste au-dessus de « def »."
        )
    if "name 'pharmacy_stock' is not defined" in output:
        return (
            "Un test utilise pharmacy_stock sans la demander. "
            "Écris ce nom entre les parenthèses du test, sur la ligne « def »."
        )
    errors = [line[1:].strip() for line in output.splitlines() if line[:2] == "E "]
    detail = errors[-1] if errors else ""
    if "collection failure" in reasons.values() or not statuses:
        return (
            f"pytest ne peut pas lire un de tes fichiers : {detail or 'aucun test'}. "
            "Lance python -m pytest dans starter/ et lis les lignes E."
        )
    missing = [name for name in EXPECTED_TESTS if name not in statuses]
    if missing:
        return (
            f"pytest ne trouve pas : {', '.join(missing)}. "
            "Garde les noms du départ, et ne donne pas le même nom à deux tests."
        )
    failed = [name for name, status in statuses.items() if status != "passed"]
    if not failed:
        return None
    for name in failed:
        # Rouge avec les autres, vert tout seul : la cause est une donnée partagée.
        alone, _ = run(work_dir.with_name(f"{work_dir.name}-{short(name)}"), [name])
        if alone.get(name) == "passed":
            return f"{short(name)} réussit seul, mais échoue avec les autres. {SHARED_DATA}"
    name, reason = next(iter(reasons.items()), (failed[0], "test ignoré"))
    return (
        f"{short(name)} ne réussit pas alors que le code est juste : {reason}. "
        "Compare le stock de ta fixture avec l'énoncé, puis refais le calcul à la main."
    )


@pytest.fixture(scope="session")
def first_problem(tmp_path_factory):
    """Ce qui empêche de juger les tests (message), ou None si tout est prêt."""
    return problem_in_files() or problem_on_correct_code(
        tmp_path_factory.mktemp("runs") / "correct"
    )


def run_all(jobs, root):
    """Fait plusieurs lancements, trois à la fois.

    Renvoie une fonction : results_of(nom du lancement) donne {test: résultat}.
    """
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {
            name: pool.submit(run, root / f"run{number}", **options)
            for number, (name, options) in enumerate(jobs.items())
        }
    results = {name: future.result()[0] for name, future in futures.items()}
    # Sur un PC très occupé, un lancement peut être trop lent : on le refait, seul.
    for number, (name, options) in enumerate(jobs.items()):
        if results[name] is TOO_SLOW:
            results[name], _ = run(root / f"retry{number}", **options)

    def results_of(name):
        if results[name] is TOO_SLOW:
            raise AssertionError(
                "Un lancement de tes tests n'a pas fini à temps. Ton PC est sans doute "
                "très occupé : ferme des programmes, puis relance la vérification."
            )
        return results[name]

    return results_of


def always_raise(problem):
    """Remplace results_of quand les tests ne peuvent pas encore être jugés."""

    def results_of(name):
        raise AssertionError(problem)

    return results_of


@pytest.fixture(scope="session")
def per_test_runs(first_problem, tmp_path_factory):
    """Deux lancements où chacun des quatre tests doit échouer."""
    if first_problem:
        return always_raise(first_problem)
    root = tmp_path_factory.mktemp("per_test")
    # Son conftest.py, avec un stock vide à la place du sien.
    empty_conftest = root / "conftest_empty.py"
    empty_conftest.write_text(
        (TARGET_DIR / "conftest.py").read_text(encoding="utf-8")
        + (VERSIONS / "empty_stock.py").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    jobs = {
        "empty_stock": {"extra": {"conftest.py": empty_conftest}},
        "all_wrong": {"version": "all_wrong"},
    }
    return run_all(jobs, root)


@pytest.fixture(scope="session")
def runs(first_problem, tmp_path_factory):
    """L'ordre inverse, chaque test seul, et les versions fausses."""
    if first_problem:
        return always_raise(first_problem)
    jobs = {
        # Le dernier test passe en premier, puis les deux tests du correcteur.
        "reverse": {
            "test_ids": [*EXPECTED_TESTS[::-1], PROBE_FILE],
            "extra": {PROBE_FILE: VERSIONS / "probe.py"},
        },
    }
    jobs |= {name: {"version": name} for name in WRONG_VERSIONS}
    # Le dernier est déjà passé le premier dans l'ordre inverse, donc sans rien avant lui.
    jobs |= {name: {"test_ids": [name]} for name in EXPECTED_TESTS[:-1]}
    return run_all(jobs, tmp_path_factory.mktemp("runs"))


# Plus bas, « raise AssertionError » au lieu de « assert » : pytest n'ajoute alors
# aucun détail technique au message.


def test_tes_tests_reussissent_sur_le_code_juste(first_problem):
    if first_problem:
        raise AssertionError(first_problem)


@pytest.mark.parametrize("name", EXPECTED_TESTS)
def test_chaque_test_utilise_la_fixture_de_conftest(per_test_runs, name):
    if per_test_runs("empty_stock").get(name) == "passed":
        raise AssertionError(
            f"{short(name)} reste vert quand la fixture de conftest.py donne un stock vide. "
            "Il doit demander pharmacy_stock et vérifier un résultat sur ce stock-là. "
            "As-tu recopié le stock dans le fichier de tests, ou oublié un assert ?"
        )


@pytest.mark.parametrize("name", EXPECTED_TESTS)
def test_chaque_test_verifie_un_resultat(per_test_runs, name):
    # Ces tests réussissent sur le code juste : « failed » vient du résultat faux.
    if per_test_runs("all_wrong").get(name) != "failed":
        raise AssertionError(
            f"{short(name)} reste vert quand tous les résultats de stock.py sont faux. "
            "Écris un assert qui compare avec un nombre calculé par toi."
        )


def test_chaque_test_recoit_un_stock_neuf(runs):
    probes = [
        status
        for name, status in runs("reverse").items()
        if name.startswith(PROBE_FILE)
    ]
    if probes != ["passed", "passed"]:
        raise AssertionError(
            "On a ajouté deux tests : le premier vide le stock, et le second ne reçoit "
            f"pas un stock complet. {SHARED_DATA}"
        )


def test_tes_tests_reussissent_dans_l_ordre_inverse(runs):
    results = runs("reverse")
    failed = [short(name) for name in EXPECTED_TESTS if results.get(name) != "passed"]
    if failed:
        raise AssertionError(
            f"Dans l'ordre inverse, ces tests ne réussissent plus : {', '.join(failed)}. "
            "Un test ne doit pas compter sur ce qu'un autre a fait avant lui."
        )


@pytest.mark.parametrize("name", EXPECTED_TESTS[:-1])
def test_chaque_test_reussit_seul(runs, name):
    if runs(name).get(name) != "passed":
        raise AssertionError(
            f"{short(name)} échoue quand on le lance seul. "
            "Il ne doit pas compter sur ce qu'un autre test a fait avant lui."
        )


@pytest.mark.parametrize("version", WRONG_VERSIONS)
def test_tes_tests_attrapent_la_version_fausse(runs, version):
    if "failed" not in runs(version).values():
        raise AssertionError(
            "Tous tes tests restent verts sur une version fausse de stock.py. "
            f"Ils ne surveillent pas {WRONG_VERSIONS[version]}"
        )
