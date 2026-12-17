"""Solution de référence : étals de marché avec __init__ et méthodes."""


class MarketStand:
    """Étal de marché gérant son prix unitaire, son stock et ses recettes."""

    def __init__(
        self,
        product: str,
        unit_price: int,
        stock: int = 0,
        tags: list[str] | None = None,
    ) -> None:
        clean_product = product.strip()
        if not clean_product:
            raise ValueError("Le nom du produit ne peut pas être vide.")
        if unit_price <= 0:
            raise ValueError("Le prix unitaire doit être strictement positif.")
        if stock < 0:
            raise ValueError("Le stock initial ne peut pas être négatif.")

        self.product = clean_product
        self.unit_price = unit_price
        self.stock = stock
        self.revenue = 0
        # Copie défensive pour éviter de partager une liste entre instances
        self.tags = [] if tags is None else list(tags)

    def sell(self, quantity: int) -> int:
        """Vend une quantité d'articles, met à jour stock et recette, renvoie le montant."""
        if quantity <= 0:
            raise ValueError("La quantité vendue doit être strictement positive.")
        if quantity > self.stock:
            raise ValueError(
                f"Stock insuffisant pour {self.product} : {self.stock} disponible(s)."
            )
        self.stock -= quantity
        amount = quantity * self.unit_price
        self.revenue += amount
        return amount

    def restock(self, quantity: int) -> int:
        """Ajoute des articles au stock et renvoie le nouveau stock."""
        if quantity <= 0:
            raise ValueError("La quantité ajoutée doit être strictement positive.")
        self.stock += quantity
        return self.stock

    def stock_value(self) -> int:
        """Renvoie la valeur marchande du stock restant en FCFA."""
        return self.stock * self.unit_price

    def summary(self) -> str:
        """Renvoie un résumé lisible de l'étal."""
        return (
            f"{self.product} : {self.stock} en stock, "
            f"{self.revenue} FCFA encaissés"
        )


def count_valid_stands(items: list[object]) -> int:
    """Compte le nombre d'éléments qui sont des instances de MarketStand."""
    return sum(1 for item in items if isinstance(item, MarketStand))
