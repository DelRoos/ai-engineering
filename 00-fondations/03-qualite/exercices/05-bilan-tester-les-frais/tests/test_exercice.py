"""Tests de l'exercice « Bilan : tester les frais ».

Ils jugent deux choses : les tests écrits par l'apprenante, puis sa correction de fees.py.
Ses tests tournent deux fois : sur un code juste, puis sur un code où tout est faux.
"""

import importlib.util
import os
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from lancer_tests import run_learner_tests

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent / os.environ.get("CHECK_TARGET", "starter")
VERSIONS = HERE / "versions"
TEST_FILE = "test_fees.py"

# Cas demandés par l'énoncé : montants qui conviennent, puis description pour le message.
NEEDED_CASES = {
    "forfait": (range(1_001, 10_000), "un montant ordinaire au forfait"),
    "pourcentage": (range(10_002, 199_934), "un montant ordinaire à 1,5 %"),
    "plafond": (range(200_001, 400_000), "un montant ordinaire où le plafond joue"),
    "premier-accepte": ([1_000], "le plus petit montant accepté"),
    "dernier-forfait": ([10_000], "le dernier montant au forfait"),
    "premier-pourcentage": ([10_001], "le premier montant à 1,5 %"),
    "dernier-accepte": ([400_000], "le plus grand montant accepté"),
    "refus-trop-petit": ([999], "le montant refusé juste avant le plus petit accepté"),
    "refus-trop-grand": ([400_001], "le montant refusé juste après le plus grand"),
}

# Frais calculés à la main avec la règle. En commentaire : 1,5 % avant l'arrondi.
FLAT_FEES = {1_000: 100, 4_700: 100, 9_999: 100, 10_000: 100}
RATE_FEES = {
    10_001: 151,  # 150,015
    10_066: 151,  # 150,99
    10_067: 152,  # 151,005
    18_000: 270,  # 270 tout juste
    33_333: 500,  # 499,995
    64_200: 963,  # 963 tout juste
    199_933: 2_999,  # 2 998,995
}
CAPPED_FEES = {199_934: 3_000, 200_000: 3_000, 200_001: 3_000, 275_500: 3_000}
CAPPED_FEES |= {400_000: 3_000}
REFUSED_AMOUNTS = [999, 400_001, 0, -5_000, 650_000]


def spaced(amount):
    """Écrit un nombre à la française : 10 000."""
    return f"{amount:,}".replace(",", " ")


# ---------------------------------------------------------------- les tests de l'apprenante


def run_version(work_dir, version):
    """Lance ses tests sur une version de fees.py.

    Renvoie {test: résultat}, {test: raison de l'échec}, {test: montants demandés},
    et le texte affiché.
    """
    replacements = {
        "fees.py": VERSIONS / "spy.py",
        "real_fees.py": VERSIONS / f"{version}.py",
    }
    results, code, output = run_learner_tests(
        work_dir, TARGET_DIR, [TEST_FILE], replacements
    )
    if code == -1:
        raise AssertionError(f"Le lancement de tes tests a été {output}")
    statuses = {name.split("::", 1)[-1]: status for name, status in results.items()}
    reasons, amounts = {}, {}
    if (work_dir / "report.xml").exists():
        for case in ET.parse(work_dir / "report.xml").getroot().iter("testcase"):
            for problem in [*case.findall("failure"), *case.findall("error")]:
                lines = problem.get("message", "").splitlines() or ["erreur"]
                reasons[case.get("name")] = lines[0]
    if (work_dir / "calls.txt").exists():
        for line in (work_dir / "calls.txt").read_text(encoding="utf-8").splitlines():
            amount, test_id = line.split("\t", 1)
            amounts.setdefault(test_id.split("::")[-1], []).append(amount)
    return statuses, reasons, amounts, output


def collection_problem(output):
    """Résume pourquoi pytest n'a pas pu lancer ses tests."""
    if "the number of names" in output:
        return "une ligne de parametrize n'a pas autant de valeurs qu'il y a de noms"
    errors = [line[1:].strip() for line in output.splitlines() if line[:2] == "E "]
    for line in [*errors, *map(str.strip, output.splitlines())]:
        # Les noms du décorateur et ceux des parenthèses du test sont différents.
        if line.startswith("fixture '") or "uses no argument" in line:
            return line
    return errors[-1] if errors else "aucun test trouvé"


def problem_on_correct_code(statuses, reasons, output):
    """Renvoie un message si ses tests manquent ou échouent sur le code juste."""
    todo = [name for name, text in reasons.items() if "NotImplementedError" in text]
    if todo:
        return (
            f"Il te reste {len(todo)} test(s) à écrire dans {TEST_FILE} : {', '.join(todo)}. "
            "On regardera ta correction de fees.py quand tes tests seront écrits."
        )
    if not statuses or "error" in statuses.values():
        detail = collection_problem(output)
        return (
            f"pytest ne peut pas lancer {TEST_FILE} : {detail}. "
            "Lance « python -m pytest » dans starter/ et lis les lignes E. "
            "Si tout marche chez toi, importe seulement compute_fee depuis fees."
        )
    if reasons:
        name, reason = next(iter(reasons.items()))
        if reason.startswith("NameError"):
            return (
                f"{name} utilise un nom inconnu : {reason}. "
                f"Vérifie les imports en haut de {TEST_FILE}, et l'orthographe des noms."
            )
        return (
            f"{name} échoue sur un code juste : {reason}. "
            "Relis la règle et refais ton calcul à la main. "
            "Ne prends jamais le résultat affiché par fees.py."
        )
    skipped = [name for name, status in statuses.items() if status != "passed"]
    if skipped:
        return f"Ces tests n'ont pas vraiment tourné : {', '.join(skipped)}."
    return None


