"""Exercice : garder son fork à jour avec le dépôt d'origine (upstream).

Complète la fonction ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/38-garder-son-fork-a-jour
"""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Exécute une commande Git dans `repo_path` et renvoie sa sortie.

    Lève ValueError si Git répond par une erreur (code de retour non nul).
    Cette fonction d'aide est déjà écrite : utilise-la telle quelle.
    Exemple : _run_git(repo_path, ["remote"]) renvoie les noms des remotes, un par ligne.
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
        raise ValueError(
            f"Erreur Git ({' '.join(args)}) : {result.stderr.strip() or result.stdout.strip()}"
        )
    return result.stdout.strip()


def sync_fork(repo_dir: Path | str, upstream_url: str) -> int:
    """Met à jour `main` du clone, puis du fork (`origin`), avec le dépôt d'origine.

    Ajoute le remote `upstream` s'il manque ; lève ValueError s'il existe avec une autre URL.
    Avance `main` sans merge commit (`--ff-only`), puis pousse `main` vers `origin`.
    Lève ValueError si `main` a des commits à lui : `main` et le fork ne bougent pas.
    Revient toujours sur la branche de départ.
    Renvoie le nombre de commits que `main` a reçus (0 s'il était déjà à jour).
    """
    raise NotImplementedError(
        "À toi de jouer : prépare le remote upstream, lance git fetch upstream, "
        "avance main avec --ff-only, pousse main vers origin, puis reviens sur ta branche."
    )
