"""Exercice : portefeuille mobile avec variables de classe et convention _.

Complète la classe ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/66-portefeuille-mobile-variables-prive
"""


class MobileWallet:
    """Portefeuille mobile avec taux de frais partagé et solde non public."""

    fee_rate: float = 0.02

    def __init__(self, owner: str, initial_balance: int = 0) -> None:
        raise NotImplementedError(
            "À toi de jouer : valide owner et initial_balance, puis crée self.owner, self._balance et self._history."
        )

    def balance(self) -> int:
        """Renvoie le solde actuel en FCFA."""
        raise NotImplementedError(
            "À toi de jouer : renvoie self._balance."
        )

    def history(self) -> list[int]:
        """Renvoie une copie de l'historique des mouvements."""
        raise NotImplementedError(
            "À toi de jouer : renvoie une copie de self._history avec list(...)."
        )

    def deposit(self, amount: int) -> int:
        """Dépose un montant positif et renvoie le nouveau solde."""
        raise NotImplementedError(
            "À toi de jouer : valide amount > 0, ajoute-le à _balance et à _history."
        )

    def withdraw(self, amount: int) -> int:
        """Retire un montant avec frais (self.fee_rate) et renvoie le nouveau solde."""
        raise NotImplementedError(
            "À toi de jouer : calcule fee = int(amount * self.fee_rate) et débite amount + fee."
        )
