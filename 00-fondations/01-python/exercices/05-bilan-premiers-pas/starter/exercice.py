"""Exercice : bilan d'une livraison à Adjamé.

Complète la fonction ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/05-bilan-premiers-pas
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
    raise NotImplementedError("À toi de jouer : vérifie les types, calcule et formate le bilan.")
