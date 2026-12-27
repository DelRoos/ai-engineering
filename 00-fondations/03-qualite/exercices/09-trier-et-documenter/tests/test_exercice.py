"""Juge le petit projet de la radio : ce que doctest et pytest font avec ses fichiers.

Ses fichiers sont copiés dans un dossier temporaire, puis lancés cinq fois. Le contrôle suit
les étapes de l'énoncé et donne un seul message : celui de la première étape à revoir.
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

FUNCTIONS = ["format_duration", "parse_duration"]
QUICK_TESTS = ["test_parse_song", "test_format_jingle"]
SLOW_TEST = "test_every_duration_of_a_day"
BUG_TEST = "test_parse_long_show"
GIVEN_TESTS = [*QUICK_TESTS, SLOW_TEST, BUG_TEST]

# Ajouté à la fin d'une copie de duration.py : les deux fonctions gardent leur docstring,
# mais répondent faux. Un exemple utile doit alors échouer.
WRONG_ANSWERS = """

def _give_wrong_answers(function):
    from functools import wraps

    @wraps(function)
    def wrong(*args, **kwargs):
        try:
            result = function(*args, **kwargs)
        except Exception:
            return "réponse au lieu d'une erreur"
        return -1 - result if isinstance(result, int) else "durée fausse"

    return wrong


parse_duration = _give_wrong_answers(parse_duration)
format_duration = _give_wrong_answers(format_duration)
"""

EXAMPLES, TIDY, SLOW, KNOWN_BUG, WARNED = range(1, 6)


class Problem(Exception):
    """Première étape à revoir, avec son message."""


class SettingsProblem(Problem):
    """Fichier de réglages illisible : aucune étape ne peut être jugée."""


def need(condition, message):
    """Arrête le contrôle avec ce message si la condition est fausse."""
    if not condition:
        raise Problem(message)


# ---------------------------------------------------------------- lire ses fichiers


def parse_file(path):
    """Lit un fichier Python et enlève ses docstrings, que l'apprenante peut changer."""
    label = path.relative_to(TARGET_DIR) if path.is_relative_to(TARGET_DIR) else path
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError as error:
        raise Problem(
            f"Python ne peut pas lire {label}, ligne {error.lineno} : {error.msg}. "
            "Relis cette ligne et celle du dessus."
        ) from None
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef)) and ast.get_docstring(node):
            node.body = node.body[1:]
    return tree


def test_bodies(path):
    """Associe chaque fonction de test à son contenu, sans ses marqueurs."""
    return {
        node.name: [ast.dump(line) for line in node.body]
        for node in ast.walk(parse_file(path))
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test")
    }


test_bodies.__test__ = False


def check_code():
    """Vérifie que seules les docstrings de duration.py ont changé."""
    path = TARGET_DIR / "duration.py"
    need(path.is_file(), f"duration.py est introuvable dans {TARGET_DIR.name}/.")
    original = parse_file(VERSIONS / "original_duration.py")
    need(
        ast.dump(parse_file(path)) == ast.dump(original),
        "Le code de duration.py a changé. Dans cet exercice, tu modifies seulement ses "
        "docstrings : remets les autres lignes comme au départ. Le bug connu reste en place.",
    )


def check_places():
    """Vérifie que les tests d'Issouf sont dans tests/, entiers et une seule fois."""
    left = [*TARGET_DIR.glob("test_*.py"), *TARGET_DIR.glob("*_test.py")]
    folder = TARGET_DIR / "tests"
    need(
        not left,
        f"{left[0].name if left else ''} est encore à côté de duration.py. "
        f"Déplace-le dans un dossier tests/, à créer dans {TARGET_DIR.name}/.",
    )
    found = {}
    for path in sorted([*folder.rglob("test_*.py"), *folder.rglob("*_test.py")]):
        found |= test_bodies(path)
    need(
        found,
        f"Aucun test dans {TARGET_DIR.name}/tests/. Range test_duration.py dans ce dossier.",
    )
    original = test_bodies(VERSIONS / "original_tests.py")
    for name in GIVEN_TESTS:
        need(
            name in found,
            f"{name} a disparu de tests/. Garde les quatre tests d'Issouf et leurs noms.",
        )
        need(
            found[name] == original[name],
            f"Le contenu de {name} a changé. Ajoute des marqueurs au-dessus du test, "
            "mais laisse les lignes du test comme au départ.",
        )


# ---------------------------------------------------------------- lancer pytest


def launch(work_dir, options, replacements=None):
    """Lance pytest sur une copie de son projet.

    Renvoie {nom du test: (état, message)} et le texte affiché.
    """
    results, code, output = run_learner_tests(
        work_dir, TARGET_DIR, options, replacements
    )
    need(code != -1, f"Le lancement de tes tests a été {output}")
    need_readable_settings(code, output)
    states = {}
    if results:
        for case in ET.parse(work_dir / "report.xml").getroot().iter("testcase"):
            state, message = "passed", ""
            for tag in ("skipped", "failure", "error"):
                problem = case.find(tag)
                if problem is not None:
                    state, message = tag, problem.get("message") or ""
                    if problem.get("type") == "pytest.xfail":
                        state = "xfail"
            states[case.get("name").split("[")[0]] = (state, message)
    return states, output


