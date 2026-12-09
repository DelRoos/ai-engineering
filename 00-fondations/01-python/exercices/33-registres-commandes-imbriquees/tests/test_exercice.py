"""Tests de l'exercice « Registre de commandes avec des données imbriquées »."""

import pytest
from exercice import (
    aggregate_quantities_by_product,
    compute_orders_total,
    orders_for_client,
)


def _sample_orders() -> list[dict]:
    return [
        {"client": "Awa", "product": "Beignet", "quantity": 6, "unit_price": 100},
        {"client": "Moussa", "product": "Bissap", "quantity": 2, "unit_price": 250},
        {"client": "Awa", "product": "Bissap", "quantity": 3, "unit_price": 250},
        {"client": "Kadiatou", "product": "Beignet", "quantity": 4, "unit_price": 100},
    ]


def test_compute_orders_total_nominal_et_vide():
    orders = _sample_orders()
    # 6*100 + 2*250 + 3*250 + 4*100 = 600 + 500 + 750 + 400 = 2250
    assert compute_orders_total(orders) == 2250, (
        f"Total attendu 2250 FCFA, obtenu {compute_orders_total(orders)!r}."
    )
    assert compute_orders_total([]) == 0, (
        "Pour une liste de commandes vide, attendu 0 FCFA."
    )


def test_compute_orders_total_valeurs_nulles_et_negatives():
    zero_order = [{"client": "Test", "product": "Eau", "quantity": 0, "unit_price": 0}]
    assert compute_orders_total(zero_order) == 0, (
        "Une quantité ou un prix à 0 doit être accepté et donner 0."
    )
    with pytest.raises(ValueError):
        compute_orders_total(
            [{"client": "Awa", "product": "Beignet", "quantity": -1, "unit_price": 100}]
        )
    with pytest.raises(ValueError):
        compute_orders_total(
            [{"client": "Awa", "product": "Beignet", "quantity": 2, "unit_price": -100}]
        )


def test_aggregate_quantities_by_product_nominal_et_vide():
    orders = _sample_orders()
    result = aggregate_quantities_by_product(orders)
    assert result == {"Beignet": 10, "Bissap": 5}, (
        f"Attendu {{'Beignet': 10, 'Bissap': 5}}, obtenu {result!r}."
    )
    assert aggregate_quantities_by_product([]) == {}, (
        "Pour une liste vide, attendu un dictionnaire vide {}."
    )


def test_orders_for_client_nominal_copie_et_absent():
    orders = _sample_orders()
    awa_orders = orders_for_client(orders, "Awa")
    assert len(awa_orders) == 2, (
        f"Awa a 2 commandes, obtenu {len(awa_orders)}."
    )
    assert awa_orders[0]["product"] == "Beignet" and awa_orders[1]["product"] == "Bissap", (
        f"Commandes d'Awa inattendues : {awa_orders!r}."
    )
    # Vérifie que la modification d'une copie n'altère pas l'original
    awa_orders[0]["quantity"] = 999
    assert orders[0]["quantity"] == 6, (
        "Modifier une commande renvoyée ne doit pas modifier la liste d'origine."
    )
    assert orders_for_client(orders, "Inconnu") == [], (
        "Pour un client sans commande, attendu une liste vide []."
    )
