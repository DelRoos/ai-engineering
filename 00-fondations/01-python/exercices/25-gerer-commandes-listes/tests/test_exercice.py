"""Tests de l'exercice « Gérer les commandes avec des listes et du slicing »."""

import pytest
from exercice import every_second_from, first_and_last, slice_orders


def test_first_and_last_nominal():
    orders = [1500, 3000, 2250, 4500]
    result = first_and_last(orders)
    assert result == [1500, 4500], (
        f"Pour {orders}, attendu [1500, 4500], obtenu {result!r}."
    )


def test_first_and_last_un_seul_element():
    result = first_and_last([750])
    assert result == [750, 750], (
        f"Pour une liste à un seul élément [750], attendu [750, 750], obtenu {result!r}."
    )


def test_first_and_last_vide():
    with pytest.raises(ValueError):
        first_and_last([])


def test_slice_orders_nominal():
    orders = [500, 1000, 1500, 2000, 2500]
    result = slice_orders(orders, 1, 4)
    assert result == [1000, 1500, 2000], (
        f"Pour tranche [1:4] de {orders}, attendu [1000, 1500, 2000], obtenu {result!r}."
    )


def test_slice_orders_bornes_limites():
    orders = [500, 1000, 1500]
    assert slice_orders(orders, 0, 2) == [500, 1000], (
        "Avec start=0 et end=2, attendu les deux premiers éléments."
    )
    assert slice_orders(orders, 2, 1) == [], (
        "Quand start >= end, le slicing doit renvoyer une liste vide []."
    )
    assert slice_orders(orders, 0, 0) == [], (
        "Avec start=0 et end=0, attendu une liste vide []."
    )


def test_slice_orders_bornes_negatives():
    with pytest.raises(ValueError):
        slice_orders([500, 1000], -1, 2)
    with pytest.raises(ValueError):
        slice_orders([500, 1000], 0, -1)


def test_every_second_from_nominal():
    items = ["A1", "B2", "C3", "D4", "E5"]
    result = every_second_from(items, 0)
    assert result == ["A1", "C3", "E5"], (
        f"Depuis l'indice 0 avec un pas de 2 sur {items}, attendu ['A1', 'C3', 'E5'], obtenu {result!r}."
    )
    result_from_one = every_second_from(items, 1)
    assert result_from_one == ["B2", "D4"], (
        f"Depuis l'indice 1 avec un pas de 2 sur {items}, attendu ['B2', 'D4'], obtenu {result_from_one!r}."
    )


def test_every_second_from_liste_vide_ou_start_grand():
    assert every_second_from([], 0) == [], "Sur une liste vide, attendu []."
    assert every_second_from(["X", "Y"], 5) == [], (
        "Si start dépasse la taille de la liste, attendu []."
    )


def test_every_second_from_start_negatif():
    with pytest.raises(ValueError):
        every_second_from(["A1", "B2"], -1)
