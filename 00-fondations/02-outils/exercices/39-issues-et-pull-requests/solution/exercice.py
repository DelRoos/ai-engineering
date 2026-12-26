"""Solution de référence : lire une pull request et vérifier un rapport de bug."""

from __future__ import annotations

# Les neuf mots-clés de fermeture listés par la documentation de GitHub
# (leçon « Les issues : signaler et suivre un problème »).
CLOSING_KEYWORDS = [
    "close",
    "closes",
    "closed",
    "fix",
    "fixes",
    "fixed",
    "resolve",
    "resolves",
    "resolved",
]

# Les quatre rubriques d'un rapport de bug, dans l'ordre de la leçon.
BUG_REPORT_SECTIONS = [
    "Étapes pour reproduire",
    "Résultat attendu",
    "Résultat obtenu",
    "Versions",
]


def _is_closing_keyword(word: str) -> bool:
    """Dit si un mot est un mot-clé de fermeture, avec ou sans deux-points final."""
    # removesuffix() retire « : » s'il est à la fin, et ne fait rien sinon.
    word = word.removesuffix(":")
    # Les majuscules sont acceptées : on compare en minuscules.
    return word.lower() in CLOSING_KEYWORDS


def _issue_number(word: str) -> int | None:
    """Renvoie le numéro d'un renvoi « #12 », ou None si le mot n'en est pas un.

    Le numéro, ce sont les chiffres écrits juste après « # ». Il s'arrête au
    premier caractère qui n'est pas un chiffre (une virgule, un point…).
    """
    if not word.startswith("#"):
        return None
    digits = ""
    for char in word[1:]:
        if not char.isdigit():
            break
        digits += char
    if digits == "":
        return None
    return int(digits)


def find_closed_issues(description: str) -> list[int]:
    """Renvoie les numéros des issues du dépôt que la pull request fermera.

    Un renvoi ne ferme une issue que s'il suit directement un mot-clé de
    fermeture. Les numéros sont renvoyés triés, chacun une seule fois.
    """
    # split() sans argument coupe sur les espaces et les sauts de ligne.
    words = description.split()
    numbers = set()
    # On s'arrête à l'avant-dernier mot : un mot-clé doit avoir un mot après lui.
    for position in range(len(words) - 1):
        if not _is_closing_keyword(words[position]):
            continue
        number = _issue_number(words[position + 1])
        if number is not None:
            numbers.add(number)
    return sorted(numbers)


def _section_title(line: str) -> str | None:
    """Renvoie le titre d'une ligne « ## Titre », en minuscules, ou None.

    Les espaces en trop (début, fin, espaces répétés) ne comptent pas.
    Seul « ## » suivi d'une espace fait un titre de rubrique :
    « # Titre », « ### Titre » et « ##Titre » n'en sont pas.
    """
    words = line.split()
    if not words or words[0] != "##":
        return None
    return " ".join(words[1:]).lower()


def find_missing_sections(report: str) -> list[str]:
    """Renvoie les rubriques de BUG_REPORT_SECTIONS qui manquent dans le rapport.

    Une rubrique est présente si son titre « ## » est suivi d'au moins une
    ligne non vide avant le titre « ## » suivant. Une rubrique vide manque.
    """
    # Titres (en minuscules) des rubriques qui ont un contenu.
    filled = set()
    current = None
    for line in report.splitlines():
        title = _section_title(line)
        if title is not None:
            current = title
        elif current is not None and line.strip() != "":
            filled.add(current)

    missing = []
    for section in BUG_REPORT_SECTIONS:
        if section.lower() not in filled:
            missing.append(section)
    return missing
