"""Solution de référence : comparer les stocks et décider de l'état.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def is_stock_sufficient(quantity: int, minimum: int = 20) -> bool:
    """Indique si le stock atteint ou dépasse le seuil minimum.

    Args:
        quantity: nombre de beignets disponibles.
        minimum: seuil minimal souhaité (20 par défaut).

    Returns:
        True si quantity >= minimum, sinon False.
    """
    # On renvoie directement le résultat booléen de la comparaison
    return quantity >= minimum


def classify_stock(quantity: int) -> str:
    """Classe le niveau de stock en quatre catégories.

    Args:
        quantity: nombre de beignets disponibles.

    Returns:
        "rupture" si quantity <= 0,
        "faible" si 1 <= quantity < 20,
        "normal" si 20 <= quantity < 50,
        "abondant" si quantity >= 50.
    """
    if quantity <= 0:
        return "rupture"
    elif quantity < 20:
        return "faible"
    elif quantity < 50:
        return "normal"
    else:
        return "abondant"
