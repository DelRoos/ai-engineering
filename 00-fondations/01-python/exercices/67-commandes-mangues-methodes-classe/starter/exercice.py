"""Exercice : commandes de mangues avec @classmethod et @staticmethod.

Complète les classes ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/67-commandes-mangues-methodes-classe
"""


class MangoOrder:
    """Commande de mangues avec constructeurs alternatifs et utilitaires."""

    delivery_fee: int = 1000

    def __init__(self, product: str, quantity: int, unit_price: int) -> None:
        raise NotImplementedError(
            "À toi de jouer : valide product, quantity (via is_valid_quantity) et unit_price."
        )

    @staticmethod
    def is_valid_quantity(quantity: int) -> bool:
        """Vérifie que la quantité est un entier strictement positif (hors booléen)."""
        raise NotImplementedError(
            "À toi de jouer : vérifie type(quantity) is int et quantity > 0."
        )

    @staticmethod
    def format_fcfa(amount: int) -> str:
        """Formate un montant entier avec des espaces pour les milliers."""
        raise NotImplementedError(
            "À toi de jouer : formate amount avec f'{amount:,}'.replace(',', ' ') + ' FCFA'."
        )

    @classmethod
    def from_csv_line(cls, line: str) -> "MangoOrder":
        """Construit une commande à partir d'une ligne 'produit,quantite,prix'."""
        raise NotImplementedError(
            "À toi de jouer : découpe line en 3 champs et appelle cls(...)."
        )

    @classmethod
    def from_dict(cls, data: dict) -> "MangoOrder":
        """Construit une commande à partir d'un dictionnaire."""
        raise NotImplementedError(
            "À toi de jouer : lis product, quantity, unit_price dans data et appelle cls(...)."
        )

    def total_with_delivery(self) -> int:
        """Calcule le montant total incluant les frais de livraison."""
        raise NotImplementedError(
            "À toi de jouer : renvoie quantity * unit_price + self.delivery_fee."
        )


class ExpressMangoOrder(MangoOrder):
    """Commande express vers Ségou ou Sikasso avec livraison majorée."""

    delivery_fee: int = 2500
