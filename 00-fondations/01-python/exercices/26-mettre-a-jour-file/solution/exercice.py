"""Solution de référence : mettre à jour la file des commandes.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def add_urgent_order(queue: list[str], client: str) -> None:
    """Ajoute un client prioritaire en tête de la file d'attente.

    Args:
        queue: liste des clients en attente (modifiée sur place).
        client: nom du client à placer en première position.

    Raises:
        ValueError: si le nom du client est vide.
    """
    if not client:
        raise ValueError("Le nom du client ne doit pas être vide.")
    # On insère à l'indice 0 pour placer le client en tête de file
    queue.insert(0, client)


def serve_next(queue: list[str]) -> str:
    """Retire et renvoie le premier client de la file d'attente.

    Args:
        queue: liste des clients en attente (modifiée sur place).

    Returns:
        Le nom du client servi.

    Raises:
        ValueError: si la file d'attente est vide.
    """
    if not queue:
        raise ValueError("Impossible de servir : la file d'attente est vide.")
    return queue.pop(0)


def cancel_order(queue: list[str], client: str) -> bool:
    """Annule la première commande trouvée pour un client donné.

    Args:
        queue: liste des clients en attente (modifiée sur place).
        client: nom du client à retirer.

    Returns:
        True si le client a été trouvé et retiré, False sinon.
    """
    if client in queue:
        queue.remove(client)
        return True
    return False
