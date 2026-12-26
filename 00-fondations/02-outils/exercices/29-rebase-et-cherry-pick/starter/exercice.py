"""Exercice : remettre une branche à jour (rebase) et reprendre un seul commit (cherry-pick).

Complète les deux fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/29-rebase-et-cherry-pick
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


def rebase_on_main(repo_dir: Path | str, branch: str) -> dict[str, object]:
    """Rejoue les commits de `branch` au bout de `main` avec git rebase.

    Renvoie {"old_tip": ..., "new_tip": ..., "replayed": ...}.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie branch et le dossier de travail, place-toi sur branch, "
        "lance git rebase main (git rebase --abort en cas d'échec), puis renvoie le dictionnaire."
    )


def pick_commit(
    repo_dir: Path | str,
    commit: str,
    target_branch: str,
    trace: bool = False,
) -> str:
    """Reprend le seul commit `commit` sur `target_branch` avec git cherry-pick.

    Avec trace=True, ajoute l'option -x (trace du commit d'origine dans le message).
    Renvoie le hash complet du nouveau commit.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie la branche, le commit et le dossier de travail, place-toi sur "
        "target_branch, lance git cherry-pick (avec -x si trace), git cherry-pick --abort en cas d'échec."
    )
