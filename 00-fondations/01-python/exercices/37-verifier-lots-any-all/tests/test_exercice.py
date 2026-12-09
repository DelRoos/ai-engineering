"""Tests de l'exercice « Vérifier des lots avec any et all »."""

import pytest
from exercice import all_lots_valid, has_urgent_order, summarize_stock_alerts


def test_all_lots_valid_nominal_et_limites():
    valid_lots = [
        {"quantity": 1, "unit_price": 0},
        {"quantity": 10, "unit_price": 750},
    ]
    assert all_lots_valid(valid_lots) is True, (
        "Des lots avec quantity >= 1 et unit_price >= 0 doivent être valides."
    )
    assert all_lots_valid([{"quantity": 0, "unit_price": 500}]) is False, (
        "Un lot avec quantity == 0 doit être invalide (quantity > 0 exigé)."
    )
    assert all_lots_valid([{"quantity": 5, "unit_price": -1}]) is False, (
        "Un lot avec unit_price < 0 doit être invalide."
    )
    assert all_lots_valid([{"quantity": 5, "unit_price": 200}, {"quantity": 0, "unit_price": 200}]) is False, (
        "Un seul lot invalide doit faire renvoyer False."
    )
    assert all_lots_valid([]) is False, (
        "Une liste vide de lots doit renvoyer False (attention à all([]) == True)."
    )


def test_has_urgent_order_nominal_et_limites():
    orders = [
        {"amount": 50000, "urgent": False},
        {"amount": 15000, "urgent": True},
        {"amount": 25000, "urgent": True},
    ]
    assert has_urgent_order(orders, 25000) is True, (
        "Une commande urgente de exactement 25000 doit déclencher True (>= threshold)."
    )
    assert has_urgent_order(orders, 30000) is False, (
        "La commande à 50000 n'est pas urgente : attendu False."
    )
    assert has_urgent_order([{"amount": 0, "urgent": True}], 0) is True, (
        "Un seuil de 0 FCFA est valide et doit accepter une commande urgente de montant 0."
    )
    assert has_urgent_order([], 1000) is False, (
        "Pour une liste vide, attendu False."
    )


def test_has_urgent_order_erreur():
    with pytest.raises(ValueError):
        has_urgent_order([{"amount": 1000, "urgent": True}], -1)


def test_summarize_stock_alerts_nominal_et_limites():
    stock = {"Mil": 12, "Riz": 5, "Sucre": 0, "Huile": 4}
    rupture, bas = summarize_stock_alerts(stock, 5)
    assert rupture is True, "Sucre est à 0 : alerte_rupture doit valoir True."
    assert bas == ["Huile", "Sucre"], (
        f"Avec min_qty=5 (strictement inférieur), attendu ['Huile', 'Sucre'], obtenu {bas!r}."
    )

    rupture_ok, bas_ok = summarize_stock_alerts({"Mil": 10, "Riz": 6}, 5)
    assert rupture_ok is False, "Aucun stock <= 0 : alerte_rupture doit valoir False."
    assert bas_ok == [], f"Aucun produit sous 5 : attendu [], obtenu {bas_ok!r}."

    rupture_un, bas_un = summarize_stock_alerts({"Mil": 1}, 5)
    assert rupture_un is False and bas_un == ["Mil"], (
        "Un stock de 1 n'est pas en rupture (<= 0), mais est sous le seuil de 5."
    )
    assert summarize_stock_alerts({"Mil": 3}, 0) == (False, []), (
        "Un seuil min_qty=0 est valide : aucun produit sous 0."
    )
    assert summarize_stock_alerts({}, 5) == (False, []), (
        "Pour un stock vide, attendu (False, [])."
    )


def test_summarize_stock_alerts_erreur():
    with pytest.raises(ValueError):
        summarize_stock_alerts({"Mil": 3}, -1)
