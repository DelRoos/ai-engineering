"""Exercice : simuler le service et l'épargne avec while.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/20-simuler-service-while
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
    # Contrôles fournis. Garde ces lignes.
    if batch_size <= 0:
        raise ValueError("La taille du sachet doit être strictement positive.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : utilise une boucle while pour servir les clients.")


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
    # Contrôles fournis. Garde ces lignes.
    if target <= 0:
        return 0
    if daily_profit <= 0:
        raise ValueError("Le bénéfice journalier doit être strictement positif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : compte les jours avec une boucle while.")
