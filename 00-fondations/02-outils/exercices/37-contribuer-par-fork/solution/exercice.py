"""Solution de référence : préparer une contribution dans le clone d'un fork."""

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
    repo_path = Path(repo_dir)

    # Les trois refus arrivent avant toute commande qui change quelque chose.
    if branch == "main":
        raise ValueError(
            "On ne prépare pas une contribution sur main : choisis un nom de branche à part."
        )

    status = _run_git(repo_path, ["status", "--porcelain"])
    if status:
        raise ValueError(
            "Ton working tree n'est pas propre : fais un commit ou mets ta modification "
            f"de côté avant de commencer ({status.splitlines()[0]})."
        )

    # git branch --list n'affiche rien si la branche n'existe pas.
    if _run_git(repo_path, ["branch", "--list", branch]):
        raise ValueError(f"La branche {branch!r} existe déjà : choisis un autre nom.")

    # Comme dans la leçon : on part de main, mis à jour depuis le fork (origin).
    _run_git(repo_path, ["switch", "main"])
    _run_git(repo_path, ["pull"])
    _run_git(repo_path, ["switch", "-c", branch])

    # Le fichier de la contribution, puis le commit.
    (repo_path / file_name).write_text(content, encoding="utf-8")
    _run_git(repo_path, ["add", file_name])
    _run_git(repo_path, ["commit", "-m", message])

    # -u règle la branche amont : origin/<branch>.
    _run_git(repo_path, ["push", "-u", "origin", branch])

    return {"base": "main", "head_fork": head_fork, "compare": branch}
