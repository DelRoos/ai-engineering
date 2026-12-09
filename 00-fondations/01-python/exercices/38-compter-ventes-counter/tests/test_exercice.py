"""Tests de l'exercice « Compter les ventes avec Counter »."""

import pytest
from exercice import (
    count_articles,
    merge_daily_sales,
    missing_from_delivery,
    top_articles,
)


def test_count_articles_nominal_et_vide():
    sales = ["Gingembre", "Pagne", "Gingembre", "Bissap", "Gingembre", "Pagne"]
    result = count_articles(sales)
    assert result == {"Gingembre": 3, "Pagne": 2, "Bissap": 1}, (
        f"Comptage inattendu : attendu {{'Gingembre': 3, 'Pagne': 2, 'Bissap': 1}}, obtenu {result!r}."
    )
    assert count_articles([]) == {}, (
        "Pour une liste vide, count_articles doit renvoyer un dictionnaire vide {}."
    )


def test_top_articles_nominal_et_limites():
    sales = ["Mil", "Sorgho", "Mil", "Mil", "Niébé", "Sorgho"]
    top2 = top_articles(sales, 2)
    assert top2 == [("Mil", 3), ("Sorgho", 2)], (
        f"Top 2 attendu [('Mil', 3), ('Sorgho', 2)], obtenu {top2!r}."
    )
    assert top_articles(sales, 0) == [], (
        "Avec n=0, top_articles doit renvoyer une liste vide []."
    )
    assert top_articles(sales, 10) == [("Mil", 3), ("Sorgho", 2), ("Niébé", 1)], (
        "Si n dépasse le nombre d'articles distincts, tous les articles doivent être renvoyés."
    )
    assert top_articles([], 3) == [], (
        "Pour une liste vide, top_articles doit renvoyer []."
    )


def test_top_articles_erreur():
    with pytest.raises(ValueError):
        top_articles(["Mil", "Sorgho"], -1)


def test_merge_daily_sales_nominal_et_vide():
    day1 = ["Pagne", "Pagne", "Savon"]
    day2 = ["Savon", "Huile", "Pagne"]
    merged = merge_daily_sales(day1, day2)
    assert merged == {"Pagne": 3, "Savon": 2, "Huile": 1}, (
        f"Fusion attendue {{'Pagne': 3, 'Savon': 2, 'Huile': 1}}, obtenu {merged!r}."
    )
    assert merge_daily_sales([], ["Huile"]) == {"Huile": 1}, (
        "Si le jour 1 est vide, la fusion doit contenir les ventes du jour 2."
    )
    assert merge_daily_sales([], []) == {}, (
        "Si les deux jours sont vides, la fusion doit renvoyer {}."
    )


def test_missing_from_delivery_nominal_et_surplus():
    ordered = ["Riz", "Riz", "Sucre", "Huile"]
    delivered = ["Riz", "Huile", "Huile", "Thé"]
    missing = missing_from_delivery(ordered, delivered)
    assert missing == {"Riz": 1, "Sucre": 1}, (
        f"Manquants attendus {{'Riz': 1, 'Sucre': 1}} (sans surplus négatif), obtenu {missing!r}."
    )
    assert missing_from_delivery(["Riz"], ["Riz"]) == {}, (
        "Si tout a été livré, missing_from_delivery doit renvoyer {}."
    )
    assert missing_from_delivery([], ["Riz"]) == {}, (
        "Si rien n'a été commandé, missing_from_delivery doit renvoyer {}."
    )
