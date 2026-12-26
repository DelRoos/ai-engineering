"""Exercice : retrouver un commit perdu (reflog) et chercher dans une version passée (git grep).

Complète les deux fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/34-retrouver-et-chercher
"""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_dir: Path | str, args: list[str]) -> subprocess.CompletedProcess:
    """Lance `git <args>` dans `repo_dir` et renvoie le résultat, sans lever d'erreur.

    Cette fonction d'aide est déjà écrite : utilise-la telle quelle.
    Le résultat a trois attributs utiles : `returncode` (0 si Git a réussi),
    `stdout` (ce que Git affiche) et `stderr` (ses messages d'erreur).
    Exemple : _run_git(repo_dir, ["reflog", "--format=%H %s"]).stdout
    """
    return subprocess.run(
        ["git", *args],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def recover_commit(repo_dir: Path | str, message: str, new_branch: str) -> str:
    """Retrouve dans le reflog de HEAD le commit dont le titre vaut `message`.

    Crée la branche `new_branch` sur ce commit, sans changer de branche,
    et renvoie le hash complet du commit retrouvé.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie que new_branch est libre, cherche le titre dans le reflog "
        "(de haut en bas), puis crée la branche avec git branch <nom> <hash>."
    )


def grep_in_version(
    repo_dir: Path | str, pattern: str, commit: str
) -> list[tuple[str, int, str]]:
    """Cherche `pattern` dans les fichiers de la version `commit` avec git grep -n.

    Renvoie une liste de triplets (fichier, numéro de ligne, texte), dans l'ordre de Git.
    Renvoie une liste vide si le motif n'apparaît nulle part dans cette version.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie le commit, lance git grep -n <motif> <commit>, "
        "lis son code de sortie, puis découpe chaque ligne en triplet."
    )
