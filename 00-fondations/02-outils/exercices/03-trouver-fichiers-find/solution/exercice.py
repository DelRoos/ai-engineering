"""Solution de référence : retrouver des fichiers avec find.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

import fnmatch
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
    results: list[str] = []
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if maxdepth is not None and len(rel.parts) > maxdepth:
            continue
        if entry_type == "f" and not path.is_file():
            continue
        if entry_type == "d" and not path.is_dir():
            continue
        if name_pattern is not None:
            if ignore_case:
                matched = fnmatch.fnmatchcase(path.name.lower(), name_pattern.lower())
            else:
                matched = fnmatch.fnmatchcase(path.name, name_pattern)
            if not matched:
                continue
        if min_size_kib is not None and (
            not path.is_file() or path.stat().st_size <= min_size_kib * 1024
        ):
            continue
        results.append(rel.as_posix())
    return sorted(results)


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
    parts = ["find", start_dir]
    if maxdepth is not None:
        parts.extend(["-maxdepth", str(maxdepth)])
    if entry_type is not None:
        if entry_type not in {"f", "d", "l"}:
            raise ValueError(f"Type inconnu pour -type : {entry_type!r}")
        parts.extend(["-type", entry_type])
    if pattern is not None:
        flag = "-iname" if ignore_case else "-name"
        parts.extend([flag, f"'{pattern}'"])
    if exec_cmd is not None:
        terminator = "+" if batch else r"\;"
        parts.extend(["-exec", exec_cmd, "{}", terminator])
    return " ".join(parts)
