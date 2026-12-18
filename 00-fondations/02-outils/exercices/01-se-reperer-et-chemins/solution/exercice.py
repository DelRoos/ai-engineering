"""Solution de référence : se repérer dans les dossiers et fichiers cachés.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations


def resolve_cd(
    current_dir: str,
    old_dir: str | None,
    target: str,
    home: str = "/home/awa",
) -> tuple[str, str]:
    """Simule la commande `cd` et renvoie `(nouveau_dossier, ancien_dossier)`."""
    if not target:
        return home, current_dir

    if target == "-":
        if not old_dir:
            raise ValueError("OLDPWD n'est pas défini : aucun dossier précédent.")
        return old_dir, current_dir

    if target == "~":
        return home, current_dir

    if target.startswith("~/"):
        raw_path = home.rstrip("/") + "/" + target[2:]
    elif target.startswith("/"):
        raw_path = target
    else:
        raw_path = current_dir.rstrip("/") + "/" + target

    parts: list[str] = []
    for segment in raw_path.split("/"):
        if segment in ("", "."):
            continue
        if segment == "..":
            if parts:
                parts.pop()
        else:
            parts.append(segment)

    new_dir = "/" + "/".join(parts)
    return new_dir, current_dir


def list_visible_entries(
    entries: list[str],
    show_all: bool = False,
    almost_all: bool = False,
) -> list[str]:
    """Filtre et trie une liste d'entrées selon `ls`, `ls -a` ou `ls -A`."""
    if show_all:
        visible = set(entries) | {".", ".."}
        return sorted(visible)

    if almost_all:
        visible = {entry for entry in entries if entry not in {".", ".."}}
        return sorted(visible)

    visible = {entry for entry in entries if not entry.startswith(".")}
    return sorted(visible)
