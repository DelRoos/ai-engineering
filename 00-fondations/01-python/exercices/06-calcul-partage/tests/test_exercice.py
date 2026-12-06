"""Tests de l'exercice « Partage des beignets et capacité du plateau »."""

import pytest
from exercice import compute_tray_capacity, split_into_boxes


def test_partage_avec_reste():
    result = split_into_boxes(47, 12)
    assert result == (3, 11), (
        f"Pour 47 beignets en boîtes de 12, attendu (3, 11), obtenu {result}. "
        "Utilise // pour les boîtes pleines et % pour le reste."
    )


def test_partage_exact():
    result = split_into_boxes(36, 6)
    assert result == (6, 0), (
        f"Pour 36 beignets en boîtes de 6, attendu (6, 0), obtenu {result}."
    )


def test_partage_moins_que_boite():
    result = split_into_boxes(5, 8)
    assert result == (0, 5), (
        f"Pour 5 beignets et des boîtes de 8, on obtient 0 boîte pleine et 5 restants, "
        f"obtenu {result}."
    )


def test_partage_zero_beignet():
    result = split_into_boxes(0, 10)
    assert result == (0, 0), (
        f"Pour 0 beignet, attendu (0, 0), obtenu {result}."
    )


def test_partage_boite_de_un():
    result = split_into_boxes(5, 1)
    assert result == (5, 0), (
        f"Pour 5 beignets en boîtes de 1, attendu (5, 0), obtenu {result}."
    )


def test_boite_invalide():
    with pytest.raises(ValueError):
        split_into_boxes(20, 0)


def test_capacite_plateau():
    result = compute_tray_capacity(7)
    assert result == 49, (
        f"Pour un plateau carré de côté 7, attendu 49 (7 ** 2), obtenu {result}. "
        "Attention à bien utiliser ** 2 et non * 2."
    )


def test_capacite_plateau_petit_et_nul():
    assert compute_tray_capacity(0) == 0, "Un plateau de côté 0 contient 0 beignet."
    assert compute_tray_capacity(1) == 1, "Un plateau de côté 1 contient 1 beignet."
    assert compute_tray_capacity(3) == 9, "Un plateau de côté 3 contient 9 beignets."
