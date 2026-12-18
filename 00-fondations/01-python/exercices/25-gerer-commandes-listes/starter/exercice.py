"""Exercice : gérer les commandes avec des listes et du slicing.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/25-gerer-commandes-listes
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
    # Contrôles fournis. Garde ces lignes.
    if not orders:
        raise ValueError("La liste des commandes ne doit pas être vide.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : extrais le premier et le dernier élément.")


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
    # Contrôles fournis. Garde ces lignes.
    if start < 0 or end < 0:
        raise ValueError("Les bornes start et end doivent être positives ou nulles.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : utilise le slicing orders[start:end].")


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
    # Contrôles fournis. Garde ces lignes.
    if start < 0:
        raise ValueError("L'indice de départ start doit être positif ou nul.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : utilise un slicing avec pas.")
