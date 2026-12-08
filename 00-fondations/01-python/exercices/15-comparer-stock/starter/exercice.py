"""Exercice : comparer les stocks et décider de l'état.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/15-comparer-stock
"""


def is_stock_sufficient(quantity: int, minimum: int = 20) -> bool:
    """Indique si le stock atteint ou dépasse le seuil minimum.

    Args:
        quantity: nombre de beignets disponibles.
        minimum: seuil minimal souhaité (20 par défaut).

    Returns:
        True si quantity >= minimum, sinon False.
    """
    raise NotImplementedError("À toi de jouer : compare quantity et minimum.")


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
    raise NotImplementedError("À toi de jouer : classe le stock avec if, elif et else.")
