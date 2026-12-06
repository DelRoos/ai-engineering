"""Solution de référence : calcul de remise et frais de livraison.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    # On calcule d'abord le sous-total des boîtes, puis on applique la remise
    # avec des parenthèses pour que la soustraction passe avant la multiplication.
    subtotal = unit_price * quantity
    discounted_subtotal = subtotal * (1 - discount_percent / 100)
    # Les frais de livraison s'ajoutent après la remise.
    return discounted_subtotal + delivery_fee
