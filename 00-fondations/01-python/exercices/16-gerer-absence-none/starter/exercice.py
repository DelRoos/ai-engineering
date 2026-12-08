"""Exercice : gérer les valeurs absentes avec None et pass.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/16-gerer-absence-none
"""


def format_price(amount: int | None) -> str:
    """Formate un prix en FCFA ou indique qu'il n'est pas encore fixé.

    Args:
        amount: montant en FCFA, ou None si le prix n'est pas encore fixé.

    Returns:
        "Prix non fixé" si amount vaut None, sinon "<amount> FCFA".
    """
    raise NotImplementedError("À toi de jouer : teste si amount is None.")


def apply_discount(price: int, discount: int | None) -> int:
    """Applique une remise éventuelle sur un prix sans descendre sous 0.

    Args:
        price: prix initial en FCFA.
        discount: montant de la remise en FCFA, ou None si aucune remise.

    Returns:
        Le prix final (jamais négatif).
    """
    raise NotImplementedError("À toi de jouer : gère le cas où discount is None.")
