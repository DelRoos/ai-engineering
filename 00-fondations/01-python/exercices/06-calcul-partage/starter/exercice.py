"""Exercice : partage des beignets et capacité du plateau.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/06-calcul-partage
"""


def split_into_boxes(total_beignets: int, box_size: int) -> tuple[int, int]:
    """Répartit les beignets dans des boîtes pleines et calcule le reste.

    Args:
        total_beignets: nombre total de beignets préparés (entier >= 0).
        box_size: nombre de beignets par boîte (entier > 0).

    Returns:
        Un couple (boîtes_pleines, beignets_restants).
    """
    # Contrôles fournis. Garde ces lignes.
    if box_size <= 0:
        raise ValueError("La taille d'une boîte doit être strictement positive.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : calcule les boîtes pleines et le reste.")


def compute_tray_capacity(side_count: int) -> int:
    """Calcule la capacité d'un plateau carré de côté side_count.

    Args:
        side_count: nombre de beignets sur un côté du plateau (entier >= 0).

    Returns:
        Le nombre total de beignets que le plateau peut contenir.
    """
    raise NotImplementedError("À toi de jouer : calcule la capacité du plateau carré.")
