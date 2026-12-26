"""Solution de référence : garder son fork à jour avec le dépôt d'origine (upstream)."""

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


def sync_fork(repo_dir: Path | str, upstream_url: str) -> int:
    """Met à jour `main` du clone, puis du fork (`origin`), avec le dépôt d'origine.

    Ajoute le remote `upstream` s'il manque ; lève ValueError s'il existe avec une autre URL.
    Avance `main` sans merge commit (`--ff-only`), puis pousse `main` vers `origin`.
    Lève ValueError si `main` a des commits à lui : `main` et le fork ne bougent pas.
    Revient toujours sur la branche de départ.
    Renvoie le nombre de commits que `main` a reçus (0 s'il était déjà à jour).
    """
    repo_path = Path(repo_dir)
    upstream_url = str(upstream_url)

    # Le remote upstream : on l'ajoute s'il manque, sinon on vérifie son URL.
    if "upstream" in _run_git(repo_path, ["remote"]).splitlines():
        current_url = _run_git(repo_path, ["remote", "get-url", "upstream"])
        if current_url != upstream_url:
            raise ValueError(
                f"Le remote upstream existe déjà avec une autre URL : {current_url} "
                f"(attendu : {upstream_url}). Vérifie-le avec git remote -v."
            )
    else:
        _run_git(repo_path, ["remote", "add", "upstream", upstream_url])

    # Geste 1 : récupérer les commits du dépôt d'origine dans upstream/main.
    _run_git(repo_path, ["fetch", "upstream"])

    start_branch = _run_git(repo_path, ["branch", "--show-current"])
    _run_git(repo_path, ["switch", "main"])
    try:
        # Les commits d'upstream/main absents de main : ceux que main va recevoir.
        received = int(_run_git(repo_path, ["rev-list", "--count", "main..upstream/main"]))

        # Geste 2 : avancer main. Si main a divergé, Git refuse et _run_git lève ValueError.
        _run_git(repo_path, ["merge", "--ff-only", "upstream/main"])

        # Si seul main a avancé, Git répond « Already up to date » sans erreur : on vérifie.
        own = int(_run_git(repo_path, ["rev-list", "--count", "upstream/main..main"]))
        if own > 0:
            raise ValueError(
                f"main a {own} commit(s) à lui, absent(s) du dépôt d'origine. "
                "Ne travaille pas sur main : mets ce travail sur une branche."
            )

        # Geste 3 : publier main sur le fork.
        _run_git(repo_path, ["push", "origin", "main"])
    finally:
        # Qu'il y ait une erreur ou non, on revient sur la branche de départ.
        _run_git(repo_path, ["switch", start_branch])

    return received
