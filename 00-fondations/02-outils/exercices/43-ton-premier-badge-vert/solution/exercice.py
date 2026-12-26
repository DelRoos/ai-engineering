"""Solution de référence : le workflow, le badge et la vérification du clone."""

from __future__ import annotations

import string
import subprocess
from pathlib import Path

BRANCH = "mes-exercices"
WORKFLOW_FILE = "mes-exercices.yml"
WORKFLOW_PATH = f".github/workflows/{WORKFLOW_FILE}"
ALLOWED = string.ascii_letters + string.digits + "-_./"

# Le début du workflow, le même pour tout le monde. Les steps des exercices s'ajoutent à la fin.
WORKFLOW_START = f"""\
name: Mes exercices

on:
  push:
    branches: [{BRANCH}]

permissions:
  contents: read

jobs:
  exercices:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.14"
      - name: Installer les outils de la formation
        run: python -m pip install -r outils/requirements.txt
"""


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


def _simplify_url(url: str) -> str:
    """Donne la même écriture à toutes les adresses d'un même dépôt (HTTPS, SSH, « .git »…)."""
    url = url.removesuffix("/").removesuffix(".git")
    return url.replace("git@github.com:", "https://github.com/").lower()


def build_workflow(exercises: list[str]) -> str:
    """Renvoie le texte du workflow qui teste ces exercices à chaque push sur `mes-exercices`.

    `exercises` contient des chemins depuis la racine du dépôt.
    Lève ValueError si la liste est vide, ou si un chemin est absolu ou a un caractère interdit.
    """
    if not exercises:
        raise ValueError("Donne au moins un exercice : sans lui, le badge ne prouverait rien.")

    text = WORKFLOW_START
    for path in exercises:
        if path == "" or path.startswith("/"):
            raise ValueError(f"{path!r} : donne un chemin depuis la racine du dépôt.")
        for character in path:
            if character not in ALLOWED:
                raise ValueError(f"{path!r} contient un caractère interdit : {character!r}.")
        text += f"      - name: Tester {path}\n"
        text += f"        run: python outils/check.py {path}\n"
    return text


def build_badge(account: str, repo: str) -> str:
    """Renvoie le Markdown du badge de `mes-exercices.yml`, pour la branche `mes-exercices`.

    Lève ValueError si un nom est vide, ou si le compte est celui du dépôt d'origine.
    """
    if account == "" or repo == "":
        raise ValueError("Il faut le nom de ton compte et le nom de ton dépôt.")
    if account.lower() == "delroos":
        raise ValueError("DelRoos est le compte du dépôt d'origine : donne le tien.")
    address = f"https://github.com/{account}/{repo}/actions/workflows/{WORKFLOW_FILE}/badge.svg"
    return f"![Mes exercices]({address}?branch={BRANCH})"


def _remote_is(repo_path: Path, name: str, expected_url: str) -> bool:
    """Répond True si le remote `name` existe et désigne le dépôt attendu."""
    if name not in _run_git(repo_path, ["remote"]).splitlines():
        return False
    url = _run_git(repo_path, ["remote", "get-url", name])
    return _simplify_url(url) == _simplify_url(expected_url)


def find_missing(repo_dir: Path | str, fork_url: str, original_url: str) -> list[str]:
    """Renvoie les points qui manquent au clone, dans cet ordre, sans rien changer.

    Points possibles : "origin", "upstream", "branche", "workflow", "push".
    Lève ValueError si `repo_dir` n'est pas la racine d'un dépôt, ou si les deux URL
    désignent le même dépôt.
    """
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").exists():
        raise ValueError(f"{repo_path} n'est pas la racine d'un dépôt Git.")
    if _simplify_url(fork_url) == _simplify_url(original_url):
        raise ValueError("L'adresse de ton fork est celle du dépôt d'origine.")

    missing = []
    if not _remote_is(repo_path, "origin", fork_url):
        missing.append("origin")
    if not _remote_is(repo_path, "upstream", original_url):
        missing.append("upstream")

    # Sans la branche, rien n'a pu être enregistré ni poussé : les trois points manquent.
    if _run_git(repo_path, ["branch", "--list", BRANCH]) == "":
        return [*missing, "branche", "workflow", "push"]

    # On lit le dernier commit de la branche, pas les fichiers du dossier.
    if _run_git(repo_path, ["ls-tree", "--name-only", BRANCH, WORKFLOW_PATH]) == "":
        missing.append("workflow")

    # origin/mes-exercices montre où en était le fork au dernier push ou fetch.
    pushed = _run_git(repo_path, ["branch", "-r", "--list", f"origin/{BRANCH}"])
    if pushed == "" or _run_git(repo_path, ["rev-parse", BRANCH]) != _run_git(
        repo_path, ["rev-parse", f"origin/{BRANCH}"]
    ):
        missing.append("push")
    return missing
