"""Rapport du marché, vendeur par vendeur. Il est juste, mais lent."""

from market_data import read_sales, read_vendors


def compute_average(vendors_path, sales_path):
    """Renvoie la moyenne du marché : toutes les ventes / nombre de vendeurs inscrits."""
    market_total = 0
    for sale in read_sales(sales_path):
        market_total += sale["amount"]
    return market_total / len(read_vendors(vendors_path))


def compute_total(vendor, sales_path):
    """Renvoie le total des ventes d'un vendeur."""
    total = 0
    for sale in read_sales(sales_path):
        if sale["vendor"] == vendor:
            total += sale["amount"]
    return total


def find_best_product(vendor, sales_path):
    """Renvoie le produit qui a rapporté le plus à un vendeur, ou None."""
    sales = read_sales(sales_path)
    best_product = None
    best_total = 0
    for sale in sales:
        if sale["vendor"] == vendor:
            product_total = 0
            for other in sales:
                if other["vendor"] == vendor and other["product"] == sale["product"]:
                    product_total += other["amount"]
            if product_total > best_total:
                best_product = sale["product"]
                best_total = product_total
    return best_product


def build_report(vendors_path, sales_path):
    """Renvoie une liste de tuples (vendeur, total, meilleur produit, au-dessus ?)."""
    report = []
    for vendor in read_vendors(vendors_path):
        total = compute_total(vendor, sales_path)
        product = find_best_product(vendor, sales_path)
        above = total > compute_average(vendors_path, sales_path)
        report.append((vendor, total, product, above))
    return report


if __name__ == "__main__":
    for vendor, total, product, above in build_report("vendors.csv", "sales.csv"):
        mark = "au-dessus de la moyenne" if above else ""
        print(vendor, total, "FC", product, mark)
