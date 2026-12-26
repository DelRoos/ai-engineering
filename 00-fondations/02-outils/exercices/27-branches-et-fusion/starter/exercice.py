"""Exercice : une branche pour la page, puis retour dans main.

Complète les trois fonctions ci-dessous, puis lance les tests depuis la racine du dépôt :
    python outils/check.py 00-fondations/02-outils/exercices/27-branches-et-fusion
"""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Lance une commande Git dans `repo_path` et renvoie sa sortie (stdout).

    Cette fonction d'aide est déjà écrite. Exemple : _run_git(repo_path, ["branch"]).
    Si Git échoue (code de retour non nul), elle lève ValueError avec le message de Git.
    """
    result = subprocess.run(
        ["git", *args],
        cwd=repo_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if result.returncode != 0:
        details = result.stderr.strip() or result.stdout.strip()
        raise ValueError(f"Git a refusé « git {' '.join(args)} » : {details}")
    return result.stdout.rstrip("\r\n")


def start_feature(repo_dir: Path | str, name: str) -> str:
    """Crée la branche `name` sur le commit courant, bascule dessus et renvoie la branche courante."""
    raise NotImplementedError(
        "À toi de jouer : vérifie le dépôt et le nom, refuse un nom déjà pris, "
        "puis crée la branche et bascule dessus (git switch -c)."
    )


def merge_into_main(repo_dir: Path | str, branch: str, no_ff: bool = False) -> dict[str, object]:
    """Ramène `branch` dans main et décrit la fusion obtenue."""
    raise NotImplementedError(
        "À toi de jouer : place-toi sur main, lance git merge (avec --no-ff si demandé et -m), "
        "puis renvoie merge_type, main_hash et parent_count."
    )


def delete_merged_branch(repo_dir: Path | str, branch: str) -> list[str]:
    """Supprime une branche déjà fusionnée dans main et renvoie les branches restantes."""
    raise NotImplementedError(
        "À toi de jouer : refuse main, la branche courante et une branche pas encore dans main, "
        "puis supprime avec git branch -d et renvoie la liste triée des branches."
    )
