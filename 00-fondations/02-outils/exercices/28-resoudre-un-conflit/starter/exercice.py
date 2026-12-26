"""Exercice : résoudre un conflit de fusion avec Git.

Complète les quatre fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/28-resoudre-un-conflit
"""

from __future__ import annotations

import subprocess
from pathlib import Path


# Fonction d'aide déjà écrite : tu peux t'en servir telle quelle.
def _run_git(repo_dir: Path | str, args: list[str]) -> subprocess.CompletedProcess:
    """Lance `git <args>` dans `repo_dir` et renvoie le résultat, sans lever d'erreur.

    Le résultat a trois attributs utiles : `returncode` (0 si tout va bien),
    `stdout` (ce que Git affiche) et `stderr` (ses messages d'erreur).
    Exemple : `_run_git(repo_dir, ["status", "-s"]).stdout`
    """
    return subprocess.run(
        ["git", *args],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


# Fonction d'aide déjà écrite : tu peux t'en servir telle quelle.
def _merge_in_progress(repo_dir: Path | str) -> bool:
    """Dit si une fusion est en pause : Git garde alors le fichier .git/MERGE_HEAD."""
    return (Path(repo_dir) / ".git" / "MERGE_HEAD").is_file()


def merge_and_list_conflicts(repo_dir: Path | str, branch: str) -> list[str]:
    """Fusionne `branch` dans la branche courante et renvoie les fichiers en conflit."""
    raise NotImplementedError(
        "À toi de jouer : lance git merge --no-edit, "
        "puis renvoie la liste triée des fichiers marqués UU dans git status -s."
    )


def resolve_file(repo_dir: Path | str, path: str, final_text: str) -> None:
    """Écrit le contenu final d'un fichier en conflit, puis le marque comme résolu."""
    raise NotImplementedError(
        "À toi de jouer : refuse un fichier hors conflit ou un texte avec un marqueur, "
        "écris final_text dans le fichier, puis lance git add."
    )


def finish_merge(repo_dir: Path | str, message: str) -> str:
    """Crée le merge commit et renvoie son hash complet."""
    raise NotImplementedError(
        "À toi de jouer : refuse s'il n'y a pas de fusion en cours ou s'il reste un conflit, "
        "puis lance git commit -m et renvoie le hash du nouveau commit."
    )


def abort_merge(repo_dir: Path | str) -> None:
    """Abandonne la fusion en cours et remet le dépôt dans l'état d'avant."""
    raise NotImplementedError(
        "À toi de jouer : refuse s'il n'y a pas de fusion en cours, puis lance git merge --abort."
    )
