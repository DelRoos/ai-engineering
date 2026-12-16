"""Solution de référence : gérer un stock avec des fonctions pures et sans variable globale.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def apply_restock(stock: dict[str, int], product: str, quantity: int) -> dict[str, int]:
    """Renvoie un nouveau stock après réapprovisionnement, sans modifier l'original.

    Args:
        stock: dictionnaire associant chaque produit à sa quantité en stock.
        product: nom du produit réapprovisionné.
        quantity: quantité ajoutée (positive ou nulle).

    Returns:
        Nouveau dictionnaire de stock mis à jour.

    Raises:
        ValueError: si quantity < 0.
    """
    if quantity < 0:
        raise ValueError("La quantité ajoutée ne peut pas être négative.")

    # On copie le dictionnaire pour préserver la pureté de la fonction
    updated = dict(stock)
    updated[product] = updated.get(product, 0) + quantity
    return updated


def filter_low_stock(stock: dict[str, int], threshold: int) -> dict[str, int]:
    """Renvoie les produits dont le stock est strictement inférieur au seuil.

    Args:
        stock: dictionnaire des quantités en stock.
        threshold: seuil d'alerte (positif ou nul).

    Returns:
        Nouveau dictionnaire contenant uniquement les produits sous le seuil.

    Raises:
        ValueError: si threshold < 0.
    """
    if threshold < 0:
        raise ValueError("Le seuil ne peut pas être négatif.")

    return {
        product: qty
        for product, qty in stock.items()
        if qty < threshold
    }


def simulate_sales(
    stock: dict[str, int],
    sales: list[tuple[str, int]],
) -> tuple[dict[str, int], int]:
    """Simule une série de ventes sans modifier les entrées.

    Args:
        stock: dictionnaire initial des quantités en stock.
        sales: liste de couples (produit, quantite_demandee).

    Returns:
        Tuple (nouveau_stock, total_unites_vendues).

    Raises:
        ValueError: si une quantité demandée est négative.
    """
    for _, quantity in sales:
        if quantity < 0:
            raise ValueError("Une quantité vendue ne peut pas être négative.")

    updated = dict(stock)
    total_sold = 0
    for product, requested in sales:
        available = updated.get(product, 0)
        sold = min(available, requested)
        if product in updated:
            updated[product] = available - sold
        total_sold += sold

    return updated, total_sold
