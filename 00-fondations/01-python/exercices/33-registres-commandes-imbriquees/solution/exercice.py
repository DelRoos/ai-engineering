"""Solution de référence : registre de commandes avec des données imbriquées.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def compute_orders_total(orders: list[dict]) -> int:
    """Calcule le montant total de toutes les commandes en FCFA.

    Chaque commande est un dictionnaire avec les clés :
    'client', 'product', 'quantity', 'unit_price'.

    Args:
        orders: liste de dictionnaires de commandes.

    Returns:
        La somme des (quantity * unit_price) en FCFA.

    Raises:
        ValueError: si une quantité ou un prix unitaire est négatif.
    """
    total = 0
    for order in orders:
        quantity = order["quantity"]
        unit_price = order["unit_price"]
        if quantity < 0 or unit_price < 0:
            raise ValueError("Les quantités et prix unitaires doivent être positifs ou nuls.")
        total += quantity * unit_price
    return total


def aggregate_quantities_by_product(orders: list[dict]) -> dict[str, int]:
    """Regroupe les quantités commandées par nom de produit.

    Args:
        orders: liste de dictionnaires de commandes.

    Returns:
        Un dictionnaire {produit: quantite_totale}.
    """
    totals: dict[str, int] = {}
    for order in orders:
        product = order["product"]
        totals[product] = totals.get(product, 0) + order["quantity"]
    return totals


def orders_for_client(orders: list[dict], client: str) -> list[dict]:
    """Renvoie la liste des commandes passées par un client donné.

    Args:
        orders: liste de dictionnaires de commandes.
        client: nom exact du client recherché.

    Returns:
        Une nouvelle liste contenant une copie de chaque commande du client.
    """
    result: list[dict] = []
    for order in orders:
        if order["client"] == client:
            result.append(order.copy())
    return result
