"""Juge le journal écrit par le programme de nuit, et les réponses de findings.py.

Le code tourne dans un Python à part (observer.py), avec d'autres relevés que ceux de
l'énoncé. On regarde les niveaux et ce qui est noté, jamais le texte exact.
"""

import ast
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent / os.environ.get("CHECK_TARGET", "starter")

# réservoir, niveau, téléphone, code : tout est inventé
ROWS = [
    ("K-310", "55", "00004127", "7391"),
    ("K-320", "0", "00005238", "7482"),
    ("K-330", "vide", "00006349", "7573"),
    ("K-340", "20", "00004916", "7664"),
    ("K-350", "19", "00008572", "7755"),
    ("K-360", "101", "00009683", "7846"),
    ("K-370", "100", "00002794", "7937"),
    ("K-380", "-1", "00003815", "8028"),
]
LOW = {"K-320", "K-350"}
UNREADABLE = {"K-330", "K-360", "K-380"}
# (45 + 100 + 80 + 81 + 0) % à remplir, 2 m3 pour 1 %
TOTAL = 612

ANSWERS = {
    "PUMP_TO_WATCH": ("P-1", "Quel niveau de log dit « ça marche encore, mais… » ?"),
    "PUMP_NOT_READ": ("P-4", "Quel niveau de log dit qu'une tâche a échoué ?"),
    "TEXT_RECEIVED": ("douze", "Lis la dernière ligne du traceback."),
}


def fail_if(condition, message):
    """Échoue avec le message seul, sans détail technique."""
    __tracebackhide__ = True
    if condition:
        raise AssertionError(message)


