"""Exercice clé 0.0-ex01 : la vérification de ton installation.

Complète les quatre fonctions ci-dessous puis lance :
    python outils/check.py 00-fondations/00-preparer-son-pc/exercices/01-verification-installation
"""

from pathlib import Path


def is_python_ready(version_info: tuple[int, int]) -> bool:
    """Indique si la version de Python atteint le minimum requis (3.11)."""
    raise NotImplementedError(
        "À toi de jouer : renvoie True si version_info est >= (3, 11)."
    )


def missing_tools(
    required_tools: list[str], available_tools: set[str]
) -> list[str]:
    """Renvoie la liste triée des outils requis qui manquent sur le PC."""
    raise NotImplementedError(
        "À toi de jouer : renvoie la liste triée des outils absents."
    )


def has_repo_files(repo_root: Path, expected_files: list[str]) -> bool:
    """Vérifie que tous les fichiers attendus existent dans le dépôt cloné."""
    raise NotImplementedError(
        "À toi de jouer : vérifie que chaque fichier attendu existe."
    )


def extract_error_type(traceback_text: str) -> str:
    """Extrait le nom de l'erreur sur la dernière ligne non vide d'un traceback."""
    raise NotImplementedError(
        "À toi de jouer : lis la dernière ligne non vide avant ':'."
    )
