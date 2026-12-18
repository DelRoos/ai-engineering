"""Solution de référence : jokers du shell et gestion des fichiers.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

import fnmatch
import shlex
import shutil
from pathlib import Path


def expand_glob(filenames: list[str], pattern: str) -> list[str]:
    """Simule l'expansion de jokers Bash (`*`, `?`, `[...]`) dans un dossier."""
    include_hidden = pattern.startswith(".")
    matches: list[str] = []
    for name in filenames:
        if name.startswith(".") and not include_hidden:
            continue
        if fnmatch.fnmatchcase(name, pattern):
            matches.append(name)
    return sorted(matches)


def _split_flags(args: list[str]) -> tuple[set[str], list[str]]:
    """Sépare les options courtes (`-p`, `-r`) des arguments positionnels."""
    flags: set[str] = set()
    positional: list[str] = []
    for arg in args:
        if arg.startswith("-") and len(arg) > 1:
            flags.update(arg[1:])
        else:
            positional.append(arg)
    return flags, positional


def apply_file_command(root: Path, command: str) -> str:
    """Exécute une commande de gestion de fichiers (`mkdir`, `touch`, `cp`, `mv`, `rmdir`, `rm`)."""
    tokens = shlex.split(command)
    if not tokens:
        raise ValueError("Commande vide.")

    cmd, rest = tokens[0], tokens[1:]
    flags, args = _split_flags(rest)

    if cmd == "mkdir":
        parents = "p" in flags
        for rel in args:
            (root / rel).mkdir(parents=parents, exist_ok=parents)
        return "OK"

    if cmd == "touch":
        for rel in args:
            (root / rel).touch()
        return "OK"

    if cmd == "cp":
        if len(args) != 2:
            raise ValueError("cp attend exactement une source et une destination.")
        src = root / args[0]
        dst = root / args[1]
        if src.is_dir():
            if "r" not in flags:
                raise IsADirectoryError(f"cp: -r non précisé ; dossier ignoré '{args[0]}'")
            target = dst / src.name if dst.is_dir() else dst
            shutil.copytree(src, target)
        else:
            target = dst / src.name if dst.is_dir() else dst
            shutil.copy2(src, target)
        return "OK"

    if cmd == "mv":
        if len(args) != 2:
            raise ValueError("mv attend exactement une source et une destination.")
        src = root / args[0]
        dst = root / args[1]
        target = dst / src.name if dst.is_dir() else dst
        shutil.move(str(src), str(target))
        return "OK"

    if cmd == "rmdir":
        for rel in args:
            (root / rel).rmdir()
        return "OK"

    if cmd == "rm":
        for rel in args:
            target = root / rel
            if target.is_dir():
                if "r" not in flags:
                    raise IsADirectoryError(f"rm: impossible de supprimer '{rel}' : est un dossier")
                shutil.rmtree(target)
            else:
                target.unlink()
        return "OK"

    raise ValueError(f"Commande inconnue : {cmd}")
