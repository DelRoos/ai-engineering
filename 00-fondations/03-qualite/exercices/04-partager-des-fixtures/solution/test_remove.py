"""Tests de remove_boxes : le stock vient de conftest.py."""

from stock import remove_boxes


def test_remove_some_boxes(pharmacy_stock):
    """Une vente ordinaire : l'article perd les boîtes vendues."""
    remove_boxes(pharmacy_stock, "aspirine", 4)
    assert pharmacy_stock["aspirine"] == 26


def test_remove_last_boxes(pharmacy_stock):
    """On peut vendre toutes les boîtes d'un article : il en reste zéro."""
    remove_boxes(pharmacy_stock, "pansements", 7)
    assert pharmacy_stock["pansements"] == 0
