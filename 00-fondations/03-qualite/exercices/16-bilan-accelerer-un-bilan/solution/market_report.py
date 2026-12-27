"""Rapport du marché, vendeur par vendeur."""

from market_data import read_sales, read_vendors


def group_by_vendor(sales):
    """Range les ventes par vendeur, en un seul passage."""
    sales_by_vendor = {}
    for sale in sales:
        sales_by_vendor.setdefault(sale["vendor"], []).append(sale)
    return sales_by_vendor


def find_best_product(vendor_sales):
    """Renvoie le produit qui a rapporté le plus, ou None s'il n'y a aucune vente."""
    totals = {}
    for sale in vendor_sales:
        product = sale["product"]
        totals[product] = totals.get(product, 0) + sale["amount"]
    # Le dictionnaire garde l'ordre des premières ventes. En cas d'égalité, max garde
    # le premier produit.
    return max(totals, key=totals.get, default=None)


def build_report(vendors_path, sales_path):
    """Renvoie une liste de tuples (vendeur, total, meilleur produit, au-dessus ?)."""
    vendors = read_vendors(vendors_path)
    if not vendors:
        return []

    # Tout ce qui ne change pas d'un vendeur à l'autre est préparé une seule fois.
    sales = read_sales(sales_path)
    average = sum(sale["amount"] for sale in sales) / len(vendors)
    sales_by_vendor = group_by_vendor(sales)

    report = []
    for vendor in vendors:
        vendor_sales = sales_by_vendor.get(vendor, [])
        total = sum(sale["amount"] for sale in vendor_sales)
        product = find_best_product(vendor_sales)
        report.append((vendor, total, product, total > average))
    return report


if __name__ == "__main__":
    for vendor, total, product, above in build_report("vendors.csv", "sales.csv"):
        mark = "au-dessus de la moyenne" if above else ""
        print(vendor, total, "FC", product, mark)
