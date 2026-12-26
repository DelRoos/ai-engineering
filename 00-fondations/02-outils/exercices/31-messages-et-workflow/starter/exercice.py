"""Exercice : vérifier les messages de commit et les noms de branche.

Complète les trois fonctions ci-dessous, puis lance les tests depuis la racine du dépôt :
    python outils/check.py 00-fondations/02-outils/exercices/31-messages-et-workflow
"""

from __future__ import annotations

# Limites enseignées dans la leçon « Écrire de bons messages de commit ».
MAX_TITLE_LENGTH = 50
MAX_BODY_LINE_LENGTH = 72


def check_commit_message(message: str) -> list[str]:
    """Renvoie la liste des problèmes d'un message de commit.

    Codes possibles, toujours dans cet ordre :
    "titre-trop-long", "ligne-vide-manquante", "ligne-corps-trop-longue".
    Un message vide donne seulement ["message-vide"].
    """
    raise NotImplementedError(
        "À toi de jouer : découpe le message en lignes, puis vérifie le titre, "
        "la ligne vide et les lignes du corps."
    )


def parse_conventional(title: str) -> dict[str, str | None]:
    """Découpe un titre Conventional Commits en type, étendue et description.

    Formes acceptées : "type: description" et "type(étendue): description".
    Lève ValueError si le titre ne suit pas l'une de ces formes.
    """
    raise NotImplementedError(
        "À toi de jouer : sépare le titre au premier « : », puis cherche "
        "l'étendue entre parenthèses."
    )


def check_branch_name(name: str) -> list[str]:
    """Renvoie la liste des problèmes d'un nom de branche.

    Codes possibles, toujours dans cet ordre : "espace", "majuscule".
    Un nom vide (ou fait seulement d'espaces) donne seulement ["nom-vide"].
    """
    raise NotImplementedError(
        "À toi de jouer : cherche les espaces et les majuscules dans le nom."
    )
