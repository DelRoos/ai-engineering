"""Exercice : revenir en arrière avec git restore et git revert.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/24-annuler-restore-revert
"""

from __future__ import annotations

from pathlib import Path


def discard_working_changes(repo_dir: Path | str, file_path: str) -> str:
    """Annule les modifications non indexées de `file_path` avec `git restore`."""
    raise NotImplementedError(
        "À toi de jouer : vérifie que le fichier est suivi puis lance git restore."
    )


def unstage_preserving_worktree(
    repo_dir: Path | str,
    file_path: str,
) -> dict[str, object]:
    """Retire `file_path` de la staging area sans perdre les modifications sur disque."""
    raise NotImplementedError(
        "À toi de jouer : lance git restore --staged et vérifie le statut et le contenu sur disque."
    )


def revert_commit_safely(
    repo_dir: Path | str,
    commit_ref: str = "HEAD",
) -> dict[str, object]:
    """Annule un commit passé en créant un nouveau commit inverse avec `git revert --no-edit`."""
    raise NotImplementedError(
        "À toi de jouer : vérifie que le working tree est propre puis lance git revert --no-edit."
    )
