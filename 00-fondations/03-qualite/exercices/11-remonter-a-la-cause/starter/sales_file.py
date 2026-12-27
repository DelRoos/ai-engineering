"""Lecture du fichier des ventes."""


def read_sales(path):
    """Renvoie les ventes du fichier, un dictionnaire par ligne."""
    sales = []
    with open(path, encoding="utf-8") as file:
        next(file)  # la première ligne contient les titres
        for line in file:
            hour, status, adults, children, town = line.split(";")
            sale = {
                "hour": hour,
                "status": status,
                "adults": int(adults),
                "children": int(children),
                "town": town,
            }
            sales.append(sale)
    return sales


def remove_cancelled(sales):
    """Renvoie les ventes, sans celles qui sont annulées."""
    for sale in sales:
        if sale["status"] == "annulé":
            sales.remove(sale)
    return sales
