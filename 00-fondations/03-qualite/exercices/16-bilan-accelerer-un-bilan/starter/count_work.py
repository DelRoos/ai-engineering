"""Compte le travail de build_report sur deux tailles. Tu n'as pas à lire ce fichier.

Les ventes et les codes sont remplacés par des copies qui comptent : chaque valeur lue
dans une vente, chaque texte comparé ou cherché, chaque addition de montants.
"""

import market_data

SIZES = [20, 80]
SALES_PER_VENDOR = 2
work = {"vendors": 0, "sales": 0, "operations": 0}


def count(name, original, wrap=lambda result: result):
    """Fabrique une méthode qui compte ses appels."""

    def method(self, *args):
        work["operations"] += 1
        return wrap(getattr(original, name)(self, *args))

    return method


def wrap_int(result):
    """Garde un montant qui compte, même après une addition."""
    return result if result is NotImplemented else CountingInt(result)


class CountingText(str):
    """Un texte qui compte ses comparaisons et ses recherches."""

    __eq__ = count("__eq__", str)
    __hash__ = count("__hash__", str)


class CountingInt(int):
    """Un montant qui compte ses additions et ses comparaisons."""

    __add__ = count("__add__", int, wrap_int)
    __radd__ = count("__radd__", int, wrap_int)
    __lt__ = count("__lt__", int)
    __gt__ = count("__gt__", int)


class CountingSale(dict):
    """Une vente qui compte les valeurs lues."""

    __getitem__ = count("__getitem__", dict)
    get = count("get", dict)


all_vendors = market_data.read_vendors("vendors.csv")
all_sales = market_data.read_sales("sales.csv")
# Le petit marché du moment : les premiers vendeurs, et leurs premières ventes.
market = {"vendors": [], "sales": []}


def set_market(size):
    """Prépare un marché avec ce nombre de vendeurs."""
    market["vendors"] = all_vendors[:size]
    market["sales"] = []
    counts = dict.fromkeys(market["vendors"], 0)
    for sale in all_sales:
        if counts.get(sale["vendor"], SALES_PER_VENDOR) < SALES_PER_VENDOR:
            counts[sale["vendor"]] += 1
            market["sales"].append(sale)


def read_vendors(path):
    """Compte une lecture, et renvoie les codes du petit marché."""
    work["vendors"] += 1
    return [CountingText(code) for code in market["vendors"]]


def read_sales(path):
    """Compte une lecture, et renvoie les ventes du petit marché."""
    work["sales"] += 1
    return [
        CountingSale(
            vendor=CountingText(sale["vendor"]),
            product=CountingText(sale["product"]),
            amount=CountingInt(sale["amount"]),
        )
        for sale in market["sales"]
    ]


if __name__ == "__main__":
    market_data.read_vendors = read_vendors
    market_data.read_sales = read_sales
    from market_report import build_report

    operations = []
    for size in SIZES:
        set_market(size)
        work.update(vendors=0, sales=0, operations=0)
        build_report("vendors.csv", "sales.csv")
        operations.append(work["operations"])
        print(f"{size} vendeurs, {len(market['sales'])} ventes")
        print("  lectures de vendors.csv :", work["vendors"])
        print("  lectures de sales.csv :", work["sales"])
        print("  opérations :", work["operations"])
    if operations[0]:
        growth = operations[1] / operations[0]
        print(f"Marché 4 fois plus grand, opérations x {growth:.1f}")
