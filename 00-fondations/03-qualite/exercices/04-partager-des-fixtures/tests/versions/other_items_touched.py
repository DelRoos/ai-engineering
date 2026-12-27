"""Version fausse : la vente retire aussi des boîtes aux autres articles."""


def remove_boxes(stock, item, quantity):
    if quantity > stock[item]:
        raise ValueError(f"stock insuffisant pour {item} : {stock[item]} boîtes")
    for name in stock:
        stock[name] = max(0, stock[name] - quantity)


def total_boxes(stock):
    return sum(stock.values())
