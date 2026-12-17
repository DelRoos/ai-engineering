"""Exercice : journal de caisse avec else et finally.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/61-journal-caisse-else-finally
"""

from collections.abc import Callable
from pathlib import Path


def execute_with_cleanup(
    action: Callable[[], int],
    cleanup_log: list[str],
) -> tuple[str, int | None]:
    """Exécute action(), journalise le succès dans else et nettoie dans finally."""
    raise NotImplementedError(
        "À toi de jouer : utilise try, except (ValueError, ZeroDivisionError), else et finally."
    )


def process_daily_file(file_path: str | Path, status_log: list[str]) -> int:
    """Somme les montants entiers d'un fichier en journalisant l'état via else/finally."""
    raise NotImplementedError(
        "À toi de jouer : lis le fichier en UTF-8 et gère FileNotFoundError/ValueError avec else/finally."
    )
