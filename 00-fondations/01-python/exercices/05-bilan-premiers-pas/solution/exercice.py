"""Solution de référence : bilan d'une livraison à Adjamé.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def build_delivery_summary(
    item_name: str,
    unit_price: int,
    quantity: int,
    transport_fee: int,
) -> str:
    """Valide les types, calcule le montant net et renvoie une ligne de bilan.

    Args:
        item_name: nom de l'article livré.
        unit_price: prix unitaire en FCFA.
        quantity: nombre d'unités livrées.
        transport_fee: frais de transport en FCFA à déduire.

    Returns:
        Une ligne de bilan formatée en FCFA.

    Raises:
        TypeError: si un argument n'a pas le type attendu (bool exclu pour les entiers).
    """
    # On vérifie le type de chaque donnée avant de lancer le calcul.
    if not isinstance(item_name, str):
        raise TypeError("item_name doit être un texte (str).")
    if isinstance(unit_price, bool) or not isinstance(unit_price, int):
        raise TypeError("unit_price doit être un entier (int).")
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise TypeError("quantity doit être un entier (int).")
    if isinstance(transport_fee, bool) or not isinstance(transport_fee, int):
        raise TypeError("transport_fee doit être un entier (int).")

    gross_amount = unit_price * quantity
    net_amount = gross_amount - transport_fee
    return (
        f"{item_name} | {quantity} x {unit_price} FCFA"
        f" - {transport_fee} FCFA = {net_amount} FCFA"
    )
