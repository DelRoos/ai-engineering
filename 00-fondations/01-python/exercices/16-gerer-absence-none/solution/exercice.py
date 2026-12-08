"""Solution de référence : gérer les valeurs absentes avec None et pass.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def format_price(amount: int | None) -> str:
    """Formate un prix en FCFA ou indique qu'il n'est pas encore fixé.

    Args:
        amount: montant en FCFA, ou None si le prix n'est pas encore fixé.

    Returns:
        "Prix non fixé" si amount vaut None, sinon "<amount> FCFA".
    """
    # On teste avec "is None" pour ne pas confondre 0 FCFA avec une absence de prix
    if amount is None:
        return "Prix non fixé"
    return f"{amount} FCFA"


def apply_discount(price: int, discount: int | None) -> int:
    """Applique une remise éventuelle sur un prix sans descendre sous 0.

    Args:
        price: prix initial en FCFA.
        discount: montant de la remise en FCFA, ou None si aucune remise.

    Returns:
        Le prix final (jamais négatif).
    """
    if discount is None:
        # Aucune remise à appliquer : ce bloc reste volontairement vide avec pass
        pass
    else:
        price = max(0, price - discount)
    return price
