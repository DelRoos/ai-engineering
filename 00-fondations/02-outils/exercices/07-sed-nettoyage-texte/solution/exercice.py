"""Solution de référence : nettoyer et transformer du texte avec sed.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

import re
from pathlib import Path


def sed_substitute(
    lines: list[str],
    pattern: str,
    replacement: str,
    global_replace: bool = False,
    ignore_case: bool = False,
) -> list[str]:
    """Simule `sed 's/pattern/replacement/[g][I]'` sur chaque ligne."""
    flags = re.IGNORECASE if ignore_case else 0
    count = 0 if global_replace else 1
    compiled = re.compile(pattern, flags)
    return [compiled.sub(replacement, line, count=count) for line in lines]


def sed_delete(
    lines: list[str],
    pattern: str | None = None,
    line_range: tuple[int, int] | None = None,
) -> list[str]:
    """Simule `sed '/pattern/d'` ou `sed 'debut,fin d'` (numéros à partir de 1)."""
    if pattern is None and line_range is None:
        raise ValueError("Indique au moins un motif ou une plage de lignes à supprimer.")

    if line_range is not None:
        start, end = line_range
        if start < 1 or end < start:
            raise ValueError(f"Plage de lignes invalide : {line_range!r}")
    else:
        start, end = 0, -1

    compiled = re.compile(pattern) if pattern is not None else None
    kept: list[str] = []
    for idx, line in enumerate(lines, start=1):
        match_pattern = compiled is not None and compiled.search(line) is not None
        in_range = line_range is not None and start <= idx <= end
        if not (match_pattern or in_range):
            kept.append(line)
    return kept


def sed_print_range(lines: list[str], start: int, end: int) -> list[str]:
    """Simule `sed -n 'start,end p'` (1-indexé inclusif)."""
    if start < 1 or end < start:
        raise ValueError(f"Plage de lignes invalide : ({start}, {end})")
    return [line for idx, line in enumerate(lines, start=1) if start <= idx <= end]


def sed_in_place_backup(
    file_path: Path,
    pattern: str,
    replacement: str,
    backup_ext: str = ".bak",
) -> Path:
    """Simule `sed -i.bak 's/pattern/replacement/g' file_path` et renvoie le chemin de sauvegarde."""
    if not backup_ext:
        raise ValueError("backup_ext ne doit pas être vide.")
    original = file_path.read_text(encoding="utf-8")
    backup_path = file_path.with_name(file_path.name + backup_ext)
    backup_path.write_text(original, encoding="utf-8")

    lines = original.splitlines()
    updated_lines = sed_substitute(lines, pattern, replacement, global_replace=True)
    updated_text = "\n".join(updated_lines) + ("\n" if original.endswith("\n") else "")
    file_path.write_text(updated_text, encoding="utf-8")
    return backup_path