def need_readable_settings(code, output):
    """S'arrête si pytest refuse le fichier de réglages."""
    for line in output.splitlines():
        wrong_type = re.search(r"TypeError: .*(config option .*)", line)
        if wrong_type or (code == 4 and line.startswith("ERROR: ")):
            detail = wrong_type[1] if wrong_type else line.removeprefix("ERROR: ")
            detail = re.sub(r"^\S*/", "", detail)
            raise SettingsProblem(
                f"pytest refuse ton fichier de réglages : {detail}. "
                "Compare-le avec l'exemple de la leçon 2.5 : crochets, guillemets, « true » "
                "sans majuscule."
            )


def main_error(output):
    """Renvoie la ligne la plus utile quand pytest n'a pas pu lancer les tests."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    errors = [line[1:].strip() for line in lines if line.startswith("E ")]
    return (errors or lines or ["aucun test trouvé"])[-1]


def launch_all(folder, jobs):
    """Fait plusieurs lancements en même temps, trois au plus."""
    with ThreadPoolExecutor(max_workers=3) as pool:
        waiting = {
            name: pool.submit(launch, folder / name, *arguments)
            for name, arguments in jobs.items()
        }
        return {name: job.result() for name, job in waiting.items()}


# ---------------------------------------------------------------- juger chaque étape


def check_examples(normal, broken):
    """Juge les exemples des docstrings, sur son code puis sur un code qui répond faux."""
    states, output = normal
    if not states or "error" in {state for state, _ in states.values()}:
        need(
            "lacks blank after" not in output and "inconsistent" not in output,
            "doctest ne peut pas lire un exemple de duration.py. Mets un espace après >>> "
            "et aligne la réponse sous les chevrons.",
        )
    for function in FUNCTIONS:
        state, message = states.get(f"duration.{function}", ("absent", ""))
        need(
            state != "absent",
            f"La docstring de {function} n'a pas d'exemple que doctest reconnaît. "
            "Écris l'appel après >>> et un espace, et la réponse sur la ligne du dessous.",
        )
        need(
            state != "skipped",
            f"L'exemple de {function} est sauté : doctest ne le vérifie pas. Enlève SKIP.",
        )
        need(
            "Expected nothing" not in message,
            f"Un exemple de {function} n'a pas de réponse. Écris-la sous la ligne >>>, "
            "exactement comme Python l'affiche.",
        )
        need(
            state == "passed",
            f"Un exemple de {function} échoue. Lance « python -m doctest duration.py », "
            "compare Expected et Got, puis relis la règle de la radio pour savoir qui a raison.",
        )
        need(
            broken[0].get(f"duration.{function}", ("", ""))[0] == "failure",
            f"L'exemple de {function} réussit même quand la fonction répond faux : il ne montre "
            "pas sa réponse. Appelle la fonction après >>> et écris le résultat en dessous.",
        )


def check_slow(full, quick):
    """Juge le marqueur slow : déclaré, posé sur le bon test, et sur lui seul."""
    states, output = full
    unknown = re.search(r"'([^']+)' not found in `markers`", output)
    if unknown:
        misplaced = (TARGET_DIR / "tests" / "pytest.toml").is_file()
        raise Problem(
            f"pytest ne connaît pas le marqueur « {unknown[1]} ». "
            + (
                "Ton pytest.toml est dans tests/ : place-le à côté de duration.py."
                if misplaced
                else "Déclare-le dans un fichier pytest.toml placé à côté de duration.py. "
                "Si c'est fait, vérifie l'orthographe et la ligne [pytest]."
            )
        )
    need(
        any(name in states for name in GIVEN_TESTS),
        f"pytest ne peut pas lancer tes tests : {main_error(output)}. "
        f"Lance « python -m pytest » dans {TARGET_DIR.name}/ et lis les lignes E.",
    )
    need(
        SLOW_TEST in states,
        "Sans option, pytest doit lancer tous les tests, même le test lent. "
        "Enlève de pytest.toml le réglage qui l'écarte toujours.",
    )
    chosen = quick[0]
    need(
        SLOW_TEST not in chosen,
        'Avec -m "not slow", le test le plus long tourne encore. Cherche-le avec '
        "--durations=5, puis pose le marqueur slow juste au-dessus de lui.",
    )
    for name in [*QUICK_TESTS, BUG_TEST]:
        need(
            name in chosen,
            f'Avec -m "not slow", {name} est écarté aussi, alors qu\'il est rapide. '
            "Pose le marqueur slow seulement sur le test le plus long.",
        )


def check_known_bug(full):
    """Juge le marqueur du bug connu, et vérifie que rien d'autre n'est caché."""
    states, output = full
    state, message = states.get(BUG_TEST, ("absent", ""))
    first_line = (message.splitlines() or [""])[0]
    need(
        state != "skipped",
        f"{BUG_TEST} est sauté : il ne tourne plus, donc il ne dira jamais que le bug est "
        "réparé. Choisis le marqueur qui lance le test et attend un échec.",
    )
    need(
        "Error evaluating" not in message,
        f"pytest prend ta raison pour une condition, au-dessus de {BUG_TEST}. "
        "Écris reason= devant le texte.",
    )
    need(
        state == "xfail",
        f"{BUG_TEST} doit être un échec attendu (lettre x). Obtenu : "
        f"{first_line or 'un test réussi'}. Pose le marqueur du bug connu au-dessus de lui. "
        "S'il y est déjà, relis ce que tu as écrit entre ses parenthèses.",
    )
    need(
        len(re.findall(r"\w+", first_line)) >= 2,
        f"{BUG_TEST} n'a pas de raison lisible. Écris en quelques mots, dans reason, "
        "ce que le programme refuse.",
    )
    for name, (other, detail) in states.items():
        if name == BUG_TEST or other == "passed":
            continue
        raise Problem(
            f"{name} doit réussir normalement, sans être sauté ni attendu en échec. "
            f"Obtenu : {(detail.splitlines() or [other])[0]}"
        )
    hidden = re.search(r"^XPASS .*::(\w+)", output, flags=re.MULTILINE)
    need(
        not hidden,
        f"{hidden[1] if hidden else ''} réussit : il n'a pas de bug connu. "
        "Enlève son marqueur d'échec attendu.",
    )


def check_warned(repaired):
    """Vérifie qu'une réparation du bug se voit : le test marqué doit devenir rouge."""
    state, message = repaired[0].get(BUG_TEST, ("absent", ""))
    need(
        state != "xfail",
        f"Le contrôle a réparé le bug dans une copie, et {BUG_TEST} reste un échec attendu. "
        "Le marqueur doit laisser le test tourner : enlève run=False.",
    )
    need(
        state == "failure" and "XPASS(strict)" in message,
        f"Le contrôle a réparé le bug dans une copie, et {BUG_TEST} ne prévient personne : "
        "rien n'est rouge. Rends ton échec attendu strict (leçon 2.5).",
    )


