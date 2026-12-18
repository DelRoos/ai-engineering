"""Solution de référence : lire et filtrer des fichiers avec cat et grep.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

import re
from pathlib import Path


def number_lines(lines: list[str]) -> list[str]:
    """Numérote les lignes à partir de 1, comme `cat -n` (format `n: ligne`)."""
    return [f"{idx}: {line}" for idx, line in enumerate(lines, start=1)]


def grep_lines(
    lines: list[str],
    pattern: str,
    ignore_case: bool = False,
    invert: bool = False,
    line_numbers: bool = False,
    count_only: bool = False,
) -> list[str] | int:
    """Filtre `lines` selon une expression régulière comme `grep` (`-i`, `-v`, `-n`, `-c`)."""
    flags = re.IGNORECASE if ignore_case else 0
    compiled = re.compile(pattern, flags)

    matched: list[str] = []
    for idx, line in enumerate(lines, start=1):
        found = compiled.search(line) is not None
        keep = (not found) if invert else found
        if keep:
            matched.append(f"{idx}:{line}" if line_numbers else line)

    if count_only:
        return len(matched)
    return matched


def grep_directory(
    root: Path,
    pattern: str,
    ignore_case: bool = False,
    invert: bool = False,
) -> list[str]:
    """Parcourt récursivement les fichiers de `root` comme `grep -rn`."""
    results: list[str] = []
    files = sorted(p for p in root.rglob("*") if p.is_file())
    for path in files:
        rel = path.relative_to(root).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        hits = grep_lines(
            lines,
            pattern,
            ignore_case=ignore_case,
            invert=invert,
            line_numbers=True,
        )
        assert isinstance(hits, list)
        for hit in hits:
            results.append(f"{rel}:{hit}")
    return results
