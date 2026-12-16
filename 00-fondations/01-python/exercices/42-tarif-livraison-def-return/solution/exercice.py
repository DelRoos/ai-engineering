"""Solution de référence : calculer des tarifs de livraison avec des fonctions.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def calculate_delivery_fee(distance_km: float, rate_per_km: int) -> int:
    """Calcule le tarif d'une livraison avec un minimum de 500 FCFA.

    Args:
        distance_km: distance du trajet en kilomètres (positive ou nulle).
        rate_per_km: tarif au kilomètre en FCFA (strictement positif).

    Returns:
        Montant entier de la livraison en FCFA (au moins 500).

    Raises:
        ValueError: si distance_km < 0 ou rate_per_km <= 0.
    """
    if distance_km < 0:
        raise ValueError("La distance ne peut pas être négative.")
    if rate_per_km <= 0:
        raise ValueError("Le tarif au kilomètre doit être strictement positif.")

    raw_fee = round(distance_km * rate_per_km)
    # Le tarif plancher garantit un minimum de 500 FCFA par course
    return max(500, raw_fee)


def is_free_delivery(order_amount: int, threshold: int) -> bool:
    """Indique si une commande bénéficie de la livraison gratuite.

    Args:
        order_amount: montant de la commande en FCFA (positif ou nul).
        threshold: seuil minimal pour la gratuité en FCFA (positif ou nul).

    Returns:
        True si order_amount est supérieur ou égal à threshold, False sinon.

    Raises:
        ValueError: si order_amount < 0 ou threshold < 0.
    """
    if order_amount < 0:
        raise ValueError("Le montant de la commande ne peut pas être négatif.")
    if threshold < 0:
        raise ValueError("Le seuil de gratuité ne peut pas être négatif.")

    return order_amount >= threshold


def format_receipt(client_name: str, amount: int) -> str:
    """Formate une ligne de reçu pour un client.

    Args:
        client_name: nom du client.
        amount: montant total à payer en FCFA.

    Returns:
        Chaîne formatée « Client : <nom> | Total : <montant> FCFA ».
    """
    return f"Client : {client_name} | Total : {amount} FCFA"
