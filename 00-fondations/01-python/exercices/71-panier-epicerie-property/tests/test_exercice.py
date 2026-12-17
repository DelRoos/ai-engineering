"""Tests de l'exercice « Panier d'épicerie et attributs calculés avec property »."""

import pytest
from exercice import ProductItem


def test_product_item_properties_et_validation():
    item = ProductItem("Jus de bissap", 500, quantity=4, discount_rate=0.1)

    assert item.name == "Jus de bissap", f"Nom attendu 'Jus de bissap', obtenu {item.name!r}."
    assert item.unit_price == 500, f"Prix attendu 500, obtenu {item.unit_price!r}."
    assert item.quantity == 4, f"Quantité attendue 4, obtenu {item.quantity!r}."
    assert item.discount_rate == 0.1, f"Remise attendue 0.1, obtenu {item.discount_rate!r}."
    assert item.subtotal == 1800, f"Sous-total attendu 1800, obtenu {item.subtotal!r}."
    assert item.is_in_stock is True, "is_in_stock doit valoir True quand quantity > 0."

    item.quantity = 0
    assert item.is_in_stock is False, (
        "is_in_stock doit passer à False quand quantity vaut 0."
    )
    assert item.subtotal == 0, f"Sous-total attendu 0 pour quantité nulle, obtenu {item.subtotal!r}."

    item.quantity = 3
    item.unit_price = 650
    item.discount_rate = 0.0
    assert item.subtotal == 1950, (
        f"Sous-total recalculé attendu 1950, obtenu {item.subtotal!r}."
    )

    with pytest.raises(AttributeError):
        item.subtotal = 100  # type: ignore[misc]
    with pytest.raises(AttributeError):
        item.is_in_stock = False  # type: ignore[misc]


def test_product_item_valeurs_limites_et_erreurs():
    with pytest.raises(ValueError):
        ProductItem("Gingembre", 0)
    with pytest.raises(ValueError):
        ProductItem("Gingembre", -100)
    with pytest.raises(ValueError):
        ProductItem("Gingembre", 300, quantity=-1)
    with pytest.raises(ValueError):
        ProductItem("Gingembre", 300, discount_rate=-0.05)
    with pytest.raises(ValueError):
        ProductItem("Gingembre", 300, discount_rate=1.0)

    item = ProductItem("Pain de singe", 400)
    assert item.quantity == 1, "La quantité par défaut doit valoir 1."
    assert item.is_in_stock is True, "is_in_stock doit valoir True quand quantity == 1."
    assert item.discount_rate == 0.0, "La remise par défaut doit valoir 0.0."

    min_item = ProductItem("Bonbon", 1)
    assert min_item.unit_price == 1, "Un prix unitaire de 1 FCFA doit être accepté."

    with pytest.raises(ValueError):
        item.unit_price = 0
    with pytest.raises(ValueError):
        item.quantity = -2
    with pytest.raises(ValueError):
        item.discount_rate = 1.0
    with pytest.raises(ValueError):
        item.discount_rate = -0.1

    assert item.unit_price == 400, (
        "Un setter qui échoue ne doit pas modifier unit_price."
    )
    assert item.quantity == 1, "Un setter qui échoue ne doit pas modifier quantity."
    assert item.discount_rate == 0.0, (
        "Un setter qui échoue ne doit pas modifier discount_rate."
    )
