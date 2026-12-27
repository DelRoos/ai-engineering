"""Lecture du fichier des ventes."""


def read_sales(path):
    """Renvoie les ventes du fichier, un dictionnaire par ligne."""
    sales = []
    with open(path, encoding="utf-8") as file:
        next(file)  # la première ligne contient les titres
        for line in file:
            # Sans strip, la ville garderait le retour à la ligne.
            hour, status, adults, children, town = line.strip().split(";")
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
    # Une nouvelle liste : on ne retire rien dans celle qu'on parcourt.
    return [sale for sale in sales if sale["status"] != "annulé"]
