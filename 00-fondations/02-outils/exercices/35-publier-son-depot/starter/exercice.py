"""Exercice : publier son dépôt sur GitHub avec une URL SSH.

Complète les deux fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/35-publier-son-depot
"""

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
    Cette fonction d'aide est déjà écrite : utilise-la telle quelle.
    Exemple : _run_git(repo_path, ["remote"]) renvoie les noms des remotes.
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
    raise NotImplementedError(
        "À toi de jouer : vérifie le début de l'URL, retire le / final puis le .git final, "
        "découpe le reste en compte et dépôt, vérifie chaque caractère, puis construis l'URL SSH."
    )


def publish_repo(repo_dir: Path | str, url: str) -> str:
    """Publie la branche main du dépôt `repo_dir` vers le remote origin.

    Si origin manque, il est ajouté avec `url`. S'il existe avec une autre URL,
    lève ValueError sans rien modifier. Pousse ensuite main avec sa branche amont
    (git push -u origin main) et renvoie l'URL utilisée.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie que main existe, regarde si origin existe et compare "
        "son URL, ajoute-le s'il manque, puis pousse main avec sa branche amont."
    )
