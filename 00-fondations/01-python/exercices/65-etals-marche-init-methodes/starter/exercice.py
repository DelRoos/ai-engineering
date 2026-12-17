"""Exercice : étals de marché avec __init__ et méthodes.

Complète la classe et la fonction ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/65-etals-marche-init-methodes
"""


class MarketStand:
    """Étal de marché gérant son prix unitaire, son stock et ses recettes."""

    def __init__(
        self,
        product: str,
        unit_price: int,
        stock: int = 0,
        tags: list[str] | None = None,
    ) -> None:
        raise NotImplementedError(
            "À toi de jouer : valide product, unit_price, stock et initialise les attributs sur self."
        )

    def sell(self, quantity: int) -> int:
        """Vend une quantité d'articles, met à jour stock et recette, renvoie le montant."""
        raise NotImplementedError(
            "À toi de jouer : vérifie quantity, diminue self.stock, augmente self.revenue et renvoie le montant."
        )

    def restock(self, quantity: int) -> int:
        """Ajoute des articles au stock et renvoie le nouveau stock."""
        raise NotImplementedError(
            "À toi de jouer : vérifie quantity > 0 puis ajoute-la à self.stock."
        )

    def stock_value(self) -> int:
        """Renvoie la valeur marchande du stock restant en FCFA."""
        raise NotImplementedError(
            "À toi de jouer : multiplie self.stock par self.unit_price."
        )

    def summary(self) -> str:
        """Renvoie un résumé lisible de l'étal."""
        raise NotImplementedError(
            "À toi de jouer : renvoie '<product> : <stock> en stock, <revenue> FCFA encaissés'."
        )


def count_valid_stands(items: list[object]) -> int:
    """Compte le nombre d'éléments qui sont des instances de MarketStand."""
    raise NotImplementedError(
        "À toi de jouer : utilise isinstance(item, MarketStand) pour compter les instances."
    )
