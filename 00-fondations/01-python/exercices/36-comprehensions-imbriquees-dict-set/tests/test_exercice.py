"""Tests de l'exercice « Compréhensions imbriquées, dictionnaires et ensembles »."""

import pytest
from exercice import build_price_index, flatten_and_filter_items, unique_categories


def test_flatten_and_filter_items_nominal_et_limites():
    baskets = [["  Riz ", "Eau", "  "], ["Attiéké", "  Sel  "], []]
    result = flatten_and_filter_items(baskets, min_length=4)
    assert result == ["Attiéké"], (
        f"Avec min_length=4, seul 'Attiéké' (7 lettres) est attendu, obtenu {result!r}."
    )
    result_3 = flatten_and_filter_items(baskets, min_length=3)
    assert result_3 == ["Riz", "Eau", "Attiéké", "Sel"], (
        f"Avec min_length=3 (inclus), attendu ['Riz', 'Eau', 'Attiéké', 'Sel'], obtenu {result_3!r}."
    )
    assert flatten_and_filter_items([["  Riz ", "A", "  "]]) == ["Riz", "A"], (
        "Par défaut (min_length=1), les articles d'une seule lettre doivent être gardés."
    )
    assert flatten_and_filter_items(baskets) == ["Riz", "Eau", "Attiéké", "Sel"], (
        "Par défaut (min_length=1), tous les articles non vides doivent être gardés."
    )
    assert flatten_and_filter_items([]) == [], "Pour une liste vide, attendu []."


def test_flatten_and_filter_items_erreur():
    with pytest.raises(ValueError):
        flatten_and_filter_items([["Riz"]], min_length=0)


def test_build_price_index_nominal_et_doublon():
    products = [("  Beignet  ", 100), ("Bissap", 250), ("Ataya", 0)]
    result = build_price_index(products)
    assert result == {"Beignet": 100, "Bissap": 250, "Ataya": 0}, (
        f"Index des prix inattendu : obtenu {result!r}."
    )
    assert isinstance(result, dict), (
        f"build_price_index doit renvoyer un dict, pas {type(result).__name__}."
    )
    assert build_price_index([]) == {}, "Pour une liste vide, attendu {}."


def test_build_price_index_erreurs():
    with pytest.raises(ValueError):
        build_price_index([("   ", 100)])
    with pytest.raises(ValueError):
        build_price_index([("Beignet", -5)])


def test_unique_categories_nominal_et_vides():
    items = [
        {"name": "Bissap", "category": "  Boisson "},
        {"name": "Ataya", "category": "BOISSON"},
        {"name": "Beignet", "category": "Patisserie"},
        {"name": "Eau", "category": "   "},
        {"name": "Sucre"},
    ]
    result = unique_categories(items)
    assert result == {"boisson", "patisserie"}, (
        f"Catégories attendues {{'boisson', 'patisserie'}}, obtenu {result!r}."
    )
    assert isinstance(result, set), (
        f"unique_categories doit renvoyer un set, pas {type(result).__name__}."
    )
    assert unique_categories([]) == set(), "Pour une liste vide, attendu set()."
