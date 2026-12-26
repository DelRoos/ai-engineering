"""Solution de référence : vérifier les messages de commit et les noms de branche."""

from __future__ import annotations

# Limites enseignées dans la leçon « Écrire de bons messages de commit ».
MAX_TITLE_LENGTH = 50
MAX_BODY_LINE_LENGTH = 72


def _is_blank(line: str) -> bool:
    """Dit si une ligne est vide ou faite seulement d'espaces."""
    return line.strip() == ""


def check_commit_message(message: str) -> list[str]:
    """Renvoie la liste des problèmes d'un message de commit.

    Codes possibles, toujours dans cet ordre :
    "titre-trop-long", "ligne-vide-manquante", "ligne-corps-trop-longue".
    Un message vide donne seulement ["message-vide"].
    """
    lines = message.splitlines()

    # Comme Git, on ignore les lignes vides au début et à la fin du message.
    while lines and _is_blank(lines[0]):
        lines.pop(0)
    while lines and _is_blank(lines[-1]):
        lines.pop()

    if not lines:
        return ["message-vide"]

    problems = []
    title = lines[0]
    body_lines = lines[1:]

    if len(title) > MAX_TITLE_LENGTH:
        problems.append("titre-trop-long")

    # S'il y a une suite, la deuxième ligne doit être vide.
    if body_lines and not _is_blank(body_lines[0]):
        problems.append("ligne-vide-manquante")

    # Le code n'apparaît qu'une fois, même si plusieurs lignes sont trop longues.
    for line in body_lines:
        if len(line) > MAX_BODY_LINE_LENGTH:
            problems.append("ligne-corps-trop-longue")
            break

    return problems


def _check_word(word: str, what: str, title: str) -> None:
    """Lève ValueError si `word` (le type ou l'étendue) est vide ou mal formé."""
    if word == "":
        raise ValueError(f"{what} est vide dans le titre {title!r}.")
    for forbidden in (" ", "(", ")"):
        if forbidden in word:
            raise ValueError(
                f"{what} {word!r} contient {forbidden!r} dans le titre {title!r}."
            )


def parse_conventional(title: str) -> dict[str, str | None]:
    """Découpe un titre Conventional Commits en type, étendue et description.

    Formes acceptées : "type: description" et "type(étendue): description".
    Lève ValueError si le titre ne suit pas l'une de ces formes.
    """
    # Le premier « deux-points suivi d'un espace » sépare l'en-tête de la description.
    parts = title.split(": ", maxsplit=1)
    if len(parts) < 2:
        raise ValueError(
            f"Le titre {title!r} n'a pas la forme « type: description » "
            "(il manque « : », deux-points suivi d'un espace)."
        )
    head = parts[0]
    description = parts[1].strip()
    if description == "":
        raise ValueError(f"La description est vide dans le titre {title!r}.")

    # Étendue facultative : « type(étendue) ».
    open_position = head.find("(")
    if open_position != -1 and head.endswith(")"):
        commit_type = head[:open_position]
        scope = head[open_position + 1 : -1]
        _check_word(scope, "L'étendue", title)
    else:
        commit_type = head
        scope = None
    _check_word(commit_type, "Le type", title)

    return {"type": commit_type, "scope": scope, "description": description}


def check_branch_name(name: str) -> list[str]:
    """Renvoie la liste des problèmes d'un nom de branche.

    Codes possibles, toujours dans cet ordre : "espace", "majuscule".
    Un nom vide (ou fait seulement d'espaces) donne seulement ["nom-vide"].
    """
    if name.strip() == "":
        return ["nom-vide"]

    problems = []
    if " " in name:
        problems.append("espace")
    # Un nom sans majuscule ne change pas quand on le passe en minuscules.
    if name != name.lower():
        problems.append("majuscule")
    return problems