@pytest.fixture(scope="session")
def review(tmp_path_factory):
    """Suit les étapes dans l'ordre. Renvoie (étape à revoir, message)."""
    folder = tmp_path_factory.mktemp("radio")
    step = EXAMPLES
    try:
        check_code()
        # Son code, suivi de quelques lignes qui rendent fausses toutes les réponses.
        broken = folder / "broken_duration.py"
        broken.write_text(
            (TARGET_DIR / "duration.py").read_text(encoding="utf-8") + WRONG_ANSWERS,
            encoding="utf-8",
        )
        examples = ["duration.py", "--doctest-modules"]
        runs = launch_all(
            folder,
            {
                "normal": (examples,),
                "broken": (examples, {"duration.py": broken}),
            },
        )
        check_examples(runs["normal"], runs["broken"])
        step = TIDY
        check_places()
        step = SLOW
        # Le point désigne tout le projet : un réglage testpaths ne cache alors rien.
        everything = [".", "--strict-markers", "-ra"]
        repaired = {"duration.py": VERSIONS / "repaired.py"}
        runs = launch_all(
            folder,
            {
                "full": ([*everything, "--doctest-modules"],),
                "quick": ([*everything, "-m", "not slow"],),
                "repaired": (everything, repaired),
            },
        )
        check_slow(runs["full"], runs["quick"])
        step = KNOWN_BUG
        check_known_bug(runs["full"])
        step = WARNED
        check_warned(runs["repaired"])
    except SettingsProblem as problem:
        return EXAMPLES, str(problem)
    except Problem as problem:
        return step, f"Étape {step} : {problem}"
    return None, ""


def stop_if_not_reached(review, step):
    """Échoue si le contrôle s'est arrêté à cette étape ou avant."""
    __tracebackhide__ = True
    stopped, message = review
    if stopped is not None and stopped <= step:
        raise AssertionError(message)


def test_etape_1_les_exemples_sont_justes(review):
    stop_if_not_reached(review, EXAMPLES)


def test_etape_2_les_tests_sont_ranges(review):
    stop_if_not_reached(review, TIDY)


def test_etape_3_le_test_lent_est_marque(review):
    stop_if_not_reached(review, SLOW)


def test_etape_4_le_bug_connu_est_marque(review):
    stop_if_not_reached(review, KNOWN_BUG)


def test_etape_5_la_reparation_se_verra(review):
    stop_if_not_reached(review, WARNED)
