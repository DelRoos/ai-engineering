"""Tests de l'exercice « Trier et filtrer un catalogue avec lambda »."""

import pytest
from exercice import (
    filter_products,
    sort_by_stock_then_price,
    sort_products,
    transform_prices,
)

CATALOG = [
    {"name": "Bissap", "price": 1200, "stock": 5},
    {"name": "Mil", "price": 750, "stock": 12},
    {"name": "Mangues", "price": 900, "stock": 12},
    {"name": "Arachides", "price": 1500, "stock": 0},
]


def test_sort_products_ordre_et_non_mutation():
    original = [dict(item) for item in CATALOG]
    by_price = sort_products(original, key_fn=lambda p: p["price"])
    assert [p["name"] for p in by_price] == ["Mil", "Mangues", "Bissap", "Arachides"], (
        f"Tri croissant par prix inattendu : {by_price!r}."
    )
    assert [p["name"] for p in original] == ["Bissap", "Mil", "Mangues", "Arachides"], (
        "La liste d'origine ne doit pas être modifiée par sort_products."
    )

    by_price_desc = sort_products(original, key_fn=lambda p: p["price"], reverse=True)
    assert [p["name"] for p in by_price_desc] == ["Arachides", "Bissap", "Mangues", "Mil"], (
        f"Tri décroissant par prix inattendu : {by_price_desc!r}."
    )


def test_filter_products_nominal_et_vide():
    in_stock = filter_products(CATALOG, lambda p: int(p["stock"]) > 0)
    assert [p["name"] for p in in_stock] == ["Bissap", "Mil", "Mangues"], (
        f"Produits en stock attendus ['Bissap', 'Mil', 'Mangues'], obtenu {in_stock!r}."
    )
    none_match = filter_products(CATALOG, lambda p: int(p["price"]) > 5000)
    assert none_match == [], f"Aucun produit ne devrait correspondre, obtenu {none_match!r}."


def test_sort_by_stock_then_price():
    result = sort_by_stock_then_price(CATALOG)
    assert [p["name"] for p in result] == ["Mil", "Mangues", "Bissap", "Arachides"], (
        f"Attendu stock décroissant puis prix croissant (Mil, Mangues, Bissap, Arachides), obtenu {[p['name'] for p in result]!r}."
    )
    assert sort_by_stock_then_price([]) == [], "Une liste vide doit renvoyer une liste vide."


def test_transform_prices_nominal_et_erreurs():
    discounted = transform_prices([1000, 2500, 0], lambda x: x - 100 if x >= 500 else x)
    assert discounted == [900, 2400, 0], (
        f"Prix transformés attendus [900, 2400, 0], obtenu {discounted!r}."
    )
    assert transform_prices([], lambda x: x * 2) == [], (
        "Une liste vide de prix doit renvoyer []."
    )
    with pytest.raises(ValueError):
        transform_prices([1000, -50], lambda x: x)
