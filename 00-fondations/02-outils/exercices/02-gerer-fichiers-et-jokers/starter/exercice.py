"""Exercice : jokers du shell et gestion des fichiers.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/02-gerer-fichiers-et-jokers
"""

from __future__ import annotations

from pathlib import Path


def expand_glob(filenames: list[str], pattern: str) -> list[str]:
    """Simule l'expansion de jokers Bash (`*`, `?`, `[...]`) dans un dossier."""
    raise NotImplementedError(
        "À toi de jouer : ignore les fichiers commençant par '.' sauf si le motif commence par '.', puis filtre avec fnmatch.fnmatchcase."
    )


def apply_file_command(root: Path, command: str) -> str:
    """Exécute une commande de gestion de fichiers (`mkdir`, `touch`, `cp`, `mv`, `rmdir`, `rm`)."""
    raise NotImplementedError(
        "À toi de jouer : découpe la commande avec shlex.split et exécute l'opération correspondante dans root."
    )
