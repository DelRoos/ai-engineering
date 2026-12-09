"""Solution de référence : compréhensions imbriquées, dictionnaires et ensembles.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def flatten_and_filter_items(baskets: list[list[str]], min_length: int = 1) -> list[str]:
    """Aplatit une liste de paniers en une liste d'articles nettoyés et assez longs.

    Args:
        baskets: liste de paniers, chaque panier étant une liste de noms d'articles.
        min_length: longueur minimale (strictement positive) après .strip().

    Returns:
        Liste plate des articles nettoyés dont la longueur vaut au moins min_length.

    Raises:
        ValueError: si min_length < 1.
    """
    if min_length < 1:
        raise ValueError("min_length doit être supérieur ou égal à 1.")

    return [
        item.strip()
        for basket in baskets
        for item in basket
        if len(item.strip()) >= min_length
    ]


def build_price_index(products: list[tuple[str, int]]) -> dict[str, int]:
    """Construit un dictionnaire {produit: prix} à partir d'une liste de couples.

    Args:
        products: liste de tuples (nom_produit, prix_fcfa).

    Returns:
        Dictionnaire associant chaque nom nettoyé à son prix.

    Raises:
        ValueError: si un nom nettoyé est vide ou si un prix est strictement négatif.
    """
    for name, price in products:
        if not name.strip():
            raise ValueError("Un nom de produit ne peut pas être vide.")
        if price < 0:
            raise ValueError("Un prix ne peut pas être négatif.")

    return {name.strip(): price for name, price in products}


def unique_categories(items: list[dict[str, str]]) -> set[str]:
    """Extrait l'ensemble des catégories uniques en minuscules.

    Args:
        items: liste de dictionnaires décrivant des articles (clé "category" possible).

    Returns:
        Ensemble (set) des catégories nettoyées et mises en minuscules, sans vide.
    """
    return {
        item["category"].strip().lower()
        for item in items
        if item.get("category", "").strip()
    }
