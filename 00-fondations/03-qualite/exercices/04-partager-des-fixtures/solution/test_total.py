"""Tests de total_boxes : le stock vient de conftest.py."""

from stock import remove_boxes, total_boxes


def test_total_in_the_morning(pharmacy_stock):
    """Avant toute vente, le total compte les boîtes de tous les articles."""
    # 30 + 18 + 7
    assert total_boxes(pharmacy_stock) == 55


def test_total_after_a_sale(pharmacy_stock):
    """Après une vente, le total baisse seulement du nombre de boîtes vendues."""
    remove_boxes(pharmacy_stock, "vitamine C", 3)
    # 55 - 3
    assert total_boxes(pharmacy_stock) == 52
