"""Version fausse : le total oublie le dernier article."""


def remove_boxes(stock, item, quantity):
    if quantity > stock[item]:
        raise ValueError(f"stock insuffisant pour {item} : {stock[item]} boîtes")
    stock[item] -= quantity


def total_boxes(stock):
    return sum(list(stock.values())[:-1])
