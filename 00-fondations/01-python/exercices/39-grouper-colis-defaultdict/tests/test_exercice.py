"""Tests de l'exercice « Regrouper des colis avec defaultdict »."""

import pytest
from exercice import (
    group_parcels_by_city,
    sum_weights_by_category,
    unique_senders_by_city,
)


def test_group_parcels_by_city_nominal_et_vide():
    parcels = [
        ("Sikasso", "C-101"),
        ("Ségou", "C-102"),
        ("Sikasso", "C-103"),
        ("Mopti", "C-104"),
    ]
    result = group_parcels_by_city(parcels)
    assert result == {
        "Sikasso": ["C-101", "C-103"],
        "Ségou": ["C-102"],
        "Mopti": ["C-104"],
    }, f"Regroupement inattendu par ville : obtenu {result!r}."
    assert group_parcels_by_city([]) == {}, (
        "Pour une liste vide de colis, attendu un dictionnaire vide {}."
    )


def test_sum_weights_by_category_nominal_et_limites():
    items = [
        ("Céréales", 25),
        ("Textiles", 10),
        ("Céréales", 15),
        ("Épices", 0),
    ]
    result = sum_weights_by_category(items)
    assert result == {"Céréales": 40, "Textiles": 10, "Épices": 0}, (
        f"Cumul des poids attendu {{'Céréales': 40, 'Textiles': 10, 'Épices': 0}}, obtenu {result!r}."
    )
    assert sum_weights_by_category([]) == {}, (
        "Pour une liste vide d'articles, attendu {}."
    )


def test_sum_weights_by_category_erreur():
    with pytest.raises(ValueError):
        sum_weights_by_category([("Céréales", 10), ("Textiles", -2)])


def test_unique_senders_by_city_nominal_et_vide():
    records = [
        ("Bamako", "Kadiatou"),
        ("Kayes", "Oumar"),
        ("Bamako", "Seydou"),
        ("Bamako", "Kadiatou"),
    ]
    result = unique_senders_by_city(records)
    assert result == {
        "Bamako": {"Kadiatou", "Seydou"},
        "Kayes": {"Oumar"},
    }, f"Expéditeurs uniques attendus {{'Bamako': {{'Kadiatou', 'Seydou'}}, 'Kayes': {{'Oumar'}}}}, obtenu {result!r}."
    assert unique_senders_by_city([]) == {}, (
        "Pour une liste vide d'enregistrements, attendu {}."
    )
