"""Solution de référence : programmer le diagnostic d'installation de 0.0.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

import shutil
from collections.abc import Callable
from pathlib import Path


def check_python_version(
    version_info: tuple[int, ...],
    minimum: tuple[int, int] = (3, 11),
) -> bool:
    """Vérifie que la version de Python atteint au moins minimum."""
    if len(version_info) < 2 or len(minimum) < 2:
        raise ValueError("Les tuples de version doivent contenir au moins 2 entiers.")
    for part in (*version_info, *minimum):
        if type(part) is not int or part < 0:
            raise ValueError("Chaque partie de version doit être un entier positif ou nul.")

    return (version_info[0], version_info[1]) >= (minimum[0], minimum[1])


def find_missing_files(root: Path, required_files: list[str]) -> list[str]:
    """Renvoie la liste des fichiers attendus absents dans le dossier root."""
    if not root.is_dir():
        raise FileNotFoundError(f"Dossier introuvable : {root}")

    missing: list[str] = []
    for relative_path in required_files:
        if not (root / relative_path).is_file():
            missing.append(relative_path)
    return missing


def find_missing_tools(
    tools: list[str],
    which_fn: Callable[[str], str | None] = shutil.which,
) -> list[str]:
    """Renvoie la liste des outils absents du terminal selon which_fn."""
    missing: list[str] = []
    for tool in tools:
        cleaned = tool.strip()
        if not cleaned:
            raise ValueError("Le nom d'un outil ne peut pas être vide.")
        if which_fn(cleaned) is None:
            missing.append(cleaned)
    return missing


def run_diagnostic(
    root: Path,
    report_path: Path,
    version_info: tuple[int, ...],
    required_files: list[str],
    required_tools: list[str],
    which_fn: Callable[[str], str | None] = shutil.which,
) -> list[str]:
    """Exécute le diagnostic complet, écrit le rapport UTF-8 et renvoie les problèmes."""
    errors: list[str] = []

    if not check_python_version(version_info):
        errors.append(f"Python 3.11 ou plus requis (trouvé {version_info[0]}.{version_info[1]}).")

    for missing_file in find_missing_files(root, required_files):
        errors.append(f"Fichier manquant : {missing_file}")

    for missing_tool in find_missing_tools(required_tools, which_fn=which_fn):
        errors.append(f"Outil manquant : {missing_tool}")

    report_path.parent.mkdir(parents=True, exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as report_file:
        if not errors:
            report_file.write("OK : installation conforme.\n")
        else:
            report_file.write("PROBLÈMES DÉTECTÉS :\n")
            report_file.writelines(f"- {error}\n" for error in errors)

    return errors
