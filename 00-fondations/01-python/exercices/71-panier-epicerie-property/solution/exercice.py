"""Solution de référence : caisse de marché et propriétés calculées."""


class ProductItem:
    """Ligne de produit vendue au marché de Sandaga."""

    def __init__(
        self,
        name: str,
        unit_price: int,
        quantity: int = 1,
        discount_rate: float = 0.0,
    ) -> None:
        """Initialise l'article en passant par les setters de validation."""
        self.name = name
        self.unit_price = unit_price
        self.quantity = quantity
        self.discount_rate = discount_rate

    @property
    def unit_price(self) -> int:
        """Prix unitaire du produit en FCFA."""
        return self._unit_price

    @unit_price.setter
    def unit_price(self, value: int) -> None:
        if value <= 0:
            raise ValueError("Le prix unitaire doit être strictement positif.")
        self._unit_price = value

    @property
    def quantity(self) -> int:
        """Quantité en stock ou dans le panier."""
        return self._quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if value < 0:
            raise ValueError("La quantité ne peut pas être négative.")
        self._quantity = value

    @property
    def discount_rate(self) -> float:
        """Taux de remise compris entre 0.0 inclus et 1.0 exclu."""
        return self._discount_rate

    @discount_rate.setter
    def discount_rate(self, value: float) -> None:
        if not (0.0 <= value < 1.0):
            raise ValueError(
                "Le taux de remise doit être compris entre 0.0 inclus et 1.0 exclu."
            )
        self._discount_rate = value

    @property
    def subtotal(self) -> int:
        """Montant total de la ligne après remise, en FCFA."""
        return round(self._unit_price * self._quantity * (1 - self._discount_rate))

    @property
    def is_in_stock(self) -> bool:
        """Indique si au moins une unité est disponible."""
        return self._quantity > 0
