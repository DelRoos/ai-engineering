"""Solution de référence : journal de caisse avec else et finally.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from collections.abc import Callable
from pathlib import Path


def execute_with_cleanup(
    action: Callable[[], int],
    cleanup_log: list[str],
) -> tuple[str, int | None]:
    """Exécute action(), journalise le succès dans else et nettoie dans finally."""
    try:
        result = action()
    except (ValueError, ZeroDivisionError):
        return ("erreur", None)
    else:
        cleanup_log.append("succes")
        return ("ok", result)
    finally:
        # Toujours exécuté, même en cas de return ou d'exception non attrapée.
        cleanup_log.append("nettoyage")


def process_daily_file(file_path: str | Path, status_log: list[str]) -> int:
    """Somme les montants entiers d'un fichier en journalisant l'état via else/finally."""
    try:
        total = 0
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                stripped = line.strip()
                if stripped:
                    total += int(stripped)
    except (FileNotFoundError, ValueError):
        status_log.append("echec")
        return -1
    else:
        status_log.append("valide")
        return total
    finally:
        status_log.append("termine")
