"""Tests de l'exercice « Bilan : mener l'enquête ».

Ils jugent deux choses, séparément, pour chacune des trois plaintes :
- le test de l'apprenante, rejoué sur un shop.py juste, puis avec le bug de cette plainte ;
- son shop.py : la plainte elle-même, des cas déjà justes au départ, et des cas voisins.
"""

import ast
import contextlib
import copy
import importlib.util
import io
import os
import re
import sys
import threading
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from lancer_tests import run_learner_tests

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent / os.environ.get("CHECK_TARGET", "starter")
VERSIONS = HERE / "versions"
TEST_FILE = "test_shop.py"
CODE_TIME_LIMIT = 10  # secondes, pour tous les cas ensemble

COMPLAINTS = {
    1: "test_complaint_1_credit",
    2: "test_complaint_2_ticket",
    3: "test_complaint_3_winner",
}
# Ce qu'il faut relire si le test d'une plainte reste vert avec son bug.
REPLAY_HINTS = {
    1: "Rejoue exactement le montant payé par Hanta.",
    2: (
        "Voahirana n'est pas la première cliente de l'histoire. Ton test doit rejouer "
        "tout ce qui s'est passé avant elle, dans la même fonction de test."
    ),
    3: "Rejoue la journée avec les deux recharges dont parle Naivo.",
}

# Un scénario est une suite d'appels faits dans un programme neuf : (fonction, arguments,
# réponse calculée à la main). « plainte » : l'histoire du client. « intacts » : des cas
# justes dès le départ. « voisins » : des cas du même genre, faux au départ.
BASE = ["appels", "SMS"]
STUDENT = ["SMS", "internet"]
DAY = ["Faly;700", "Noro;20000", "Sitraka;2500", "Zo;12000", "Bako;8000"]
TIE = ["Solo;11000", "Vola;45000", "Rija;45000"]
SCENARIOS = {
    1: {
        "plainte": [[("compute_credit", [10_000], 11_000)]],
        "intacts": [
            [("compute_credit", [amount], credit)]
            for amount, credit in {
                500: 500,
                9_900: 9_900,
                10_100: 11_110,  # 10 % : 1 010
                12_000: 13_200,
                29_900: 32_890,  # 10 % : 2 990
                30_100: 36_120,  # 20 % : 6 020
                50_000: 60_000,
            }.items()
        ],
        "voisins": [[("compute_credit", [30_000], 36_000)]],
    },
    2: {
        "plainte": [
            [
                ("build_ticket", ["Famille", ["radio"]], [*BASE, "radio"]),
                ("build_ticket", ["Famille", []], BASE),
            ]
        ],
        "intacts": [
            [("build_ticket", ["Famille", []], BASE)],
            [
                (
                    "build_ticket",
                    ["Étudiant", ["sport", "radio"]],
                    [*STUDENT, "sport", "radio"],
                )
            ],
        ],
        "voisins": [
            [
                ("build_ticket", ["Famille", ["radio"]], [*BASE, "radio"]),
                ("build_ticket", ["Famille", ["sport"]], [*BASE, "sport"]),
                ("build_ticket", ["Famille", ["radio"]], [*BASE, "radio"]),
            ],
            [
                ("build_ticket", ["Étudiant", ["sport"]], [*STUDENT, "sport"]),
                ("build_ticket", ["Famille", []], BASE),
                ("build_ticket", ["Étudiant", []], STUDENT),
            ],
        ],
    },
    3: {
        "plainte": [[("find_winner", [["Mamy;9000", "Naivo;15000"]], "Naivo")]],
        "intacts": [
            [("find_winner", [["Lanto;3000"]], "Lanto")],
            [("find_winner", [TIE], "Vola")],
            [("rank_clients", [TIE], ["Vola", "Rija", "Solo"])],
        ],
        "voisins": [
            [("find_winner", [DAY], "Noro")],
            [("rank_clients", [DAY], ["Noro", "Zo", "Bako", "Sitraka", "Faly"])],
        ],
    },
}


def fail(message):
    """Échoue avec ce message seul, sans le détail technique d'un assert."""
    __tracebackhide__ = True
    raise AssertionError(message)


