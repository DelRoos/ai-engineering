"""Solution de référence : simuler le service et l'épargne avec while.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def serve_clients(initial_stock: int, batch_size: int) -> int:
    """Calcule combien de clients peuvent être servis avec un stock donné.

    Args:
        initial_stock: nombre de beignets disponibles au départ.
        batch_size: nombre de beignets par sachet vendu (strictement positif).

    Returns:
        Le nombre de sachets complets servis.

    Raises:
        ValueError: si batch_size <= 0.
    """
    if batch_size <= 0:
        raise ValueError("La taille du sachet doit être strictement positive.")

    stock = initial_stock
    clients = 0
    # Tant qu'il reste assez de beignets pour un sachet complet, on sert un client
    while stock >= batch_size:
        stock -= batch_size
        clients += 1
    return clients


def days_to_reach_target(daily_profit: int, target: int) -> int:
    """Calcule le nombre de jours nécessaires pour atteindre un objectif d'épargne.

    Args:
        daily_profit: somme économisée chaque jour en FCFA.
        target: objectif d'épargne à atteindre ou dépasser en FCFA.

    Returns:
        Le nombre de jours nécessaires (0 si target <= 0).

    Raises:
        ValueError: si target > 0 et daily_profit <= 0.
    """
    if target <= 0:
        return 0
    if daily_profit <= 0:
        raise ValueError("Le bénéfice journalier doit être strictement positif.")

    saved = 0
    days = 0
    # On cumule les économies jour après jour jusqu'à atteindre l'objectif
    while saved < target:
        saved += daily_profit
        days += 1
    return days
