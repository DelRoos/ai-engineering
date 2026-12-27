"""Bilan de la journée : recette et voyageurs par ville."""

from fares import compute_price
from sales_file import read_sales, remove_cancelled


def price_sales(sales):
    """Renvoie le prix de chaque vente, en FCFA."""
    prices = []
    for sale in sales:
        # Un enfant occupe une place : il paie comme un adulte.
        price = compute_price(sale["town"], sale["adults"] + sale["children"])
        prices.append(price)
    return prices


def count_by_town(sales):
    """Renvoie le nombre de voyageurs pour chaque ville."""
    counts = {}
    for sale in sales:
        town = sale["town"]
        travellers = sale["adults"] + sale["children"]
        counts[town] = counts.get(town, 0) + travellers
    return counts


def build_report(path):
    """Renvoie la recette et les voyageurs par ville, pour un fichier."""
    sales = read_sales(path)
    paid = remove_cancelled(sales)
    prices = price_sales(paid)
    return {"total": sum(prices), "travellers": count_by_town(paid)}


if __name__ == "__main__":
    report = build_report("sales.csv")
    print("Recette :", report["total"], "FCFA")
    for name, count in report["travellers"].items():
        print("Voyageurs pour", name, ":", count)
