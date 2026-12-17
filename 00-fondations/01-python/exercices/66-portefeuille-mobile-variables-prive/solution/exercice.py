"""Solution de référence : portefeuille mobile avec variables de classe et convention _."""


class MobileWallet:
    """Portefeuille mobile avec taux de frais partagé et solde non public."""

    # Variable de classe partagée par tous les portefeuilles par défaut
    fee_rate: float = 0.02

    def __init__(self, owner: str, initial_balance: int = 0) -> None:
        clean_owner = owner.strip()
        if not clean_owner:
            raise ValueError("Le nom du titulaire ne peut pas être vide.")
        if initial_balance < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")

        self.owner = clean_owner
        # Attributs non publics modifiés uniquement via les méthodes de la classe
        self._balance = initial_balance
        self._history: list[int] = []

    def balance(self) -> int:
        """Renvoie le solde actuel en FCFA."""
        return self._balance

    def history(self) -> list[int]:
        """Renvoie une copie de l'historique des mouvements."""
        return list(self._history)

    def deposit(self, amount: int) -> int:
        """Dépose un montant positif et renvoie le nouveau solde."""
        if amount <= 0:
            raise ValueError("Le montant du dépôt doit être strictement positif.")
        self._balance += amount
        self._history.append(amount)
        return self._balance

    def withdraw(self, amount: int) -> int:
        """Retire un montant avec frais (self.fee_rate) et renvoie le nouveau solde."""
        if amount <= 0:
            raise ValueError("Le montant du retrait doit être strictement positif.")
        fee = int(amount * self.fee_rate)
        total = amount + fee
        if total > self._balance:
            raise ValueError("Solde insuffisant pour couvrir le retrait et les frais.")
        self._balance -= total
        self._history.append(-total)
        return self._balance
