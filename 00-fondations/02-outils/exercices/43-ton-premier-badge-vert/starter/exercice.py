"""Exercice clé : le workflow, le badge et la vérification du clone.

Complète les trois fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/43-ton-premier-badge-vert
"""

from __future__ import annotations

import string
import subprocess
from pathlib import Path

BRANCH = "mes-exercices"
WORKFLOW_FILE = "mes-exercices.yml"
WORKFLOW_PATH = f".github/workflows/{WORKFLOW_FILE}"
ALLOWED = string.ascii_letters + string.digits + "-_./"


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Exécute une commande Git dans `repo_path` et renvoie sa sortie.

    Lève ValueError si Git répond par une erreur (code de retour non nul).
    Cette fonction d'aide est déjà écrite : utilise-la telle quelle.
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


def _simplify_url(url: str) -> str:
    """Donne la même écriture à toutes les adresses d'un même dépôt (HTTPS, SSH, « .git »…).

    Cette fonction d'aide est déjà écrite : utilise-la pour comparer deux adresses.
    """
    url = url.removesuffix("/").removesuffix(".git")
    return url.replace("git@github.com:", "https://github.com/").lower()


def build_workflow(exercises: list[str]) -> str:
    """Renvoie le texte du workflow qui teste ces exercices à chaque push sur `mes-exercices`.

    `exercises` contient des chemins depuis la racine du dépôt.
    Lève ValueError si la liste est vide, ou si un chemin est absolu ou a un caractère interdit.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie les chemins, puis assemble le texte du workflow, "
        "avec un step par exercice."
    )


def build_badge(account: str, repo: str) -> str:
    """Renvoie le Markdown du badge de `mes-exercices.yml`, pour la branche `mes-exercices`.

    Lève ValueError si un nom est vide, ou si le compte est celui du dépôt d'origine.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie le compte et le dépôt, puis écris l'image Markdown du badge."
    )


def find_missing(repo_dir: Path | str, fork_url: str, original_url: str) -> list[str]:
    """Renvoie les points qui manquent au clone, dans cet ordre, sans rien changer.

    Points possibles : "origin", "upstream", "branche", "workflow", "push".
    Lève ValueError si `repo_dir` n'est pas la racine d'un dépôt, ou si les deux URL
    désignent le même dépôt.
    """
    raise NotImplementedError(
        "À toi de jouer : vérifie origin, upstream, la branche, le workflow, puis le push."
    )