@pytest.fixture(scope="session")
def correct_run(tmp_path_factory):
    """Lance ses tests sur le code juste : (premier problème ou None, montants demandés)."""
    if not (TARGET_DIR / TEST_FILE).is_file():
        return f"{TEST_FILE} est introuvable dans {TARGET_DIR.name}/. Garde ce nom.", {}
    try:
        statuses, reasons, amounts, output = run_version(
            tmp_path_factory.mktemp("correct"), "correct"
        )
    except AssertionError as error:
        return str(error), {}
    return problem_on_correct_code(statuses, reasons, output), amounts


@pytest.fixture(scope="session")
def wrong_run(correct_run, tmp_path_factory):
    """Lance ses tests sur la version où tout est faux.

    Renvoie {test rouge: montant qui l'a fait échouer}.
    """
    if correct_run[0]:
        return {}
    statuses, _, amounts, _ = run_version(tmp_path_factory.mktemp("wrong"), "wrong")
    failed = {
        test.split("::")[-1] for test, status in statuses.items() if status == "failed"
    }
    # Un test s'arrête à son premier échec : le coupable est le dernier montant demandé.
    return {name: calls[-1] for name, calls in amounts.items() if name in failed}


# « raise AssertionError » au lieu de « assert » : pytest n'ajoute alors aucun détail
# technique au message.


def stop_if_not_ready(correct_run):
    """Donne un seul message tant que ses tests manquent ou échouent sur un code juste."""
    if correct_run[0]:
        raise AssertionError(correct_run[0])


def test_tes_tests_reussissent_sur_un_code_juste(correct_run):
    stop_if_not_ready(correct_run)


@pytest.mark.parametrize("case", NEEDED_CASES)
def test_chaque_cas_est_surveille(correct_run, wrong_run, case):
    stop_if_not_ready(correct_run)
    wanted, description = NEEDED_CASES[case]
    texts = {str(amount) for amount in wanted}
    if texts & set(wrong_run.values()):
        return
    # Un test demande-t-il ce montant, sans que ce montant le fasse échouer ?
    users = [name for name, calls in correct_run[1].items() if texts & set(calls)]
    if not users:
        raise AssertionError(
            f"Il manque un cas dans tes tests : {description}. Relis la règle, "
            "ajoute ce montant à ton tableau et calcule le résultat à la main."
        )
    grouped = [name for name in users if name in wrong_run]
    if grouped:
        raise AssertionError(
            f"{grouped[0].split('[')[0]} essaie plusieurs montants à la suite : le premier échec cache "
            "les autres. Donne à chaque montant sa ligne dans le tableau de parametrize."
        )
    raise AssertionError(
        f"{users[0].split('[')[0]} reste vert quand tous les résultats de fees.py sont faux : "
        "il ne vérifie rien. Pour des frais, écris « assert » et compare avec un nombre "
        "calculé par toi, sans formule. Pour un refus, utilise pytest.raises."
    )


# ---------------------------------------------------------------- sa correction de fees.py


def load_compute_fee():
    """Renvoie la fonction compute_fee de son fees.py."""
    try:
        spec = importlib.util.spec_from_file_location(
            "learner_fees", TARGET_DIR / "fees.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.compute_fee
    except Exception as error:  # noqa: BLE001 - toute erreur donne un message clair
        raise AssertionError(
            f"Impossible d'utiliser compute_fee dans fees.py : {type(error).__name__}, "
            f"{error}. Relis ta dernière modification."
        ) from None


def check_fees(expected_fees):
    """Compare ses frais aux frais calculés à la main, et s'arrête à la première erreur."""
    compute_fee = load_compute_fee()
    for amount, expected in expected_fees.items():
        try:
            result = compute_fee(amount)
        except Exception as error:  # noqa: BLE001 - toute erreur donne un message clair
            result = f"l'erreur {type(error).__name__} ({error})"
        if result != expected:
            given = spaced(result) if isinstance(result, int) else result
            raise AssertionError(
                f"fees.py est encore faux : pour {spaced(amount)} FCFA, il donne {given}, "
                f"et la règle donne {spaced(expected)}. Lance tes tests dans starter/, "
                "puis corrige fees.py, pas le résultat attendu."
            )


def test_correction_du_forfait(correct_run):
    stop_if_not_ready(correct_run)
    check_fees(FLAT_FEES)


def test_correction_du_pourcentage(correct_run):
    stop_if_not_ready(correct_run)
    check_fees(RATE_FEES)


def test_correction_du_plafond(correct_run):
    stop_if_not_ready(correct_run)
    check_fees(CAPPED_FEES)


def test_les_refus_marchent_toujours(correct_run):
    stop_if_not_ready(correct_run)
    compute_fee = load_compute_fee()
    for amount in REFUSED_AMOUNTS:
        try:
            result = compute_fee(amount)
        except ValueError:
            continue
        except Exception as error:  # noqa: BLE001 - toute erreur donne un message clair
            result = type(error).__name__
        raise AssertionError(
            f"fees.py doit refuser {spaced(amount)} FCFA avec une ValueError, "
            f"mais il donne {result}. Ce refus marchait dans le fichier de départ."
        )
