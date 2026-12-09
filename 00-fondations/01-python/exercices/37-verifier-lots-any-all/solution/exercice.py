"""Solution de référence : vérifier des lots et synthétiser avec any et all.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def all_lots_valid(lots: list[dict[str, int]]) -> bool:
    """Vérifie que tous les lots ont une quantité > 0 et un prix unitaire >= 0.

    Args:
        lots: liste de dictionnaires contenant "quantity" et "unit_price".

    Returns:
        True si la liste est non vide et tous les lots sont valides, False sinon.
    """
    # all([]) vaut True en Python : on exige une liste non vide
    if not lots:
        return False

    return all(lot["quantity"] > 0 and lot["unit_price"] >= 0 for lot in lots)


def has_urgent_order(orders: list[dict], threshold: int) -> bool:
    """Indique s'il existe au moins une commande urgente d'au moins threshold FCFA.

    Args:
        orders: liste de dictionnaires avec les clés "amount" (int) et "urgent" (bool).
        threshold: montant minimal en FCFA (positif ou nul).

    Returns:
        True si au moins une commande est urgente et atteint le seuil, False sinon.

    Raises:
        ValueError: si threshold < 0.
    """
    if threshold < 0:
        raise ValueError("Le seuil ne peut pas être négatif.")

    return any(bool(order.get("urgent")) and order["amount"] >= threshold for order in orders)


def summarize_stock_alerts(stock: dict[str, int], min_qty: int) -> tuple[bool, list[str]]:
    """Détecte les ruptures de stock et liste les produits sous le seuil min_qty.

    Args:
        stock: dictionnaire {produit: quantite}.
        min_qty: seuil minimal de stock souhaité (positif ou nul).

    Returns:
        Un tuple (alerte_rupture, produits_bas) où :
        - alerte_rupture vaut True si au moins un produit a une quantité <= 0 ;
        - produits_bas est la liste triée des produits dont la quantité < min_qty.

    Raises:
        ValueError: si min_qty < 0.
    """
    if min_qty < 0:
        raise ValueError("min_qty ne peut pas être négatif.")

    has_out_of_stock = any(qty <= 0 for qty in stock.values())
    low_products = sorted(name for name, qty in stock.items() if qty < min_qty)
    return (has_out_of_stock, low_products)
