"""Exercice : retrouver des fichiers avec find.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/03-trouver-fichiers-find
"""

from __future__ import annotations

from pathlib import Path


def find_files(
    root: Path,
    maxdepth: int | None = None,
    entry_type: str | None = None,
    name_pattern: str | None = None,
    ignore_case: bool = False,
    min_size_kib: int | None = None,
) -> list[str]:
    """Parcourt `root` et filtre les entrées comme `find` (`-maxdepth`, `-type`, `-name`/`-iname`, `-size +Nk`)."""
    raise NotImplementedError(
        "À toi de jouer : parcours root.rglob('*') et applique les filtres demandés."
    )


def format_find_command(
    start_dir: str,
    maxdepth: int | None = None,
    entry_type: str | None = None,
    pattern: str | None = None,
    ignore_case: bool = False,
    exec_cmd: str | None = None,
    batch: bool = True,
) -> str:
    """Construit une commande `find` valide avec options ordonnées et motif protégé."""
    raise NotImplementedError(
        "À toi de jouer : assemble la commande find en plaçant -maxdepth au début et en protégeant le motif."
    )
