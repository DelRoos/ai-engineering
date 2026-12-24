"""Exercice : analyser status, log, diff et show dans un dépôt Git.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/23-status-log-et-diff
"""

from __future__ import annotations

from pathlib import Path


def parse_git_status_porcelain(porcelain_output: str) -> dict[str, list[str]]:
    """Analyse une sortie `git status --porcelain` en quatre listes triées."""
    raise NotImplementedError(
        "À toi de jouer : lis les deux colonnes d'état de chaque ligne porcelain."
    )


def inspect_working_and_staged_diffs(repo_dir: Path | str) -> dict[str, object]:
    """Compare working tree vs staging area (`git diff`) et staging area vs HEAD (`--staged`)."""
    raise NotImplementedError(
        "À toi de jouer : exécute git diff et git diff --staged et compte les lignes + et -."
    )


def read_commit_history(
    repo_dir: Path | str,
    limit: int = 5,
    commit_ref: str = "HEAD",
) -> dict[str, object]:
    """Lit `git log --oneline -n <limit>` et inspecte `commit_ref` avec `git show`."""
    raise NotImplementedError(
        "À toi de jouer : récupère le log abrégé et les détails de git show."
    )