def observe(work_dir, mode, with_readings=True):
    """Copie le code, le lance, et renvoie ce qui a été observé."""
    shutil.copytree(
        TARGET_DIR,
        work_dir,
        ignore=shutil.ignore_patterns("__pycache__", "*.log", "readings.csv", ".*"),
    )
    if with_readings:
        lines = ["tank,level,phone,code", *(",".join(row) for row in ROWS)]
        text = "\n".join(lines) + "\n"
        (work_dir / "readings.csv").write_text(text, encoding="utf-8")
    report = work_dir / "observed.json"
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    try:
        done = subprocess.run(
            [sys.executable, HERE / "observer.py", mode, work_dir, report],
            cwd=work_dir,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=20,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return {
            "problem": "Ton programme n'a pas fini en 20 s. Ferme les autres programmes et "
            "relance. Si le message revient, cherche une boucle sans fin."
        }
    if not report.exists():
        last = (done.stderr.strip().splitlines() or ["aucun détail"])[-1]
        return {"problem": f"Ton code n'a pas pu être lancé : {last}"}
    seen = json.loads(report.read_text("utf-8"))
    seen["stdout"] = done.stdout
    log_file = work_dir / "night.log"
    seen["log"] = (
        log_file.read_text("utf-8", errors="replace") if log_file.exists() else None
    )
    seen["problem"] = problem_in(seen)
    return seen


def problem_in(seen):
    """Renvoie le premier problème qui empêche de juger le reste, ou None."""
    if (TARGET_DIR / "logging.py").exists():
        return (
            "Un fichier de ton dossier s'appelle logging.py : Python l'importe à la place "
            "du vrai module. Renomme-le."
        )
    if seen["crash"] and seen["crash_type"] == "ValueError":
        return (
            f"Le calcul s'arrête au premier relevé illisible ({seen['crash']}). "
            "Attrape cette erreur dans la boucle de plan_pumping, puis passe au suivant."
        )
    if seen["crash"] and seen["crash_type"] != "FileNotFoundError":
        return (
            f"Ton code s'arrête sur une erreur : {seen['crash']}. "
            "Lance « python night_run.py » dans starter/ et lis le traceback."
        )
    broken = [record for record in seen["records"] if record["broken"]]
    if broken:
        return (
            f"Le message « {broken[0]['message']} » ne peut pas être assemblé. "
            "Compte les %s : il en faut un par valeur (et %% pour écrire le signe %)."
        )
    return None


@pytest.fixture(scope="session")
def function_run(tmp_path_factory):
    """plan_pumping appelée seule, avec tous les niveaux visibles."""
    return observe(tmp_path_factory.mktemp("fonction") / "work", "function")


@pytest.fixture(scope="session")
def program_run(tmp_path_factory):
    """night_run.py lancé comme la nuit."""
    return observe(tmp_path_factory.mktemp("programme") / "work", "program")


@pytest.fixture(scope="session")
def missing_run(tmp_path_factory):
    """night_run.py lancé sans le fichier des relevés."""
    work_dir = tmp_path_factory.mktemp("absent") / "work"
    return observe(work_dir, "program", with_readings=False)


@pytest.fixture
def messages(function_run):
    """Messages de pumping.py, quand le calcul va jusqu'au bout."""
    if function_run["problem"]:
        pytest.skip("le calcul doit d'abord aller jusqu'au bout")
    return function_run["records"]


@pytest.fixture
def night(program_run):
    """Le lancement de nuit, quand night.log est bien écrit."""
    if program_run["problem"] or not program_run["log"]:
        pytest.skip("night.log doit d'abord être écrit")
    return program_run


def levels_of(records, tank):
    """Niveaux des messages qui nomment ce réservoir."""
    return {record["level"] for record in records if tank in record["message"]}


def lines_with(log, message):
    """Lignes du fichier qui contiennent le début de ce message, sans lui."""
    start = message.splitlines()[0] if message else ""
    return [line.replace(start, "") for line in log.splitlines() if start in line]


def parse_findings():
    """Lit findings.py sans l'exécuter, ou échoue avec un message clair."""
    __tracebackhide__ = True
    try:
        return ast.parse((TARGET_DIR / "findings.py").read_text("utf-8"))
    except (OSError, SyntaxError) as error:
        raise AssertionError(f"findings.py ne peut pas être lu : {error}") from None


@pytest.mark.parametrize("name", ANSWERS)
def test_ancien_journal(name):
    tree = parse_findings()
    values = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
            values.update({ast.unparse(t): node.value.value for t in node.targets})
    fail_if(
        values.get(name) is None,
        f"{name} n'est pas rempli dans findings.py. Cherche la réponse dans old_night.txt.",
    )
    expected, hint = ANSWERS[name]
    given = str(values[name]).strip().strip("'\"").upper()
    fail_if(
        given != expected.upper(),
        f"{name} vaut {values[name]!r} : ce n'est pas ce que dit le journal. {hint} "
        "Vérifie aussi la date : il y a deux nuits dans le fichier.",
    )


def test_le_calcul_continue(function_run):
    fail_if(function_run["problem"], function_run["problem"])
    fail_if(
        function_run["total"] != TOTAL,
        f"plan_pumping doit renvoyer {TOTAL} m3 pour nos relevés, obtenu : "
        f"{function_run['total']}. Seuls les relevés illisibles sont laissés de côté, "
        "et les règles du calcul ne changent pas.",
    )


def test_logger_du_module(function_run, messages):
    fail_if(
        not messages,
        "plan_pumping n'écrit aucun message de log. Remplace ses print, avec un logger "
        "créé en haut de pumping.py.",
    )
    fail_if(
        any(record["name"] == "root" for record in messages),
        "pumping.py écrit sans logger à lui. Crée-le avec logging.getLogger(__name__), "
        "puis écris logger.… et jamais logging.… pour un message.",
    )
    fail_if(
        function_run["module_configures"],
        "pumping.py règle la sortie des logs. Fais ce réglage une seule fois, dans "
        "night_run.py.",
    )


def test_releve_recu(messages):
    for tank, *_ in ROWS:
        fail_if(
            "DEBUG" not in levels_of(messages, tank),
            f"Aucun message DEBUG ne nomme le réservoir {tank}. Chaque relevé reçu laisse "
            "ce détail, même s'il est illisible ensuite.",
        )
        extra = levels_of(messages, tank) - {"DEBUG"}
        fail_if(
            extra and tank not in LOW | UNREADABLE,
            f"Le relevé de {tank} est normal (LOW_LEVEL est la limite), mais il laisse un "
            f"message {', '.join(sorted(extra))}. Relis le tableau de l'énoncé.",
        )


def test_niveau_bas(messages):
    for tank in sorted(LOW):
        levels = levels_of(messages, tank) - {"DEBUG"}
        fail_if(
            levels != {"WARNING"},
            f"{tank} est presque vide, mais le pompage continue. Il faut un message d'un "
            f"seul niveau, qui nomme {tank}. "
            f"Obtenu : {', '.join(sorted(levels)) or 'aucun message'}. "
            "Une tâche a-t-elle échoué ? Quelqu'un doit-il s'en occuper ?",
        )


def test_releve_illisible(messages):
    for tank in sorted(UNREADABLE):
        levels = levels_of(messages, tank) - {"DEBUG"}
        fail_if(
            levels != {"ERROR"},
            f"Le relevé de {tank} n'a pas pu être traité. Il faut un message d'un seul "
            f"niveau, qui nomme {tank}. "
            f"Obtenu : {', '.join(sorted(levels)) or 'aucun message'}. "
            "Une tâche a-t-elle échoué ? Le programme peut-il continuer ?",
        )
        fail_if(
            not any(
                record["traceback"]
                for record in messages
                if record["level"] == "ERROR" and tank in record["message"]
            ),
            f"L'erreur de {tank} est notée sans son traceback : on ne sait pas pourquoi. "
            "Quelle méthode du logger l'ajoute, dans un except ?",
        )


def test_donnees_privees(function_run, messages):
    if not messages:
        pytest.skip("il faut d'abord des messages de log")
    written = "\n".join(f"{r['message']}\n{r['error']}" for r in messages)
    # Les chemins d'un traceback contiennent des nombres sans rapport avec les relevés.
    written = re.sub(r'File "[^\n]*', "", written)
    for place, text in {
        "un message de log": written,
        "un print de pumping.py": function_run["stdout"],
    }.items():
        for tank, _, phone, code in ROWS:
            # Quatre chiffres de suite, c'est déjà trop pour un numéro masqué.
            parts = [phone[i : i + 4] for i in range(len(phone) - 3)]
            fail_if(
                any(part in text for part in parts),
                f"Le téléphone du gardien de {tank} se lit dans {place}. Écris seulement "
                "ce qui sert : le réservoir et son niveau.",
            )
            fail_if(
                code in text,
                f"Le code du gardien de {tank} se lit dans {place}, même si c'est "
                "seulement en DEBUG. N'écris jamais tout le dictionnaire.",
            )
    fail_if(
        function_run["stdout"].strip(),
        "Il reste un print dans pumping.py : personne ne lit l'écran la nuit. "
        "Remplace-le par un log.",
    )


def test_fichier_de_log(program_run):
    fail_if(program_run["problem"], program_run["problem"])
    fail_if(
        program_run["config_calls"] > 1,
        "logging est réglé plusieurs fois : seul le premier réglage compte. Garde un seul "
        "basicConfig, dans night_run.py, et n'écris jamais logging.info(…).",
    )
    fail_if(
        program_run["log"] is None,
        "night_run.py ne crée pas night.log. Règle la sortie avec logging.basicConfig, "
        "avant le premier message, et vérifie le nom du fichier.",
    )
    fail_if(
        not program_run["log"].strip(),
        "night.log est créé, mais il reste vide. Vérifie le seuil, et que des messages "
        "partent après le réglage.",
    )


def test_seuil_et_format(night):
    for record in night["records"]:
        lines = lines_with(night["log"], record["message"])
        if record["level"] == "DEBUG":
            fail_if(
                lines,
                "night.log contient des messages DEBUG. La nuit, le fichier commence au "
                "niveau INFO : vérifie level dans basicConfig.",
            )
            continue
        fail_if(
            not lines,
            f"Un message {record['level']} n'arrive pas dans night.log : "
            f"« {record['message']} ». Vérifie le seuil.",
        )
        fail_if(
            not any(re.search(r"\d{1,2} ?[:hH] ?\d{2}", line) for line in lines),
            "Une ligne de night.log ne dit pas l'heure. Complète format dans basicConfig.",
        )
        fail_if(
            not any(record["level"] in line for line in lines),
            "Une ligne de night.log ne dit pas son niveau. Complète format dans "
            "basicConfig.",
        )
        fail_if(
            not any(record["name"] in line for line in lines),
            "Une ligne de night.log ne dit pas quel logger l'a écrite. Complète format "
            "dans basicConfig.",
        )


def test_debut_et_fin(night):
    own = [record for record in night["records"] if record["level"] != "DEBUG"]
    first, last = own[0], own[-1]
    fail_if(
        first["level"] != "INFO" or "K-" in first["message"],
        "Le premier message de la nuit doit annoncer le début, au niveau d'une étape "
        f"normale. Obtenu : {first['level']}, « {first['message']} ».",
    )
    fail_if(
        last["level"] != "INFO" or str(TOTAL) not in last["message"],
        "Le dernier message de la nuit doit annoncer la fin et le total, au niveau d'une "
        f"étape normale. Obtenu : {last['level']}, « {last['message']} ».",
    )


def test_releves_introuvables(missing_run, night):
    fail_if(missing_run["problem"], missing_run["problem"])
    records = [r for r in missing_run["records"] if r["level"] != "DEBUG"]
    levels = [record["level"] for record in records]
    fail_if(
        "CRITICAL" not in levels,
        "Sans readings.csv, le programme ne peut rien faire, et night.log doit le dire au "
        f"niveau le plus grave. Obtenu : {', '.join(levels) or 'aucun message'}. "
        "Attrape FileNotFoundError dans night_run.py.",
    )
    fail_if(
        levels[-1] != "CRITICAL",
        "Sans readings.csv, le programme écrit encore un message après l'erreur. Il doit "
        "s'arrêter là, sans annoncer une fin normale.",
    )
    fail_if(
        levels[0] != "INFO",
        "Sans readings.csv, night.log doit quand même commencer par le début du "
        "traitement. Écris ce message avant de lire le fichier.",
    )
    fail_if(
        not lines_with(missing_run["log"] or "", records[-1]["message"]),
        "Sans readings.csv, le message le plus grave n'arrive pas dans night.log. "
        "Règle la sortie avant de lire les relevés.",
    )
