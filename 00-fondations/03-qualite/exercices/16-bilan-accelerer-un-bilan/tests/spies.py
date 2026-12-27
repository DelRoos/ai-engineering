"""Objets espions : ils comptent les lectures des fichiers et les opérations.

Une opération est une valeur lue dans une vente, un texte comparé ou cherché, une addition
ou une comparaison de montants. Module sans test : pytest ne le collecte pas.
"""

import os
import sys

work = {"vendors": 0, "sales": 0, "operations": 0}
opened = {"vendors": 0, "sales": 0}
watched = {}


def reset(vendors_path, sales_path):
    """Remet les compteurs à zéro et surveille ces deux fichiers."""
    work.update(vendors=0, sales=0, operations=0)
    opened.update(vendors=0, sales=0)
    watched.clear()
    watched[os.path.realpath(vendors_path)] = "vendors"
    watched[os.path.realpath(sales_path)] = "sales"


def count_openings(event, args):
    """Compte chaque ouverture, même faite sans market_data.py."""
    if event == "open" and watched and isinstance(args[0], (str, bytes, os.PathLike)):
        name = watched.get(os.path.realpath(os.fsdecode(args[0])))
        if name:
            opened[name] += 1


sys.addaudithook(count_openings)


def count(name, original, wrap=lambda result: result):
    """Fabrique une méthode qui compte ses appels."""

    def method(self, *args):
        work["operations"] += 1
        return wrap(getattr(original, name)(self, *args))

    return method


def wrap_int(result):
    """Garde un montant espion, même après une addition."""
    return result if result is NotImplemented else CountingInt(result)


class CountingText(str):
    __slots__ = ()
    __eq__ = count("__eq__", str)
    __hash__ = count("__hash__", str)


class CountingInt(int):
    __add__ = count("__add__", int, wrap_int)
    __radd__ = count("__radd__", int, wrap_int)
    __lt__ = count("__lt__", int)
    __le__ = count("__le__", int)
    __gt__ = count("__gt__", int)
    __ge__ = count("__ge__", int)


class CountingSale(dict):
    __getitem__ = count("__getitem__", dict)
    get = count("get", dict)


def install(market_data):
    """Remplace les deux lectures par des versions qui comptent."""
    read_vendors, read_sales = market_data.read_vendors, market_data.read_sales

    def spy_vendors(path):
        work["vendors"] += 1
        return [CountingText(code) for code in read_vendors(path)]

    def spy_sales(path):
        work["sales"] += 1
        return [
            CountingSale(
                vendor=CountingText(sale["vendor"]),
                product=CountingText(sale["product"]),
                amount=CountingInt(sale["amount"]),
            )
            for sale in read_sales(path)
        ]

    market_data.read_vendors, market_data.read_sales = spy_vendors, spy_sales
