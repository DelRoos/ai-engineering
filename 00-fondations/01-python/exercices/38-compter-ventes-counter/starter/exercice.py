"""Exercice : compter et comparer des ventes avec Counter.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/38-compter-ventes-counter
"""

from collections import Counter


def count_articles(articles: list[str]) -> dict[str, int]:
    """Compte le nombre d'occurrences de chaque article vendu.

    Args:
        articles: liste des noms d'articles vendus.

    Returns:
        Dictionnaire associant chaque article à son nombre de ventes.
    """
    raise NotImplementedError("À toi de jouer : utilise Counter(articles).")


def top_articles(articles: list[str], n: int) -> list[tuple[str, int]]:
    """Renvoie les n articles les plus vendus, du plus fréquent au moins fréquent.

    Args:
        articles: liste des noms d'articles vendus.
        n: nombre maximal d'articles à renvoyer (positif ou nul).

    Returns:
        Liste de tuples (article, quantite) de longueur au plus n.

    Raises:
        ValueError: si n < 0.
    """
    # Contrôles fournis. Garde ces lignes.
    if n < 0:
        raise ValueError("Le nombre n ne peut pas être négatif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : vérifie n < 0 puis utilise most_common(n).")


def merge_daily_sales(day1: list[str], day2: list[str]) -> dict[str, int]:
    """Additionne les ventes de deux journées.

    Args:
        day1: articles vendus le premier jour.
        day2: articles vendus le deuxième jour.

    Returns:
        Dictionnaire des quantités cumulées sur les deux jours.
    """
    raise NotImplementedError("À toi de jouer : additionne deux Counter.")


def missing_from_delivery(ordered: list[str], delivered: list[str]) -> dict[str, int]:
    """Calcule les articles commandés mais non encore livrés.

    Args:
        ordered: liste des articles commandés.
        delivered: liste des articles effectivement livrés.

    Returns:
        Dictionnaire des articles manquants avec la quantité restante à livrer.
    """
    raise NotImplementedError("À toi de jouer : soustrais deux Counter.")
