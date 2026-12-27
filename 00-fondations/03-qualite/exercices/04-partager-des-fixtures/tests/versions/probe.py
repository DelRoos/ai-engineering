"""Tests ajoutés par le correcteur : le stock est-il neuf pour chaque test ?"""

FIRST_STOCK = {}


def test_probe_empties_the_stock(pharmacy_stock):
    FIRST_STOCK.update(pharmacy_stock)
    pharmacy_stock.clear()


def test_probe_gets_a_new_stock(pharmacy_stock):
    assert pharmacy_stock == FIRST_STOCK
