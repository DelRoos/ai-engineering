"""Exercice : préparer une contribution dans le clone d'un fork.

Complète la fonction prepare_contribution puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/37-contribuer-par-fork
"""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Exécute une commande Git dans `repo_path` et renvoie sa sortie.

    Lève ValueError si Git répond par une erreur (code de retour non nul).
    Cette fonction d'aide est déjà écrite : utilise-la telle quelle.
    Exemple : _run_git(repo_path, ["rev-parse", "HEAD"]) renvoie le hash du commit actuel.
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


def prepare_contribution(
    repo_dir: Path | str,
    branch: str,
    file_name: str,
    content: str,
    message: str,
    head_fork: str,
) -> dict[str, str]:
    """Prépare une contribution dans le clone d'un fork, jusqu'au push vers le fork.

    Part de `main` à jour, crée la branche `branch`, écrit `content` dans `file_name`,
    fait un commit avec `message`, puis pousse la branche vers origin avec son suivi.
    Renvoie les trois choix du formulaire de pull request :
    {"base": "main", "head_fork": head_fork, "compare": branch}.
    """
    raise NotImplementedError(
        "À toi de jouer : refuse main, un working tree pas propre et une branche qui existe, "
        "puis pars de main à jour, crée la branche, fais le commit et pousse-la avec -u."
    )
