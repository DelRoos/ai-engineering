"""Solution de référence : commandes de mangues avec @classmethod et @staticmethod."""


class MangoOrder:
    """Commande de mangues avec constructeurs alternatifs et utilitaires."""

    delivery_fee: int = 1000

    def __init__(self, product: str, quantity: int, unit_price: int) -> None:
        clean_product = product.strip()
        if not clean_product:
            raise ValueError("Le nom du produit ne peut pas être vide.")
        if not self.is_valid_quantity(quantity):
            raise ValueError("La quantité doit être un entier strictement positif.")
        if unit_price <= 0:
            raise ValueError("Le prix unitaire doit être strictement positif.")

        self.product = clean_product
        self.quantity = quantity
        self.unit_price = unit_price

    @staticmethod
    def is_valid_quantity(quantity: int) -> bool:
        """Vérifie que la quantité est un entier strictement positif (hors booléen)."""
        return type(quantity) is int and quantity > 0

    @staticmethod
    def format_fcfa(amount: int) -> str:
        """Formate un montant entier avec des espaces pour les milliers."""
        return f"{amount:,}".replace(",", " ") + " FCFA"

    @classmethod
    def from_csv_line(cls, line: str) -> "MangoOrder":
        """Construit une commande à partir d'une ligne 'produit,quantite,prix'."""
        product, raw_qty, raw_price = line.strip().split(",")
        return cls(product, int(raw_qty), int(raw_price))

    @classmethod
    def from_dict(cls, data: dict) -> "MangoOrder":
        """Construit une commande à partir d'un dictionnaire."""
        return cls(data["product"], data["quantity"], data["unit_price"])

    def total_with_delivery(self) -> int:
        """Calcule le montant total incluant les frais de livraison."""
        return self.quantity * self.unit_price + self.delivery_fee


class ExpressMangoOrder(MangoOrder):
    """Commande express vers Ségou ou Sikasso avec livraison majorée."""

    delivery_fee: int = 2500
