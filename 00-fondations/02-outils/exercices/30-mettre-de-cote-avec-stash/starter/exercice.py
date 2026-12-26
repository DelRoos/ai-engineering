"""Exercice : mettre son travail de côté avec git stash.

Complète les trois fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/30-mettre-de-cote-avec-stash
"""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_dir: Path | str, args: list[str]) -> subprocess.CompletedProcess:
    """Lance `git <args>` dans `repo_dir` et renvoie le résultat, sans lever d'erreur.

    Cette fonction d'aide est déjà écrite : utilise-la telle quelle.
    Le résultat a trois attributs utiles : `returncode` (0 si Git a réussi),
    `stdout` (ce que Git affiche) et `stderr` (ses messages d'erreur).
    Exemple : _run_git(repo_dir, ["stash", "list"]).stdout
    """
    return subprocess.run(
        ["git", *args],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def save_work(repo_dir: Path | str, message: str, include_untracked: bool = False) -> int:
    """Met le travail en cours de côté dans le stash et renvoie le nombre d'entrées."""
    raise NotImplementedError(
        "À toi de jouer : vérifie le message et le working tree, "
        "puis lance git stash push -m (avec -u si demandé)."
    )


def list_saved(repo_dir: Path | str) -> list[str]:
    """Renvoie les messages des entrées du stash, de la plus récente à la plus ancienne."""
    raise NotImplementedError(
        "À toi de jouer : lis git stash list et garde seulement le message de chaque ligne."
    )


def restore_work(repo_dir: Path | str, index: int = 0, keep: bool = False) -> int:
    """Réapplique l'entrée `index` du stash et renvoie le nombre d'entrées restantes."""
    raise NotImplementedError(
        "À toi de jouer : vérifie que stash@{index} existe, "
        "puis lance git stash apply (keep=True) ou git stash pop."
    )
