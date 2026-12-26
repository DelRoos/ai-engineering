"""Solution de référence : publier son dépôt sur GitHub avec une URL SSH."""

from __future__ import annotations

import subprocess
from pathlib import Path

# Le début exact d'une URL HTTPS de GitHub, et le début de l'URL SSH qui la remplace.
HTTPS_PREFIX = "https://github.com/"
SSH_PREFIX = "git@github.com:"

# Les seuls caractères permis dans le nom du compte et dans le nom du dépôt.
ALLOWED = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_."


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


def https_to_ssh(url: str) -> str:
    """Transforme l'URL HTTPS d'un dépôt GitHub en URL SSH.

    https://github.com/<compte>/<depot> (avec ou sans .git, avec ou sans / final)
    devient git@github.com:<compte>/<depot>.git.
    Lève ValueError pour toute autre URL, y compris une URL déjà en SSH.
    """
    if not url.startswith(HTTPS_PREFIX):
        raise ValueError(
            f"{url!r} n'est pas une URL HTTPS de GitHub : "
            f"elle doit commencer par {HTTPS_PREFIX!r}."
        )

    # Ce qui suit l'hôte : « compte/depot », avec peut-être un / final et .git.
    # removesuffix retire la fin seulement si elle est là ; l'ordre compte (….git/).
    path = url[len(HTTPS_PREFIX):]
    path = path.removesuffix("/")
    path = path.removesuffix(".git")

    parts = path.split("/")
    if len(parts) != 2:
        raise ValueError(
            f"{url!r} doit avoir exactement deux parties après github.com/ : "
            "le compte, puis le dépôt."
        )
    for part in parts:
        if part == "":
            raise ValueError(f"{url!r} : le compte ou le dépôt est vide.")
        for char in part:
            if char not in ALLOWED:
                raise ValueError(f"{url!r} : le caractère {char!r} n'est pas permis.")

    account = parts[0]
    repo = parts[1]
    return f"{SSH_PREFIX}{account}/{repo}.git"


def publish_repo(repo_dir: Path | str, url: str) -> str:
    """Publie la branche main du dépôt `repo_dir` vers le remote origin.

    Si origin manque, il est ajouté avec `url`. S'il existe avec une autre URL,
    lève ValueError sans rien modifier. Pousse ensuite main avec sa branche amont
    (git push -u origin main) et renvoie l'URL utilisée.
    """
    repo_path = Path(repo_dir)

    # Sans commit, main n'existe pas : on refuse avant de toucher aux remotes.
    _run_git(repo_path, ["rev-parse", "--verify", "refs/heads/main"])

    # git remote liste les noms des remotes, un par ligne.
    remotes = _run_git(repo_path, ["remote"]).splitlines()
    if "origin" in remotes:
        current = _run_git(repo_path, ["remote", "get-url", "origin"])
        if current != url:
            raise ValueError(
                f"Le remote origin existe déjà avec l'URL {current!r}, pas {url!r}. "
                "Vérifie l'URL, ou change-la toi-même avec git remote set-url."
            )
    else:
        _run_git(repo_path, ["remote", "add", "origin", url])

    # -u retient origin/main comme branche amont de main.
    _run_git(repo_path, ["push", "-u", "origin", "main"])
    return url
