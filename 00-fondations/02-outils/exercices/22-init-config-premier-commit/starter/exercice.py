"""Exercice : initialiser un dépôt Git, le configurer et créer le premier commit.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/22-init-config-premier-commit
"""

from __future__ import annotations

from pathlib import Path


def init_and_configure_repo(
    repo_dir: Path | str,
    user_name: str,
    user_email: str,
    default_branch: str = "main",
) -> dict[str, object]:
    """Initialise un dépôt Git et configure l'identité locale et l'éditeur."""
    raise NotImplementedError(
        "À toi de jouer : initialise le dépôt avec git init -b et configure user.name, user.email et core.editor en local."
    )


def stage_and_commit(
    repo_dir: Path | str,
    files_to_stage: list[str],
    message: str,
) -> dict[str, object]:
    """Ajoute les fichiers choisis dans la staging area puis crée un commit."""
    raise NotImplementedError(
        "À toi de jouer : lance git add sur files_to_stage puis git commit -m et renvoie les détails du commit."
    )


def inspect_repo_zones(repo_dir: Path | str) -> dict[str, list[str]]:
    """Renvoie les fichiers classés par zone : staged, unstaged, untracked, tracked."""
    raise NotImplementedError(
        "À toi de jouer : analyse git status --porcelain et git ls-files."
    )
