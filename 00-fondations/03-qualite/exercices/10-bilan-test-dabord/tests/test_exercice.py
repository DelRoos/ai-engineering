"""Tests de l'exercice « Bilan : le test d'abord ».

Ils jugent deux choses, séparément :
- les tests de l'apprenante, rejoués sur un ride.py juste et sur des ride.py faux ;
- son ride.py, avec des cas calculés à la main.
"""

import importlib.util
import os
import re
import threading
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from lancer_tests import run_learner_tests

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent / os.environ.get("CHECK_TARGET", "starter")
VERSIONS = HERE / "versions"
TEST_FILE = "test_ride.py"
CODE_TIME_LIMIT = 10  # secondes, pour tous les cas ensemble

# Pour chaque groupe : version fausse, puis ce que ses tests ne surveillent pas.
MISSING_CASES = {
    "tarif": {
        "prise_en_charge": "le montant de la prise en charge",
        "prix_du_km": "le prix d'un kilomètre",
        "supplement": "le montant du supplément de nuit",
    },
    "kilometres": {
        "km_entier_en_trop": "une distance qui tombe juste sur un kilomètre entier",
        "km_entame_oublie": "une distance qui vient à peine d'entamer un nouveau kilomètre",
    },
    "nuit": {
        "nuit_trop_tot": "la dernière heure de départ avant le début de la nuit",
        "nuit_trop_tard": "la première heure de départ de la nuit",
        "matin_trop_tot": "la dernière heure de départ de la nuit",
        "matin_trop_tard": "la première heure de départ après la fin de la nuit",
    },
    "limites": {
        "plus_courte_refusee": "la plus petite distance acceptée",
        "plus_longue_refusee": "la plus grande distance acceptée",
        "trop_courte_acceptee": "la distance refusée juste avant la plus petite acceptée",
        "trop_longue_acceptee": "la distance refusée juste après la plus grande acceptée",
    },
}

# Prix calculés à la main : (distance en mètres, heure de départ) -> FCFA.
DAY_FARES = {
    (1, 12): 250,  # 1 km compté : 150 + 100
    (640, 8): 250,
    (999, 15): 250,
    (1_000, 7): 250,
    (1_001, 7): 350,  # 2 km : 150 + 200
    (3_000, 16): 450,  # 3 km : 150 + 300
    (3_001, 16): 550,  # 4 km : 150 + 400
    (7_999, 11): 950,  # 8 km : 150 + 800
    (12_450, 20): 1_450,  # 13 km : 150 + 1 300
    (15_000, 13): 1_650,  # 15 km : 150 + 1 500
}
# 2 800 m : 3 km, donc 450 le jour et 650 la nuit.
NIGHT_FARES = {(2_800, hour): 650 for hour in (22, 23, 0, 1, 4)}
NIGHT_FARES |= {(2_800, hour): 450 for hour in (21, 5, 6, 12)}
NIGHT_FARES |= {(1, 22): 450, (15_000, 3): 1_850}
REFUSED = [(0, 10), (15_001, 10), (-1, 10), (-4_000, 23), (15_001, 2), (40_000, 12)]


def fail(message):
    """Échoue avec ce message seul, sans le détail technique d'un assert."""
    __tracebackhide__ = True
    raise AssertionError(message)


# ---------------------------------------------------------------- ses tests


def read_report(report):
    """Lit report.xml : {version: {test: (résultat, première ligne de l'erreur)}}."""
    runs = {}
    if not report.exists():
        return runs
    for case in ET.parse(report).getroot().iter("testcase"):
        full_name = case.get("name", "")
        found = re.search(r"version:(\w+)-?", full_name)
        if not found:
            continue
        name = full_name.replace(found.group(0), "").replace("-]", "]")
        name = name.replace("[]", "")
        status, reason = "passed", ""
        for tag in ("skipped", "failure", "error"):
            problem = case.find(tag)
            if problem is not None:
                status = tag
                reason = (problem.get("message") or "erreur").splitlines()[0]
        runs.setdefault(found.group(1), {})[name] = (status, reason)
    return runs


