"""Exercice : validation de paiements Mobile Money et exceptions personnalisées.

Complète les classes et fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/62-validation-mobile-money-raise
"""

from typing import Any


class PaymentError(Exception):
    """Erreur de base pour les opérations de paiement Mobile Money."""


class InvalidAmountError(PaymentError):
    """Levée quand un montant est illisible, négatif ou nul."""


class InsufficientBalanceError(PaymentError):
    """Levée quand le solde du compte ne couvre pas le paiement."""


def parse_fcfa_amount(raw_amount: Any) -> int:
    """Convertit une saisie en montant entier strictement positif en FCFA."""
    raise NotImplementedError(
        "À toi de jouer : lève InvalidAmountError avec `from err` si la conversion échoue."
    )


def debit_account(balance: int, raw_amount: Any) -> int:
    """Débite raw_amount du solde balance et renvoie le nouveau solde."""
    raise NotImplementedError(
        "À toi de jouer : valide balance, appelle parse_fcfa_amount et lève InsufficientBalanceError si besoin."
    )
