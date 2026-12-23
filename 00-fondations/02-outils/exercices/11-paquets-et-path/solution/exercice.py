"""Solution de référence : paquets apt/pip, sudo et résolution dans $PATH.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

_SUDO_APT_SUBCOMMANDS = {"update", "install", "remove", "autoremove", "upgrade"}
_READONLY_APT_SUBCOMMANDS = {"search", "show", "list"}


def resolve_command_in_path(
    command: str,
    path_env: str,
    executables_by_dir: dict[str, set[str] | list[str]],
) -> dict[str, object]:
    """Simule la recherche d'une commande dans `$PATH` (de gauche à droite)."""
    if not command:
        raise ValueError("Le nom de commande ne peut pas être vide.")

    if "/" in command:
        dir_part, base_name = command.rsplit("/", 1)
        lookup_dir = "/" if dir_part == "" else dir_part
        found = base_name in executables_by_dir.get(lookup_dir, ())
        return {
            "found": found,
            "path": command if found else None,
            "exit_code": 0 if found else 127,
            "searched_in_path": False,
        }

    for raw_dir in path_env.split(":"):
        directory = "." if raw_dir == "" else raw_dir
        if command in executables_by_dir.get(directory, ()):
            full_path = f"/{command}" if directory == "/" else f"{directory}/{command}"
            return {
                "found": True,
                "path": full_path,
                "exit_code": 0,
                "searched_in_path": True,
            }

    return {
        "found": False,
        "path": None,
        "exit_code": 127,
        "searched_in_path": True,
    }


def prepend_to_path(current_path: str, new_dir: str) -> str:
    """Ajoute `new_dir` en tête de `$PATH` sans écraser les dossiers existants."""
    cleaned_dir = new_dir.strip()
    if not cleaned_dir or ":" in cleaned_dir:
        raise ValueError(f"Dossier invalide pour PATH : {new_dir!r}.")

    existing = [part for part in current_path.split(":") if part and part != cleaned_dir]
    return ":".join([cleaned_dir, *existing])


def diagnose_apt_command(command_line: str, index_updated: bool = True) -> dict[str, object]:
    """Diagnostique une commande `apt` ou `pip` (besoin de `sudo`, index à jour)."""
    tokens = command_line.strip().split()
    if not tokens:
        raise ValueError("La ligne de commande est vide.")

    uses_sudo = tokens[0] == "sudo"
    cmd = tokens[1:] if uses_sudo else tokens
    if not cmd:
        raise ValueError("Aucune commande après sudo.")

    tool = cmd[0]
    if tool == "pip":
        if uses_sudo:
            return {
                "ok": False,
                "manager": "pip",
                "reason": "Ne jamais lancer sudo pip : installe dans un venv sans sudo.",
                "suggestion": " ".join(cmd),
            }
        return {
            "ok": True,
            "manager": "pip",
            "reason": "Commande pip valide sans sudo.",
            "suggestion": None,
        }

    if tool not in {"apt", "apt-get"} or len(cmd) < 2:
        raise ValueError(f"Commande non reconnue : {command_line!r}.")

    subcommand = cmd[1]
    if subcommand in _READONLY_APT_SUBCOMMANDS:
        return {
            "ok": True,
            "manager": "apt",
            "reason": f"Lecture de l'index ({subcommand}) sans sudo nécessaire.",
            "suggestion": None,
        }

    if subcommand in _SUDO_APT_SUBCOMMANDS:
        if not uses_sudo:
            return {
                "ok": False,
                "manager": "apt",
                "reason": "Permission denied : sudo est requis pour modifier les paquets système.",
                "suggestion": f"sudo {' '.join(cmd)}",
            }
        if subcommand == "install" and not index_updated:
            return {
                "ok": False,
                "manager": "apt",
                "reason": "Index local périmé : exécute d'abord sudo apt update.",
                "suggestion": f"sudo apt update && sudo {' '.join(cmd)}",
            }
        return {
            "ok": True,
            "manager": "apt",
            "reason": f"Commande {subcommand} valide avec sudo.",
            "suggestion": None,
        }

    raise ValueError(f"Sous-commande apt inconnue : {subcommand!r}.")
