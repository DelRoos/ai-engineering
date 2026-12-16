"""Tests de l'exercice « Fonctions pures et portée pour gérer un stock »."""

import pytest
from exercice import (
    apply_restock,
    filter_low_stock,
    simulate_sales,
)


def test_apply_restock_purete_ajout_et_erreur():
    initial = {"Mil": 40, "Sorgho": 15}
    updated = apply_restock(initial, "Mil", 25)
    assert updated == {"Mil": 65, "Sorgho": 15}, (
        f"Stock attendu {{'Mil': 65, 'Sorgho': 15}}, obtenu {updated!r}."
    )
    assert initial == {"Mil": 40, "Sorgho": 15}, (
        "apply_restock doit être pure : le dictionnaire initial ne doit pas être modifié."
    )
    with_new = apply_restock(initial, "Maïs", 10)
    assert with_new == {"Mil": 40, "Sorgho": 15, "Maïs": 10}, (
        f"Un nouveau produit doit être ajouté avec sa quantité : obtenu {with_new!r}."
    )
    zero_add = apply_restock(initial, "Sorgho", 0)
    assert zero_add == {"Mil": 40, "Sorgho": 15}, (
        "Un ajout de 0 doit conserver le stock inchangé."
    )
    with pytest.raises(ValueError):
        apply_restock({"Mil": 10}, "Mil", -5)


def test_filter_low_stock_purete_seuil_et_erreur():
    initial = {"Mil": 40, "Sorgho": 15, "Niébé": 5, "Maïs": 10}
    low = filter_low_stock(initial, 15)
    assert low == {"Niébé": 5, "Maïs": 10}, (
        f"Seuls les produits strictement inférieurs à 15 doivent apparaître, obtenu {low!r}."
    )
    assert initial == {"Mil": 40, "Sorgho": 15, "Niébé": 5, "Maïs": 10}, (
        "filter_low_stock ne doit pas modifier le dictionnaire reçu."
    )
    assert filter_low_stock(initial, 0) == {}, (
        "Avec un seuil à 0 et des stocks positifs, le résultat doit être {}."
    )
    with pytest.raises(ValueError):
        filter_low_stock({"Mil": 10}, -1)


def test_simulate_sales_purete_limites_et_erreur():
    initial = {"Mil": 20, "Sorgho": 5}
    sales = [("Mil", 8), ("Sorgho", 10), ("Riz", 4), ("Mil", 0)]
    new_stock, total_sold = simulate_sales(initial, sales)
    assert new_stock == {"Mil": 12, "Sorgho": 0}, (
        f"Nouveau stock attendu {{'Mil': 12, 'Sorgho': 0}}, obtenu {new_stock!r}."
    )
    assert total_sold == 13, (
        f"Total vendu attendu 13 (8 Mil + 5 Sorgho + 0 Riz), obtenu {total_sold!r}."
    )
    assert initial == {"Mil": 20, "Sorgho": 5}, (
        "simulate_sales doit être pure : le stock initial ne doit pas être modifié."
    )
    empty_stock, empty_sold = simulate_sales(initial, [])
    assert empty_stock == {"Mil": 20, "Sorgho": 5} and empty_sold == 0, (
        "Sans ventes, le stock reste identique (copié) et le total vendu vaut 0."
    )
    with pytest.raises(ValueError):
        simulate_sales({"Mil": 10}, [("Mil", -2)])
