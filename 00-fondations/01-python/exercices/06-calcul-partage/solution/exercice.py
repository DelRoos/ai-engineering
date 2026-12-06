"""Solution de référence : partage des beignets et capacité du plateau.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def split_into_boxes(total_beignets: int, box_size: int) -> tuple[int, int]:
    """Répartit les beignets dans des boîtes pleines et calcule le reste.

    Args:
        total_beignets: nombre total de beignets préparés (entier >= 0).
        box_size: nombre de beignets par boîte (entier > 0).

    Returns:
        Un couple (boîtes_pleines, beignets_restants).
    """
    if box_size <= 0:
        raise ValueError("La taille d'une boîte doit être strictement positive.")
    # La division entière donne le nombre de boîtes complètes.
    full_boxes = total_beignets // box_size
    # Le modulo donne les beignets qui ne remplissent pas une boîte.
    leftover = total_beignets % box_size
    return full_boxes, leftover


def compute_tray_capacity(side_count: int) -> int:
    """Calcule la capacité d'un plateau carré de côté side_count.

    Args:
        side_count: nombre de beignets sur un côté du plateau (entier >= 0).

    Returns:
        Le nombre total de beignets que le plateau peut contenir.
    """
    # Un plateau carré contient côté puissance 2 beignets.
    return side_count ** 2