def find_breakpoint(path):
    """Renvoie la ligne d'un point d'arrêt oublié dans le fichier, sinon None."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, ValueError):
        return None  # le lancement donnera un message plus précis
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = getattr(node.func, "id", getattr(node.func, "attr", ""))
            if name in {"breakpoint", "set_trace"}:
                return node.lineno
    return None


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
    return errors[-1].split(" (/")[0] if errors else "erreur inconnue"


@pytest.fixture(scope="session")
def test_runs(tmp_path_factory):
    """Lance ses tests une fois : (problème général ou None, résultats par version)."""
    path = TARGET_DIR / TEST_FILE
    if not path.is_file():
        return (
            f"TES TESTS : {TEST_FILE} est introuvable dans {TARGET_DIR.name}/. Garde ce nom.",
            {},
        )
    line = find_breakpoint(path)
    if line:
        return (
            f"TES TESTS : un point d'arrêt est resté dans {TEST_FILE}, ligne {line}. "
            "Retire-le, puis relance."
        ), {}
    work_dir = tmp_path_factory.mktemp("versions")
    _, code, output = run_learner_tests(
        work_dir,
        TARGET_DIR,
        [TEST_FILE, "-p", "rejoue"],
        {name: VERSIONS / name for name in ("shop.py", "rejoue.py")},
    )
    if code == -1:
        return f"TES TESTS : leur lancement a été {output}", {}
    runs = read_report(work_dir / "report.xml")
    if code != 5 and "juste" not in runs:
        return (
            f"TES TESTS : pytest ne peut pas lancer {TEST_FILE} : "
            f"{collection_problem(output)}. Lance « python -m pytest » dans starter/ et "
            "lis les lignes E."
        ), {}
    return None, runs


def results_of(runs, version, complaint):
    """Résultats du test d'une plainte (plusieurs s'il est paramétré)."""
    wanted = COMPLAINTS[complaint]
    results = runs.get(version, {})
    return [result for name, result in results.items() if name.split("[")[0] == wanted]


def missing_test(runs, complaint):
    """Renvoie un message si le test de cette plainte n'est pas encore écrit."""
    name = COMPLAINTS[complaint]
    results = results_of(runs, "juste", complaint)
    if not results:
        return f"TES TESTS : {name} est introuvable dans {TEST_FILE}. Garde ce nom."
    if any("NotImplementedError" in reason for _, reason in results):
        return (
            f"TES TESTS : {name} n'est pas encore écrit. Commence par lui : "
            f"reproduis la plainte {complaint} avant de toucher à shop.py."
        )
    return None


def unusable_test(name, status, reason):
    """Renvoie un message si ce test ne réussit pas sur un shop.py juste."""
    if status == "skipped":
        return (
            f"TES TESTS : {name} est sauté ou marqué xfail. Il doit vraiment tourner."
        )
    if status == "error" or "NameError" in reason:
        return (
            f"TES TESTS : {name} contient une faute : {reason}. "
            f"Vérifie les imports et l'orthographe des noms dans {TEST_FILE}."
        )
    if status == "failure":
        return (
            f"TES TESTS : {name} échoue sur un shop.py juste : {reason}. Ton code n'est "
            "pas en cause ici. Relis la règle et refais ton calcul à la main."
        )
    return None


def test_tes_tests_reussissent_sur_un_code_juste(test_runs):
    problem, runs = test_runs
    if problem:
        fail(problem)
    for complaint in COMPLAINTS:
        problem = missing_test(runs, complaint)
        if problem:
            fail(problem)
    for name, (status, reason) in runs["juste"].items():
        problem = unusable_test(name, status, reason)
        if problem:
            fail(problem)


@pytest.mark.parametrize("complaint", COMPLAINTS)
def test_ton_test_reproduit_la_plainte(test_runs, complaint):
    problem, runs = test_runs
    problem = problem or missing_test(runs, complaint)
    if problem:
        fail(problem)
    name = COMPLAINTS[complaint]
    for status, reason in results_of(runs, "juste", complaint):
        problem = unusable_test(name, status, reason)
        if problem:
            fail(problem)
    results = results_of(runs, f"bug_{complaint}", complaint)
    if all(status != "failure" for status, _ in results):
        fail(
            f"TES TESTS : {name} reste vert alors que le bug de la plainte {complaint} est "
            f"là : il ne la reproduit pas. {REPLAY_HINTS[complaint]} "
            "Vérifie aussi que tu compares avec assert."
        )


# ---------------------------------------------------------------- son code