def collection_problem(output):
    """Résume pourquoi pytest n'a pas pu lancer ses tests."""
    errors = [line[1:].strip() for line in output.splitlines() if line[:2] == "E "]
    for line in [*errors, *map(str.strip, output.splitlines())]:
        # Les noms du décorateur et ceux des parenthèses du test sont différents.
        if line.startswith("fixture '") or "uses no argument" in line:
            return line
    if "the number of names" in output:
        return "une ligne de parametrize n'a pas autant de valeurs qu'il y a de noms"
    return errors[-1].split(" (/")[0] if errors else "erreur inconnue"


def first_problem(runs, code, output):
    """Renvoie un message si ses tests ne sont pas utilisables, sinon None."""
    if code == -1:
        return f"TES TESTS : leur lancement a été {output}"
    if code == 5:
        return (
            f"TES TESTS : {TEST_FILE} ne contient encore aucun test. Commence par là, "
            "avant ride.py. Le nom de chaque test commence par test_."
        )
    results = runs.get("juste", {})
    if not results:
        return (
            f"TES TESTS : pytest ne peut pas lancer {TEST_FILE} : "
            f"{collection_problem(output)}. Lance « python -m pytest » dans starter/ et "
            "lis les lignes E. Depuis ride, importe seulement compute_fare."
        )
    for name, (status, reason) in results.items():
        if status == "skipped":
            return f"TES TESTS : {name} est sauté ou marqué xfail. Il doit vraiment tourner."
        if "NameError" in reason or "fixture '" in reason or status == "error":
            return (
                f"TES TESTS : {name} contient une faute : {reason}. "
                f"Vérifie les imports et l'orthographe des noms dans {TEST_FILE}."
            )
        if status == "failure":
            return (
                f"TES TESTS : {name} échoue sur un ride.py juste : {reason}. "
                "Ton code n'est pas en cause ici. Relis la règle et refais ton calcul à la main."
            )
    return None


@pytest.fixture(scope="session")
def test_runs(tmp_path_factory):
    """Lance ses tests une fois : (premier problème ou None, résultats par version)."""
    if not (TARGET_DIR / TEST_FILE).is_file():
        return (
            f"TES TESTS : {TEST_FILE} est introuvable dans {TARGET_DIR.name}/. Garde ce nom.",
            {},
        )
    work_dir = tmp_path_factory.mktemp("versions")
    _, code, output = run_learner_tests(
        work_dir,
        TARGET_DIR,
        [TEST_FILE, "-p", "rejoue"],
        {name: VERSIONS / name for name in ("ride.py", "rejoue.py")},
    )
    runs = read_report(work_dir / "report.xml")
    return first_problem(runs, code, output), runs


def test_tes_tests_reussissent_sur_un_code_juste(test_runs):
    if test_runs[0]:
        fail(test_runs[0])


def test_chacun_de_tes_tests_verifie_quelque_chose(test_runs):
    problem, runs = test_runs
    if problem:
        fail(problem)
    for name in runs["juste"]:
        if all(results[name][0] == "passed" for results in runs.values()):
            fail(
                f"TES TESTS : {name} reste vert même quand tous les prix sont faux et que "
                "rien n'est refusé : il ne vérifie rien. Pour un prix, compare avec assert. "
                "Pour un refus, utilise pytest.raises."
            )


def is_all_green(results):
    """Dit si aucun de ses tests n'a échoué avec cette version."""
    return all(status == "passed" for status, _ in results.values())


@pytest.mark.parametrize("group", MISSING_CASES)
def test_tes_tests_surveillent(test_runs, group):
    problem, runs = test_runs
    if problem:
        fail(problem)
    if group == "limites" and is_all_green(runs["autre_erreur"]):
        fail(
            "TES TESTS : ils restent verts quand un refus lève une autre erreur que "
            "ValueError, ou bien aucun test ne vérifie un refus. Écris le type exact "
            "de l'erreur dans pytest.raises."
        )
    for version, behaviour in MISSING_CASES[group].items():
        if is_all_green(runs[version]):
            fail(
                f"TES TESTS : ils ne surveillent pas {behaviour}. Un ride.py faux à cet "
                "endroit les laisse tous verts. Relis la règle, ajoute ce cas à ta liste, "
                "calcule son résultat à la main, puis écris son test."
            )


