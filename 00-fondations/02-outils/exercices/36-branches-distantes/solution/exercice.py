"""Solution de référence : avance et retard sur la branche amont, branche d'un collègue."""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Exécute une commande Git dans `repo_path` et renvoie sa sortie.

    Lève ValueError si Git répond par une erreur (code de retour non nul).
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
    repo_path = Path(repo_dir)

    # Sans branche amont (ou en detached HEAD), Git répond par une erreur.
    try:
        _run_git(repo_path, ["rev-parse", "--abbrev-ref", "@{upstream}"])
    except ValueError:
        raise ValueError(
            "La branche courante n'a pas de branche amont : pousse-la une fois "
            "avec git push -u origin <branche>."
        )

    # Reprendre la photo : seules les branches de suivi à distance bougent.
    _run_git(repo_path, ["fetch", "--quiet"])

    # Comme git log --oneline main..origin/main : les commits de droite absents de gauche.
    ahead = _run_git(repo_path, ["rev-list", "--count", "@{upstream}..HEAD"])
    behind = _run_git(repo_path, ["rev-list", "--count", "HEAD..@{upstream}"])
    return int(ahead), int(behind)


def track_colleague_branch(repo_dir: Path | str, branch: str) -> str:
    """Récupère la branche `branch` d'un collègue depuis origin et passe dessus.

    La branche locale est créée depuis origin/<branch>, avec cette branche amont.
    Les autres branches locales ne bougent pas.
    Renvoie le hash complet du commit sur lequel pointe la nouvelle branche.
    Lève ValueError si la branche existe déjà en local, ou si elle n'existe pas sur origin.
    """
    repo_path = Path(repo_dir)

    # Une branche locale de ce nom existe déjà : on n'y touche pas.
    if _run_git(repo_path, ["branch", "--list", branch]):
        raise ValueError(
            f"La branche {branch} existe déjà dans ton dépôt : passe dessus avec git switch."
        )

    # Reprendre la photo d'origin, et d'origin seulement.
    _run_git(repo_path, ["fetch", "--quiet", "origin"])

    # Après le fetch, origin/<branch> existe seulement si la branche est sur origin.
    try:
        _run_git(repo_path, ["rev-parse", "--verify", "--quiet", f"refs/remotes/origin/{branch}"])
    except ValueError:
        raise ValueError(
            f"La branche {branch} n'existe pas sur origin : vérifie son nom avec git branch -r."
        )

    # Nom complet origin/<branch> : un autre remote peut avoir une branche du même nom.
    _run_git(repo_path, ["switch", "--quiet", "--track", f"origin/{branch}"])
    return _run_git(repo_path, ["rev-parse", "HEAD"])
