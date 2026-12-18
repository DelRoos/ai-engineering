"""Exercice : lire et filtrer des fichiers avec cat et grep.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/04-lire-et-chercher-grep
"""

from __future__ import annotations

from pathlib import Path


def number_lines(lines: list[str]) -> list[str]:
    """Numérote les lignes à partir de 1, comme `cat -n` (format `n: ligne`)."""
    raise NotImplementedError("À toi de jouer : numérote chaque ligne avec enumerate(lines, start=1).")


def grep_lines(
    lines: list[str],
    pattern: str,
    ignore_case: bool = False,
    invert: bool = False,
    line_numbers: bool = False,
    count_only: bool = False,
) -> list[str] | int:
    """Filtre `lines` selon une expression régulière comme `grep` (`-i`, `-v`, `-n`, `-c`)."""
    raise NotImplementedError(
        "À toi de jouer : compile le motif avec re.compile et gère -i, -v, -n et -c."
    )


def grep_directory(
    root: Path,
    pattern: str,
    ignore_case: bool = False,
    invert: bool = False,
) -> list[str]:
    """Parcourt récursivement les fichiers de `root` comme `grep -rn`."""
    raise NotImplementedError(
        "À toi de jouer : parcours les fichiers triés de root et préfixe chaque résultat par le chemin relatif."
    )