def load_shop():
    """Charge son shop.py comme un programme neuf."""
    spec = importlib.util.spec_from_file_location(
        "learner_shop", TARGET_DIR / "shop.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def play(steps, record):
    """Joue un scénario. record garde (appel, réponse, copie de la réponse, attendu)."""
    module = load_shop()
    for function, args, expected in steps:
        call = f"{function}({', '.join(map(repr, args))})"
        try:
            answer = getattr(module, function)(*copy.deepcopy(args))
        except BaseException as error:  # noqa: BLE001 - toute erreur donne un message clair
            answer = error
        record.append((call, answer, copy.copy(answer), expected))


def play_all(records):
    """Remplit records : {(plainte, groupe, numéro): (affichage, appels)}."""
    try:
        for complaint, groups in SCENARIOS.items():
            for group, scenarios in groups.items():
                for number, steps in enumerate(scenarios):
                    shown, record = io.StringIO(), []
                    with contextlib.redirect_stdout(shown):
                        play(steps, record)
                    records[complaint, group, number] = (shown.getvalue(), record)
    except BaseException as error:  # noqa: BLE001 - idem : shop.py ne se charge pas
        records["import"] = error


@pytest.fixture(scope="session")
def code_records():
    """Joue tous les scénarios sur son code : (problème général ou None, réponses)."""
    line = find_breakpoint(TARGET_DIR / "shop.py")
    if line:
        return (
            f"TON CODE : un point d'arrêt est resté dans shop.py, ligne {line}. L'enquête "
            "est finie : retire-le, puis relance."
        ), {}
    records = {}
    stdout = sys.stdout
    # À part, pour pouvoir abandonner une boucle qui ne finit pas.
    thread = threading.Thread(target=play_all, args=(records,), daemon=True)
    thread.start()
    thread.join(CODE_TIME_LIMIT)
    if thread.is_alive():
        sys.stdout = stdout
        return (
            "TON CODE : shop.py n'a pas répondu à temps. Une boucle ne finit pas, ou ton PC "
            "est trop chargé : ferme les autres programmes et relance."
        ), {}
    if "import" in records:
        error = records["import"]
        return (
            f"TON CODE : shop.py ne se charge pas : {type(error).__name__}, {error}. "
            "Relis ta dernière modification."
        ), {}
    return None, records


def is_right(answer, expected):
    """Compare une réponse ; un nombre à virgule n'est pas un nombre entier d'ariary."""
    return type(answer) is type(expected) and answer == expected


def describe_answer(answer):
    """Dit ce que la fonction a répondu."""
    if isinstance(answer, BaseException):
        return f"lève {type(answer).__name__} ({answer})"
    if answer is None:
        return "ne renvoie rien"
    return f"donne {answer!r}"


def find_mistake(record):
    """Décrit la première réponse fausse d'un scénario, sinon None."""
    calls = []
    for call, _, first_answer, expected in record:
        if not is_right(first_answer, expected):
            before = f"après {' puis '.join(calls)}, " if calls else ""
            return f"{before}{call} {describe_answer(first_answer)} au lieu de {expected!r}"
        calls.append(call)
    for call, answer, _, expected in record:
        if answer != expected:
            return (
                f"la liste rendue par {call} était juste, mais un appel suivant l'a changée : "
                f"elle contient maintenant {answer!r}"
            )
    return None


@pytest.mark.parametrize("complaint", COMPLAINTS)
def test_ton_code_regle_la_plainte(test_runs, code_records, complaint):
    # Le test d'abord : sans lui, son code n'est pas regardé pour cette plainte.
    problem, runs = test_runs
    problem = problem or missing_test(runs, complaint) or code_records[0]
    if problem:
        fail(problem)
    advice = {
        "plainte": (
            f"la plainte {complaint} n'est pas réglée : ",
            "Reprends ton enquête : quelle valeur devient fausse en premier ?",
        ),
        "intacts": (
            f"pour la plainte {complaint}, un cas qui était juste au départ est cassé : ",
            "Relis la règle et ta dernière modification.",
        ),
        "voisins": (
            f"la plainte {complaint} est réglée, mais un cas du même genre reste faux : ",
            "As-tu corrigé la cause, ou seulement l'exemple ? Écris un test pour ce cas, puis corrige.",
        ),
    }
    records = code_records[1]
    for group, (start, end) in advice.items():
        for number in range(len(SCENARIOS[complaint][group])):
            mistake = find_mistake(records[complaint, group, number][1])
            if mistake:
                fail(f"TON CODE : {start}{mistake}. {end}")
    for (number, _, _), (shown, _) in records.items():
        if number == complaint and shown:
            fail(
                f"TON CODE : la plainte {complaint} est réglée, mais shop.py affiche encore "
                f"« {shown.splitlines()[0]} ». Retire les print de ton enquête."
            )
