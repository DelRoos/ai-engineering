"""Exercice : maîtriser git reset et protéger son dépôt avec .gitignore.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/25-reset-et-gitignore
"""

from __future__ import annotations

from pathlib import Path


def reset_last_commit(
    repo_dir: Path | str,
    mode: str = "mixed",
    target: str = "HEAD~1",
) -> dict[str, object]:
    """Déplace HEAD vers `target` selon `mode` ('soft', 'mixed' ou 'hard')."""
    raise NotImplementedError(
        "À toi de jouer : exécute git reset --<mode> <target> puis inspecte HEAD, ORIG_HEAD et git status."
    )


def write_python_gitignore(
    repo_dir: Path | str,
    extra_patterns: list[str] | None = None,
) -> str:
    """Écrit un `.gitignore` adapté à Python et aux secrets à la racine du dépôt."""
    raise NotImplementedError(
        "À toi de jouer : génère .gitignore avec les motifs Python/secrets sans doublons."
    )


def untrack_secret_file(
    repo_dir: Path | str,
    secret_path: str,
    commit_message: str = "Stop tracking secret file",
) -> dict[str, object]:
    """Retire un fichier sensible déjà suivi via `git rm --cached` et l'ignore."""
    raise NotImplementedError(
        "À toi de jouer : ajoute secret_path dans .gitignore, lance git rm --cached puis fais un commit."
    )
