"""Exercice : Git dans VS Code (Source Control, diff et commit).

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/20-vscode-git-et-diff
"""

from __future__ import annotations


def parse_source_control_status(porcelain_output: str) -> dict[str, object]:
    """Convertit une sortie `git status -s` en sections Source Control de VS Code."""
    raise NotImplementedError(
        "À toi de jouer : classe les fichiers entre Changes (`M`, `U`, `D`) et Staged Changes."
    )


def validate_commit_message(message: str) -> dict[str, object]:
    """Vérifie la qualité de la première ligne d'un message de commit."""
    raise NotImplementedError(
        "À toi de jouer : vérifie que le sujet est descriptif, entre 10 et 72 caractères, sans point final."
    )


def prepare_commit_plan(
    status_data: dict[str, object],
    files_to_stage: list[str],
    commit_message: str,
    discard_files: list[str] | None = None,
) -> dict[str, object]:
    """Simule Stage Changes (+), Discard Changes et Commit dans Source Control."""
    raise NotImplementedError(
        "À toi de jouer : déplace les fichiers choisis dans Staged Changes et valide le commit."
    )
