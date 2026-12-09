"""Exercice : mettre à jour la file des commandes.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/26-mettre-a-jour-file
"""


def add_urgent_order(queue: list[str], client: str) -> None:
    """Ajoute un client prioritaire en tête de la file d'attente.

    Args:
        queue: liste des clients en attente (modifiée sur place).
        client: nom du client à placer en première position.

    Raises:
        ValueError: si le nom du client est vide.
    """
    raise NotImplementedError("À toi de jouer : insère le client en tête de file.")


def serve_next(queue: list[str]) -> str:
    """Retire et renvoie le premier client de la file d'attente.

    Args:
        queue: liste des clients en attente (modifiée sur place).

    Returns:
        Le nom du client servi.

    Raises:
        ValueError: si la file d'attente est vide.
    """
    raise NotImplementedError("À toi de jouer : retire et renvoie le premier élément.")


def cancel_order(queue: list[str], client: str) -> bool:
    """Annule la première commande trouvée pour un client donné.

    Args:
        queue: liste des clients en attente (modifiée sur place).
        client: nom du client à retirer.

    Returns:
        True si le client a été trouvé et retiré, False sinon.
    """
    raise NotImplementedError("À toi de jouer : vérifie la présence puis retire le client.")
