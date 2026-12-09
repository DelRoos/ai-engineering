"""Solution de référence : gérer les commandes avec des listes et du slicing.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def first_and_last(orders: list[int]) -> list[int]:
    """Renvoie une liste contenant le premier et le dernier montant.

    Args:
        orders: liste non vide de montants en FCFA.

    Returns:
        Une liste à deux éléments : [premier, dernier].

    Raises:
        ValueError: si la liste orders est vide.
    """
    if not orders:
        raise ValueError("La liste des commandes ne doit pas être vide.")
    # On utilise l'indice 0 pour le début et -1 pour la fin
    return [orders[0], orders[-1]]


def slice_orders(orders: list[int], start: int, end: int) -> list[int]:
    """Extrait une tranche de commandes entre start (inclus) et end (exclu).

    Args:
        orders: liste des montants de commandes en FCFA.
        start: indice de début (>= 0).
        end: indice de fin (>= 0).

    Returns:
        La sous-liste extraite par slicing.

    Raises:
        ValueError: si start ou end est négatif.
    """
    if start < 0 or end < 0:
        raise ValueError("Les bornes start et end doivent être positives ou nulles.")
    return orders[start:end]


def every_second_from(items: list[str], start: int) -> list[str]:
    """Renvoie un élément sur deux à partir de l'indice start.

    Args:
        items: liste de libellés ou de codes de lots.
        start: indice de départ (>= 0).

    Returns:
        La sous-liste contenant un élément sur deux depuis start.

    Raises:
        ValueError: si start est négatif.
    """
    if start < 0:
        raise ValueError("L'indice de départ start doit être positif ou nul.")
    # Le pas 2 permet de sauter un élément sur deux
    return items[start::2]
