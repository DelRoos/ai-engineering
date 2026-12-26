"""Exercice : avance et retard sur la branche amont, branche d'un collègue.

Complète les deux fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/36-branches-distantes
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


def count_ahead_behind(repo_dir: Path | str) -> tuple[int, int]:
    """Renvoie (avance, retard) de la branche courante sur sa branche amont.

    L'avance compte les commits de la branche courante absents de sa branche amont
    (à envoyer avec git push). Le retard compte les commits de la branche amont
    absents de la branche courante (à récupérer). Un git fetch passe d'abord,
    pour que la photo du dépôt distant soit à jour. Aucune branche locale ne bouge.
    Lève ValueError si la branche courante n'a pas de branche amont.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie la branche amont, lance git fetch, "
        "puis compte les commits de chaque côté avec git rev-list."
    )


def track_colleague_branch(repo_dir: Path | str, branch: str) -> str:
    """Récupère la branche `branch` d'un collègue depuis origin et passe dessus.

    La branche locale est créée depuis origin/<branch>, avec cette branche amont.
    Les autres branches locales ne bougent pas.
    Renvoie le hash complet du commit sur lequel pointe la nouvelle branche.
    Lève ValueError si la branche existe déjà en local, ou si elle n'existe pas sur origin.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie que la branche n'existe pas en local, lance git fetch origin, "
        "vérifie origin/<branche>, puis crée la branche avec git switch --track."
    )
