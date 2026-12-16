"""Solution de référence : trier et filtrer un catalogue de produits avec lambda et fonctions en argument.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    return sorted(products, key=key_fn, reverse=reverse)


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
    return [product for product in products if predicate(product)]


def sort_by_stock_then_price(
    products: list[dict[str, object]],
) -> list[dict[str, object]]:
    """Trie les produits par stock décroissant, puis par prix croissant.

    Args:
        products: liste de produits avec les clés 'stock' (int) et 'price' (int).

    Returns:
        Nouvelle liste triée selon ces deux critères.
    """
    # Le signe moins inverse l'ordre sur stock pour trier du plus grand au plus petit
    return sorted(
        products,
        key=lambda product: (-int(product["stock"]), int(product["price"])),
    )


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
    for price in prices:
        if price < 0:
            raise ValueError("Chaque prix doit être positif ou nul.")
    return [transform(price) for price in prices]
