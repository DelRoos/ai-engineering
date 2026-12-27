"""Tests de référence du tarif des bagages. À ouvrir après avoir réussi."""

from luggage import luggage_fee


# Cas normaux : un poids au milieu de chaque tranche
def test_light_luggage_is_free():
    assert luggage_fee(8) == 0


def test_medium_luggage_pays_the_standard_fee():
    assert luggage_fee(25) == 2_000


def test_large_luggage_pays_the_heavy_fee():
    assert luggage_fee(55) == 5_000


# Cas limites : les deux poids voisins de chaque bord
def test_last_free_weight():
    assert luggage_fee(15) == 0


def test_first_weight_with_the_standard_fee():
    assert luggage_fee(16) == 2_000


def test_last_weight_with_the_standard_fee():
    assert luggage_fee(39) == 2_000


def test_first_weight_with_the_heavy_fee():
    assert luggage_fee(40) == 5_000
