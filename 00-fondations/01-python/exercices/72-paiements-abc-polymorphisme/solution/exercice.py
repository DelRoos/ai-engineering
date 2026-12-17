"""Solution de référence : moyens de paiement, classes abstraites et polymorphisme."""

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
        if amount <= 0:
            raise ValueError("Le montant du paiement doit être strictement positif.")
        return amount + self.fee(amount)


class CashPayment(PaymentMethod):
    """Paiement en espèces à la livraison, sans frais."""

    def fee(self, amount: int) -> int:
        """Renvoie 0 FCFA de frais pour un paiement valide."""
        if amount <= 0:
            raise ValueError("Le montant du paiement doit être strictement positif.")
        return 0

    def pay(self, amount: int) -> str:
        """Valide un paiement en espèces et renvoie le reçu."""
        total = self.total_to_charge(amount)
        return f"Paiement espèces : {total} FCFA"


class MobileMoneyPayment(PaymentMethod):
    """Paiement par Mobile Money avec 1,5 % de frais."""

    def __init__(self, provider: str, phone: str) -> None:
        """Initialise l'opérateur et le numéro du compte."""
        self.provider = provider
        self.phone = phone

    def fee(self, amount: int) -> int:
        """Calcule 1,5 % de frais arrondis à l'entier le plus proche."""
        if amount <= 0:
            raise ValueError("Le montant du paiement doit être strictement positif.")
        return round(amount * 0.015)

    def pay(self, amount: int) -> str:
        """Valide un paiement Mobile Money et renvoie le reçu."""
        total = self.total_to_charge(amount)
        return f"{self.provider} ({self.phone}) : {total} FCFA"


class PrepaidCardPayment(PaymentMethod):
    """Paiement par carte prépayée avec 200 FCFA de frais fixes."""

    def __init__(self, card_id: str, balance: int) -> None:
        """Initialise l'identifiant de la carte et son solde en FCFA."""
        if balance < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")
        self.card_id = card_id
        self.balance = balance

    def fee(self, amount: int) -> int:
        """Renvoie 200 FCFA de frais fixes pour un montant valide."""
        if amount <= 0:
            raise ValueError("Le montant du paiement doit être strictement positif.")
        return 200

    def pay(self, amount: int) -> str:
        """Débite la carte si le solde couvre montant + frais."""
        total = self.total_to_charge(amount)
        if total > self.balance:
            raise ValueError("Solde insuffisant sur la carte prépayée.")
        self.balance -= total
        return f"Carte {self.card_id} : {total} FCFA (reste {self.balance} FCFA)"


def collect_payments(payments: list[tuple[PaymentMethod, int]]) -> dict:
    """Encaisse une série de paiements de manière polymorphe."""
    receipts: list[str] = []
    total_collected = 0
    for method, amount in payments:
        if not isinstance(method, PaymentMethod):
            raise TypeError("Chaque moyen de paiement doit hériter de PaymentMethod.")
        total = method.total_to_charge(amount)
        receipts.append(method.pay(amount))
        total_collected += total
    return {"receipts": receipts, "total_collected": total_collected}
