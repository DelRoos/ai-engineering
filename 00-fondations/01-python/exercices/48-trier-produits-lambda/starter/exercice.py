"""Exercice : trier et filtrer un catalogue de produits avec lambda et fonctions en argument.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/48-trier-produits-lambda
"""

from collections.abc import Callable


def sort_products(
    products: list[dict[str, object]],
    key_fn: Callable[[dict[str, object]], object],
    reverse: bool = False,
) -> list[dict[str, object]]:
    """Renvoie une nouvelle liste de produits triée selon key_fn.

    Args:
        products: liste de dictionnaires représentant des produits.
        key_fn: fonction qui extrait la clé de tri d'un produit.
        reverse: True pour trier par ordre décroissant.

    Returns:
        Nouvelle liste triée sans modifier la liste d'origine.
    """
    raise NotImplementedError("À toi de jouer : utilise sorted(products, key=key_fn, reverse=reverse).")


def filter_products(
    products: list[dict[str, object]],
    predicate: Callable[[dict[str, object]], bool],
) -> list[dict[str, object]]:
    """Filtre les produits qui satisfont le prédicat donné.

    Args:
        products: liste de dictionnaires représentant des produits.
        predicate: fonction qui renvoie True si le produit doit être gardé.

    Returns:
        Nouvelle liste contenant uniquement les produits retenus.
    """
    raise NotImplementedError("À toi de jouer : garde les éléments pour lesquels predicate(p) vaut True.")


def sort_by_stock_then_price(
    products: list[dict[str, object]],
) -> list[dict[str, object]]:
    """Trie les produits par stock décroissant, puis par prix croissant.

    Args:
        products: liste de produits avec les clés 'stock' (int) et 'price' (int).

    Returns:
        Nouvelle liste triée selon ces deux critères.
    """
    raise NotImplementedError("À toi de jouer : trie avec une lambda renvoyant (-stock, price).")


def transform_prices(
    prices: list[int],
    transform: Callable[[int], int],
) -> list[int]:
    """Applique une fonction de transformation à chaque prix de la liste.

    Args:
        prices: liste de prix entiers (>= 0).
        transform: fonction appliquée à chaque prix.

    Returns:
        Nouvelle liste des prix transformés.

    Raises:
        ValueError: si un prix d'entrée est négatif.
    """
    # Contrôle fourni. Garde ces lignes.
    for price in prices:
        if price < 0:
            raise ValueError("Chaque prix doit être positif ou nul.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : applique transform à chaque prix.")
