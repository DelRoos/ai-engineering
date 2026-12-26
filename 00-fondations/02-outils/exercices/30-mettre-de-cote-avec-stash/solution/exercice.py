"""Solution de référence : mettre son travail de côté avec git stash."""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_dir: Path | str, args: list[str]) -> subprocess.CompletedProcess:
    """Lance `git <args>` dans `repo_dir` et renvoie le résultat, sans lever d'erreur.

    Le résultat a trois attributs utiles : `returncode` (0 si Git a réussi),
    `stdout` (ce que Git affiche) et `stderr` (ses messages d'erreur).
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
    # 1. Un message vide ne dirait rien sur l'entrée : on refuse avant de toucher au dépôt.
    if not message.strip():
        raise ValueError("Le message ne peut pas être vide : décris le travail mis de côté.")

    # 2. Y a-t-il quelque chose à mettre de côté ?
    # Dans `git status --porcelain`, les fichiers non suivis commencent par « ?? ».
    status = _run_git(repo_dir, ["status", "--porcelain"]).stdout.splitlines()
    if not include_untracked:
        status = [line for line in status if not line.startswith("??")]
    if not status:
        raise ValueError("Rien à mettre de côté : le working tree est déjà propre.")

    # 3. On met de côté, avec -u si on veut aussi les fichiers non suivis.
    args = ["stash", "push"]
    if include_untracked:
        args.append("-u")
    args.extend(["-m", message])
    result = _run_git(repo_dir, args)
    if result.returncode != 0:
        raise ValueError(f"git stash push a échoué : {result.stderr.strip()}")

    return len(list_saved(repo_dir))


def list_saved(repo_dir: Path | str) -> list[str]:
    """Renvoie les messages des entrées du stash, de la plus récente à la plus ancienne."""
    # Chaque ligne ressemble à « stash@{0}: On page-produits: Huile de karité en cours ».
    # On coupe aux deux premiers « : » et on garde le reste : le message.
    lines = _run_git(repo_dir, ["stash", "list"]).stdout.splitlines()
    return [line.split(": ", 2)[2] for line in lines]


def restore_work(repo_dir: Path | str, index: int = 0, keep: bool = False) -> int:
    """Réapplique l'entrée `index` du stash et renvoie le nombre d'entrées restantes."""
    # 1. L'entrée demandée existe-t-elle ? Les numéros vont de 0 à (taille - 1).
    count = len(list_saved(repo_dir))
    if index < 0 or index >= count:
        raise ValueError(
            f"L'entrée stash@{{{index}}} n'existe pas : le stash contient {count} entrée(s)."
        )

    # 2. apply garde l'entrée dans la pile, pop la retire.
    command = "apply" if keep else "pop"
    result = _run_git(repo_dir, ["stash", command, f"stash@{{{index}}}"])

    # 3. En cas d'échec (par exemple un conflit), Git garde l'entrée dans la pile.
    if result.returncode != 0:
        conflicts = _run_git(repo_dir, ["diff", "--name-only", "--diff-filter=U"]).stdout.split()
        raise ValueError(
            f"Impossible de réappliquer stash@{{{index}}} (conflit dans : "
            f"{', '.join(conflicts) or 'aucun fichier listé'}). L'entrée est gardée dans la pile : "
            "résous le conflit, fais git add, puis git stash drop."
        )

    return len(list_saved(repo_dir))
