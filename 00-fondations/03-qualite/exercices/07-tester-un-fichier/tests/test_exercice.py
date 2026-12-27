"""Juge les tests écrits dans test_readings.py.

Ils tournent sur la version juste de readings.py, puis sur trois versions fausses.
Chaque test est jugé à part. On note aussi les chemins qu'il donne aux fonctions.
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
TEST_FILE = "test_readings.py"

BOTH_STREAMS = "Vérifie les deux textes, .out et .err : l'un des deux doit être vide."

# Pour chaque test : ce que fait chaque version fausse, et une piste.
WATCHED = {
    "test_read_readings": {
        "wrong_place": "le dernier relevé est oublié. Compare toute la liste renvoyée.",
        "wrong_value": "le compteur reste un texte. Compare-le avec un nombre, sans guillemets.",
        "wrong_text": "les accents sont abîmés. Mets un nom avec un accent dans ton fichier, "
        "et compare-le aussi.",
    },
    "test_unreadable_meter": {
        "wrong_place": "le relevé illisible est sauté sans erreur. Écris un seul défaut dans "
        "ton fichier, le compteur, et utilise pytest.raises.",
        "wrong_value": "le compteur illisible est accepté. Utilise pytest.raises.",
    },
    "test_write_report": {
        "wrong_place": "l'eau pompée est fausse. Relis le fichier et vérifie aussi cette ligne.",
        "wrong_value": "le nombre de relevés est faux. Relis le fichier et vérifie aussi "
        "cette ligne.",
        "wrong_text": "le bilan est vide. Relis le contenu du fichier avec read_text.",
    },
    "test_normal_volume": {
        "wrong_place": f"le message part sur la sortie d'erreur. {BOTH_STREAMS}",
        "wrong_value": "le volume affiché est faux. Cherche un texte qui contient le nombre.",
        "wrong_text": f"le message part aussi sur la sortie d'erreur. {BOTH_STREAMS}",
    },
    "test_alert": {
        "wrong_place": f"l'alerte part sur la sortie normale. {BOTH_STREAMS}",
        "wrong_value": "le volume affiché est faux. Cherche un texte qui contient le nombre.",
        "wrong_text": f"l'alerte part aussi sur la sortie normale. {BOTH_STREAMS}",
    },
}
WRONG_VERSIONS = ["wrong_place", "wrong_value", "wrong_text"]


def run_version(work_dir, replacements):
    """Lance ses tests avec ces fichiers.

    Renvoie {test: état}, {test: première ligne de l'erreur} et le texte affiché.
    """
    results, code, output = run_learner_tests(
        work_dir, TARGET_DIR, [TEST_FILE], replacements
    )
    if code == -1:
        raise AssertionError(f"Le lancement de tes tests a été {output}")
    states, errors = {}, {}
    for test_id, state in results.items():
        # Un test paramétré compte comme un seul test : un cas en échec suffit.
        name = test_id.split("::")[-1].split("[")[0]
        if states.get(name, "passed") == "passed":
            states[name] = state
    if (work_dir / "report.xml").exists():
        for case in ET.parse(work_dir / "report.xml").getroot().iter("testcase"):
            for problem in [*case.findall("failure"), *case.findall("error")]:
                lines = problem.get("message", "").splitlines() or ["erreur"]
                errors.setdefault(case.get("name").split("[")[0], lines[0])
    return states, errors, output


def collection_problem(output):
    """Résume pourquoi pytest n'a pas pu lancer ses tests."""
    errors = [line[1:].strip() for line in output.splitlines() if line[:2] == "E "]
    for line in errors:
        if line.startswith("fixture '"):
            return line
    return errors[-1].split(" (/")[0] if errors else "aucun test trouvé"


def code_is_unchanged():
    """Compare readings.py au fichier de départ, sans les commentaires ni les espaces."""
    expected = ast.dump(ast.parse((VERSIONS / "correct.py").read_text("utf-8")))
    try:
        code = (TARGET_DIR / "readings.py").read_text("utf-8")
        return ast.dump(ast.parse(code)) == expected
    except (OSError, SyntaxError):
        return False


def path_outside(work_dir, temp_root):
    """Renvoie (test, chemin) pour le premier chemin qui n'est pas dans tmp_path."""
    notes = work_dir / "paths.txt"
    if not notes.exists():
        return None
    for line in notes.read_text(encoding="utf-8").splitlines():
        test_id, given, full = line.split("\t")
        if not Path(full).is_relative_to(temp_root.resolve()):
            return test_id.split("::")[-1], given
    return None


def problem_on_correct_code(work_dir, temp_root):
    """Renvoie un message si ses tests manquent, écrivent ailleurs ou échouent à tort."""
    states, errors, output = run_version(
        work_dir,
        {
            "readings.py": VERSIONS / "spy.py",
            "real_readings.py": VERSIONS / "correct.py",
        },
    )
    todo = [name for name, text in errors.items() if "NotImplementedError" in text]
    if todo:
        return f"Il te reste {len(todo)} test(s) à écrire dans {TEST_FILE} : {', '.join(todo)}."
    if not states or "error" in states.values():
        return (
            f"pytest ne peut pas lancer {TEST_FILE} : {collection_problem(output)}. "
            "Lance « python -m pytest » dans starter/ et lis les lignes E."
        )
    missing = [name for name in WATCHED if name not in states]
    if missing:
        return f"{missing[0]} a disparu de {TEST_FILE}. Remets ce nom exact."
    outside = path_outside(work_dir, temp_root)
    if outside:
        return (
            f"{outside[0]} travaille hors de tmp_path, avec le chemin « {outside[1]} ». "
            'Un vrai fichier pourrait être écrasé. Construis ce chemin avec tmp_path / "…".'
        )
    for name in WATCHED:
        if name in errors:
            if errors[name].startswith("NameError"):
                return (
                    f"{name} utilise un nom inconnu : {errors[name]}. Vérifie tes imports, "
                    "et la fixture à écrire entre les parenthèses du test."
                )
            return (
                f"{name} doit réussir, car readings.py est juste. Obtenu : {errors[name]}. "
                "Lance « python -m pytest » dans starter/ et lis le rapport."
            )
        if states[name] != "passed":
            return f"{name} n'a pas vraiment tourné : il a été sauté."
    return None


@pytest.fixture(scope="session")
def temp_root(tmp_path_factory):
    """Dossier où les pytest lancés ici rangent leurs tmp_path, loin de ceux d'Awa."""
    root = tmp_path_factory.mktemp("temp")
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("PYTEST_DEBUG_TEMPROOT", str(root))
        yield root


@pytest.fixture(scope="session")
def first_problem(tmp_path_factory, temp_root):
    """Premier problème trouvé avant les versions fausses, ou None."""
    if not code_is_unchanged():
        return (
            "readings.py a changé : ce sont les tests qu'on te demande d'écrire. "
            "Remets ce fichier comme au départ."
        )
    if not (TARGET_DIR / TEST_FILE).is_file():
        return f"{TEST_FILE} est introuvable dans {TARGET_DIR.name}/. Garde ce nom."
    try:
        return problem_on_correct_code(tmp_path_factory.mktemp("juste"), temp_root)
    except AssertionError as error:
        return str(error)


@pytest.fixture(scope="session")
def wrong_runs(first_problem, tmp_path_factory, temp_root):
    """État de ses tests sur chaque version fausse, lancées toutes les trois ensemble."""
    if first_problem:
        return {}
    work_dir = tmp_path_factory.mktemp("fausses")

    def run(version):
        try:
            replacements = {"readings.py": VERSIONS / f"{version}.py"}
            return run_version(work_dir / version, replacements)
        except AssertionError as error:
            return {}, {}, str(error)

    with ThreadPoolExecutor(max_workers=3) as pool:
        return dict(zip(WRONG_VERSIONS, pool.map(run, WRONG_VERSIONS)))


# « raise AssertionError » au lieu de « assert » : pytest n'ajoute alors aucun détail
# technique au message.


def stop_if_not_ready(first_problem):
    """Donne un seul message tant que ses tests ne sont pas prêts."""
    if first_problem:
        raise AssertionError(first_problem)


def test_tes_tests_reussissent_sur_un_code_juste(first_problem):
    stop_if_not_ready(first_problem)


@pytest.mark.parametrize("name", WATCHED)
def test_repere_un_code_faux(first_problem, wrong_runs, name):
    stop_if_not_ready(first_problem)
    for version, behaviour in WATCHED[name].items():
        states, _, output = wrong_runs[version]
        if name not in states:
            detail = output if not states else "test introuvable"
            raise AssertionError(
                f"{name} n'a pas pu être lancé sur une version fausse : "
                f"{detail.strip().splitlines()[-1]}"
            )
        if states[name] == "passed":
            raise AssertionError(f"{name} reste vert alors que {behaviour}")
