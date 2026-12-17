"""Exercice : panier d'épicerie et attributs calculés avec property.

Complète la classe ProductItem ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/71-panier-epicerie-property
"""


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
        raise NotImplementedError(
            "À toi de jouer : initialise self.name, puis passe par les propriétés unit_price, quantity et discount_rate."
        )

    @property
    def unit_price(self) -> int:
        """Prix unitaire du produit en FCFA."""
        raise NotImplementedError("À toi de jouer : renvoie self._unit_price.")

    @unit_price.setter
    def unit_price(self, value: int) -> None:
        raise NotImplementedError(
            "À toi de jouer : refuse value <= 0 avec ValueError, sinon stocke dans self._unit_price."
        )

    @property
    def quantity(self) -> int:
        """Quantité en stock ou dans le panier."""
        raise NotImplementedError("À toi de jouer : renvoie self._quantity.")

    @quantity.setter
    def quantity(self, value: int) -> None:
        raise NotImplementedError(
            "À toi de jouer : refuse value < 0 avec ValueError, sinon stocke dans self._quantity."
        )

    @property
    def discount_rate(self) -> float:
        """Taux de remise compris entre 0.0 inclus et 1.0 exclu."""
        raise NotImplementedError("À toi de jouer : renvoie self._discount_rate.")

    @discount_rate.setter
    def discount_rate(self, value: float) -> None:
        raise NotImplementedError(
            "À toi de jouer : refuse value hors de [0.0, 1.0[ avec ValueError, sinon stocke dans self._discount_rate."
        )

    @property
    def subtotal(self) -> int:
        """Montant total de la ligne après remise, en FCFA."""
        raise NotImplementedError(
            "À toi de jouer : calcule round(self.unit_price * self.quantity * (1 - self.discount_rate))."
        )

    @property
    def is_in_stock(self) -> bool:
        """Indique si au moins une unité est disponible."""
        raise NotImplementedError("À toi de jouer : renvoie self.quantity > 0.")
