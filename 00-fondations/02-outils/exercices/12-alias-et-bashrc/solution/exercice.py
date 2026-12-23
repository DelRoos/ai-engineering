"""Solution de référence : alias bash et fichier ~/.bashrc.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

from pathlib import Path

_FORBIDDEN_NAME_CHARS = set("/$= \t\n\"'")


def _validate_alias_name(name: str) -> None:
    """Vérifie qu'un nom d'alias respecte les règles de Bash."""
    if not name or any(ch in _FORBIDDEN_NAME_CHARS for ch in name):
        raise ValueError(f"Nom d'alias invalide : {name!r}.")


def parse_alias_definition(line: str) -> tuple[str, str]:
    """Analyse une ligne `alias nom='commande'` et renvoie `(nom, commande)`."""
    stripped = line.strip()
    if not stripped.startswith("alias "):
        raise ValueError(f"La ligne doit commencer par 'alias ' : {line!r}.")

    body = stripped[len("alias ") :].lstrip()
    if "=" not in body:
        raise ValueError(f"Signe '=' manquant dans {line!r}.")

    name, raw_value = body.split("=", 1)
    if name.endswith(" ") or raw_value.startswith(" "):
        raise ValueError(f"Aucun espace autorisé autour de '=' dans {line!r}.")

    _validate_alias_name(name)

    if len(raw_value) >= 2 and raw_value[0] == raw_value[-1] and raw_value[0] in {"'", '"'}:
        value = raw_value[1:-1]
    elif "'" not in raw_value and '"' not in raw_value and " " not in raw_value:
        value = raw_value
    else:
        raise ValueError(f"Guillemets mal fermés ou manquants dans {line!r}.")

    return name, value


def expand_alias_command(command_line: str, aliases: dict[str, str]) -> str:
    """Développe un alias sur le premier mot d'une commande simple (ou `\\cmd` pour contourner)."""
    stripped = command_line.strip()
    if not stripped:
        return ""

    parts = stripped.split(maxsplit=1)
    first = parts[0]
    rest = f" {parts[1]}" if len(parts) > 1 else ""

    if first.startswith("\\") and len(first) > 1:
        return f"{first[1:]}{rest}"

    if first in aliases:
        return f"{aliases[first]}{rest}"

    return stripped


def upsert_bashrc_alias(bashrc_path: Path, name: str, command: str) -> str:
    """Ajoute ou met à jour `alias name='command'` dans `bashrc_path` avec guillemets simples."""
    _validate_alias_name(name)
    if "'" in command:
        raise ValueError("La commande ne doit pas contenir d'apostrophe simple (').")

    new_line = f"alias {name}='{command}'"
    if bashrc_path.exists():
        lines = bashrc_path.read_text(encoding="utf-8").splitlines()
    else:
        lines = []

    prefix = f"alias {name}="
    updated = False
    result_lines: list[str] = []
    for line in lines:
        if line.lstrip().startswith(prefix):
            result_lines.append(new_line)
            updated = True
        else:
            result_lines.append(line)

    if not updated:
        result_lines.append(new_line)

    bashrc_path.parent.mkdir(parents=True, exist_ok=True)
    bashrc_path.write_text("\n".join(result_lines) + "\n", encoding="utf-8")
    return new_line
