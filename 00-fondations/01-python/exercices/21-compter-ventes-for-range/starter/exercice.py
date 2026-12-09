"""Exercice : compter et additionner avec for, range et accumulateurs.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/21-compter-ventes-for-range
"""


def sum_even_tickets(max_ticket: int) -> int:
    """Additionne les numéros de tickets pairs de 2 jusqu'à max_ticket inclus.

    Args:
        max_ticket: plus grand numéro de ticket possible.

    Returns:
        La somme des entiers pairs de 2 à max_ticket inclus (0 si max_ticket < 2).
    """
    raise NotImplementedError("À toi de jouer : utilise for et range avec un pas de 2.")


def count_digits_in_receipt(receipt_line: str) -> int:
    """Compte le nombre de chiffres présents dans une ligne de reçu.

    Args:
        receipt_line: texte d'une ligne du cahier de caisse.

    Returns:
        Le nombre de caractères qui sont des chiffres ('0' à '9').
    """
    raise NotImplementedError("À toi de jouer : parcours receipt_line avec for et un compteur.")
