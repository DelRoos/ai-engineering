"""Tests de l'exercice « Filtrer et transformer avec des compréhensions »."""

import pytest
from exercice import affordable_products, clean_product_names, discounted_prices


def test_clean_product_names_nominal_et_vides():
    raw = ["  bissap ", "BEIGNET", "   ", "", "  ataya  "]
    result = clean_product_names(raw)
    assert result == ["Bissap", "Beignet", "Ataya"], (
        f"Pour {raw}, attendu ['Bissap', 'Beignet', 'Ataya'], obtenu {result!r}."
    )
    assert clean_product_names([]) == [], "Pour une liste vide, attendu []."
    assert clean_product_names(["  ", ""]) == [], (
        "Une liste ne contenant que des chaînes vides doit renvoyer []."
    )


def test_discounted_prices_nominal_et_limites():
    prices = [1000, 500, 250, 0]
    result = discounted_prices(prices, 20)
    assert result == [800, 400, 200, 0], (
        f"Réduction de 20 % sur {prices} : attendu [800, 400, 200, 0], obtenu {result!r}."
    )
    assert discounted_prices([300, 150], 0) == [300, 150], (
        "Avec 0 % de réduction, les prix doivent rester inchangés."
    )
    assert discounted_prices([300, 150], 100) == [0, 0], (
        "Avec 100 % de réduction, tous les prix doivent valoir 0."
    )
    assert discounted_prices([999], 10) == [899], (
        "La division entière 999 * 90 // 100 doit donner 899."
    )
    assert discounted_prices([], 15) == [], "Pour une liste vide, attendu []."


def test_discounted_prices_erreurs():
    with pytest.raises(ValueError):
        discounted_prices([500], -1)
    with pytest.raises(ValueError):
        discounted_prices([500], 101)
    with pytest.raises(ValueError):
        discounted_prices([500, -50], 10)


def test_affordable_products_nominal_et_limites():
    items = [("Beignet", 100), ("Bissap", 300), ("Bouye", 500), ("Eau", 0)]
    result = affordable_products(items, 300)
    assert result == ["Beignet", "Bissap", "Eau"], (
        f"Avec max_price=300 (inclus), attendu ['Beignet', 'Bissap', 'Eau'], obtenu {result!r}."
    )
    assert affordable_products(items, 0) == ["Eau"], (
        "Avec max_price=0, seul le produit à 0 FCFA doit être retenu."
    )
    assert affordable_products([], 500) == [], "Pour une liste vide, attendu []."


def test_affordable_products_erreur():
    with pytest.raises(ValueError):
        affordable_products([("Beignet", 100)], -1)
