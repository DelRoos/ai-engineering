"""Tests de l'exercice « Calcul de remise et frais de livraison »."""

import math

from exercice import compute_order_total


def test_commande_avec_remise_et_livraison():
    result = compute_order_total(1500, 4, 20, 1000)
    expected = 5800.0
    assert math.isclose(result, expected, rel_tol=1e-9), (
        f"Pour 4 boîtes à 1500 FCFA avec 20 % de remise et 1000 FCFA de livraison, "
        f"attendu {expected}, obtenu {result}. "
        "Vérifie les parenthèses autour de (1 - discount_percent / 100) et ajoute la livraison après la remise."
    )


def test_commande_sans_remise():
    result = compute_order_total(800, 3, 0, 500)
    expected = 2900.0
    assert math.isclose(result, expected, rel_tol=1e-9), (
        f"Sans remise (0 %), pour 3 boîtes à 800 FCFA et 500 FCFA de livraison, "
        f"attendu {expected}, obtenu {result}."
    )


def test_commande_sans_livraison():
    result = compute_order_total(2000, 5, 15, 0)
    expected = 8500.0
    assert math.isclose(result, expected, rel_tol=1e-9), (
        f"Pour 5 boîtes à 2000 FCFA avec 15 % de remise et 0 FCFA de livraison, "
        f"attendu {expected}, obtenu {result}."
    )


def test_quantite_nulle_avec_livraison():
    result = compute_order_total(1200, 0, 10, 750)
    expected = 750.0
    assert math.isclose(result, expected, rel_tol=1e-9), (
        f"Pour 0 boîte commandée, seuls les frais de livraison (750 FCFA) restent dus, "
        f"obtenu {result}."
    )


def test_remise_totale():
    result = compute_order_total(1000, 2, 100, 600)
    expected = 600.0
    assert math.isclose(result, expected, rel_tol=1e-9), (
        f"Avec 100 % de remise sur les boîtes, il ne reste que la livraison (600 FCFA), "
        f"obtenu {result}."
    )
