"""Lance les tests écrits par l'apprenante contre une version donnée du code.

Copié tel quel dans tests/ de chaque exercice du chapitre (module sans test : pytest ne le collecte pas).
"""

import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

TIME_LIMIT = 20


def run_learner_tests(work_dir, target_dir, test_files, replacements=None):
    """Copie le dossier de l'apprenante, remplace des fichiers, lance ses tests.

    Renvoie (résultats, code de sortie, texte affiché). Les résultats associent chaque test
    (« test_fees.py::test_minimum ») à « passed », « failed », « error » ou « skipped ».
    """
    work_dir = Path(work_dir).resolve()
    shutil.copytree(
        target_dir,
        work_dir,
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"),
    )
    for name, source in (replacements or {}).items():
        shutil.copyfile(source, work_dir / name)
    report = work_dir / "report.xml"
    command = [
        sys.executable,
        "-m",
        "pytest",
        *test_files,
        "-q",
        "--color=no",
        "--tb=short",
        "-p",
        "no:cacheprovider",
        "-o",
        "junit_family=xunit1",
        f"--rootdir={work_dir}",
        f"--confcutdir={work_dir}",
        f"--junitxml={report}",
    ]
    env = dict(
        os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8", COLUMNS="80"
    )
    env.pop("PYTEST_ADDOPTS", None)
    env.pop("PYTEST_CURRENT_TEST", None)
    try:
        done = subprocess.run(
            command,
            cwd=work_dir,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIME_LIMIT,
            check=False,
        )
    except subprocess.TimeoutExpired:
        message = (
            f"arrêté après {TIME_LIMIT} secondes : ton PC est peut-être trop chargé "
            "(ferme les autres programmes et relance), ou une boucle ne finit pas."
        )
        return {}, -1, message
    results = {}
    if report.exists():
        for case in ET.parse(report).getroot().iter("testcase"):
            status = "passed"
            for tag, name in (
                ("skipped", "skipped"),
                ("error", "error"),
                ("failure", "failed"),
            ):
                if case.find(tag) is not None:
                    status = name
            results[f"{case.get('file', '?')}::{case.get('name')}"] = status
    return results, done.returncode, done.stdout + done.stderr
