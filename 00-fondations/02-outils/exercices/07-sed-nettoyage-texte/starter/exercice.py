"""Exercice : nettoyer et transformer du texte avec sed.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/07-sed-nettoyage-texte
"""

from __future__ import annotations

from pathlib import Path


def sed_substitute(
    lines: list[str],
    pattern: str,
    replacement: str,
    global_replace: bool = False,
    ignore_case: bool = False,
) -> list[str]:
    """Simule `sed 's/pattern/replacement/[g][I]'` sur chaque ligne."""
    raise NotImplementedError(
        "À toi de jouer : utilise re.compile et sub(..., count=0 si global_replace sinon 1)."
    )


def sed_delete(
    lines: list[str],
    pattern: str | None = None,
    line_range: tuple[int, int] | None = None,
) -> list[str]:
    """Simule `sed '/pattern/d'` ou `sed 'debut,fin d'` (numéros à partir de 1)."""
    raise NotImplementedError(
        "À toi de jouer : supprime les lignes qui correspondent au motif ou à la plage."
    )


def sed_print_range(lines: list[str], start: int, end: int) -> list[str]:
    """Simule `sed -n 'start,end p'` (1-indexé inclusif)."""
    raise NotImplementedError(
        "À toi de jouer : valide start/end et ne garde que les lignes entre start et end."
    )


def sed_in_place_backup(
    file_path: Path,
    pattern: str,
    replacement: str,
    backup_ext: str = ".bak",
) -> Path:
    """Simule `sed -i.bak 's/pattern/replacement/g' file_path` et renvoie le chemin de sauvegarde."""
    raise NotImplementedError(
        "À toi de jouer : écris la sauvegarde, applique sed_substitute global et réécris file_path."
    )
