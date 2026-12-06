"""Exercice : calcul de remise et frais de livraison.

Complète la fonction ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/07-priorite-remise
"""


def compute_order_total(
    unit_price: int,
    quantity: int,
    discount_percent: float,
    delivery_fee: int,
) -> float:
    """Calcule le montant total d'une commande avec remise puis livraison.

    Args:
        unit_price: prix d'une boîte en FCFA.
        quantity: nombre de boîtes commandées.
        discount_percent: pourcentage de remise appliqué aux boîtes (ex. 10 pour 10 %).
        delivery_fee: frais de livraison fixes en FCFA (non remisés).

    Returns:
        Le montant total à payer en FCFA.
    """
    raise NotImplementedError("À toi de jouer : calcule le total avec remise et livraison.")
