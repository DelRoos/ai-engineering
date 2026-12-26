"""Exercice : lire une pull request et vérifier un rapport de bug.

Complète les deux fonctions ci-dessous, puis lance les tests depuis la racine du dépôt :
    python outils/check.py 00-fondations/02-outils/exercices/39-issues-et-pull-requests
"""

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


def find_closed_issues(description: str) -> list[int]:
    """Renvoie les numéros des issues du dépôt que la pull request fermera.

    Un renvoi ne ferme une issue que s'il suit directement un mot-clé de
    fermeture. Les numéros sont renvoyés triés, chacun une seule fois.
    """
    raise NotImplementedError(
        "À toi de jouer : découpe la description en mots, puis cherche chaque "
        "mot-clé suivi d'un « # » et d'un numéro."
    )


def find_missing_sections(report: str) -> list[str]:
    """Renvoie les rubriques de BUG_REPORT_SECTIONS qui manquent dans le rapport.

    Une rubrique est présente si son titre « ## » est suivi d'au moins une
    ligne non vide avant le titre « ## » suivant. Une rubrique vide manque.
    """
    raise NotImplementedError(
        "À toi de jouer : lis le rapport ligne par ligne, repère les titres « ## » "
        "et note les rubriques qui ont du contenu."
    )
