"""Exercice : calculer des tarifs de livraison avec des fonctions.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/42-tarif-livraison-def-return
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
    # Contrôles fournis. Garde ces lignes.
    if distance_km < 0:
        raise ValueError("La distance ne peut pas être négative.")
    if rate_per_km <= 0:
        raise ValueError("Le tarif au kilomètre doit être strictement positif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : calcule round(distance_km * rate_per_km) avec un minimum de 500.")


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
    # Contrôles fournis. Garde ces lignes.
    if order_amount < 0:
        raise ValueError("Le montant de la commande ne peut pas être négatif.")
    if threshold < 0:
        raise ValueError("Le seuil de gratuité ne peut pas être négatif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : renvoie un booléen avec return.")


def format_receipt(client_name: str, amount: int) -> str:
    """Formate une ligne de reçu pour un client.

    Args:
        client_name: nom du client.
        amount: montant total à payer en FCFA.

    Returns:
        Chaîne formatée « Client : <nom> | Total : <montant> FCFA ».
    """
    raise NotImplementedError("À toi de jouer : renvoie une f-string avec return (pas print).")
