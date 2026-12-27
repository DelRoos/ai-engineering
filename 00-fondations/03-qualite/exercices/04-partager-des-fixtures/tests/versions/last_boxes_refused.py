"""Version fausse : refuse de vendre les dernières boîtes."""


def remove_boxes(stock, item, quantity):
    if quantity >= stock[item]:
        raise ValueError(f"stock insuffisant pour {item} : {stock[item]} boîtes")
    stock[item] -= quantity


def total_boxes(stock):
    return sum(stock.values())
