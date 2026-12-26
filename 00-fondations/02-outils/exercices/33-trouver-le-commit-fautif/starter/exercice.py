"""Exercice : trouver le premier mauvais commit avec git bisect run.

Complète la fonction ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/33-trouver-le-commit-fautif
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


def find_first_bad_commit(
    repo_dir: Path | str,
    good: str,
    bad: str,
    test_script: Path | str,
) -> str:
    """Trouve le premier mauvais commit entre `good` et `bad` avec git bisect run.

    `test_script` est un script exécutable, placé hors du dépôt :
    code 0 si le commit est bon, 1 s'il est mauvais, 125 pour le sauter.
    Renvoie le hash complet du premier mauvais commit.
    Le dépôt est toujours laissé hors bisect, même en cas d'erreur.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie le script, les deux commits et le working tree, "
        "lance git bisect start puis git bisect run, et termine toujours par git bisect reset."
    )
