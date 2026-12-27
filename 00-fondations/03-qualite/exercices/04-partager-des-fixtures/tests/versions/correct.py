"""Stock d'une pharmacie de quartier (données inventées)."""


def remove_boxes(stock, item, quantity):
    """Retire quantity boîtes de l'article item. Modifie le stock reçu.

    S'il n'y a pas assez de boîtes, lève ValueError et ne retire rien.
    """
    if quantity > stock[item]:
        raise ValueError(f"stock insuffisant pour {item} : {stock[item]} boîtes")
    stock[item] -= quantity


def total_boxes(stock):
    """Renvoie le nombre total de boîtes, tous articles réunis."""
    return sum(stock.values())
