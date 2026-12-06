"""Exercice : écarts de caisse et arrondis.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/08-arrondi-monnaie
"""


def cash_gap(expected_amount: float, actual_amount: float) -> float:
    """Calcule l'écart absolu entre le montant attendu et le montant en caisse.

    Args:
        expected_amount: montant théorique attendu.
        actual_amount: montant réellement compté en caisse.

    Returns:
        L'écart positif ou nul, arrondi à 2 décimales.
    """
    raise NotImplementedError("À toi de jouer : calcule l'écart de caisse arrondi.")


def is_cash_balanced(expected_amount: float, actual_amount: float) -> bool:
    """Vérifie si la caisse correspond au montant attendu malgré les flottants.

    Args:
        expected_amount: montant théorique attendu.
        actual_amount: montant réellement compté en caisse.

    Returns:
        True si les deux montants sont égaux à la tolérance flottante près.
    """
    raise NotImplementedError("À toi de jouer : compare les deux montants avec math.isclose.")
