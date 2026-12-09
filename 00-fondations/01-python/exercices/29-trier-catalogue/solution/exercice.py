"""Solution de référence : trier le catalogue et les ventes avec sorted.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def sort_amounts_desc(amounts: list[int]) -> list[int]:
    """Renvoie une nouvelle liste des montants triés du plus grand au plus petit.

    Args:
        amounts: liste de montants en FCFA.

    Returns:
        Une nouvelle liste triée par ordre décroissant.
    """
    return sorted(amounts, reverse=True)


def sort_by_name_length(names: list[str]) -> list[str]:
    """Trie des noms de produits par longueur croissante sans modifier l'originale.

    Args:
        names: liste des noms d'articles.

    Returns:
        Une nouvelle liste triée du nom le plus court au plus long.
    """
    # sorted conserve l'ordre d'origine en cas d'égalité de longueur
    return sorted(names, key=len)


def top_n_sales(amounts: list[int], n: int) -> list[int]:
    """Renvoie les n plus grosses ventes dans l'ordre décroissant.

    Args:
        amounts: liste des montants de ventes en FCFA.
        n: nombre de ventes à retenir (>= 0).

    Returns:
        Les n plus grands montants (ou tous si n dépasse la taille de la liste).

    Raises:
        ValueError: si n est strictement négatif.
    """
    if n < 0:
        raise ValueError("Le nombre n doit être positif ou nul.")
    return sorted(amounts, reverse=True)[:n]
