"""Version fausse : retire une seule boîte, quelle que soit la quantité."""


def remove_boxes(stock, item, quantity):
    if quantity > stock[item]:
        raise ValueError(f"stock insuffisant pour {item} : {stock[item]} boîtes")
    stock[item] -= 1


def total_boxes(stock):
    return sum(stock.values())
