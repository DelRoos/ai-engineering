"""Exercice : programmer le diagnostic d'installation de 0.0.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/64-diagnostic-installation
"""

import shutil
from collections.abc import Callable
from pathlib import Path


def check_python_version(
    version_info: tuple[int, ...],
    minimum: tuple[int, int] = (3, 11),
) -> bool:
    """Vérifie que la version de Python atteint au moins minimum."""
    raise NotImplementedError(
        "À toi de jouer : valide les tuples avec ValueError puis compare les 2 premiers entiers."
    )


def find_missing_files(root: Path, required_files: list[str]) -> list[str]:
    """Renvoie la liste des fichiers attendus absents dans le dossier root."""
    raise NotImplementedError(
        "À toi de jouer : vérifie que root est un dossier puis teste chaque fichier avec Path.is_file()."
    )


def find_missing_tools(
    tools: list[str],
    which_fn: Callable[[str], str | None] = shutil.which,
) -> list[str]:
    """Renvoie la liste des outils absents du terminal selon which_fn."""
    raise NotImplementedError(
        "À toi de jouer : nettoie chaque nom d'outil et vérifie sa présence avec which_fn."
    )


def run_diagnostic(
    root: Path,
    report_path: Path,
    version_info: tuple[int, ...],
    required_files: list[str],
    required_tools: list[str],
    which_fn: Callable[[str], str | None] = shutil.which,
) -> list[str]:
    """Exécute le diagnostic complet, écrit le rapport UTF-8 et renvoie les problèmes."""
    raise NotImplementedError(
        "À toi de jouer : assemble les trois contrôles puis écris le rapport avec open(..., encoding='utf-8')."
    )
