"""Solution de référence : écarts de caisse et arrondis.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

import math


def cash_gap(expected_amount: float, actual_amount: float) -> float:
    """Calcule l'écart absolu entre le montant attendu et le montant en caisse.

    Args:
        expected_amount: montant théorique attendu.
        actual_amount: montant réellement compté en caisse.

    Returns:
        L'écart positif ou nul, arrondi à 2 décimales.
    """
    # abs() garantit un écart positif même s'il manque de l'argent en caisse.
    difference = abs(actual_amount - expected_amount)
    return round(difference, 2)


def is_cash_balanced(expected_amount: float, actual_amount: float) -> bool:
    """Vérifie si la caisse correspond au montant attendu malgré les flottants.

    Args:
        expected_amount: montant théorique attendu.
        actual_amount: montant réellement compté en caisse.

    Returns:
        True si les deux montants sont égaux à la tolérance flottante près.
    """
    # math.isclose() évite les faux négatifs comme 0.1 + 0.2 != 0.3.
    return math.isclose(expected_amount, actual_amount, rel_tol=1e-9, abs_tol=1e-9)
