"""Solution de référence : la facture du cahier d'Ibrahima.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def compute_invoice_total(unit_price: int, quantity: int, discount: int) -> int:
    """Calcule le montant total d'une facture en FCFA après remise.

    Args:
        unit_price: prix d'une unité en FCFA.
        quantity: nombre d'unités achetées.
        discount: remise fixe accordée en FCFA.

    Returns:
        Le montant net à payer en FCFA.
    """
    # On calcule d'abord le sous-total, puis on retire la remise.
    subtotal = unit_price * quantity
    total = subtotal - discount
    return total