# ---------------------------------------------------------------- son code


def call_learner_code(answers):
    """Remplit answers : {(distance, heure): prix, ou erreur levée}."""
    try:
        spec = importlib.util.spec_from_file_location(
            "learner_ride", TARGET_DIR / "ride.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        compute_fare = module.compute_fare
    except BaseException as error:  # noqa: BLE001 - toute erreur donne un message clair
        answers["import"] = error
        return
    for case in [*DAY_FARES, *NIGHT_FARES, *REFUSED]:
        answers["en cours"] = case
        try:
            answers[case] = compute_fare(*case)
        except BaseException as error:  # noqa: BLE001 - idem
            answers[case] = error
    del answers["en cours"]


@pytest.fixture(scope="session")
def code_answers(test_runs):
    """Appelle son code sur tous les cas : (premier problème ou None, réponses)."""
    problem = test_runs[0]
    if problem and "aucun test" in problem:
        return problem, {}
    answers = {}
    # À part, pour pouvoir abandonner une boucle qui ne finit pas.
    thread = threading.Thread(target=call_learner_code, args=(answers,), daemon=True)
    thread.start()
    thread.join(CODE_TIME_LIMIT)
    if thread.is_alive():
        case = answers.get("en cours")
        where = f" pour {describe(case)}" if case else ""
        return (
            f"TON CODE : ride.py n'a pas répondu à temps{where}. Une boucle ne finit pas, "
            "ou ton PC est trop chargé : ferme les autres programmes et relance."
        ), {}
    if "import" in answers:
        error = answers["import"]
        return (
            f"TON CODE : compute_fare est inutilisable dans ride.py : "
            f"{type(error).__name__}, {error}. Relis ta dernière modification."
        ), {}
    if any(isinstance(answer, NotImplementedError) for answer in answers.values()):
        return (
            "TON CODE : compute_fare n'est pas encore écrite. Pour chaque cas de ta liste, "
            "écris le test, puis juste assez de code dans ride.py."
        ), {}
    return None, answers


def describe(case):
    """Décrit une course : « 1 200 m à 21 h »."""
    return f"{case[0]:,} m à {case[1]} h".replace(",", " ")


def check_fares(code_answers, expected_fares):
    """Compare ses prix aux prix calculés à la main, jusqu'à la première erreur."""
    __tracebackhide__ = True
    problem, answers = code_answers
    if problem:
        fail(problem)
    for case, expected in expected_fares.items():
        answer = answers[case]
        if not isinstance(answer, BaseException) and answer == expected:
            continue
        given = f"donne {answer!r}"
        if isinstance(answer, BaseException):
            given = f"lève {type(answer).__name__} ({answer})"
        elif answer is None:
            given = "ne renvoie rien (as-tu écrit return ?)"
        fail(
            f"TON CODE : pour {describe(case)}, ride.py {given}, et la règle donne "
            f"{expected} FCFA. Un de tes tests doit être rouge sur un cas du même genre : "
            "s'il n'existe pas, écris-le. Puis corrige ride.py."
        )


def test_ton_code_compte_les_kilometres(code_answers):
    check_fares(code_answers, DAY_FARES)


def test_ton_code_ajoute_le_supplement_de_nuit(code_answers):
    check_fares(code_answers, NIGHT_FARES)


def test_ton_code_refuse_les_distances_interdites(code_answers):
    problem, answers = code_answers
    if problem:
        fail(problem)
    for case in REFUSED:
        answer = answers[case]
        if isinstance(answer, ValueError):
            continue
        given = f"donne {answer!r}"
        if isinstance(answer, BaseException):
            given = f"lève {type(answer).__name__}"
        fail(
            f"TON CODE : pour {describe(case)}, ride.py doit lever une ValueError, mais il "
            f"{given}. Un de tes tests doit être rouge sur ce genre de refus : s'il n'existe "
            "pas, écris-le. Puis corrige ride.py."
        )
