"""Tests de l'exercice « Bilan des ventes en parcourant un dictionnaire »."""

import pytest
from exercice import best_selling_product, filter_above_threshold, total_revenue


def test_total_revenue_nominal_et_vide():
    sales = {"Beignet": 4500, "Bissap": 3250, "Gnamakoudji": 1800}
    assert total_revenue(sales) == 9550, (
        f"Pour {sales}, attendu 9550 FCFA, obtenu {total_revenue(sales)!r}."
    )
    assert total_revenue({}) == 0, (
        "Pour un dictionnaire vide, total_revenue doit renvoyer 0."
    )


def test_best_selling_product_nominal():
    sales = {"Bissap": 3250, "Beignet": 6000, "Ataya": 1500}
    result = best_selling_product(sales)
    assert result == "Beignet", (
        f"Pour {sales}, attendu 'Beignet', obtenu {result!r}."
    )


def test_best_selling_product_egalite_et_montant_nul():
    sales_tie = {"Mil": 2000, "Riz": 2000, "Sucre": 1000}
    assert best_selling_product(sales_tie) == "Mil", (
        "En cas d'égalité, le premier produit rencontré ('Mil') doit être renvoyé."
    )
    sales_zero = {"Échantillon": 0}
    assert best_selling_product(sales_zero) == "Échantillon", (
        "Avec un seul produit à 0 FCFA, attendu 'Échantillon'."
    )


def test_best_selling_product_vide():
    with pytest.raises(ValueError):
        best_selling_product({})


def test_filter_above_threshold_nominal_et_borne():
    sales = {"Beignet": 5000, "Bissap": 2000, "Eau": 800, "Bouye": 2000}
    result = filter_above_threshold(sales, 2000)
    assert result == {"Beignet": 5000, "Bissap": 2000, "Bouye": 2000}, (
        f"Les produits >= 2000 FCFA sont attendus (borne incluse), obtenu {result!r}."
    )
    assert sales == {"Beignet": 5000, "Bissap": 2000, "Eau": 800, "Bouye": 2000}, (
        "Le dictionnaire d'origine sales ne doit pas être modifié."
    )


def test_filter_above_threshold_seuil_nul_et_negatif():
    sales = {"Beignet": 500, "Eau": 0}
    assert filter_above_threshold(sales, 0) == {"Beignet": 500, "Eau": 0}, (
        "Avec min_amount=0, tous les produits >= 0 doivent être conservés."
    )
    with pytest.raises(ValueError):
        filter_above_threshold(sales, -1)
