"""Exercice : enquêter dans l'historique avec git blame, git log -S et git show.

Complète les trois fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/32-enqueter-dans-l-historique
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


def who_wrote_line(
    repo_dir: Path | str,
    path: str,
    line_number: int,
    ignore_whitespace: bool = False,
) -> dict[str, str]:
    """Dit quel commit a modifié en dernier la ligne `line_number` du fichier `path`.

    Avec ignore_whitespace=True, ajoute l'option -w (les changements d'espaces ne comptent pas).
    Renvoie {"commit": hash complet, "author": nom de l'auteur, "summary": titre du message}.
    """
    raise NotImplementedError(
        "À toi de jouer : lance git blame --porcelain sur cette seule ligne (-L), avec -w si "
        "ignore_whitespace, puis lis le hash et les lignes « author » et « summary »."
    )


def commits_touching_text(
    repo_dir: Path | str,
    text: str,
    path: str | None = None,
) -> list[str]:
    """Liste les commits qui ajoutent ou retirent `text` (git log -S), du plus récent au plus ancien.

    Avec `path`, ne garde que les commits qui changent ce fichier.
    Renvoie la liste des hash complets ; une liste vide si aucun commit ne correspond.
    """
    raise NotImplementedError(
        "À toi de jouer : lance git log -S avec --format=%H (et -- path si path est donné), "
        "puis découpe la sortie en une liste de hash."
    )


def file_at_commit(repo_dir: Path | str, commit: str, path: str) -> str:
    """Renvoie le contenu du fichier `path` tel qu'il était dans le commit `commit`.

    Le contenu est celui que renvoie _run_git : sans le saut de ligne final.
    Ne touche à aucun fichier du dossier de travail.
    """
    raise NotImplementedError(
        "À toi de jouer : refuse un commit ou un chemin vide, puis lance git show <commit>:<path>."
    )
