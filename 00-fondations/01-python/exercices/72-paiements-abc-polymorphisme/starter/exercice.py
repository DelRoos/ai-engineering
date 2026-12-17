"""Exercice : moyens de paiement, classes abstraites et polymorphisme.

Complète les classes et la fonction ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/72-paiements-abc-polymorphisme
"""

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Contrat abstrait commun à tous les moyens de paiement."""

    @abstractmethod
    def fee(self, amount: int) -> int:
        """Calcule les frais de transaction en FCFA."""

    @abstractmethod
    def pay(self, amount: int) -> str:
        """Exécute le paiement et renvoie le reçu textuel."""

    def total_to_charge(self, amount: int) -> int:
        """Calcule le montant total à débiter (montant + frais)."""
        raise NotImplementedError(
            "À toi de jouer : refuse amount <= 0 avec ValueError, sinon renvoie amount + self.fee(amount)."
        )


class CashPayment(PaymentMethod):
    """Paiement en espèces à la livraison, sans frais."""

    def fee(self, amount: int) -> int:
        """Renvoie 0 FCFA de frais pour un paiement valide."""
        raise NotImplementedError(
            "À toi de jouer : refuse amount <= 0 avec ValueError, sinon renvoie 0."
        )

    def pay(self, amount: int) -> str:
        """Valide un paiement en espèces et renvoie le reçu."""
        raise NotImplementedError(
            "À toi de jouer : renvoie 'Paiement espèces : <total> FCFA'."
        )


class MobileMoneyPayment(PaymentMethod):
    """Paiement par Mobile Money avec 1,5 % de frais."""

    def __init__(self, provider: str, phone: str) -> None:
        """Initialise l'opérateur et le numéro du compte."""
        raise NotImplementedError(
            "À toi de jouer : stocke self.provider et self.phone."
        )

    def fee(self, amount: int) -> int:
        """Calcule 1,5 % de frais arrondis à l'entier le plus proche."""
        raise NotImplementedError(
            "À toi de jouer : refuse amount <= 0 avec ValueError, sinon renvoie round(amount * 0.015)."
        )

    def pay(self, amount: int) -> str:
        """Valide un paiement Mobile Money et renvoie le reçu."""
        raise NotImplementedError(
            "À toi de jouer : renvoie '<provider> (<phone>) : <total> FCFA'."
        )


class PrepaidCardPayment(PaymentMethod):
    """Paiement par carte prépayée avec 200 FCFA de frais fixes."""

    def __init__(self, card_id: str, balance: int) -> None:
        """Initialise l'identifiant de la carte et son solde en FCFA."""
        raise NotImplementedError(
            "À toi de jouer : refuse balance < 0 avec ValueError, puis stocke self.card_id et self.balance."
        )

    def fee(self, amount: int) -> int:
        """Renvoie 200 FCFA de frais fixes pour un montant valide."""
        raise NotImplementedError(
            "À toi de jouer : refuse amount <= 0 avec ValueError, sinon renvoie 200."
        )

    def pay(self, amount: int) -> str:
        """Débite la carte si le solde couvre montant + frais."""
        raise NotImplementedError(
            "À toi de jouer : vérifie total <= self.balance sinon ValueError, déduis total et renvoie le reçu."
        )


def collect_payments(payments: list[tuple[PaymentMethod, int]]) -> dict:
    """Encaisse une série de paiements de manière polymorphe."""
    raise NotImplementedError(
        "À toi de jouer : vérifie isinstance(method, PaymentMethod), encaisse chaque paiement et renvoie le bilan."
    )
