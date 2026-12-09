"""Solution de référence : filtrer et transformer avec des compréhensions de liste.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def clean_product_names(raw_names: list[str]) -> list[str]:
    """Nettoie et normalise une liste de noms de produits.

    Args:
        raw_names: liste brute de noms (avec espaces superflus ou chaînes vides).

    Returns:
        Liste des noms nettoyés (strip + capitalize), sans les chaînes vides.
    """
    # On filtre d'abord sur name.strip() pour ignorer les chaînes vides ou blanches
    return [name.strip().capitalize() for name in raw_names if name.strip()]


def discounted_prices(prices: list[int], discount_percent: int) -> list[int]:
    """Applique une réduction entière en pourcentage à chaque prix.

    Args:
        prices: liste des prix initiaux en FCFA (entiers positifs ou nuls).
        discount_percent: pourcentage de réduction entre 0 et 100 inclus.

    Returns:
        Nouvelle liste des prix réduits (division entière).

    Raises:
        ValueError: si discount_percent est hors [0, 100] ou si un prix est négatif.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Le pourcentage de réduction doit être compris entre 0 et 100.")
    for price in prices:
        if price < 0:
            raise ValueError("Un prix ne peut pas être négatif.")

    return [price * (100 - discount_percent) // 100 for price in prices]


def affordable_products(items: list[tuple[str, int]], max_price: int) -> list[str]:
    """Renvoie les noms des produits dont le prix ne dépasse pas max_price.

    Args:
        items: liste de tuples (nom_produit, prix_fcfa).
        max_price: budget maximal en FCFA (positif ou nul).

    Returns:
        Liste des noms de produits accessibles dans l'ordre d'origine.

    Raises:
        ValueError: si max_price est strictement négatif.
    """
    if max_price < 0:
        raise ValueError("Le prix maximal ne peut pas être négatif.")

    return [name for name, price in items if price <= max_price]
