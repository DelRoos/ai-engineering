"""Tests de l'exercice « Numéroter le menu et calculer un panier »."""

import pytest
from exercice import cart_total, format_menu


def test_format_menu_nominal():
    products = ["Beignet simple", "Beignet coco", "Bissap"]
    result = format_menu(products)
    assert result == [
        "1. Beignet simple",
        "2. Beignet coco",
        "3. Bissap",
    ], f"Pour {products}, attendu numérotation à partir de 1, obtenu {result!r}."


def test_format_menu_vide():
    assert format_menu([]) == [], "Pour une liste vide, format_menu doit renvoyer []."


def test_cart_total_nominal():
    quantities = [3, 2, 1]
    unit_prices = [150, 200, 500]
    result = cart_total(quantities, unit_prices)
    assert result == 1350, (
        f"Pour quantités {quantities} et prix {unit_prices}, attendu 1350 FCFA, obtenu {result!r}."
    )


def test_cart_total_vide_et_zeros():
    assert cart_total([], []) == 0, "Pour deux listes vides, le total doit être 0."
    assert cart_total([0, 4], [500, 0]) == 0, (
        "Avec des quantités ou prix à 0, attendu 0 sans erreur."
    )


def test_cart_total_tailles_differentes():
    with pytest.raises(ValueError):
        cart_total([1, 2], [500])


def test_cart_total_valeurs_negatives():
    with pytest.raises(ValueError):
        cart_total([-1, 2], [500, 200])
    with pytest.raises(ValueError):
        cart_total([1, 2], [500, -200])
