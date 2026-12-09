"""Solution de référence : compter et additionner avec for, range et accumulateurs.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def sum_even_tickets(max_ticket: int) -> int:
    """Additionne les numéros de tickets pairs de 2 jusqu'à max_ticket inclus.

    Args:
        max_ticket: plus grand numéro de ticket possible.

    Returns:
        La somme des entiers pairs de 2 à max_ticket inclus (0 si max_ticket < 2).
    """
    total = 0
    # range(2, max_ticket + 1, 2) génère 2, 4, 6... jusqu'à max_ticket inclus
    for ticket in range(2, max_ticket + 1, 2):
        total += ticket
    return total


def count_digits_in_receipt(receipt_line: str) -> int:
    """Compte le nombre de chiffres présents dans une ligne de reçu.

    Args:
        receipt_line: texte d'une ligne du cahier de caisse.

    Returns:
        Le nombre de caractères qui sont des chiffres ('0' à '9').
    """
    digits = 0
    for char in receipt_line:
        if char.isdigit():
            digits += 1
    return digits
