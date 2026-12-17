"""Solution de référence : validation de paiements Mobile Money et exceptions personnalisées.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    try:
        cleaned = raw_amount.strip() if isinstance(raw_amount, str) else raw_amount
        amount = int(cleaned)
    except (ValueError, TypeError) as err:
        # On conserve la cause technique dans __cause__ grâce à « from err ».
        raise InvalidAmountError(f"Montant invalide : {raw_amount!r}") from err

    if amount <= 0:
        raise InvalidAmountError("Le montant doit être strictement positif.")
    return amount


def debit_account(balance: int, raw_amount: Any) -> int:
    """Débite raw_amount du solde balance et renvoie le nouveau solde."""
    if balance < 0:
        raise InvalidAmountError("Le solde initial ne peut pas être négatif.")

    amount = parse_fcfa_amount(raw_amount)
    if amount > balance:
        raise InsufficientBalanceError(
            f"Solde insuffisant : {balance} FCFA disponibles pour {amount} FCFA demandés."
        )
    return balance - amount
